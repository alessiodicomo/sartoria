# accessibile · WCAG 2.2 AA in pratica

## Controllo in 10 minuti
1. **Tastiera**: Tab dall'inizio alla fine. Si vede sempre dove si è? L'ordine segue la lettura? Si apre e chiude tutto (menù, finestre) senza mouse? Esc chiude?
2. **Salto al contenuto**: primo elemento focalizzabile, «Vai al contenuto».
3. **Contrasti**: testo 4,5:1, testo grande e icone 3:1, anche negli stati hover e disabilitato quando servono.
4. **Struttura**: un `h1`, titoli in ordine, `main`, `nav`, `footer`. Le liste sono liste.
5. **Moduli**: etichette, errori collegati al campo (`aria-describedby`), messaggio che dice come correggere, campi obbligatori indicati anche a parole.
6. **Immagini**: `alt` che dice che cosa serve sapere; vuoto per le decorative.
7. **Pulsanti e link**: un pulsante fa un'azione, un link porta a una pagina. Testi che si capiscono fuori contesto (non «clicca qui»).
8. **Movimento**: `prefers-reduced-motion` rispettato; niente autoplay con audio; caroselli con pausa.
9. **Zoom 200% e 320px**: niente testo tagliato né scroll orizzontale della pagina.
10. **Bersagli**: almeno 24×24px (WCAG 2.5.8), meglio 44×44.

## Finestre e menù
- Una finestra modale sposta il focus dentro di sé, lo tiene lì, lo restituisce all'elemento che l'ha aperta alla chiusura. Usa `<dialog>` quando puoi.
- I componenti personalizzati (schede, menù a tendina, fisarmoniche) seguono gli schemi ARIA APG; se esiste l'elemento nativo (`<details>`, `<select>`), usa quello.

## In Italia
Per molti servizi privati vale il D.Lgs. 82/2022 (European Accessibility Act) dal 28 giugno 2025; le microimprese che forniscono servizi sono escluse. Anche dove non è obbligo, WCAG 2.2 AA è il riferimento.
