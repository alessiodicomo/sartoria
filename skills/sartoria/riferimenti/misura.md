# misura · critica con punteggio

La critica serve a decidere che cosa fare, non a fare bella figura. Ogni osservazione deve indicare **dove**, **perché conta** e **come si corregge**.

## Procedura

1. Stabilisci il lavoro della schermata (convincere, lavorare, leggere, mostrare) e chi la usa. Se non è chiaro, chiedilo con una domanda sola.
2. Lancia `scripts/misura.py` sulla cartella dell'interfaccia e tieni la scheda a portata.
3. Guarda la pagina renderizzata a 390px e a 1440px. Annota quello che vedi **prima** di rileggere il codice: il visitatore vede la pagina, non il CSS.
4. Dai un voto da 0 a 4 a ciascuno degli 8 criteri qui sotto. Scrivi una riga di motivo per ogni voto.
5. Elenca i problemi per gravità, con la correzione.
6. Proponi un piano: quali comandi lanciare, in che ordine.

## Gli 8 criteri

| Criterio | Domanda | 4 vuol dire |
|---|---|---|
| **Scopo** | In 5 secondi si capisce che cosa è e che cosa fare? | Titolo e azione principale leggibili senza scorrere, anche su telefono |
| **Gerarchia** | L'occhio sa dove andare prima, dopo, alla fine? | Un solo elemento dominante, poi una scala chiara |
| **Ritmo** | Spazi e allineamenti hanno una logica? | Griglia rispettata, gruppi evidenti, niente valori a caso |
| **Tipografia** | Il testo si legge bene e ha carattere? | Scala di 6-8 dimensioni, righe di 60-75 caratteri, 2 famiglie al massimo |
| **Colore** | Il colore ha un significato? | Palette a ruoli, accento raro, contrasti a norma |
| **Contenuto** | Testi e immagini sono specifici e veri? | Nessuna frase che vada bene per qualunque prodotto, nessuna foto stock riconoscibile |
| **Interazione** | Ogni cosa cliccabile lo sembra e risponde? | Stati hover, focus, attivo, disabilitato, caricamento, errore |
| **Accesso** | Funziona per tutti? | Tastiera, lettori di schermo, contrasti, movimento ridotto, 200% di zoom |

Punteggio = somma × 100 / 32, arrotondato. Fasce: **90-100** consegnabile · **75-89** buono, rifinire · **55-74** da sistemare prima di mostrare · **sotto 55** da ripensare.

## Gravità

- **Strappo**: impedisce l'uso o esclude qualcuno (azione invisibile su mobile, focus assente, contrasto sotto 3:1, modulo che non dice l'errore). Si corregge prima di tutto il resto.
- **Piega**: abbassa la fiducia (spaziature incoerenti, troppi colori, testo generico, immagini sgranate).
- **Filo**: dettaglio da rifinitura (un'icona fuori allineamento, un raggio diverso, una transizione brusca).

## Formato del rapporto

```markdown
## Misura · <schermata>
Lavoro: convincere · Utente: titolare di un B&B che controlla le prenotazioni dal telefono

| Criterio | Voto | Perché |
|---|---|---|
| Scopo | 2 | Il titolo dice «Benvenuti»; l'azione è sotto la piega a 390px |
...
**Punteggio: 63/100** · da sistemare prima di mostrare

### Strappi
1. Pulsante «Prenota» bianco su giallo (1,9:1) → testo scuro o giallo più scuro (min 4,5:1)

### Pieghe
...

### Piano
1. `chiarisci` sui titoli e sui pulsanti
2. `ritmo` sulla home
3. `rifinisci`
```

Non gonfiare i voti per gentilezza e non abbassarli per sembrare esigente. Se la schermata è buona, dillo e suggerisci al massimo tre ritocchi.
