# Identità: la scheda clinica

## L'idea

Il sito dice tutto in chiaro: il tariffario intero, chi ti cura con anni e
atenei, come si svolge ogni cura disegnata in sezione, le fonti di ogni dato.
L'identità visiva nasce da qui. Lo studio si presenta come una **scheda
clinica leggibile**: lo stesso linguaggio di una scheda tecnica (etichette,
dati, linee di quota, numeri allineati), applicato a un pubblico che non è
fatto di dentisti.

L'identità precedente (fondo crema, serif morbido con una parola in corsivo
colorata, pulsanti arancioni a pillola, angoli molto arrotondati) era lo stile
di moltissimi siti già fatti: comunicava lifestyle, non uno studio medico.

## Il marchio: l'arcata

Nove denti disposti a ferro di cavallo, come nello schema che il dentista
compila alla prima visita. Uno solo è acceso, nel colore segnale.

- In home e nelle pagine generali è acceso l'incisivo centrale.
- Nelle pagine dei trattamenti si accende il dente che quel trattamento
  riguarda: un molare per l'implantologia, gli incisivi per l'estetica, tre
  denti per l'ortodonzia, tutta l'arcata per l'igiene (`DENTE_PAGINA` in
  `build/ui.py`).
- In home l'arcata diventa grande e navigabile: ogni dente porta al suo
  trattamento, con le linee di richiamo di uno schema tecnico
  (`arcata_nav()` in `build/componenti.py`).

Il marchio non usa croci: la croce rossa su fondo bianco, anche disegnata a
barre, si confonde con l'emblema protetto della Croce Rossa.

Geometria: `_arcata_marchio()` in `build/ui.py`. I denti sono distribuiti a
lunghezza d'arco costante su un'ellisse aperta, stretti al centro e larghi ai
lati. Si legge fino a 16 px.

## Colori

| Ruolo | Valore | Uso |
|---|---|---|
| Inchiostro | `#0C0E12` | titoli, testo forte, fondi scuri |
| Testo | `#22262E` | corpo del testo |
| Grigio | `#555D6B` | testo secondario (7:1 su bianco) |
| Linee | `#DCE0E6` | bordi, separatori |
| Superficie | `#F4F5F7` | fondi di sezione |
| Bianco | `#FFFFFF` | fondo |
| **Segnale** | `#3A2FE3` | marchio, pulsanti, link, dente acceso |
| Malattia | `#D93A3F` | solo negli schemi clinici |

Il segnale è il blu-violetto della lampada che indurisce le otturazioni
(circa 470 nm): un colore che in uno studio esiste davvero e che nessuno
studio usa come colore di marca, a differenza del blu-verde ospedaliero.
Si usa poco: dove si agisce e dove si indica. Mai come fondo di una sezione.

## Caratteri

- **Geist** per titoli e testo. Un solo carattere in tutto il sito: la
  gerarchia la fanno peso, dimensione e spaziatura (titoli 600, interlinea
  stretta, tracking negativo).
- **Geist Mono** per i dati: prezzi, anni, orari, durate, etichette di
  sezione, didascalie. È la voce «scheda tecnica» del sistema, e allinea le
  cifre in colonna.

Entrambi con licenza SIL Open Font, ospitati nel sito (`assets/fonts/`).

## Elementi grafici

- **Etichetta di sezione**: quadratino nel colore segnale, testo monospaziato
  maiuscolo. Come la legenda di una scheda.
- **Testata dei dati**: i numeri chiave in grande, ciascuno con un trattino
  segnale sopra e l'etichetta in monospaziato sotto.
- **Linee al posto delle ombre**: bordi a 1 px, angoli di 4-8 px. La scheda
  si accende al passaggio cambiando il bordo in inchiostro, senza sollevarsi.
- **Schemi in sezione**: le illustrazioni dei trattamenti
  (`build/illustrazioni.py`) usano gli stessi colori: inchiostro per i
  contorni, segnale per le azioni, rosso solo per la malattia.

## Movimento

Il movimento rivela e disegna, non decora: le linee di richiamo dell'arcata
si tracciano, i denti si accendono in sequenza una volta sola, gli schemi
mostrano l'azione (l'impianto che scende, la corona che si posa). Tutto si
ferma con `prefers-reduced-motion`.

## Dove sta nel codice

- token: `site/assets/css/base.css`, sezione 2;
- linguaggio dei componenti: `site/assets/css/components.css`, sezione
  «IDENTITÀ · Scheda clinica» in fondo;
- marchio e favicon: `build/ui.py` (`marchio`), `build/make.py` (`favicon`).

## La home: l'impianto in 3D

La home è costruita come la pagina di un prodotto, attorno a un solo oggetto:
un impianto dentale reso in 3D (`site/assets/js/impianto3d.js`, three.js).
I tre pezzi sono generati dal codice, senza modelli scaricati:

- la vite in titanio è una superficie con un filetto elicoidale vero (passo
  0,8, profilo asimmetrico, punta arrotondata, colletto liscio), in titanio
  sabbiato con riflessi anisotropi;
- il moncone è un profilo tornito, in titanio anodizzato color champagne;
- la corona è un molare in zirconia con quattro cuspidi e i solchi.

La luce viene da una mappa HDR di studio fotografico (Poly Haven,
`studio_small_09`, CC0, in `site/assets/hdri/`). Scorrendo, l'impianto passa
da destra al centro, gira, si scompone con le didascalie dei tre pezzi, si
ricompone e infine la camera entra nella filettatura, dove compare il numero
degli impianti inseriti dal 1999.

Sotto: una griglia di blocchi con i fatti dello studio (TAC, prima visita,
orari, laboratorio, recensioni, sedazione, tasso zero, estratto del
tariffario), l'elenco tipografico dei trattamenti con l'immagine che segue il
cursore, l'équipe, le recensioni, le convenzioni, la mappa e la prenotazione.
Fondo `#F5F5F7`, testo `#1D1D1F`, titoli a due toni.

Librerie, tutte nel sito (`assets/js/vendor/`): three.js 0.170 con
RGBELoader (MIT), GSAP 3.13 con ScrollTrigger, Lenis 1.3 (MIT). Si caricano
solo in home.

Senza JavaScript, senza WebGL o con il movimento ridotto si vede l'immagine
fissa dell'impianto (`assets/img/impianto.webp`, resa dalla stessa scena) e le
sezioni restano una pagina normale. Per rigenerare l'immagine fissa: aprire
la scena con `setProgress(0)` su fondo trasparente a 600×660 e salvare lo
screenshot a densità 2.
