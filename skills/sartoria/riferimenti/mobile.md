# mobile · il sito nel palmo

Più della metà delle visite ai siti delle piccole attività arriva da telefono. Progetta da 360px in su, poi allarga.

## Controlli
- L'azione principale è visibile senza scorrere a 390×844.
- Per i settori che vivono di chiamate: barra fissa in basso con 1-2 azioni (Chiama, WhatsApp, Prenota), alta 56-64px, rispettando `env(safe-area-inset-bottom)`.
- Bersagli di almeno 44×44px, con almeno 8px tra due bersagli vicini.
- Le azioni importanti stanno nella metà bassa dello schermo, dove arriva il pollice.

## Contenuto
- Niente scroll orizzontale della pagina a 320px. Le tabelle larghe scorrono dentro un contenitore, con la prima colonna fissa.
- Menù: massimo 5-6 voci; se sono di più, il menù si apre a tutta pagina con voci grandi.
- Moduli: il tipo di tastiera giusto (`type="tel"`, `inputmode="numeric"`, `autocomplete`).
- Corpo del testo almeno 16px (sotto, iOS ingrandisce i campi quando li tocchi).

## Prestazioni
- Immagini con `srcset` e `sizes`, in AVIF o WebP; la prima in alto con `fetchpriority="high"`, le altre in lazy loading.
- Niente video in apertura su rete mobile: un'immagine con il pulsante play.
- Obiettivi: LCP sotto 2,5 s, CLS sotto 0,1, INP sotto 200 ms.
