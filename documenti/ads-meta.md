# Ads Meta · Metodo Nutrizione

Quattro video nello stile della VSL: tre per **lead generation** e uno per **traffico**.
Ogni video esiste in due formati: **9:16** (Reels e Storie) e **4:5** (feed di Facebook e Instagram).
Voce provvisoria e sottotitoli impressi; la musica si aggiunge dopo. I sorgenti sono in `video/ads/`.

Regole valide per tutti i testi: si parla come Metodo Nutrizione ("noi"), si dà del tu, niente promesse di risultati, niente numeri inventati.
Limiti utili: il testo principale viene tagliato dopo circa 125 caratteri (la prima riga deve reggersi da sola); titolo entro circa 40 caratteri.

---

## Lead 1 · Passaparola

**Video:** `lead1-passaparola` (28 s) · gancio sul passaparola, mesi pieni e mesi vuoti, analisi gratuita.

**Testo principale (A)**
> La tua agenda dipende ancora dal passaparola?
> Mesi pieni e mesi vuoti, senza capire bene perché. Spesso non è una questione di competenza: è quello che il tuo profilo comunica nei primi secondi.
> Con l'analisi gratuita del tuo profilo ricevi 3 interventi prioritari, applicabili anche senza di noi.
> ✔ Gratuita ✔ Senza impegno ✔ Risposta su WhatsApp entro 48 ore lavorative

**Testo principale (B, più corto)**
> Mesi pieni, mesi vuoti? Partiamo dal tuo profilo. Analisi gratuita con 3 interventi prioritari, applicabili anche senza di noi. Ti scriviamo su WhatsApp entro 48 ore lavorative.

**Titolo:** Analisi gratuita del tuo profilo
**Descrizione:** Solo per nutrizionisti · Senza impegno
**Pulsante:** Richiedi ora (oppure "Scopri di più" con destinazione sito)

---

## Lead 2 · Tre secondi

**Video:** `lead2-tre-secondi` (29 s) · conto alla rovescia, le tre domande, il profilo successivo.

**Testo principale (A)**
> Chi ti trova su Instagram decide in pochi secondi.
> In quel tempo deve capire chi sei, per chi lavori e come si prenota. Se non lo capisce, passa al profilo successivo, anche se il tuo lavoro è ottimo.
> Con l'analisi gratuita ti mostriamo cosa vede un paziente nei primi secondi e cosa cambiare per primo.
> Nessun pagamento, nessun impegno.

**Testo principale (B)**
> Chi sei, per chi lavori, come si prenota: il tuo profilo lo dice in 3 secondi? Richiedi l'analisi gratuita: ti indichiamo cosa cambiare per primo.

**Titolo:** Il tuo profilo, visto da un paziente
**Descrizione:** Analisi gratuita · Solo nutrizionisti
**Pulsante:** Richiedi ora

---

## Lead 3 · Like senza messaggi

**Video:** `lead3-like` (24 s) · like che salgono, messaggi a zero, il percorso che si interrompe, il metodo.

**Testo principale (A)**
> Tanti like, ma pochi messaggi per prenotare?
> Spesso i like arrivano dai colleghi, mentre chi vorrebbe prenotare non trova la strada.
> Noi di Metodo Nutrizione colleghiamo profilo, contenuti e percorso di contatto, fino alla prenotazione. Si parte sempre da un'analisi gratuita del tuo profilo.
> Ti scriviamo su WhatsApp entro 48 ore lavorative.

**Testo principale (B)**
> I like non riempiono l'agenda. Un profilo che spiega chiaramente i tuoi percorsi aiuta chi ti segue a fare il passo successivo. Inizia dall'analisi gratuita.

**Titolo:** Dai like alle richieste di prenotazione
**Descrizione:** Analisi gratuita · Senza impegno
**Pulsante:** Richiedi ora

---

## Traffico · Quattro cose

**Video:** `traffico-quattro-cose` (23 s) · le 4 cose che un profilo deve dire, poi "Scopri come lavoriamo".

**Testo principale (A)**
> 4 cose che il profilo di un nutrizionista deve dire in pochi secondi:
> 1. Chi sei
> 2. Per chi lavori
> 3. Come lavori
> 4. Come si prenota
> Se ne manca anche solo una, le richieste si perdono per strada. Sul nostro sito ti spieghiamo come lavoriamo con i nutrizionisti.

**Testo principale (B)**
> Chi sei, per chi lavori, come lavori, come si prenota. Il tuo profilo risponde a tutte e quattro? Scopri come lavoriamo con i nutrizionisti.

**Titolo:** Marketing solo per nutrizionisti
**Descrizione:** Profilo, contenuti e percorso di contatto
**Pulsante:** Scopri di più
**Destinazione:** https://metodo-nutrizione.netlify.app/ (da aggiornare quando ci sarà il dominio)

---

## Impostazioni consigliate

**Campagne lead: due strade**
- **Conversioni sul sito (consigliata):** obiettivo "Lead", destinazione il sito, evento di conversione `Lead`. Il Pixel lo registra già su `grazie.html`, ma solo dopo aver inserito l'ID del Pixel nel sito. Le richieste arrivano dal modulo del sito e di solito sono più qualificate.
- **Modulo istantaneo di Meta:** il modulo si compila senza uscire da Instagram. Di solito costa meno per contatto, ma la qualità è più bassa. Se lo usate:
  - domande: nome e cognome, numero di telefono (WhatsApp), "Il tuo profilo Instagram" (risposta breve), "Come lavori?" (in studio / online / entrambi / sto iniziando);
  - tipo di modulo "Maggiore intenzione", così c'è una schermata di conferma prima dell'invio;
  - link alla privacy: https://metodo-nutrizione.netlify.app/privacy.html. Prima va aggiunto alla privacy un paragrafo sul modulo istantaneo: i dati passano da Meta;
  - schermata finale: "Grazie! Ti scriviamo su WhatsApp entro 48 ore lavorative."

**Campagna traffico:** obiettivo "Traffico", ottimizzazione "Visualizzazioni della pagina di destinazione" (richiede il Pixel attivo), pulsante "Scopri di più".

**Pubblico (punto di partenza):** Italia, 25-55 anni. Interessi legati a nutrizione, dietetica e biologia della nutrizione, oppure pubblico ampio lasciando lavorare la creatività: il video stesso seleziona chi è nutrizionista. Escludi chi ha già inviato il modulo (pubblico personalizzato dall'evento `Lead`).

**Test:** parti con le tre ads lead nello stesso gruppo di inserzioni e lascia che Meta distribuisca il budget. Dopo circa 7 giorni guarda costo per richiesta e qualità dei contatti, poi tieni le migliori.
