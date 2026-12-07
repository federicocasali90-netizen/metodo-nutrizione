# Istruzioni per Claude · progetto Metodo Nutrizione

Questo file serve a riprendere il lavoro in una nuova sessione. Leggilo tutto prima di toccare qualsiasi file.

## Cos'è il progetto

Landing page di **Metodo Nutrizione** (P.IVA 17720281009), agenzia di marketing che lavora solo con nutrizionisti e biologi nutrizionisti. Obiettivo della pagina: far lasciare a un nutrizionista nome, WhatsApp e profilo Instagram per richiedere un'**analisi gratuita del profilo**.

**Chi parla:** sempre l'azienda, al plurale ("noi di Metodo Nutrizione"), rivolta al nutrizionista. Non presentare il sito o il video come una persona che ha fondato l'agenzia e non nominare i soci: sono più di uno.

**Frontman nei video brevi:** ads, reel e video di posizionamento (non la VSL) saranno montati alternando un frontman in camera (maglietta nera), grafiche animate e B-roll AI. Il frontman fa da voce a tutto il video, parla come azienda ("noi"), non si presenta per nome. Piano di ripresa e montaggio: `documenti/reel-frontman.md`; testi da leggere: `documenti/teleprompter.md` (generato dagli script in `video/ads/`).

Email di contatto (non cambiarla): **metodonutrizioneagency@gmail.com**

**Manutenzione periodica:** `python3 manutenzione/controllo.py` (vedi `manutenzione/README.md`).

## Stato attuale

La pagina è completa e testata nel browser a 375, 841 e 1440 px: nessuno scroll orizzontale e nessun errore in console.

- **Stile:** tema scuro (#050D0B) con smeraldo (#0E8F6A), menta (#7FF2C6) e lime (#D8F46A). Font Manrope, più DM Serif corsivo per le parole in evidenza nei titoli.
- **Logo 3D:** il logo vero (una N fatta di 4 foglie, vettorializzato dal JPEG originale) è estruso in WebGL con three.js r160 (versione ridotta, file esterno caricato dopo la pagina: su telefono al primo tocco/scroll o dopo 4 s; prima si vede il logo SVG piatto). Cambia posizione per sezione tramite gli attributi `data-pose` (pose desktop nell'oggetto `D`, mobile nell'oggetto `M`). Sotto i 1000 px, nell'hero, scorre insieme al testo.
- **Hero su telefono:** compatto (sottotitolo breve `.sub-short`, logo 3D più piccolo) perché il pulsante principale si veda nella prima schermata, anche a 375×667.
- **Ordine delle sezioni (non cambiarlo):** hero, fascia garanzie, video (ora nascosta con `hidden` finché non c'è il video), problemi, cosa facciamo, come funziona, analisi gratuita, per chi è, testimonianza, chi c'è dietro, FAQ, modulo, footer.
- **Barra di navigazione:**
  - desktop: tutto su una riga;
  - sotto i 1100 px: etichette brevi (Servizi · Metodo · Analisi · FAQ);
  - telefono: logo centrato sopra e i 4 link sotto, senza hamburger.
- **Accessibilità e movimento:** con `prefers-reduced-motion` le animazioni sono disattivate. Senza WebGL compare il logo SVG piatto.

## Il modulo: NON modificarne il funzionamento senza che il cliente lo chieda

- **Invio doppio (da dicembre 2026, dopo un guasto di FormSubmit):** il JS invia la richiesta in parallelo a
  1. **Netlify Forms** (POST a `/`, modulo `analisi-gratuita`): resta salvata nel pannello Netlify, sezione Forms. Serve "Form detection" attiva sul sito Netlify; senza, Netlify risponde 404 e conta solo FormSubmit;
  2. **FormSubmit** (endpoint `/ajax/`): manda l'email a metodonutrizioneagency@gmail.com.
  Basta che uno dei due risponda per andare a `grazie.html`. Se falliscono entrambi compare il box `#form-fail` con l'email e il pulsante "Copia i tuoi dati". Senza `fetch` resta l'invio classico a FormSubmit (`action` del form).
- Campi:
  - `name`, `whatsapp`, `instagram`, `modalita`, `note`, `consenso_privacy`;
  - niente campo email, per scelta del cliente: il contatto avviene solo su WhatsApp. L'email dell'agenzia resta visibile nella pagina solo come recapito.
  - nascosti: `_subject`, `_template`, `_next`, `_url`, `_captcha`;
  - antispam: `_honey`.
- La validazione JS controlla nome, WhatsApp (almeno 8 cifre) e Instagram (almeno 2 caratteri).
- `_next` e `_url` sono vuoti nell'HTML e vengono impostati via JS su `location.origin`, quindi il redirect va a `/grazie.html` su qualsiasi dominio, senza modifiche.
- Non deve mai aprire il client di posta del visitatore.
- **Primo invio:** FormSubmit manda un'email di attivazione a metodonutrizioneagency@gmail.com. Va cliccata una volta, altrimenti le richieste non arrivano. Dopo la pubblicazione, fai subito un invio di prova.
- **Dopo l'attivazione:** FormSubmit fornisce un codice alias. Sostituisci l'email nell'`action` con `https://formsubmit.co/<alias>`, così l'indirizzo non è leggibile dai bot.

## Pixel di Meta e cookie

- In `sorgenti/build.py` ci sono due impostazioni: `META_PIXEL_ID` e `SITE_URL`.
- Con `META_PIXEL_ID` impostato, il build inserisce in tutte e tre le pagine il banner cookie e il Pixel (`sorgenti/parti/consenso.html`). Senza ID non viene inserito nulla.
- Il Pixel si carica solo dopo "Accetta"; "Rifiuta" e la X non installano nulla. La scelta resta salvata per 6 mesi (`localStorage`, chiave `mn-consenso`) e si cambia dal pulsante "Preferenze cookie" nel footer e nella privacy.
- Eventi: `PageView` su tutte le pagine; `Lead` su `grazie.html`, una sola volta per sessione.
- La privacy (sezioni 2, 3, 5, 6, 7 e 8) descrive già il Pixel. Se cambi strumenti di tracciamento, aggiornala.

## Come si modifica

1. Modifica solo i file in `sorgenti/*.template.html`. I file in `sito/` vengono generati.
2. Esegui `python3 sorgenti/build.py`. Il build sostituisce nei template i segnaposto `__MANROPE__`, `__DMSERIF_I__`, `__LOGO_PATHS__`, `__LEAVES__` con i file in `sorgenti/asset/`, e `__THREE_SRC__` con il nome del file three.js ridotto (`sito/three-logo.<impronta>.min.js`, caricato dopo la pagina: vedi `sorgenti/three-logo/README.md`), e `__ICONE__`, `__SOCIAL__` e `__CONSENSO__` in base alle impostazioni. Genera anche `sito/favicon.svg` dal logo e copia icone e immagine di anteprima (`og-image.jpg`, 1200×630).
3. Controlla la pagina in un server locale, per esempio `python3 -m http.server` dentro `sito/`, a 375 px e su desktop.

## Prima pubblicazione: GitHub + Netlify

1. Il codice è su GitHub: `federicocasali90-netizen/metodo-nutrizione`, ramo `main`.
2. Ogni push su `main` ripubblica il sito, una volta collegato Netlify.
3. Su Netlify: **Add new site → Import an existing project → GitHub** e scegli il repository. Lascia vuoto il comando di build; la cartella `sito` è già impostata in `netlify.toml`.
4. Dopo il deploy, apri il sito pubblicato e fai un invio di prova del modulo. Conferma poi l'email di attivazione di FormSubmit.

## Stato di Netlify (dicembre 2026)

- Il piano gratuito di Netlify consuma crediti a ogni deploy di produzione. A dicembre 2026 i crediti sono finiti e Netlify ha **messo in pausa i deploy di produzione** fino al nuovo ciclo di fatturazione o a un upgrade del team. Il sito resta online con l'ultima versione pubblicata.
- Finché la pausa dura, il controllo di manutenzione segnalerà che la versione online non è l'ultima: è previsto. Non fare push o commit di prova per "sistemarlo" e non cambiare impostazioni. Basta riportarlo nel report.
- Quando i deploy ripartono (push su `main` o "Trigger deploy" su Netlify), un solo deploy pubblica tutto quello che è in attesa: logo 3D caricato dopo la pagina (prestazioni da telefono), Pixel di Meta, registrazione di Netlify Forms.
- Per risparmiare crediti, raggruppa le modifiche in un solo push che tocca `sito/`. I push che non toccano `sito/` non generano deploy (regola `ignore` in `netlify.toml`).

## Cose ancora da fare

- [x] **Testimonianza di Giulia Giari** (@giuliagiari_nutrizione, nutrizionista a Roma): approvata. Non aggiungere numeri o risultati e non usare la sua foto senza il suo permesso (ora c'è l'avatar "GG").
- [ ] **Video di presentazione:** al momento è un segnaposto. La VSL da 90 secondi si genera nella cartella `video/` (vedi `video/README.md`); lo script è anche in `documenti/script-vsl.md`. La voce attuale è provvisoria: il cliente manderà la sua registrazione. Il video finale va inserito al posto del blocco `.video-inner`, con un `<iframe>` o un `<video>`.
- [x] **Privacy:** sede inserita (Via Portuense 447, Roma). La bozza va comunque fatta rivedere a un consulente.
- [x] **Pixel di Meta:** attivo con ID `1161545629623756` (in `META_PIXEL_ID`). Dopo la pubblicazione va verificato in Meta Events Manager → Test eventi.
- [x] **Anteprima social:** attiva con `SITE_URL = "https://metodo-nutrizione.netlify.app"`. Con il dominio personalizzato va aggiornato `SITE_URL` e rilanciato il build.
- [ ] **Alias FormSubmit** da inserire dopo l'attivazione (vedi sopra).
- [ ] **Dominio personalizzato**, previsto più avanti: si imposta su Netlify e il modulo funziona già.

## Regole da rispettare

- **Comunicazione sanitaria:** niente promesse di risultati clinici o di peso, niente "garantito", "esplodi", "triplica".
- **Niente dati inventati:** non inventare testimonianze, numeri, clienti, risultati o recensioni.
- **Testi:** dare del tu, tono da collega esperto e non da venditore. Si parla come azienda ("noi"), mai in prima persona singolare.
- **Effetti:** solo su `transform` e `opacity`, rispettando sempre `prefers-reduced-motion`.
- **Contrasto:** almeno WCAG AA.
