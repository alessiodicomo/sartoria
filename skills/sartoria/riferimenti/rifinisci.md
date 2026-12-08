# rifinisci · l'ultimo passaggio

La rifinitura non cambia la direzione: rende impeccabile quella che c'è. Lavora per giri su tutta la schermata, non componente per componente.

## Giro 1 · allineamenti
- Ogni elemento sta su una linea condivisa con qualcos'altro. Cerca i bordi sinistri: devono essere pochi.
- Icone e testo centrati otticamente (le icone spesso vanno alzate di 1px).
- Numeri allineati a destra, cifre tabellari.

## Giro 2 · coerenza
- Stessi elementi, stesse misure: tutte le card con lo stesso padding, tutte le righe di una lista con la stessa altezza.
- Raggi: al massimo tre valori (piccolo per i controlli, medio per le card, pieno per le pillole). Un elemento dentro un altro ha raggio interno = raggio esterno − padding.
- Ombre: al massimo tre livelli di altezza.

## Giro 3 · stati
- Hover, focus, attivo, disabilitato su ogni controllo.
- Caricamento che non sposta il layout (scheletri con le misure vere).
- Messaggi di successo e di errore vicino a dove è successa la cosa.

## Giro 4 · dettagli
- Virgolette e apostrofi tipografici (« » ’), trattino lungo dove serve, spazi non separabili tra numero e unità (10 kg, 15 €).
- Favicon, titolo della scheda, anteprima per i social.
- Selezione del testo e scrollbar non rotte dal tema.
- Transizioni tra 150 e 250 ms, solo su `opacity` e `transform` quando possibile.

## Giro 5 · prova addosso
Riguarda a 390px e a 1440px. Poi con la tastiera sola, dall'inizio alla fine. Poi con zoom al 200%.

Rapporto finale: elenco breve per giro di che cosa è cambiato.
