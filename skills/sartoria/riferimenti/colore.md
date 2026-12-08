# colore · ruoli, contrasti, accento

## Palette a ruoli
Ogni colore ha un compito. Definiscili come variabili e non scrivere colori sciolti nei componenti.

| Ruolo | Uso |
|---|---|
| sfondo | fondo della pagina |
| superficie | card, pannelli, campi (uno o due livelli sopra lo sfondo) |
| bordo | filetti sottili: il colore del testo al 8-12% |
| testo | testo principale |
| testo-secondario | didascalie, metadati (deve comunque arrivare a 4,5:1) |
| primario | azione principale, link |
| accento | evidenziazioni rare, un dettaglio firma |
| stato | successo, attenzione, errore, informazione: smorzati per stare nella palette |

## Regole
- **Neutri tinti**: i grigi prendono una punta del colore del mondo (caldi per un forno, freddi per un'officina). I grigi puri sembrano di plastica.
- **Accento raro**: se compare più di 3-4 volte per schermata non è più un accento.
- **Le superfici di lavoro restano neutre**: in un gestionale si guarda lo schermo per ore; il colore va ai dati, agli stati, alle selezioni.
- **Contrasto prima del gusto**: un primario che non regge il testo bianco a 4,5:1 si scurisce oppure ospita testo scuro.
- **Il colore non parla da solo**: errore = rosso + icona + testo.
- **Tema scuro**: non è il chiaro invertito. Sfondo grigio molto scuro (non nero puro), superfici più chiare per salire di livello, colori saturi abbassati.

## Da togliere
Gradienti di tinta su superfici e pulsanti, testo a gradiente, glow colorati, ombre colorate, bordi neon, cinque sfumature quasi uguali dello stesso colore per il testo.

## Misurare
`misura.py` conta i colori scritti nel codice: oltre 20-25 valori diversi vuol dire che mancano i token. Usa `cartamodello` per ricavarli.
