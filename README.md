# Sartoria

**Critica e rifinitura su misura delle interfacce, con i comandi in italiano. Skill per Claude Code e gli altri agenti.**

Un abito su misura non si giudica dalla stoffa ma da come cade addosso a quella persona. Sartoria fa lavorare l'agente come un sarto: prima prende le misure (dal codice, con uno script, e dalla pagina renderizzata), poi taglia, poi prova addosso, poi rifinisce.

![Prima e dopo: la home di un forno di fantasia passa da 22 a 91 su 100](assets/prima-dopo.png)

[English below](#english)

## Comandi

| Comando | Che cosa fa |
|---|---|
| `/sartoria misura` | Critica con punteggio su 8 criteri (scopo, gerarchia, ritmo, tipografia, colore, contenuto, interazione, accesso), problemi per gravità, piano di lavoro |
| `/sartoria rifinisci` | Ultimo passaggio prima di consegnare: allineamenti, coerenza, stati, dettagli tipografici |
| `/sartoria osa` | Dà carattere a un'interfaccia corretta ma anonima, con una leva forte alla volta |
| `/sartoria smorza` | Abbassa il volume di un'interfaccia che urla |
| `/sartoria asciuga` | Toglie quello che non serve finché resta l'essenziale |
| `/sartoria tipografia` | Scala, gerarchia, lunghezza della riga, caratteri |
| `/sartoria colore` | Palette a ruoli, neutri tinti, accento raro, contrasti |
| `/sartoria ritmo` | Griglia di 4px, gruppi, allineamenti |
| `/sartoria mobile` | Pollice, barra d'azione, tastiere giuste, prestazioni |
| `/sartoria stati` | Vuoto, caricamento, errore, successo, casi limite, formati italiani |
| `/sartoria accessibile` | WCAG 2.2 AA in 10 minuti, più il quadro italiano (D.Lgs. 82/2022) |
| `/sartoria chiarisci` | Pulsanti, etichette, errori e vuoti scritti bene, in italiano curato |
| `/sartoria cartamodello` | Ricava il sistema di design dal codice e scrive `DESIGN.md` |

Senza comando, la skill guarda l'interfaccia e propone i tre comandi più utili. Entra anche da sola quando chiedi di «migliorare», «rendere più professionale» o «rivedere» una schermata.

## Le misure

Lo script `misura.py` legge CSS, HTML, JSX/TSX, Vue, Svelte e Astro e conta quello che di solito si giudica a occhio:

```text
$ python3 skills/sartoria/scripts/misura.py esempi/prima.html

## Segnali
- strappo · focus tolto 1 volta e mai sostituito: chi usa la tastiera non vede dove si trova (WCAG 2.4.7)
- strappo · contrasto 1.53:1 in `button`: testo #ffffff su #facc15; il minimo è 4,5:1
- strappo · 1 immagini senza alt: lettori di schermo e SEO
- piega · 16 spaziature fuori griglia (4px, mezzi passi da 2px fino a 12px): 30px, 9px, 27px, 13px...
- piega · testo a gradiente 2 volte: uno dei segni più riconoscibili delle interfacce generate
```

Tre livelli, presi dal mestiere: **strappo** (si vede o esclude qualcuno), **piega** (abbassa la qualità percepita), **filo** (dettaglio da rifinire). Con `--cartamodello` stampa una bozza di `DESIGN.md` con i valori più usati, da trasformare in token; con `--json` i dati grezzi. Esce con codice 1 se trova uno strappo, quindi si può mettere in CI.

Esempi completi: [critica della pagina prima](esempi/misura-prima.md), [critica della pagina dopo](esempi/misura-dopo.md).

## Installazione

```bash
claude plugin marketplace add alessiodicomo/sartoria
claude plugin install sartoria@sartoria
```

Poi apri una nuova sessione. Per altri agenti copia `skills/sartoria` nella cartella delle skill.

## Principi

- **Il brief vince sul gusto**: colori, caratteri e stile fissati dall'utente si rispettano.
- **Rifinire conserva, rifare sostituisce**: una rifinitura non cambia identità, testi e comportamento.
- **Il pavimento**: dieci regole sotto le quali non si scende mai ([pavimento.md](skills/sartoria/riferimenti/pavimento.md)).
- **Prova addosso**: dopo ogni giro si riguarda la pagina a 390px e a 1440px, al massimo tre giri.
- **Nessuna dipendenza**: Python 3.10+ e la libreria standard.

## Skill della stessa famiglia

- [bottega](https://github.com/alessiodicomo/bottega): archivio di design per i siti delle attività italiane
- [senzafronzoli](https://github.com/alessiodicomo/senzafronzoli): toglie l'aspetto «fatto con l'AI» da interfacce e testi italiani
- [cruscotto](https://github.com/alessiodicomo/cruscotto): interfacce per gestionali, magazzino, ordini e dashboard

## Licenza

MIT.

---

## English

**Sartoria** ("tailor's workshop") is a design critique and refinement skill for coding agents, with commands in Italian: `misura` (scored critique on 8 criteria), `rifinisci` (polish), `osa` (bolder), `smorza` (quieter), `asciuga` (distill), `tipografia`, `colore`, `ritmo` (spacing), `mobile`, `stati` (empty/loading/error states), `accessibile` (WCAG 2.2 AA), `chiarisci` (UX copy) and `cartamodello` (derive DESIGN.md from code).

It ships a dependency-free measuring script that reads CSS/HTML/JSX/Vue/Svelte and reports font-size sprawl, colour count, off-grid spacing, removed focus outlines, low-contrast rules, images without alt or dimensions, gradient text and emoji. Install with `claude plugin marketplace add alessiodicomo/sartoria` and `claude plugin install sartoria@sartoria`.
