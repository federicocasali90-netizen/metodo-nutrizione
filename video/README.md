# VSL Metodo Nutrizione · 90 secondi

Video di presentazione della landing: grafiche animate, B-roll animato, sottotitoli impressi e voce.
La musica si aggiunge dopo, fuori da qui.

## File

| File | Cosa contiene |
|---|---|
| `script.json` | testo parlato, diviso in segmenti e frasi (`text` = sottotitolo, `say` = pronuncia per la voce sintetica) |
| `vsl.html` | tutte le scene: ogni fotogramma è calcolato da `seek(t)`, quindi il rendering è deterministico |
| `tts.py` | voce provvisoria (Coqui VITS italiano, `mai_male`) e `cues.json` con inizio e fine di ogni frase |
| `render.js` | registra la pagina fotogramma per fotogramma (Playwright) e monta il video con ffmpeg |
| `out/` | file generati, esclusi da git |

Le animazioni sono agganciate alle frasi e alle parole di `cues.json`: per esempio `data-at="metodo.1~profilo"` fa entrare un elemento quando nella frase 1 del segmento "metodo" viene detta la parola "profilo" (posizione stimata in proporzione ai caratteri). Se cambiano i tempi della voce, le grafiche si risincronizzano da sole.

## Rigenerare il video

```bash
python tts.py <cartella-modello-coqui> out          # voce provvisoria + out/cues.json
node render.js --cues out/cues.json --audio out/voce.wav --out out/vsl-90s.mp4
node render.js --cues out/cues.json --preview 5,20,40 --dir out/anteprime   # fotogrammi di controllo
```

Opzioni di `render.js`: `--nosubs` (senza sottotitoli), `--workers 3`, `--fps 30`, `--fake` (tempi stimati, senza voce).

## Ads (Meta)

Undici video nello stile della VSL: sette lead (`lead1-passaparola`, `lead2-tre-secondi`, `lead3-like`, `lead4-ricette`, `lead5-passaggi`, `lead6-bio`, `lead7-invisibile`), una traffico (`traffico-quattro-cose`) e tre di posizionamento (`pos1-chi-siamo`, `pos2-metodo`, `pos3-perche-noi`, con chiusura senza pulsante).
Testi in `ads/<id>.json`, scene in `ads/ads.html` (un solo file, mostra solo la scena dell'ad richiesta). Testi delle inserzioni in `../documenti/ads-meta.md`.

Formati: `9x16` (1080x1920, Reels e Storie) e `4x5` (1080x1350, feed). Il contenuto sta in un riquadro sicuro 1080x1000, lontano dalle zone coperte dall'interfaccia di Instagram.

```bash
python tts.py <cartella-modello-coqui> out/ads/lead1-passaparola ads/lead1-passaparola.json
node render.js --page ads/ads.html --ad lead1-passaparola --format 9x16 \
  --cues out/ads/lead1-passaparola/cues.json --audio out/ads/lead1-passaparola/voce.wav \
  --out out/ads/lead1-passaparola-9x16.mp4
python3 srt.py out/ads/lead1-passaparola/cues.json out/ads/lead1-passaparola.srt
```

Per le anteprime: `--preview 2,8,15 --dir out/anteprime-ads` al posto di `--audio`/`--out`.

## Sostituire la voce provvisoria con quella vera

1. Registra lo script di `script.json` frase per frase, lasciando circa un secondo di silenzio tra una frase e l'altra. Telefono vicino alla bocca, stanza silenziosa.
2. Dalla registrazione si ricava un nuovo `cues.json` con i tempi reali di ogni frase, individuando le pause.
3. Si rilancia `render.js` con la nuova voce: grafiche e sottotitoli seguono i nuovi tempi.

Se una frase cambia, aggiorna `script.json`. Se cambia una parola usata come aggancio (`~parola`) in `vsl.html`, aggiorna anche l'aggancio.

## Regole

Come per il sito: niente promesse di risultati clinici o di peso, niente dati inventati, testimonianza di Giulia solo con il testo approvato.
