# stati · quello che succede quando le cose non vanno come nella demo

Una schermata progettata solo con dati perfetti si rompe il primo giorno.

## Gli stati di ogni vista
| Stato | Che cosa mostrare |
|---|---|
| **Vuoto, prima volta** | Che cosa comparirà qui e il primo passo per farlo comparire, con il pulsante |
| **Vuoto, filtro senza risultati** | Che cosa è stato cercato e come allargare la ricerca |
| **Caricamento** | Scheletro con le misure vere; nessun salto quando arrivano i dati. Sopra 1 s, un'indicazione; sopra 10 s, una stima |
| **Errore** | Che cosa è successo in parole semplici, che cosa può fare l'utente, i dati inseriti restano |
| **Parziale** | Che cosa è arrivato e che cosa no |
| **Successo** | Conferma vicino all'azione, con il passo successivo; niente finestre da chiudere |
| **Senza permesso** | Perché non si vede e a chi chiederlo |

## Casi limite da provare
- Nomi e testi lunghi (una ragione sociale di 60 caratteri, un indirizzo su tre righe).
- Numeri grandi (1.234.567,89 €) e negativi.
- Liste con 0, 1, 2 e 500 elementi.
- Date: oggi, ieri, l'anno scorso; formato italiano (8 dic 2026, 08/12/2026).
- Connessione lenta, doppio clic sul pulsante d'invio, pulsante indietro del browser.
- Lingua: plurali italiani («1 ordine», «2 ordini», «nessun ordine»).

## Formati italiani
`Intl.NumberFormat('it-IT', { style: 'currency', currency: 'EUR' })` e `Intl.DateTimeFormat('it-IT')`. Il punto separa le migliaia, la virgola i decimali.
