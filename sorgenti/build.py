"""Ricostruisce le pagine in ../sito partendo dai template.

Uso (dalla cartella principale del progetto):  python3 sorgenti/build.py
Modifica sempre i file *.template.html, mai direttamente quelli in sito/.
"""
from pathlib import Path
import hashlib
import shutil

# ===== Impostazioni =====
# Indirizzo definitivo del sito, senza "/" finale (es. "https://metodonutrizione.it").
# Se è vuoto, i tag og:url, og:image e canonical non vengono inseriti.
SITE_URL = "https://metodo-nutrizione.netlify.app"
# ID del Pixel di Meta (solo cifre). Se è vuoto, banner cookie e Pixel non vengono inseriti.
META_PIXEL_ID = "1161545629623756"

ROOT = Path(__file__).resolve().parent
ASSET = ROOT / "asset"
OUT = ROOT.parent / "sito"
SUBS = {
    "__MANROPE__": "manrope.txt",          # font Manrope (woff2 base64)
    "__DMSERIF_I__": "dmserif_italic.txt",  # font DM Serif corsivo (woff2 base64)
    "__LOGO_PATHS__": "logo_paths.txt",     # logo vettoriale (path SVG)
    "__LEAVES__": "leaves_data.json",       # forme delle foglie per il logo 3D
}
PAGES = {"index.template.html": "index.html", "privacy.template.html": "privacy.html", "grazie.template.html": "grazie.html"}
STATIC = ["apple-touch-icon.png", "favicon-32.png", "og-image.jpg"]  # copiati così come sono in sito/

ICONE = ('<link rel="icon" href="favicon.svg" type="image/svg+xml">\n'
         '<link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png">\n'
         '<link rel="apple-touch-icon" href="apple-touch-icon.png">')


def social():
    if not SITE_URL:
        return '<meta name="twitter:card" content="summary">'
    url = SITE_URL.rstrip("/")
    return "\n".join([
        f'<link rel="canonical" href="{url}/">',
        f'<meta property="og:url" content="{url}/">',
        f'<meta property="og:image" content="{url}/og-image.jpg">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta property="og:image:alt" content="Metodo Nutrizione: un\'agenda che non dipende solo dal passaparola">',
        '<meta name="twitter:card" content="summary_large_image">',
    ])


def consenso():
    pid = META_PIXEL_ID.strip()
    if not pid:
        return ""
    if not pid.isdigit():
        raise SystemExit("META_PIXEL_ID deve contenere solo cifre")
    return (ROOT / "parti" / "consenso.html").read_text(encoding="utf-8").replace("__PIXEL_ID__", pid)


def favicon():
    defs = ('<defs><linearGradient id="gD" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1FBF8A"/><stop offset="1" stop-color="#0B6E52"/></linearGradient>'
            '<linearGradient id="gL" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#D8F46A"/><stop offset="1" stop-color="#7FF2C6"/></linearGradient></defs>')
    paths = (ASSET / "logo_paths.txt").read_text(encoding="utf-8")
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">' + defs +
            '<rect width="64" height="64" rx="14" fill="#050D0B"/>'
            '<g transform="translate(10.5 9.2) scale(0.1272)">' + paths + '</g></svg>\n')


# three.js ridotto per il logo 3D: file esterno caricato dopo la pagina, con l'impronta
# nel nome così il browser può tenerlo in memoria a lungo (vedi netlify.toml).
_three = (ASSET / "three-logo.min.js").read_bytes()
THREE_FILE = "three-logo." + hashlib.sha256(_three).hexdigest()[:10] + ".min.js"
for vecchio in OUT.glob("three-logo.*.min.js"):
    vecchio.unlink()
(OUT / THREE_FILE).write_bytes(_three)

extra = {"__ICONE__": ICONE, "__SOCIAL__": social(), "__CONSENSO__": consenso(), "__THREE_SRC__": THREE_FILE}

for src, dst in PAGES.items():
    html = (ROOT / src).read_text(encoding="utf-8")
    for token, value in extra.items():
        html = html.replace(token, value)
    for token, file in SUBS.items():
        if token in html:
            html = html.replace(token, (ASSET / file).read_text(encoding="utf-8"))
    # Impronta della versione: la manutenzione la confronta con il sito online
    # (Netlify modifica un po' l'HTML pubblicato, quindi non si confrontano i byte).
    impronta = hashlib.sha256(html.encode("utf-8")).hexdigest()[:12]
    html = html.replace('<meta charset="utf-8">', f'<meta charset="utf-8">\n<meta name="mn-build" content="{impronta}">', 1)
    (OUT / dst).write_text(html, encoding="utf-8")
    print("creato sito/" + dst, "· versione", impronta)

(OUT / "favicon.svg").write_text(favicon(), encoding="utf-8")
print("creato sito/favicon.svg")
for name in STATIC:
    if (ASSET / name).exists():
        shutil.copyfile(ASSET / name, OUT / name)
        print("copiato sito/" + name)

print("Pixel di Meta:", "attivo" if META_PIXEL_ID.strip() else "non impostato")
print("Anteprima social (og:image):", "attiva" if SITE_URL else "SITE_URL non impostato")
