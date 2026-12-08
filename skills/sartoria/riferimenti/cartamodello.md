# cartamodello · il sistema di design ricavato dal codice

Il cartamodello è il disegno da cui il sarto taglia ogni capo. Qui diventa `DESIGN.md`: i token e le regole che il progetto già usa, scritti in un posto solo, così chi viene dopo (persona o agente) non inventa valori nuovi.

## Procedura
1. Lancia `python3 scripts/misura.py <cartella> --cartamodello`: ottieni colori, dimensioni di testo, caratteri, spaziature, raggi e ombre in ordine di frequenza.
2. Unisci i quasi-uguali (`#1f2937` e `#1e2836` sono lo stesso colore scritto due volte) e scarta i valori usati una volta sola per errore.
3. Dai un nome di **ruolo** a ogni valore (`--colore-testo`, non `--grigio-scuro`).
4. Scrivi `DESIGN.md` con queste sezioni:
   - **Carattere**: tre parole e una frase su chi usa il prodotto.
   - **Colori**: tabella ruolo → valore → uso, con i contrasti principali.
   - **Tipografia**: famiglie, scala, pesi, interlinea.
   - **Spazi**: griglia e scala.
   - **Forme**: raggi, bordi, ombre, livelli di z-index.
   - **Componenti**: pulsanti, campi, card, tabelle, con gli stati.
   - **Movimento**: durate, curve, che cosa si anima e che cosa no.
   - **Regole**: le 5-10 decisioni che non si discutono.
5. Proponi il file di token (CSS custom properties o `@theme` di Tailwind) e, se l'utente è d'accordo, sostituisci i valori sciolti più usati.

`DESIGN.md` descrive quello che c'è, migliorato il minimo necessario. Non è il posto per una nuova direzione: per quella c'è `osa`.
