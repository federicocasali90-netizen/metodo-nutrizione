# three.js ridotto per il logo 3D

`sorgenti/asset/three-logo.min.js` contiene solo le parti di three.js r160 usate dal logo 3D (circa 500 KB invece di 670 KB).
Viene caricato **dopo** che la pagina è pronta, così il telefono mostra subito il sito con il logo piatto e il 3D arriva poco dopo.

Per rigenerarlo (es. se il logo usa una nuova classe di three.js, da aggiungere in `entry.js`):

```bash
cd sorgenti/three-logo
npm init -y && npm i three@0.160.0 esbuild
npx esbuild entry.js --bundle --minify --format=iife --target=es2019 --legal-comments=none --outfile=../asset/three-logo.min.js
```
