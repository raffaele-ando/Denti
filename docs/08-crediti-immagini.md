# Crediti delle immagini e dei dati

Questo file elenca la provenienza di ogni immagine del sito che non è stata
scattata nello studio, e dei dati usati per disegnare la mappa.

## Fotografie di repertorio

Usate nella testata delle dieci pagine dei trattamenti e nelle schede che le
elencano. Il criterio di scelta: oggetti, materiali e mani, nessun volto di
finto paziente e nessuna sala che si possa scambiare per quella dello studio.
La didascalia di ciascuna dice «Fotografia di repertorio».

Le licenze Pexels (https://www.pexels.com/license/) e Unsplash
(https://unsplash.com/license) consentono l'uso commerciale senza obbligo di
attribuzione. Le immagini con marchi visibili sono state scartate; nelle due
dell'autoclave il marchio del produttore è stato escluso dal taglio.

Lavorazione: `build/foto_stock.py` (taglio 4:5, resa cromatica comune).

| File nel sito | Soggetto | Autore | Licenza | Fonte |
|---|---|---|---|---|
| `assets/img/foto/implantologia.webp` | Gloved hand holding a titanium implant screw with ceramic crown, blurred operatory behind | Katarzyna Zygnerska | Unsplash License | https://unsplash.com/photos/gloved-hand-holding-a-dental-implant-and-crown-eHwRLpfHSKY |
| `assets/img/foto/protesi-e-corone.webp` | Technician's hands layering ceramic on a single crown with a fine brush; printed models blurred below | Quang Tri NGUYEN | Unsplash License | https://unsplash.com/photos/c4Do2U4W2nM |
| `assets/img/foto/invisalign-ortodonzia.webp` | Clear aligner resting on two gloved hands, soft blue-teal blur behind | Victor Castardo | Pexels License | https://www.pexels.com/photo/a-clear-retainer-on-a-person-s-hands-wearing-gloves-10896051/ |
| `assets/img/foto/estetica-del-sorriso.webp` | Macro of a shade guide (B1, A1, B2...) with porcelain tabs, warm neutral light | kaboompics | Pexels License | https://www.pexels.com/photo/close-up-of-teeth-veneers-6627599/ |
| `assets/img/foto/igiene-e-prevenzione.webp` | Six white/grey toothbrush heads in a row on white marble; quiet, minimal | Tara Winstead | Pexels License | https://www.pexels.com/photo/assorted-toothbrushes-display-on-white-marble-surface-6690831/ |
| `assets/img/foto/cure-conservative.webp` | Mirror and explorer on white, strong soft shadows; tiny maker engraving on mirror handle | Caroline LM | Unsplash License | https://unsplash.com/photos/dental-mirror-and-explorer-tool-ux18C551ghI |
| `assets/img/foto/chirurgia-orale.webp` | Top-down sterile set: steel tray, forceps, elevators, scissors, mallet on pale blue drape; no blood | Cedric Fauntleroy | Pexels License | https://www.pexels.com/photo/stainless-steel-dental-tools-on-the-white-surface-4270967/ |
| `assets/img/foto/paura-del-dentista.webp` | All-white empty dental chair next to a daylight window, soft grey, very calm | Katarzyna Zygnerska | Unsplash License | https://unsplash.com/photos/a-white-dental-chair-in-a-room-with-a-window-44jaETSVX2I |
| `assets/img/foto/bambini.webp` | Pastel toothbrushes with gem-like bouncy balls and a white sphere; playful still life, no logos | Pavel Avakumov | Unsplash License | https://unsplash.com/photos/toothbrushes-and-colorful-decorative-objects-are-displayed-GJEKCRU2GPQ |
| `assets/img/foto/urgenze.webp` | Gloved arm reaching up to position the operatory lamp in a white room; reads as "ready" | Cedric Fauntleroy | Pexels License | https://www.pexels.com/photo/a-person-holding-white-medical-equipment-4269491/ |
| `assets/img/foto/sterilizzazione.webp` | Gloved hands loading a tray of sealed pouches into an autoclave (cropped to 4:5 to remove maker logo) | Bakytzhan Baurzhanov | Pexels License | https://www.pexels.com/photo/doctor-operating-a-medical-instrument-9951400/ |

**Da sostituire appena possibile** con fotografie scattate nello studio, secondo
il brief di `docs/03-photo-brief.md`: una foto di repertorio è un buon
segnaposto, non una prova.

## Fotografie dello studio

`assets/img/studio/`, `assets/img/team/`, `assets/img/casi/`: archivio del
sito originale dello studio, rielaborato da `build/foto.py` e
`build/prep_images.py`.

## Video

Copertine in `assets/img/video/`, scaricate da YouTube da `build/video.py`.
Sono i video già pubblicati e collegati dal sito originale (canale dello
studio, servizi di Genova3000 e ZenaZone). Il lettore si carica solo al clic,
dal dominio youtube-nocookie.com.

## Mappa

`assets/img/mappa/base.webp` è disegnata da `build/mappa.py` con i dati di
OpenStreetMap (© OpenStreetMap contributors, licenza ODbL,
https://www.openstreetmap.org/copyright), scaricati tramite Overpass API.
Il percorso a piedi dalla stazione Brignole è calcolato con OSRM sul profilo
pedonale di routing.openstreetmap.de (FOSSGIS). L'attribuzione è nella
didascalia della mappa.

## Impianto in 3D

La scena di `assets/js/impianto3d.js` è generata dal codice: nessun modello
scaricato. La luce viene dalla mappa HDR `studio_small_09` di Poly Haven
(https://polyhaven.com/a/studio_small_09), licenza CC0, salvata in
`assets/hdri/studio_small_09_1k.hdr`. `assets/img/impianto.webp` è un
fotogramma della stessa scena.

## Caratteri delle proposte

In `assets/fonts/p/`, da Google Fonts, tutti con licenza SIL Open Font
License 1.1: Newsreader, Hanken Grotesk, Schibsted Grotesk, Figtree. Sono serviti dal sito, senza richieste a Google.

## Foto di riferimento delle proposte

In `assets/img/rif/`, licenza Pexels (uso commerciale libero, attribuzione
non obbligatoria). Servono a mostrare lo stile del servizio fotografico da
fare in studio: non ritraggono lo studio né i suoi pazienti, e nelle pagine
non sono presentate come tali.

| File | Pagina Pexels |
|---|---|
| `assets/img/rif/articolatore.webp` | https://www.pexels.com/photo/6502633/ |
| `assets/img/rif/mani-modello.webp` | https://www.pexels.com/photo/7788511/ |
| `assets/img/rif/gesso.webp` | https://www.pexels.com/photo/16309612/ |
| `assets/img/rif/stampa3d.webp` | https://www.pexels.com/photo/30874064/ |
| `assets/img/rif/riposo.webp` | https://www.pexels.com/photo/3946829/ |
| `assets/img/rif/colloquio.webp` | https://www.pexels.com/photo/4269360/ |
| `assets/img/rif/sorriso.webp` | https://www.pexels.com/photo/3881161/ |
| `assets/img/rif/chiacchiera.webp` | https://www.pexels.com/photo/3845983/ |
| `assets/img/rif/porto.webp` | https://www.pexels.com/photo/15453262/ |
| `assets/img/rif/vicolo-mare.webp` | https://www.pexels.com/photo/28585875/ |
| `assets/img/rif/de-ferrari.webp` | https://www.pexels.com/photo/14983517/ |
