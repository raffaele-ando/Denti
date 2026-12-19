# Proposte di direzione per la home

Quattro home complete con gli stessi contenuti verificati. Ogni proposta è un
sistema visivo a sé: caratteri, colori, navigazione (header, menu sul
telefono, footer), forme e movimento sono diversi. Le proposte B, C e D non
caricano né `base.css` né `components.css` né `app.js`: hanno un azzeramento
minimo (`p-reset.css`), i loro caratteri (`p-fonts.css`) e il loro foglio di
stile. In comune hanno solo i testi e i link alle pagine interne.

Confronto in `site/proposte/index.html`; in fondo a ogni proposta una barra
porta alle altre. Le pagine hanno `noindex` e non sono nella sitemap.

| | Nome | File | Caratteri | Colore | Navigazione | Movimento |
|---|---|---|---|---|---|---|
| A | Oggetto | `index.html` | Geist | grigio chiaro, nero, viola | barra in alto con menu a tendina | impianto 3D che si scompone |
| B | Luce | `proposte/luce.html` | Instrument Serif + Hanken Grotesk | madreperla generata (WebGL), nessun accento | capsula di vetro al centro, menu a tutto schermo | luce che segue il cursore, titoli che emergono sfocati, testo che si accende |
| C | Scansione | `proposte/scansione.html` | IBM Plex Sans + IBM Plex Mono | bianco freddo, blu notte, un blu di scansione | colonna laterale fissa con lo stato di apertura in tempo reale | impianto in nuvola di punti attraversato dal piano di scansione, foto annotate, mirino con le coordinate |
| D | Sera | `proposte/sera.html` | Bodoni Moda + Jost | nero caldo, avorio, oro spento, foto in seppia | testata minima con il nome al centro, menu a tutto schermo con anteprime | foto che si aprono a sipario, righe che salgono, immagine fissa che cambia col trattamento |

Codice: `build/proposte.py`; `site/assets/css/p-*.css`;
`site/assets/js/p-luce.js`, `p-scansione.js`, `p-sera.js`, `p-indice.js`;
caratteri in `site/assets/fonts/p/`. Anteprime in `site/assets/img/proposte/`.

Senza JavaScript i contenuti restano tutti; con il movimento ridotto non ci
sono animazioni di scorrimento; senza WebGL B resta su fondo perla e C mostra
l'immagine fissa dell'impianto.

Quando lo studio sceglie, la proposta diventa la home e il suo sistema va
esteso alle pagine interne; la cartella `proposte/` si toglie.

Storia: una prima serie (Editoriale, Arcata) condivideva header, footer e
caratteri del sito; una seconda (Stampa, Plastilina) era diversa ma fuori
registro per uno studio medico. Scansione e Sera le sostituiscono.
