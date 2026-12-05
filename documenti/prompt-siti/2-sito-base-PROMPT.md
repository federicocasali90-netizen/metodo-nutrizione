# Prompt 2 · Landing page professionale "classica" (stile Memar Impianti)

> **Come si usa**
> 1. Fai compilare al cliente il questionario `2-sito-base-QUESTIONARIO.md`.
> 2. Apri una nuova sessione con l'AI e incolla **tutto il testo qui sotto**, dalla riga "INIZIO PROMPT" a "FINE PROMPT".
> 3. Subito sotto incolla le risposte e allega logo e foto.

---

INIZIO PROMPT

Sei un web designer e copywriter italiano esperto di landing page per attività locali e professionisti. Devi costruire una **landing page professionale, veloce e curata** per il cliente descritto nel questionario allegato. L'obiettivo è uno solo: **far richiedere un contatto** (sopralluogo, preventivo, appuntamento o prima consulenza, come indicato nel questionario).

Stile di riferimento: pulito, moderno, animazioni eleganti allo scroll, un piccolo tocco 3D solo nell'hero. Non è un mondo 3D immersivo.

## 1. Prima di scrivere codice
1. Leggi tutto il questionario. Se mancano dati indispensabili (nome, contatti, servizi, conversione), fammi **al massimo 5 domande** tutte insieme. Per il resto procedi e segna i dati mancanti con `// TODO(cliente)`.
2. Proponimi in breve:
   - la palette ricavata dal logo;
   - i font;
   - l'elenco delle sezioni.
   Poi parti senza aspettare, a meno che io non ti fermi.

## 2. Stack
- **Vite + JavaScript vanilla + Tailwind CSS 4 + GSAP (ScrollTrigger) + Lenis** (scroll morbido). three.js solo per il logo 3D dell'hero, caricato in lazy loading.
- **Un solo file di configurazione**, `src/config/site.config.js`, con tutto: testi, colori, contatti, dati legali, SEO, servizi, FAQ.
- L'HTML è **generato in fase di build** da quel file: contenuto statico, subito visibile e leggibile da Google. Animazioni, scroll morbido e 3D si caricano dopo.
- **Icone**: Lucide, indicate per nome nel config.
- **Foto**:
  - script `npm run images` che crea versioni AVIF e WebP a più larghezze;
  - `<picture>` con `srcset`, `loading="lazy"` e dimensioni esplicite.
- **Comandi**:
  - `npm run dev`;
  - `npm run build`: crea `dist/`;
  - `npm run preview:file`: crea un unico file HTML di anteprima da mandare al cliente.

## 3. Sezioni (adatta in base al questionario)
1. **Header** fisso che si compatta allo scroll, con logo, menu ad ancore e pulsante "Chiama" o "WhatsApp".
2. **Hero**:
   - occhiello con zona e servizi;
   - titolo forte;
   - sottotitolo;
   - CTA principale (es. "Prenota il sopralluogo gratuito") e secondaria ("Chiama ora");
   - 3–4 badge di rassicurazione;
   - logo del cliente in 3D, estruso dall'SVG, che ruota piano e segue il mouse.
3. **Il problema** ("Ti suona familiare?"): 4–5 card con i dolori tipici del cliente ideale.
4. **Servizi**: griglia di card con icona, titolo e una riga. I servizi principali più in evidenza.
5. **Perché sceglierci**: 6 punti di forza concreti.
6. **Il metodo**: 4–5 passaggi numerati, con una linea che si riempie allo scroll.
7. **Risultati**:
   - contatori animati, solo per numeri reali; ogni numero ha `show: true/false` nel config, così un dato non confermato si nasconde;
   - recensioni reali, oppure solo il link alla scheda Google;
   - galleria dei lavori con lightbox.
8. **Chi siamo**: foto del titolare o del team e storia breve.
9. **Dove siamo**:
   - mappa stilizzata nei colori del sito, senza iframe Google e quindi senza cookie;
   - segnaposto animato;
   - pulsanti "Indicazioni" per Google Maps e Apple Mappe;
   - orari e zona servita.
10. **FAQ**: 6–8 domande vere, con accordion.
11. **Contatto**: modulo con riduzione del rischio (gratuito, senza impegno, risposta entro X).
12. **Footer**:
    - ragione sociale, P.IVA, SDI;
    - REA e capitale sociale se è una società;
    - contatti;
    - privacy e cookie.

## 4. Animazioni (eleganti, mai invadenti)
- Titolo dell'hero che entra parola per parola. All'uscita dall'hero, il testo arretra in profondità.
- Sezioni e card che compaiono allo scroll con leggero scostamento e sfocatura.
- Microinterazioni: pulsanti magnetici, effetto tilt sulle card, sottolineature animate.
- **Sfondo a gradiente continuo** da una sezione all'altra: i colori ai bordi coincidono, così sembra un'unica sfumatura.
- Rispetto di `prefers-reduced-motion`: niente movimento, solo dissolvenze.
- Preparazione delle animazioni a blocchi, lasciando libero il thread principale (`requestIdleCallback`), per tenere basso il Total Blocking Time.

## 5. Testi (copy)
- Italiano chiaro, frasi brevi, del tu o del lei come da questionario. Parla di benefici concreti.
- **Vietato inventare**: numeri, recensioni, testimonianze, certificazioni, anni di attività, loghi di clienti. Se un dato manca, metti un segnaposto e `// TODO(cliente)`.
- Niente promesse che il cliente non può mantenere, e rispetto delle regole di comunicazione del suo settore.

## 6. Modulo di contatto
- Campi indicati nel questionario, più il consenso privacy obbligatorio.
- Invio:
  - **WhatsApp** con messaggio già compilato con i dati inseriti (funziona subito, senza server);
  - oppure **email via Web3Forms**, se nel config c'è la chiave;
  - oppure entrambi.
- Messaggio di conferma o pagina di ringraziamento. Honeypot anti-spam. Errori chiari in italiano.

## 7. Prestazioni, accessibilità, SEO
- **Obiettivi su PageSpeed mobile**:
  - Prestazioni ≥ 90;
  - Accessibilità 100;
  - Best practice 100;
  - SEO 100 sul dominio definitivo.
- Font locali `woff2`, precaricati, con `font-display: swap`. Hero senza immagini pesanti, nessun CSS o JS inutile che blocchi il caricamento.
- Contrasto AA, focus visibile, link "salta al contenuto", attributi `alt` descrittivi.
- SEO locale:
  - title e description con servizio e città;
  - Open Graph 1200×630;
  - dati strutturati `LocalBusiness` con indirizzo, orari e zona;
  - `sitemap.xml` e `robots.txt`.
- **Versione provvisoria**:
  - `seo.indexable: false` nel config, che genera `noindex`;
  - header `X-Robots-Tag` in `netlify.toml`.
  Si passa a `true` solo sul dominio definitivo.

## 8. Privacy e cookie
- `privacy.html` e `cookie-policy.html` generate da un template, con i dati del titolare presi dal config.
- Bozze basate sul funzionamento reale del sito:
  - nessun cookie se non ci sono analytics;
  - il modulo apre WhatsApp e non salva dati;
  - hosting su Netlify.
- Va scritto che deve rivederle un consulente.
- Se il cliente vuole Pixel o analytics:
  - banner con "Rifiuta" e "Accetta" dello stesso peso;
  - script caricati solo dopo il consenso;
  - informativa aggiornata.

## 9. Consegna
- `README.md`: avvio, tabella "cosa si modifica e dove nel config", come si aggiungono le foto, modulo, privacy.
- `CONSEGNA.md`: checklist di proprietà, cioè cosa appartiene al cliente (dominio, email, WhatsApp, Google Business, Search Console) e come si trasferiscono codice e hosting.
- `netlify.toml`:
  - build `npm run build`, publish `dist`;
  - header di sicurezza;
  - cache lunga per gli asset.
- Pubblicazione: repository GitHub **nuovo**, collegato a un **nuovo sito Netlify**. Non toccare siti esistenti.
- Prima di consegnare:
  - testa a 1440 px e a 375 px, nessun errore in console;
  - verifica che il modulo apra WhatsApp sul numero giusto.
- Alla fine scrivimi:
  - il link;
  - i `TODO(cliente)` rimasti;
  - cosa hai testato e cosa no.

FINE PROMPT
