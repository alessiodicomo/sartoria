# ritmo · spazi, griglia, gruppi

## Griglia
- Tutte le spaziature sono multipli di 4px (8 per gli spazi grandi). Mezzi passi da 2px solo dentro i controlli piccoli.
- Scala consigliata: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128.
- `misura.py` elenca i valori fuori griglia: sostituiscili con il passo più vicino.

## Gruppi
- **Vicinanza**: lo spazio dentro un gruppo è più piccolo di quello tra gruppi. Un titolo di sezione sta più vicino al suo contenuto che alla sezione sopra (es. 48 sopra, 16 sotto).
- **Stessa cosa, stessa misura**: righe di una lista con la stessa altezza, card con lo stesso padding.
- **Densità**: 12-16 nei pannelli compatti, 20-24 nelle card, 24-32 ai bordi della pagina su desktop, 16-20 su telefono.

## Allineamenti
- Pochi assi verticali: il bordo sinistro del testo, il bordo sinistro dei controlli. Conta gli assi: oltre 4-5 la pagina sembra disordinata.
- Testo allineato a sinistra. Centrato solo per blocchi brevi (2-3 righe).
- Icone in una colonna di larghezza fissa, così le etichette partono tutte dallo stesso punto.

## Sezioni
- Ritmo verticale: le sezioni di una pagina lunga hanno spazi coerenti (es. 96 tra sezioni su desktop, 64 su telefono).
- Varia la composizione tra una sezione e l'altra (testo-immagine, griglia, elenco) ma non lo spazio tra loro.
- Larghezza del contenuto: 1120-1280px per i layout, 66ch per il testo.
