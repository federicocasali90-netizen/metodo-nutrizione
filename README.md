# Metodo Nutrizione · Landing

Landing page per nutrizionisti e biologi nutrizionisti, con modulo per richiedere l'analisi gratuita del profilo Instagram.

## Struttura

```
metodo-nutrizione/
├── sito/                 ← le pagine pubblicate da Netlify (generate, non modificarle a mano)
│   ├── index.html        landing (CSS, JS, font, logo 3D e three.js incorporati)
│   ├── privacy.html      informativa privacy
│   ├── grazie.html       pagina mostrata dopo l'invio del modulo
│   └── favicon, icone, og-image.jpg
├── sorgenti/             ← qui si fanno le modifiche
│   ├── index.template.html
│   ├── privacy.template.html
│   ├── grazie.template.html
│   ├── build.py          genera le pagine in sito/ (impostazioni: META_PIXEL_ID, SITE_URL)
│   ├── parti/            banner cookie + Pixel di Meta
│   └── asset/            font, logo, forme 3D, three.js, icone, immagine di anteprima
├── documenti/
│   └── script-vsl.md     script del video di presentazione
├── netlify.toml          Netlify pubblica la cartella sito/, senza comando di build
└── ISTRUZIONI-PER-CLAUDE.md
```

## Modificare il sito

1. Modifica il file `*.template.html` in `sorgenti/`.
2. Esegui `python3 sorgenti/build.py` dalla cartella principale.
3. Fai commit e push: Netlify ripubblica da solo.

## Pubblicazione

Collega il repository a Netlify. Le impostazioni sono già in `netlify.toml`: nessun comando di build, cartella da pubblicare `sito`.
