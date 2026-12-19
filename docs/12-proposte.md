# Proposte di direzione per la home

Quattro home complete, con gli stessi contenuti verificati, da mostrare allo
studio. Le pagine interne sono le stesse per tutte. Confronto in
`site/proposte/index.html`; in fondo a ogni proposta una barra porta alle
altre. Le pagine delle proposte hanno `noindex` e non sono nella sitemap.

| | Nome | File | Idea |
|---|---|---|---|
| A | Oggetto | `index.html` | L'impianto in 3D come in una pagina prodotto (vedi `11-identita.md`). |
| B | Luce | `proposte/luce.html` | Shader WebGL di madreperla dietro tutta la pagina, pannelli in vetro smerigliato, testo che si accende parola per parola, trattamenti in una fila orizzontale con le carte che si inclinano. |
| C | Editoriale | `proposte/editoriale.html` | Impaginato da rivista: griglia di 12 colonne a vista, testata a tutta larghezza, sezioni numerate, trittico che si apre, la foto dentro le cifre di «4.000», le stanze dello studio in fila, ritratti come figure. |
| D | Arcata | `proposte/arcata.html` | Il marchio in 3D: 14 denti in ceramica su un ferro di cavallo. Dall'alto sono il logo, poi si alzano e la camera gira attorno; ogni trattamento accende un dente, il dente sotto il cursore si solleva e porta alla sua pagina. |

Codice: `build/proposte.py` (HTML), `site/assets/css/p-*.css`,
`site/assets/js/p-luce.js`, `p-edit.js`, `p-arcata.js`. Le anteprime in
`site/assets/img/proposte/` sono screenshot delle pagine a 1440×900.

Tutte reggono senza JavaScript (testo e immagini restano), con il movimento
ridotto (niente scorrimento animato) e, per B e D, senza WebGL (B resta su
fondo perla, D mostra il marchio in SVG e l'elenco dei trattamenti).

Quando lo studio sceglie, la proposta scelta diventa `index.html` e le altre
si tolgono con la cartella `proposte/`.
