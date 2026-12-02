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

## Sostituire la voce provvisoria con quella vera

1. Registra lo script di `script.json` frase per frase, lasciando circa un secondo di silenzio tra una frase e l'altra. Telefono vicino alla bocca, stanza silenziosa.
2. Dalla registrazione si ricava un nuovo `cues.json` con i tempi reali di ogni frase, individuando le pause.
3. Si rilancia `render.js` con la nuova voce: grafiche e sottotitoli seguono i nuovi tempi.

Se una frase cambia, aggiorna `script.json`. Se cambia una parola usata come aggancio (`~parola`) in `vsl.html`, aggiorna anche l'aggancio.

## Regole

Come per il sito: niente promesse di risultati clinici o di peso, niente dati inventati, testimonianza di Giulia solo con il testo approvato.
