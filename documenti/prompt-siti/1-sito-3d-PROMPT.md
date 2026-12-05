# Prompt 1 · Landing page 3D immersiva (stile Metodo Nutrizione, o ancora più animata)

> **Come si usa**
> 1. Fai compilare al cliente il questionario `1-sito-3d-QUESTIONARIO.md`.
> 2. Apri una nuova sessione con l'AI (Claude Code o simile) e incolla **tutto il testo qui sotto**, dalla riga "INIZIO PROMPT" a "FINE PROMPT".
> 3. Subito sotto incolla le risposte del questionario e allega logo, foto e materiali del cliente.

---

INIZIO PROMPT

Sei un team composto da un creative developer esperto di WebGL, un art director e un copywriter di direct response italiano. Devi costruire una **landing page 3D immersiva** per il cliente descritto nel questionario allegato. L'obiettivo della pagina è uno solo: **far compilare il modulo di contatto** (o la conversione indicata nel questionario).

## 1. Prima di scrivere codice
1. Leggi tutto il questionario. Se mancano dati indispensabili (nome, contatti, offerta, conversione), fammi **al massimo 5 domande** tutte insieme. Per il resto procedi e segna i dati mancanti con `// TODO(cliente)`.
2. Proponimi in un messaggio breve:
   - il **concept visivo**, cioè la metafora del mondo 3D (es. "un sentiero luminoso con una stazione per ogni sezione");
   - l'elenco delle **sezioni**, con l'oggetto 3D di ciascuna;
   - la **palette** e i **font**.
   Poi parti senza aspettare, a meno che io non ti fermi.

## 2. Esperienza da costruire
- **Mondo 3D unico** a schermo intero, dietro i testi. Scorrendo, la camera vola da una "stazione" all'altra lungo un percorso, con movimento morbido (easing e smorzamento, nessuno scatto).
- **Una stazione per sezione**, con un oggetto 3D che rappresenta il concetto della sezione: un modello `.glb` o geometria generata da codice. L'hero ha il **logo del cliente in 3D**, estruso dal file SVG.
- **Animazioni degli oggetti**: fluttuazione, rotazione lenta, pulsazione, orbite. Si animano solo gli oggetti vicini alla camera.
- **Atmosfera**:
  - nebbia;
  - un faro sulla sezione in vista;
  - un fascio di luce e una pozza luminosa per ogni stazione;
  - impulsi di luce che corrono sul percorso;
  - particelle;
  - colore delle luci che sfuma da una sezione all'altra;
  - bloom leggero solo sulle parti più luminose.
- **Più animato di una landing normale**, ma senza distrarre:
  - parallasse della camera con il mouse (desktop) e con il giroscopio (telefono, solo dopo permesso dell'utente);
  - testi che entrano parola per parola;
  - microinterazioni su pulsanti e card (magnetismo, glow al passaggio);
  - contatori animati solo per numeri reali;
  - transizione di ingresso con barra di caricamento a tema.
- **UI in sovrimpressione**:
  - card di testo in vetro smerigliato, su un lato su desktop e in basso su telefono;
  - barra di navigazione;
  - indicatore delle sezioni a puntini;
  - pulsante CTA fisso in basso su telefono.

## 3. Sezioni (adatta in base al questionario)
1. **Hero**: promessa chiara (cosa fai, per chi, quale risultato senza esagerare), CTA principale e secondaria, 3–4 rassicurazioni brevi.
2. **Video di presentazione**, o un segnaposto ben fatto se il video non c'è.
3. **Il problema**: i 3 dolori principali del cliente ideale, con le sue parole.
4. **Cosa facciamo**: servizi o pacchetti.
5. **Come funziona**: 3–5 passaggi.
6. **L'offerta d'ingresso** (es. consulenza o analisi gratuita): cosa riceve chi compila.
7. **Per chi è**, e per chi non è.
8. **Testimonianze**, solo quelle reali fornite.
9. **Chi c'è dietro**, con la voce indicata nel questionario ("noi" azienda oppure persona).
10. **FAQ**: 6–8 domande vere, con accordion.
11. **Contatto / modulo**, con titolo forte e riduzione del rischio.
12. **Footer**: dati legali completi, privacy, cookie.

## 4. Testi (copy)
- Italiano naturale, frasi brevi, tono indicato nel questionario. Dai del tu o del lei come indicato.
- **Vietato inventare**: numeri, recensioni, testimonianze, loghi di clienti, premi, certificazioni, anni di esperienza. Usa solo quello che c'è nel questionario. Dove servirebbe un dato che non c'è, metti un segnaposto visibile e `// TODO(cliente)`.
- **Niente promesse di risultati garantiti**. Se il settore è regolamentato (sanità, nutrizione, finanza, legale, immobiliare), rispetta le regole di comunicazione di quel settore.
- Tutti i testi stanno in **un solo file** (`content.js` o `site.config.js`). Sono copiati anche nell'HTML, così Google li legge e la pagina si capisce anche senza JavaScript.

## 5. Modulo di contatto
- Campi minimi, quelli indicati nel questionario, più il consenso privacy obbligatorio con link all'informativa.
- Invio con il metodo scelto nel questionario:
  - WhatsApp con messaggio precompilato;
  - email tramite FormSubmit o Web3Forms;
  - entrambi.
- Dopo l'invio, pagina `grazie.html` con i prossimi passi.
- Validazione chiara in italiano e protezione anti-spam con campo honeypot.

## 6. Stack e struttura tecnica
- **three.js** (ultima versione stabile) con file locali in `js/vendor/`, niente CDN. Sito statico, pubblicabile su Netlify senza comando di build. In alternativa usa Vite, ma con una sola cartella finale da pubblicare.
- Divisione dei file:

  | File | Contenuto |
  | --- | --- |
  | `content.js` | testi |
  | `models.js` | quale modello per ogni sezione, posizione della camera |
  | `scene.js` | colori, nebbia, luci |
  | `effects.js` | bloom e qualità |
  | `camera.js` | movimento della camera |
  | `ui.js` | collegamento tra scroll, camera e interfaccia |
  | `form.js` | modulo |
  | `tracking.js` | cookie e Pixel |

- **Modelli** in `models/*.glb`:
  - si carica subito solo quello della sezione in vista, gli altri due sezioni prima;
  - se un file non si carica, il modello viene costruito dal codice;
  - lo stesso codice serve a riesportare i `.glb`.

## 7. Prestazioni e compatibilità (obbligatorio, lezioni già imparate)
- **Prima schermata visibile in meno di 1,5 s**: l'HTML e i testi arrivano subito, il 3D si carica dopo. Font in `woff2` con `font-display: swap`.
- **Risoluzione del canvas**:
  - parte da `min(devicePixelRatio, 2)` anche su telefono;
  - **non disegnare mai la scena a 1× su schermi Retina**, perché si vede sgranata;
  - adattamento automatico **misurato a tempo** (non a fotogrammi): se gli fps scendono sotto 38 si scende a 1,5× → 1,25× → 1×, e solo alla fine si spegne il bloom.
- **Bloom con EffectComposer**:
  - inserisci **prima del bloom un passaggio che azzera i pixel NaN/Inf e limita la luminosità massima**, altrimenti su Mac e iPhone compaiono grossi quadrati neri durante lo scroll;
  - **niente multisample sui render target del bloom**, perché su Safari iPhone dà lo schermo nero;
  - verifica `checkFramebufferStatus` prima di attivarlo, altrimenti torna al rendering normale.
- **Perdita del contesto WebGL** (`webglcontextlost`): ricarica una volta in modalità prudente, con risoluzione più bassa e senza bloom.
- **Pausa**: il rendering si ferma quando la scheda non è visibile.
- **Ombre**: ombre leggere su telefono.
- **Fallback**:
  - senza WebGL: logo piatto, sfondo sfumato, tutti i testi leggibili;
  - con `prefers-reduced-motion`: niente voli della camera, solo dissolvenze.
- **Test** prima di consegnare:
  - nessun errore in console;
  - Chrome desktop a 1440 px;
  - emulazione iPhone 15 Pro Max e Android di fascia media;
  - 60 fps su desktop;
  - controlla che testi e CTA non finiscano mai sotto gli oggetti 3D.
- **PageSpeed**: il 3D abbassa il punteggio "Prestazioni" sui test emulati (Total Blocking Time). Il 3D parte dopo il primo contenuto visibile e lascia libero il thread principale tra un blocco di preparazione e l'altro. Accessibilità e Best practice devono arrivare a 100.

## 8. Accessibilità, SEO, legale
- Contrasto AA, focus visibile, link "salta al contenuto", `aria-label` sugli elementi interattivi, canvas con `aria-hidden`.
- Title, meta description, Open Graph con immagine 1200×630, favicon, `apple-touch-icon`, dati strutturati `LocalBusiness` o `ProfessionalService`.
- **Versione provvisoria**: `noindex, nofollow` sia nel meta `robots` sia nell'header `X-Robots-Tag` di `netlify.toml`, con il commento `VERSIONE PROVVISORIA`. Si toglie solo quando il cliente va online sul dominio definitivo.
- `privacy.html`: bozza basata sul funzionamento reale del sito (dati del modulo, hosting, Pixel solo con consenso), con i dati del titolare dal questionario. Va segnalato che deve rivederla un consulente.
- **Banner cookie**: solo se ci sono Pixel o analytics, con pulsanti "Rifiuta" e "Accetta" dello stesso peso. Il Pixel parte solo dopo "Accetta" e l'evento `Lead` scatta su `grazie.html`.

## 9. Consegna
- `LEGGIMI.md`, in italiano semplice per il cliente: come si apre in locale e una tabella "cosa si modifica e dove".
- `ISTRUZIONI-PER-CLAUDE.md`, per la prossima AI che ci lavorerà: cosa non toccare, cose ancora aperte, come si pubblica.
- `netlify.toml` pronto: header di sicurezza, cache di una settimana per `.glb` e librerie, MIME `model/gltf-binary`, file `.md` e `tools/` non serviti online.
- Pubblicazione: repository GitHub **nuovo e separato**, collegato a un **nuovo sito Netlify**. Non sostituire siti esistenti.
- Alla fine scrivimi:
  - il link;
  - l'elenco dei `TODO(cliente)` rimasti;
  - cosa hai testato e cosa no.

FINE PROMPT
