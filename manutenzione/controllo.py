#!/usr/bin/env python3
"""Controllo di manutenzione del sito Metodo Nutrizione.

Uso (dalla cartella principale del progetto):
    python3 manutenzione/controllo.py            # controllo completo, scrive il report
    python3 manutenzione/controllo.py --veloce   # senza browser e senza Lighthouse

Scrive manutenzione/report/AAAA-MM-GG.md e aggiunge una riga a manutenzione/storico.csv.
Esce con codice 1 se c'è almeno un PROBLEMA.
"""
from __future__ import annotations
import csv, datetime as dt, html.parser, json, os, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITO = ROOT / "sito"
LIVE = "https://metodo-nutrizione.netlify.app"
PROVA_3D = "https://metodo-nutrizionev2.netlify.app"
EMAIL = "metodonutrizioneagency@gmail.com"
PIVA = "17720281009"
SEDE = "Via Portuense 447"
PAROLE_VIETATE = ["garantit", "esplod", "triplic", "raddoppi", "miracol", "Gabriele", "Intoppa", "dimagrimento assicurato"]
CAMPI_MODULO = ["name", "whatsapp", "instagram", "modalita", "note", "consenso_privacy", "_honey", "form-name"]
HEADER_SICUREZZA = ["x-content-type-options", "referrer-policy", "x-frame-options", "strict-transport-security"]
LIGHTHOUSE_MIN = {"performance": 50, "accessibility": 95, "best-practices": 95, "seo": 90}

risultati: list[tuple[str, str, str]] = []  # (livello, area, messaggio)
metriche: dict[str, str] = {}


def esito(livello: str, area: str, msg: str) -> None:
    risultati.append((livello, area, msg))


def curl(url: str, *extra: str, timeout: int = 25) -> tuple[int, dict, bytes, float]:
    """Scarica un URL con curl (rispetta il proxy). Ritorna stato, header, corpo, secondi."""
    hdr = ROOT / ".mn-header.tmp"
    out = subprocess.run(["curl", "-sS", "-L", "--max-time", str(timeout), "-D", str(hdr), "-w", "\n%{http_code} %{time_total}", *extra, url],
                         capture_output=True)
    body, _, tail = out.stdout.rpartition(b"\n")
    try:
        code, secs = tail.decode().split()
        code, secs = int(code), float(secs)
    except ValueError:
        code, secs = 0, 0.0
    headers = {}
    if hdr.exists():
        for line in hdr.read_text(errors="ignore").splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                headers[k.strip().lower()] = v.strip()
        hdr.unlink()
    return code, headers, body, secs


class Raccogli(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.hrefs, self.srcs, self.inputs, self.metas, self.imgs_senza_alt = set(), [], [], [], {}, 0
        self.form_attrs, self.title = {}, ""
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "a" and a.get("href"):
            self.hrefs.append(a["href"])
        if tag in ("img", "script", "link", "source") and (a.get("src") or (tag == "link" and a.get("href"))):
            self.srcs.append(a.get("src") or a.get("href"))
        if tag == "img" and "alt" not in a:
            self.imgs_senza_alt += 1
        if tag in ("input", "select", "textarea") and a.get("name"):
            self.inputs.append(a["name"])
        if tag == "meta":
            key = a.get("name") or a.get("property")
            if key:
                self.metas[key] = a.get("content", "")
        if tag == "form":
            self.form_attrs = a
        if tag == "title":
            self._in_title = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def leggi(path: Path) -> tuple[str, Raccogli]:
    testo = path.read_text(encoding="utf-8")
    r = Raccogli()
    r.feed(testo)
    return testo, r


# ---------------------------------------------------------------- controlli
def controllo_build():
    prima = subprocess.run(["git", "status", "--porcelain", "sito"], cwd=ROOT, capture_output=True, text=True).stdout
    b = subprocess.run([sys.executable, "sorgenti/build.py"], cwd=ROOT, capture_output=True, text=True)
    if b.returncode:
        esito("PROBLEMA", "Build", "sorgenti/build.py non funziona: " + b.stderr.strip()[-300:])
        return
    dopo = subprocess.run(["git", "status", "--porcelain", "sito"], cwd=ROOT, capture_output=True, text=True).stdout
    if dopo != prima:
        esito("PROBLEMA", "Build", "sito/ non era allineato ai sorgenti: il build ha cambiato dei file (da controllare e pubblicare).")
    else:
        esito("OK", "Build", "Il build funziona e sito/ è allineato ai sorgenti.")


def controllo_statico():
    pagine = {p.name: leggi(p) for p in SITO.glob("*.html")}
    for nome, (testo, r) in pagine.items():
        # ancore e file locali
        rotti = [h for h in r.hrefs if h.startswith("#") and len(h) > 1 and h[1:] not in r.ids]
        for h in r.hrefs + r.srcs:
            if re.match(r"^(https?:|mailto:|tel:|#|data:|javascript:|/\.netlify)", h) or not h:
                continue
            f = (SITO / h.split("#")[0].split("?")[0].lstrip("/"))
            if h.split("#")[0] and not f.exists():
                rotti.append(h)
        if rotti:
            esito("PROBLEMA", "Link", f"{nome}: link interni rotti: {', '.join(sorted(set(rotti)))}")
        if r.imgs_senza_alt:
            esito("ATTENZIONE", "Accessibilità", f"{nome}: {r.imgs_senza_alt} immagini senza testo alternativo.")
        vis = re.sub(r"<script.*?</script>|<style.*?</style>", " ", testo, flags=re.S)
        vis = re.sub(r"<[^>]+>", " ", vis)
        trovate = [w for w in PAROLE_VIETATE if re.search(w, vis, re.I)]
        if trovate:
            esito("PROBLEMA", "Testi", f"{nome}: parole vietate dalle regole del progetto: {', '.join(trovate)}")
        if nome == "index.html" and r.metas.get("robots", "").startswith("noindex"):
            esito("PROBLEMA", "SEO", f"{nome}: la pagina chiede a Google di NON indicizzarla (noindex).")
        if not r.metas.get("mn-build"):
            esito("ATTENZIONE", "Build", f"{nome}: manca l'impronta di versione (meta mn-build).")
    testo, r = pagine["index.html"]
    mancanti = [c for c in CAMPI_MODULO if c not in r.inputs]
    if mancanti:
        esito("PROBLEMA", "Modulo", "Campi del modulo mancanti: " + ", ".join(mancanti))
    if EMAIL not in r.form_attrs.get("action", ""):
        esito("PROBLEMA", "Modulo", "L'action del modulo non punta più a FormSubmit con l'email dell'agenzia.")
    if r.form_attrs.get("data-netlify") != "true":
        esito("PROBLEMA", "Modulo", "Il modulo non è più registrato per Netlify Forms (data-netlify).")
    if "#form-fail" not in testo or "toFormSubmit" not in testo:
        esito("PROBLEMA", "Modulo", "Manca l'invio doppio o il messaggio di errore del modulo.")
    if not mancanti:
        esito("OK", "Modulo", "Struttura del modulo completa (campi, Netlify Forms, FormSubmit, messaggio di errore).")
    for k in ("description", "og:title", "og:image", "og:url"):
        if not r.metas.get(k):
            esito("ATTENZIONE", "SEO", f"index.html: manca il meta {k}.")
    if not (20 <= len(r.title.strip()) <= 75):
        esito("ATTENZIONE", "SEO", f"Titolo della pagina lungo {len(r.title.strip())} caratteri (consigliato 20–75).")
    privacy = pagine.get("privacy.html", ("", None))[0]
    for dato, nome in ((EMAIL, "email"), (PIVA, "P.IVA"), (SEDE, "sede")):
        if dato not in privacy:
            esito("PROBLEMA", "Privacy", f"Nella privacy manca {nome}.")
    m = re.search(r"Ultimo aggiornamento:\s*([a-zà]+)\s+(\d{4})", privacy)
    if m and int(m.group(2)) < dt.date.today().year - 1:
        esito("ATTENZIONE", "Privacy", f"Privacy aggiornata l'ultima volta a {m.group(1)} {m.group(2)}: va riletta.")
    peso = (SITO / "index.html").stat().st_size / 1024
    metriche["peso_index_kb"] = f"{peso:.0f}"
    esito("OK" if peso < 1200 else "ATTENZIONE", "Prestazioni", f"Peso di index.html: {peso:.0f} KB (font e three.js inclusi).")
    if "META_PIXEL_ID = \"\"" in (ROOT / "sorgenti/build.py").read_text():
        esito("INFO", "Da fare", "Pixel di Meta non ancora impostato (manca l'ID).")


def controllo_online():
    for pagina in ("index.html", "privacy.html", "grazie.html"):
        url = LIVE + ("/" if pagina == "index.html" else "/" + pagina)
        code, headers, body, secs = curl(url)
        if code != 200:
            esito("PROBLEMA", "Online", f"{url} risponde {code}.")
            continue
        if pagina == "index.html":
            metriche["tempo_risposta_s"] = f"{secs:.2f}"
            mancanti = [h for h in HEADER_SICUREZZA if h not in headers]
            if mancanti:
                esito("ATTENZIONE", "Sicurezza", "Header di sicurezza mancanti: " + ", ".join(mancanti))
            if "noindex" in headers.get("x-robots-tag", ""):
                esito("PROBLEMA", "SEO", "Il sito online ha l'header X-Robots-Tag noindex.")
        locale = re.search(rb'name="mn-build" content="([0-9a-f]+)"', (SITO / pagina).read_bytes())
        online = re.search(rb'name="mn-build" content="([0-9a-f]+)"', body)
        if locale and (not online or online.group(1) != locale.group(1)):
            esito("PROBLEMA", "Online", f"{pagina}: il sito online NON è l'ultima versione del repository (deploy fallito, in corso o in pausa per i crediti Netlify: vedi ISTRUZIONI).")
        elif locale:
            esito("OK", "Online", f"{pagina} online risponde in {secs:.2f} s ed è l'ultima versione.")
    code, _, _, _ = curl(LIVE + "/og-image.jpg", "-o", os.devnull)
    if code != 200:
        esito("PROBLEMA", "SEO", f"Immagine di anteprima social non raggiungibile ({code}).")
    code, _, _, _ = curl(LIVE.replace("https", "http") + "/", "-o", os.devnull)
    if code == 0:
        esito("INFO", "Sicurezza", "Redirect da http:// a https:// non verificabile da questo ambiente (Netlify lo forza comunque).")
    elif code != 200:
        esito("ATTENZIONE", "Sicurezza", "La versione http:// non porta correttamente a https://.")
    # servizi del modulo
    code, _, _, _ = curl("https://formsubmit.co/", "-o", os.devnull)
    if code >= 500 or code == 0:
        esito("PROBLEMA", "Modulo", f"FormSubmit non risponde (codice {code}): le email delle richieste non partono. Le richieste restano su Netlify Forms solo se la Form detection è attiva.")
    else:
        esito("OK", "Modulo", f"FormSubmit raggiungibile (codice {code}).")
    # Netlify, quando registra il modulo, toglie l'attributo data-netlify dall'HTML pubblicato
    code, _, body, _ = curl(LIVE + "/", "-H", "Accept: text/html")
    if b'data-netlify="true"' in body:
        esito("ATTENZIONE", "Modulo", "Netlify non ha registrato il modulo: attiva 'Form detection' nel pannello Netlify (Forms) e rifai il deploy.")
    elif b'name="form-name"' in body:
        esito("OK", "Modulo", "Netlify Forms attivo: le richieste vengono salvate anche nel pannello Netlify.")
    # prova 3D
    code, headers, body, secs = curl(PROVA_3D + "/")
    if code != 200:
        esito("ATTENZIONE", "Prova 3D", f"{PROVA_3D} risponde {code}.")
    elif "noindex" not in headers.get("x-robots-tag", ""):
        esito("ATTENZIONE", "Prova 3D", "La prova 3D non ha più il noindex: Google potrebbe indicizzarla.")
    else:
        esito("OK", "Prova 3D", f"Prova 3D online ({secs:.2f} s), non indicizzata come previsto.")


def controllo_browser():
    script = Path(__file__).with_name("browser.js")
    out = subprocess.run(["node", str(script), LIVE], capture_output=True, text=True, timeout=300)
    try:
        dati = json.loads(out.stdout.strip().splitlines()[-1])
    except Exception:
        esito("ATTENZIONE", "Browser", "Test nel browser non eseguito: " + (out.stderr or out.stdout)[-300:])
        return
    for d in dati:
        nome = f"{d['w']}×{d['h']}"
        if d["errori"]:
            esito("PROBLEMA", "Browser", f"{nome}: errori in console: {' | '.join(d['errori'][:3])}")
        if d["overflow"]:
            esito("PROBLEMA", "Browser", f"{nome}: la pagina scorre in orizzontale ({d['overflow']} px).")
        if not d["cta_visibile"]:
            esito("ATTENZIONE", "Browser", f"{nome}: il pulsante principale non è visibile nella prima schermata.")
        if not d["canvas"]:
            esito("ATTENZIONE", "Browser", f"{nome}: il logo 3D non è partito (canvas assente).")
        if not (d["errori"] or d["overflow"]):
            esito("OK", "Browser", f"{nome}: nessun errore, nessuno scroll orizzontale, CTA {'visibile' if d['cta_visibile'] else 'non visibile'}.")


def controllo_lighthouse():
    lh = shutil.which("lighthouse") or os.environ.get("LIGHTHOUSE_BIN")
    if not lh:
        esito("INFO", "Lighthouse", "Lighthouse non installato: punteggi non misurati (npm i -g lighthouse).")
        return
    chrome = os.environ.get("CHROME_PATH") or "/opt/pw-browsers/chromium"
    tmp = ROOT / ".mn-lh.json"
    subprocess.run([lh, LIVE + "/", "--quiet", "--chrome-flags=--headless=new --no-sandbox", "--output=json", f"--output-path={tmp}",
                    "--only-categories=performance,accessibility,best-practices,seo"],
                   env={**os.environ, "CHROME_PATH": chrome}, capture_output=True, timeout=400)
    if not tmp.exists():
        esito("ATTENZIONE", "Lighthouse", "Lighthouse non è riuscito a misurare la pagina.")
        return
    d = json.loads(tmp.read_text())
    tmp.unlink()
    for k, v in d["categories"].items():
        s = round((v["score"] or 0) * 100)
        metriche["lh_" + k] = str(s)
        esito("OK" if s >= LIGHTHOUSE_MIN[k] else "ATTENZIONE", "Lighthouse", f"{v['title']} (mobile): {s}/100")
    for a in ("largest-contentful-paint", "total-blocking-time", "cumulative-layout-shift"):
        metriche[a] = d["audits"][a]["displayValue"].replace(" ", " ")


# ---------------------------------------------------------------- report
def scrivi_report(veloce: bool):
    oggi = dt.date.today().isoformat()
    ordine = {"PROBLEMA": 0, "ATTENZIONE": 1, "INFO": 2, "OK": 3}
    icone = {"PROBLEMA": "🔴", "ATTENZIONE": "🟠", "INFO": "🔵", "OK": "🟢"}
    n = {k: sum(1 for r in risultati if r[0] == k) for k in ordine}
    righe = [f"# Manutenzione sito · {oggi}", "",
             f"Sito: {LIVE} · controllo {'veloce' if veloce else 'completo'}", "",
             f"**{n['PROBLEMA']} problemi · {n['ATTENZIONE']} avvisi · {n['OK']} controlli ok**", "",
             "| | Area | Esito |", "| --- | --- | --- |"]
    for liv, area, msg in sorted(risultati, key=lambda r: ordine[r[0]]):
        righe.append(f"| {icone[liv]} | {area} | {msg.replace('|', '/')} |")
    if metriche:
        righe += ["", "## Metriche", ""] + [f"- {k}: {v}" for k, v in metriche.items()]
    rep = ROOT / "manutenzione" / "report" / f"{oggi}.md"
    rep.write_text("\n".join(righe) + "\n", encoding="utf-8")
    storico = ROOT / "manutenzione" / "storico.csv"
    campi = ["data", "problemi", "avvisi", "lh_performance", "lh_accessibility", "lh_best-practices", "lh_seo",
             "largest-contentful-paint", "total-blocking-time", "tempo_risposta_s", "peso_index_kb"]
    nuovo = not storico.exists()
    with storico.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campi)
        if nuovo:
            w.writeheader()
        w.writerow({"data": oggi, "problemi": n["PROBLEMA"], "avvisi": n["ATTENZIONE"], **{k: metriche.get(k, "") for k in campi[3:]}})
    print("\n".join(righe))
    print(f"\nReport: {rep.relative_to(ROOT)}")
    return n["PROBLEMA"]


if __name__ == "__main__":
    veloce = "--veloce" in sys.argv
    controllo_build()
    controllo_statico()
    controllo_online()
    if not veloce:
        controllo_browser()
        controllo_lighthouse()
    sys.exit(1 if scrivi_report(veloce) else 0)
