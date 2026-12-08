## Misura · home del forno (prima.html)
Lavoro: convincere · Utente: chi abita in zona e cerca pane fresco, quasi sempre da telefono

| Criterio | Voto | Perché |
|---|---|---|
| Scopo | 1 | Si capisce che è un forno, non dove sia né che cosa fare: l'unica azione è «Scopri di più» |
| Gerarchia | 2 | Il titolo domina, ma le tre card competono tra loro con lo stesso peso |
| Ritmo | 2 | Tutto centrato; 16 spaziature fuori griglia (13, 17, 22, 27, 41px...) |
| Tipografia | 1 | Peso 900 con testo a gradiente, menù in maiuscolo spaziato a 13px, grigi chiari poco leggibili |
| Colore | 0 | Gradiente viola-blu senza legame con un forno; pulsante bianco su giallo a 1,53:1 |
| Contenuto | 0 | «Passione», «eccellenza», «a 360 gradi», «leader nel settore»: nessun fatto, nessun orario, nessun prodotto |
| Interazione | 1 | Il pulsante non porta da nessuna parte; focus tolto; `transition: all` |
| Accesso | 0 | Manca `lang`, immagine senza alt, contrasti sotto soglia, focus invisibile |

**Punteggio: 22/100** · da ripensare (7/32)

### Strappi
1. Pulsante a 1,53:1 → testo scuro o colore più scuro (`misura.py` lo segnala)
2. Focus tolto senza sostituto → `:focus-visible` con anello di 2px
3. Immagine senza alt e senza misure

### Pieghe
4. Testo a gradiente, glow viola, emoji come icone
5. Contenuti generici: mancano orari, indirizzo, prodotti, un modo per ordinare
6. Spaziature fuori griglia

### Piano
1. `chiarisci` sui testi (con i dati veri del forno)
2. `colore` e `tipografia` con una palette presa dal mondo del pane (terracotta, crema)
3. `ritmo` sulla composizione (testo a sinistra, vetrina a destra)
4. `accessibile`, poi `rifinisci`
