# Storie in evidenza Instagram

15 storie (1080x1920) in tre gruppi da 5: **Inizia da qui**, **Chi siamo**, **FAQ**, più le 3 copertine per le storie in evidenza.
Testi presi dal sito (FAQ, Chi siamo, offerta), voce aziendale "noi".

```bash
node storie/render.js            # PNG in storie/out/ (esclusa da git)
```

Il contenuto sta tra 250 px dall'alto e 320 px dal basso, fuori dalle zone coperte dall'interfaccia delle storie. Lo script segnala ogni storia che sfora.
Nell'ultima storia di ogni gruppo c'è spazio sopra il pulsante "dal link" per aggiungere in Instagram lo sticker link verso il sito.
