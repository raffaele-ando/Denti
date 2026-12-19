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

## La home: il dente in 3D

La home è un racconto a scorrimento costruito attorno a un molare in 3D
(`site/assets/js/dente3d.js`, three.js). Il dente è fatto con gli stessi
contorni degli schemi (`build/forme3d.py` li converte), estrusi in lastre:
smalto, dentina con le radici, polpa. Scorrendo si apre negli strati, perde la
radice e riceve un impianto in titanio con la corona; ogni passaggio è legato
a un fatto dello studio (TAC in sede, sezione del dente, 4.000 impianti).

Il resto della pagina usa lo stesso registro: titoli giganti che salgono
parola per parola, trattamenti in un nastro orizzontale, numeri a tutta
larghezza, uno scontrino del tariffario che si stampa riga per riga, le
recensioni in scorrimento continuo, un cursore e pulsanti magnetici.

Librerie, tutte nel sito (`assets/js/vendor/`): three.js 0.170 (MIT),
GSAP 3.13 con ScrollTrigger, Lenis 1.3 (MIT). Si caricano solo in home.

Senza WebGL, senza JavaScript o con il movimento ridotto la pagina resta
leggibile: le sezioni si mostrano come una pagina normale e il dente resta
fermo o non compare.
