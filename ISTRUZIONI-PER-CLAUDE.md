# Istruzioni per Claude · progetto Metodo Nutrizione

Questo file serve a riprendere il lavoro in una nuova sessione. Leggilo tutto prima di toccare qualsiasi file.

## Cos'è il progetto

Landing page di **Metodo Nutrizione**, l'agenzia di marketing di Gabriele Intoppa (P.IVA 17720281009) che lavora solo con nutrizionisti e biologi nutrizionisti. Obiettivo della pagina: far lasciare a un nutrizionista nome, WhatsApp, email e profilo Instagram per richiedere un'**analisi gratuita del profilo**.

Email di contatto (non cambiarla): **metodonutrizioneagency@gmail.com**

## Stato attuale

La pagina è completa e testata nel browser a 375, 841 e 1440 px: nessuno scroll orizzontale e nessun errore in console.

- **Stile:** tema scuro (#050D0B) con smeraldo (#0E8F6A), menta (#7FF2C6) e lime (#D8F46A). Font Manrope, più DM Serif corsivo per le parole in evidenza nei titoli.
- **Logo 3D:** il logo vero (una N fatta di 4 foglie, vettorializzato dal JPEG originale) è estruso in WebGL con three.js r160 incorporato. Cambia posizione per sezione tramite gli attributi `data-pose` (pose desktop nell'oggetto `D`, mobile nell'oggetto `M`). Sotto i 1000 px, nell'hero, scorre insieme al testo.
- **Ordine delle sezioni (non cambiarlo):** hero, fascia garanzie, video, problemi, cosa facciamo, come funziona, analisi gratuita, per chi è, testimonianza, chi c'è dietro, FAQ, modulo, footer.
- **Barra di navigazione:**
  - desktop: tutto su una riga;
  - sotto i 1100 px: etichette brevi (Servizi · Metodo · Analisi · FAQ);
  - telefono: logo centrato sopra e i 4 link sotto, senza hamburger.
- **Accessibilità e movimento:** con `prefers-reduced-motion` le animazioni sono disattivate. Senza WebGL compare il logo SVG piatto.

## Il modulo: NON modificarne il funzionamento

- Invio con **FormSubmit**: `action="https://formsubmit.co/metodonutrizioneagency@gmail.com" method="POST"`.
- Campi:
  - `name`, `whatsapp`, `email`, `instagram`, `modalita`, `note`, `consenso_privacy`;
  - nascosti: `_subject`, `_template`, `_next`, `_url`, `_captcha`;
  - antispam: `_honey`.
- La validazione JS controlla nome, WhatsApp (almeno 8 cifre) e Instagram (almeno 2 caratteri).
- `_next` e `_url` vengono impostati via JS su `location.origin`, quindi il redirect va a `/grazie.html` su qualsiasi dominio, senza modifiche.
- Non deve mai aprire il client di posta del visitatore.
- **Primo invio:** FormSubmit manda un'email di attivazione a metodonutrizioneagency@gmail.com. Va cliccata una volta, altrimenti le richieste non arrivano. Dopo la pubblicazione, fai subito un invio di prova.

## Come si modifica

1. Modifica solo i file in `sorgenti/*.template.html`. I file in `sito/` vengono generati.
2. Esegui `python3 sorgenti/build.py`. Il build sostituisce nei template i segnaposto `__MANROPE__`, `__DMSERIF_I__`, `__LOGO_PATHS__`, `__LEAVES__` e `__THREE__` con i file in `sorgenti/asset/`.
3. Controlla la pagina in un server locale, per esempio `python3 -m http.server` dentro `sito/`, a 375 px e su desktop.

## Prima pubblicazione: GitHub + Netlify

1. Nella cartella principale:
   ```bash
   git init && git add . && git commit -m "Landing Metodo Nutrizione"
   ```
2. Crea il repository, **privato** consigliato, e fai il push. Con GitHub CLI:
   ```bash
   gh repo create metodo-nutrizione-landing --private --source=. --push
   ```
   Senza GitHub CLI: crea un repository vuoto su github.com, poi
   ```bash
   git remote add origin <url> && git push -u origin main
   ```
3. Su Netlify: **Add new site → Import an existing project → GitHub** e scegli il repository. Lascia vuoto il comando di build; la cartella `sito` è già impostata in `netlify.toml`.
4. Dopo il deploy, apri il sito pubblicato e fai un invio di prova del modulo. Conferma poi l'email di attivazione di FormSubmit.

## Cose ancora da fare

- [ ] **Testimonianza di Giulia Giari** (@giuliagiari_nutrizione, nutrizionista a Roma): il testo l'ha scritto Claude su richiesta di Gabriele. **Va approvato da Giulia, meglio per iscritto, prima di andare online.** Non aggiungere numeri o risultati inventati e non usare la sua foto senza il suo permesso (ora c'è l'avatar "GG").
- [ ] **Video di presentazione:** al momento è un segnaposto. Lo script è in `documenti/script-vsl.md`. Quando c'è il video, sostituisci il blocco `.video-inner` con un `<iframe>` o un `<video>`.
- [ ] **Privacy:** manca l'indirizzo della sede (segnaposto `.ph` in `privacy.template.html`). La bozza va fatta rivedere a un consulente.
- [ ] **og:image:** manca un'immagine di anteprima per la condivisione social; se si aggiunge, va anche il tag `og:url` con il dominio definitivo.
- [ ] **Dominio personalizzato**, se previsto: si imposta su Netlify e il modulo funziona già.

## Regole da rispettare

- **Comunicazione sanitaria:** niente promesse di risultati clinici o di peso, niente "garantito", "esplodi", "triplica".
- **Niente dati inventati:** non inventare testimonianze, numeri, clienti, risultati o recensioni.
- **Testi:** dare del tu, tono da collega esperto e non da venditore.
- **Effetti:** solo su `transform` e `opacity`, rispettando sempre `prefers-reduced-motion`.
- **Contrasto:** almeno WCAG AA.
