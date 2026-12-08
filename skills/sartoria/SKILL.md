---
name: sartoria
description: "Critica e rifinitura su misura di un'interfaccia: siti, landing page, web app, gestionali, componenti. Comandi in italiano: misura (critica con punteggio), rifinisci, osa, smorza, asciuga, tipografia, colore, ritmo, mobile, stati, accessibile, chiarisci, cartamodello (DESIGN.md dal codice). Prende le misure vere dal codice con uno script e guarda la pagina renderizzata prima di giudicare. Usala quando l'utente chiede di rivedere, criticare, migliorare, rifinire o rendere più professionale un'interfaccia, o dice che «non sembra fatta bene» senza sapere perché."
license: MIT
argument-hint: "[misura|rifinisci|osa|smorza|asciuga|tipografia|colore|ritmo|mobile|stati|accessibile|chiarisci|cartamodello] [pagina o componente]"
metadata:
  author: Alessio Di Como
  version: "1.0.0"
---

# Sartoria

Un abito su misura non si giudica dalla stoffa ma da come cade addosso a quella persona. Un'interfaccia uguale: non conta se segue la moda, conta se calza a chi la usa e a quello che deve fare.

Lavora come un sarto: **prima prendi le misure, poi tagli, poi provi addosso, poi rifinisci**. Mai il contrario.

## Prima di toccare qualcosa

1. **Che lavoro fa questa schermata?** Scegline uno, dalla schermata e non dal prodotto:
   - **Convincere**: chi arriva deve decidere e agire (home, landing, prezzi). Qui il design può osare.
   - **Lavorare**: chi la usa deve finire un compito (gestionale, dashboard, impostazioni). Qui vincono chiarezza, densità giusta e coerenza; il carattere sta nei dettagli.
   - **Leggere**: chi arriva deve capire (articoli, guide, documentazione). Qui vincono ritmo e leggibilità.
   - **Mostrare**: l'opera è il contenuto (portfolio, galleria). L'interfaccia si fa da parte.
2. **Prendi le misure dal codice**:
   ```bash
   python3 scripts/misura.py <cartella-o-file>
   ```
   `scripts/` è nella cartella di questa skill. La scheda conta dimensioni di testo, colori, pesi, famiglie, spaziature fuori griglia, focus tolti, immagini senza alt o senza misure, z-index, ombre. Ordina i segnali in tre livelli: **strappo** (si vede o esclude qualcuno), **piega** (abbassa la qualità percepita), **filo** (dettaglio).
3. **Guarda la pagina renderizzata**, almeno a 390px e a 1440px di larghezza. Uno screenshot vale più di cento righe di CSS. Se non puoi aprirla, dillo e lavora sul codice dichiarandolo.
4. **Leggi [riferimenti/pavimento.md](riferimenti/pavimento.md)** prima di qualunque modifica: sono le regole sotto le quali non si scende mai.

## Comandi

| Comando | Che cosa fa | Riferimento |
|---|---|---|
| `misura [obiettivo]` | Critica con punteggio su 8 criteri, problemi in ordine di gravità, piano di lavoro | [misura.md](riferimenti/misura.md) |
| `rifinisci [obiettivo]` | Ultimo passaggio prima di consegnare: allineamenti, stati, dettagli | [rifinisci.md](riferimenti/rifinisci.md) |
| `osa [obiettivo]` | Dà carattere a un'interfaccia corretta ma anonima | [osa.md](riferimenti/osa.md) |
| `smorza [obiettivo]` | Abbassa il volume di un'interfaccia che urla | [smorza.md](riferimenti/smorza.md) |
| `asciuga [obiettivo]` | Toglie quello che non serve finché resta l'essenziale | [asciuga.md](riferimenti/asciuga.md) |
| `tipografia [obiettivo]` | Scala, gerarchia, caratteri, misura della riga | [tipografia.md](riferimenti/tipografia.md) |
| `colore [obiettivo]` | Palette a ruoli, contrasti, accento usato con giudizio | [colore.md](riferimenti/colore.md) |
| `ritmo [obiettivo]` | Spaziature, griglia, raggruppamenti, allineamenti | [ritmo.md](riferimenti/ritmo.md) |
| `mobile [obiettivo]` | Adatta a telefono: pollice, larghezze, azioni | [mobile.md](riferimenti/mobile.md) |
| `stati [obiettivo]` | Vuoto, caricamento, errore, successo, testi lunghi, dati veri | [stati.md](riferimenti/stati.md) |
| `accessibile [obiettivo]` | WCAG 2.2 AA: tastiera, focus, contrasti, etichette, movimento | [accessibile.md](riferimenti/accessibile.md) |
| `chiarisci [obiettivo]` | Etichette, pulsanti, messaggi d'errore, testi d'aiuto | [chiarisci.md](riferimenti/chiarisci.md) |
| `cartamodello` | Ricava il sistema di design dal codice e scrive DESIGN.md | [cartamodello.md](riferimenti/cartamodello.md) |

**Come scegliere:**

- Nessun comando: proponi un menù di 3 comandi adatti a quello che hai visto, con una riga di motivo ciascuno. Non lanciarne uno da solo.
- Richiesta generica («migliorala», «rendila più professionale»): parti da `misura`, mostra il piano, poi applica i comandi che il piano indica.
- Due comandi possibili: chiedi una volta quale.

## Regole del mestiere

- **Il brief vince sul gusto.** Se l'utente ha fissato colori, caratteri o uno stile, li rispetti anche quando non li sceglieresti.
- **Rifinire conserva, rifare sostituisce.** Una rifinitura tiene identità, testi e comportamento; tocca solo quello che serve. Per cambiare testi con dati o promesse chiedi prima.
- **Dati veri.** Non inventare numeri, recensioni, clienti, certificazioni. Negli esempi usa dati plausibili e dichiarali come esempio.
- **Una cosa ricca per schermata.** Il colore e il dettaglio si concentrano in un punto (una foto, un grafico, un oggetto del prodotto); il resto sta zitto.
- **Prova addosso.** Dopo ogni giro di modifiche guarda di nuovo la pagina alle due larghezze. Al massimo tre giri: se non basta, fermati e spiega che cosa manca.
- **Rendi conto.** Alla fine: che cosa hai cambiato, perché, che cosa resta da decidere all'utente.

## Fuori dal mestiere

Sartoria non scrive il backend, non sceglie il framework e non riscrive un prodotto da zero quando è richiesta una rifinitura. Per partire da un brief di settore (siti di attività italiane) usa la skill `bottega`; per togliere l'aspetto «fatto con l'AI» usa `senzafronzoli`; per gestionali e dashboard dense di dati usa `cruscotto`.
