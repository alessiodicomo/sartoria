# tipografia · scala, gerarchia, leggibilità

## Scala
Usa una scala con rapporto costante. Per siti: 1,25 (terza maggiore) o 1,333 (quarta) partendo da 16-18px. Per gestionali densi: 1,2 partendo da 14px.

| Ruolo | Sito (base 17px, 1,25) | Gestionale (base 14px, 1,2) |
|---|---|---|
| Piccolo | 14 | 12 |
| Testo | 17 | 14 |
| Sottotitolo | 21 | 17 |
| Titolo 3 | 27 | 20 |
| Titolo 2 | 33 | 24 |
| Titolo 1 | 42-64 (fluido) | 29 |

Sei-otto dimensioni bastano. `misura.py` ti dice quante ne usa il progetto: le altre si accorpano alla più vicina.

Titoli fluidi con `clamp()`: `font-size: clamp(2.25rem, 1.5rem + 3vw, 4rem)`.

## Riga e interlinea
- Lunghezza: 60-75 caratteri per il testo continuo (`max-width: 66ch`), 40-50 su telefono.
- Interlinea: 1,5-1,65 per il testo, 1,1-1,25 per i titoli grandi. Più grande il corpo, più stretta l'interlinea.
- Spaziatura tra lettere: 0 nel testo; leggermente negativa (−0,01em/−0,02em) solo sui titoli grandi; mai negativa sotto i 16px.

## Caratteri
- Due famiglie al massimo: una per i titoli (può avere carattere), una per il testo (deve leggersi bene a 15px su un telefono economico).
- Tre o quattro pesi in tutto. Il 400 per il testo, il 500-600 per enfasi e titoli. Il 800-900 solo se il carattere è disegnato per quello.
- Ospitali sul sito (`@font-face` con `font-display: swap`), solo i sottoinsiemi che servono (latin, latin-ext per l'italiano).
- Fallback con metriche simili (`size-adjust`) per evitare il salto quando il carattere arriva.

## Dettagli che fanno la differenza
- Cifre tabellari nelle tabelle e nei prezzi, proporzionali nel testo.
- Maiuscole: frase normale per titoli ed etichette. Il maiuscolo spaziato ovunque è un tic, non uno stile.
- Corsivo per titoli di opere e parole straniere, non per enfasi diffusa.
- Niente righe orfane nei titoli: `text-wrap: balance` sui titoli, `text-wrap: pretty` sui paragrafi.
