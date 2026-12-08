# Il pavimento · sotto queste regole non si scende

Leggile prima di ogni modifica all'interfaccia, anche piccola. Valgono qualunque sia lo stile.

## Non negoziabili

1. **Contrasto**: testo normale almeno 4,5:1, testo grande (da 24px, o 19px in grassetto) e icone che servono almeno 3:1.
2. **Focus visibile** su ogni elemento interattivo. Se togli `outline`, metti un `:focus-visible` con un anello di almeno 2px a contrasto.
3. **Bersagli** toccabili di almeno 44×44px su telefono (24×24 è il minimo WCAG 2.2; 44 è quello che funziona col pollice).
4. **Testo vero**: niente testo dentro le immagini, niente titoli fatti con un'immagine.
5. **Etichette**: ogni campo ha una `<label>` visibile o, solo nei casi ovvi (ricerca), un `aria-label`. Il segnaposto non è un'etichetta.
6. **Immagini**: `alt` sensato (vuoto se decorative), `width` e `height` per non far saltare la pagina.
7. **Movimento**: tutto ciò che si muove rispetta `prefers-reduced-motion`. Niente lampeggi oltre 3 al secondo.
8. **Zoom**: al 200% il testo resta leggibile e niente esce dallo schermo in orizzontale a 320px.
9. **Lingua**: `lang` sull'elemento `html`, accenti e apostrofi giusti (perché, è, po', È maiuscola e non E').
10. **Niente dati inventati** presentati come veri.

## Riflessi da avere

- Prima di aggiungere, chiediti che cosa togliere.
- Un valore nuovo (colore, spaziatura, raggio) entra solo se non ce n'è già uno che va bene.
- I numeri in colonna si allineano a destra e usano cifre tabellari (`font-variant-numeric: tabular-nums`).
- Un pulsante dice che cosa succede: «Salva ordine», non «OK».
- Il colore non è mai l'unico modo di dire una cosa (errore = colore + icona o testo).
- Gli stati vuoti, di errore e di caricamento esistono: progettali.
- Testi lunghi, nomi lunghi, numeri grandi: prova la pagina con il caso peggiore, non con «Mario Rossi».
