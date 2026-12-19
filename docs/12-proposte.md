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
| C | Stampa | `proposte/stampa.html` | Archivo a larghezza variabile + IBM Plex Mono | carta, nero, arancio internazionale | testata con voci numerate e striscia di notizie, indice arancio | righe del titolo che si allargano scorrendo, ritratti che seguono il cursore |
| D | Plastilina | `proposte/plastilina.html` | Bricolage Grotesque | sei pastelli su crema, contorni neri | barra a pillola; sul telefono 4 tasti in basso | denti 3D che cadono e rimbalzano, si girano trascinando, si schiacciano al tocco |

Codice: `build/proposte.py`; `site/assets/css/p-*.css`;
`site/assets/js/p-luce.js`, `p-stampa.js`, `p-plastilina.js`, `p-indice.js`;
caratteri in `site/assets/fonts/p/`. Anteprime in `site/assets/img/proposte/`.

Senza JavaScript i contenuti restano tutti; con il movimento ridotto non ci
sono animazioni di scorrimento; senza WebGL B resta su fondo perla e D mostra
il marchio in SVG.

Quando lo studio sceglie, la proposta diventa la home e il suo sistema va
esteso alle pagine interne; la cartella `proposte/` si toglie.
