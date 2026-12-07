# Manutenzione del sito

Il sito viene controllato in automatico:

- **ogni giorno**, controllo veloce: sito online, ultima versione pubblicata, modulo e servizi di invio, prova 3D;
- **ogni settimana**, manutenzione completa: anche test nel browser (375, 841 e 1440 px) e punteggi Lighthouse. I problemi tecnici vengono corretti e pubblicati; ogni volta viene salvato un report.

## Comando

```bash
python3 manutenzione/controllo.py            # completo (serve Playwright; Lighthouse se installato)
python3 manutenzione/controllo.py --veloce   # senza browser e senza Lighthouse
```

- Report: `manutenzione/report/AAAA-MM-GG.md`
- Andamento nel tempo: `manutenzione/storico.csv` (problemi, punteggi Lighthouse, tempi)
- Codice di uscita 1 = c'è almeno un problema 🔴

## Cosa controlla

| Area | Controlli |
| --- | --- |
| Build | `sorgenti/build.py` funziona e `sito/` è allineato ai sorgenti |
| Online | le 3 pagine rispondono, tempi di risposta, il sito online è l'ultima versione (meta `mn-build`), header di sicurezza, nessun `noindex` |
| Modulo | campi e struttura, FormSubmit raggiungibile, Netlify Forms registrato |
| Testi | parole vietate dalle regole (promesse di risultati, nomi dei soci) |
| Link e SEO | link interni e file locali, meta, titolo, immagine di anteprima |
| Privacy | email, P.IVA e sede presenti, data di aggiornamento |
| Browser | errori in console, scroll orizzontale, pulsante visibile nella prima schermata, logo 3D |
| Lighthouse | prestazioni, accessibilità, best practice, SEO (mobile) |
| Prova 3D | online e non indicizzata |

## Cosa la manutenzione automatica può correggere da sola

Errori tecnici, link rotti, allineamento del build, prestazioni, accessibilità, header, piccoli bug di visualizzazione: sempre ricostruendo con `sorgenti/build.py`, testando e pubblicando.

**Non cambia mai senza l'ok del cliente:** testi e offerta, funzionamento e destinatario del modulo, design, informativa privacy (oltre ai fatti tecnici), strumenti di tracciamento. In quei casi scrive cosa serve nel report e avvisa.
