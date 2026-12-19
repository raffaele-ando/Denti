# -*- coding: utf-8 -*-
"""Proposte di direzione per la home, da mostrare allo studio.

Ogni proposta è un sistema visivo a sé: caratteri, colori, navigazione,
footer, componenti e movimento propri. Non carica il CSS né il JavaScript del
sito attuale; in comune ha solo i contenuti (verificati) e i link alle pagine
interne. La proposta A è la home pubblicata (`index.html`).

    A · Oggetto    pagina prodotto, impianto in 3D, Geist         ../index.html
    B · Luce       madreperla, serif, tutto centrato, vetro        luce.html
    C · Scansione  precisione clinica, IBM Plex, colonna laterale  scansione.html
    D · Sera       scura e calda, Bodoni e Jost, sipari            sera.html

Le pagine hanno noindex e non entrano nella sitemap.
"""

import json
from content import STUDIO as S, RECENSIONI, TEAM
from trattamenti import TRATTAMENTI
from ui import marchio
from shell import wa_link
from pagine_home import ORDINE, _prezzo

BY = {t["slug"]: t for t in TRATTAMENTI}

PROPOSTE = [
    ("a", "Oggetto", "../index.html",
     "Una pagina prodotto: l'impianto in 3D gira, si scompone e la camera entra nella filettatura."),
    ("b", "Luce", "luce.html",
     "Madreperla generata in tempo reale, un serif sottile, tutto su un asse centrale, vetro al posto delle scatole."),
    ("c", "Scansione", "scansione.html",
     "La precisione di uno strumento clinico: griglia millimetrata, l'impianto come nuvola di punti attraversata dal piano di scansione, foto annotate."),
    ("d", "Sera", "sera.html",
     "Un salotto di sera: fondo caldo e scuro, Bodoni ad alto contrasto, fotografie che si aprono a sipario, menu con le anteprime."),
]

VOCI = [("../trattamenti.html", "Trattamenti"), ("../studio.html", "Lo studio"), ("../team.html", "Il team"),
        ("../prezzi.html", "Prezzi"), ("../contatti.html", "Contatti")]

FRECCIA = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" '
           'stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>')


def _pagina(classe, titolo, descrizione, canonical, css, font, corpo, js, three=False, lettera=""):
    """Documento completo con il suo head: nessuno stile del sito attuale."""
    pre = "".join(f'<link rel="preload" href="../assets/fonts/p/{f}-latin.woff2" as="font" type="font/woff2" crossorigin>\n' for f in font)
    imp = '<script type="importmap">{"imports":{"three":"../assets/js/vendor/three.module.min.js"}}</script>\n' if three else ""
    return f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{titolo}</title>
<meta name="robots" content="noindex">
<meta name="description" content="{descrizione}">
<link rel="canonical" href="{S['sito']}/{canonical}">
<meta property="og:title" content="{titolo}">
<meta property="og:description" content="{descrizione}">
<meta property="og:image" content="{S['sito']}/assets/img/og-default.png">
<link rel="icon" href="../assets/img/brand/favicon.svg" type="image/svg+xml">
{pre}<link rel="stylesheet" href="../assets/css/p-reset.css">
<link rel="stylesheet" href="../assets/css/p-fonts.css">
<link rel="stylesheet" href="../assets/css/p-comune.css">
<link rel="stylesheet" href="../assets/css/{css}">
</head>
<body class="{classe}">
<a class="salta" href="#main">Vai al contenuto</a>
{corpo}
{_cambia(lettera) if lettera else ""}
<script src="../assets/js/vendor/gsap.min.js" defer></script>
<script src="../assets/js/vendor/ScrollTrigger.min.js" defer></script>
<script src="../assets/js/vendor/lenis.min.js" defer></script>
{imp}<script type="module" src="../assets/js/{js}"></script>
</body>
</html>'''


def _cambia(lettera):
    """Pillola fissa per passare da una proposta all'altra (strumento, non design)."""
    voci = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if k == lettera else ""}><b>{k.upper()}</b> {n}</a>'
        for k, n, h, _ in PROPOSTE)
    return f'<nav class="cambia" aria-label="Proposte di direzione"><a class="cambia__tutte" href="index.html">Proposte</a>{voci}</nav>'


def _legale():
    return (f"{S['ragione_sociale']} · P. IVA {S['piva']} · REA {S['rea']} · Capitale sociale {S['capitale']} · "
            f"Sede legale {S['sede_legale']} · Direttore sanitario {S['dir_san']}, albo {S['albo_ds']} · {S['autorizzazione']}")


def _recensioni(n=8, maxlen=230):
    return [r for r in RECENSIONI if len(r["testo"]) < maxlen][:n]


# ═══════════════════════════════════════════════════════════════════ B · LUCE
def luce():
    nav = "".join(f'<a href="{h}">{n}</a>' for h, n in VOCI)
    menu = "".join(f'<li><a href="{h}">{n}</a></li>' for h, n in VOCI)
    cerchi = "".join(f'''<li><a class="bl-cerchio" href="../trattamenti/{s}.html">
  <span class="bl-cerchio__img"><img src="../assets/img/foto/{s}-560.webp" alt="" loading="lazy" width="560" height="700"></span>
  <span class="bl-cerchio__nome">{BY[s]['nav']}</span><span class="bl-cerchio__p">{_prezzo(BY[s])}</span>
</a></li>''' for s in ORDINE)
    cit = "".join(f'<figure class="bl-cit{" is-on" if i == 0 else ""}"><blockquote>«{r["testo"]}»</blockquote>'
                  f'<figcaption>{r["nome"]}</figcaption></figure>' for i, r in enumerate(_recensioni(5, 210)))
    punti = "".join(f'<button type="button" aria-label="Recensione {i + 1}"{" aria-current=\"true\"" if i == 0 else ""}></button>'
                    for i in range(len(_recensioni(5, 210))))
    corpo = f'''
<header class="bl-capsula">
  <a class="bl-capsula__nome" href="../index.html">Piccardo</a>
  <nav class="bl-capsula__nav" aria-label="Principale">{nav}</nav>
  <a class="bl-capsula__cta" href="{S['booking']}" target="_blank" rel="noopener">Prenota</a>
  <button class="bl-capsula__menu" type="button" aria-expanded="false" aria-controls="bl-menu">Menu</button>
</header>
<div class="bl-menu" id="bl-menu" hidden>
  <ul>{menu}</ul>
  <p>{S['via']}, Genova · <a href="tel:{S['tel']}">{S['tel_display']}</a></p>
</div>
<canvas class="bl-luce" aria-hidden="true"></canvas>

<main id="main">
<section class="bl-hero" aria-labelledby="bl-t">
  <div class="bl-perla" aria-hidden="true"></div>
  <p class="bl-sopra">Studio odontoiatrico · Genova · dal 1999</p>
  <h1 id="bl-t" class="bl-h1"><span>Lo studio dentistico</span> <span>di Via Maragliano</span></h1>
  <p class="bl-hero__sub">Implantologia, Invisalign, sedazione cosciente. La TAC e il laboratorio odontotecnico sono in studio.</p>
  <div class="bl-azioni">
    <a class="bl-btn bl-btn--pieno" href="{S['booking']}" target="_blank" rel="noopener">Prenota la prima visita</a>
    <a class="bl-btn" href="tel:{S['tel']}">{S['tel_display']}</a>
  </div>
</section>

<section class="bl-sez bl-testo" aria-label="Lo studio">
  <p class="bl-accendi">Dal 1999 in Via Maragliano sono stati inseriti oltre 4.000 impianti. La TAC Cone Beam e il laboratorio
  odontotecnico sono dentro lo studio: la diagnosi, il progetto e la corona nascono nello stesso posto.</p>
</section>

<section class="bl-sez bl-numeri" aria-label="Lo studio in numeri">
  <ul>
    <li><b>4.000</b><span>impianti dal 1999</span></li>
    <li><b>110 €</b><span>la prima visita</span></li>
    <li><b>20:30</b><span>chiusura, lunedì–sabato</span></li>
  </ul>
</section>

<section class="bl-sez bl-tratt" aria-labelledby="bl-tt">
  <p class="bl-sopra">Trattamenti</p>
  <h2 id="bl-tt" class="bl-h2">10 trattamenti, una sola sede</h2>
  <ul class="bl-cerchi">{cerchi}</ul>
</section>

<section class="bl-sez bl-sed" aria-labelledby="bl-st">
  <p class="bl-sopra">Paura del dentista</p>
  <h2 id="bl-st" class="bl-h2">Le cure si possono fare in sedazione cosciente</h2>
  <ul class="bl-tre">
    <li><b>Inalatoria</b>Ossigeno e protossido d'azoto da una mascherina sul naso, per adulti e bambini.</li>
    <li><b>Per bocca</b>Una benzodiazepina prima della seduta, per le procedure brevi.</li>
    <li><b>Endovenosa</b>Per gli interventi impegnativi, con il monitoraggio dei parametri vitali.</li>
  </ul>
  <a class="bl-btn" href="../trattamenti/paura-del-dentista.html">Come funziona</a>
</section>

<section class="bl-sez bl-voci" aria-labelledby="bl-rt">
  <p class="bl-sopra" id="bl-rt">{S['voto']} su {S['n_recensioni']} recensioni Google</p>
  <div class="bl-voci__palco">{cit}</div>
  <div class="bl-punti">{punti}</div>
</section>

<section class="bl-sez bl-dove" aria-labelledby="bl-dt">
  <p class="bl-sopra">Dove siamo</p>
  <h2 id="bl-dt" class="bl-h2">Via Maragliano 5, piano terra</h2>
  <a class="bl-oblo" href="{S['gmaps']}" target="_blank" rel="noopener" aria-label="Apri la posizione in Google Maps">
    <img src="../assets/img/mappa/base.webp" alt="" width="1600" height="1100" loading="lazy"><span aria-hidden="true"></span></a>
  <p class="bl-dove__testo">670 metri a piedi dalla stazione Brignole, circa 8 minuti.<br>Lunedì–sabato, 8:00–20:30.</p>
</section>
</main>

<footer class="bl-piede">
  <p class="bl-piede__nome">Piccardo</p>
  <nav class="bl-piede__nav" aria-label="Pagine">{nav}<a href="../note-legali.html">Note legali</a></nav>
  <p class="bl-piede__contatti"><a href="tel:{S['tel']}">{S['tel_display']}</a> · <a href="{wa_link()}" target="_blank" rel="noopener">WhatsApp</a> · <a href="mailto:{S['email']}">{S['email']}</a></p>
  <p class="bl-piede__legale">{_legale()}</p>
</footer>'''
    return _pagina("bl", "Proposta B · Luce | Studio Piccardo",
                   "Proposta di direzione per la home dello Studio Piccardo: luce di madreperla, serif, composizione centrata.",
                   "proposte/luce.html", "p-luce.css", ["instrument-normal-400", "hanken-normal-300-700"],
                   corpo, "p-luce.js", lettera="b")


# ═══════════════════════════════════════════════════════════════ C · SCANSIONE
NOTE = [  # foto dello studio con le annotazioni: (file, alt, [(x%, y%, etichetta)])
    ("sala-raggi-ampia", "La sala raggi dello studio", [(52, 34, "TAC Cone Beam e ortopantomografo"), (77, 70, "Postazione con il monitor")]),
    ("sedazione", "L'apparecchio per la sedazione cosciente inalatoria", [(50, 17, "Erogatore della sedazione inalatoria"), (32, 84, "Ossigeno e protossido d'azoto")]),
    ("sterilizzazione", "La sala di sterilizzazione", [(22, 68, "Autoclave")]),
    ("laboratorio", "Il laboratorio odontotecnico interno", [(42, 52, "Banco del laboratorio odontotecnico")]),
    ("ups", "Il gruppo di continuità", [(52, 58, "Gruppo di continuità: 2 ore di autonomia")]),
]
PERCORSO = [("Prima visita", "Visita, diagnosi e preventivo scritto: 110 €."),
            ("Esami", "Panoramica, teleradiografia o TAC Cone Beam, nella sala raggi dello studio."),
            ("Progetto", "Il piano di cura con le voci del tariffario; fino a 5.000 € a tasso zero."),
            ("Cure", "In una delle tre zone operative, anche in sedazione cosciente."),
            ("Protesi", "Corone e protesi nel laboratorio odontotecnico interno.")]


def scansione():
    nav = "".join(f'<a href="{h}"><code>{i + 1:02d}</code>{n}</a>' for i, (h, n) in enumerate(VOCI))
    schede = "".join(f'''<li><a class="cn-scheda" href="../trattamenti/{s}.html">
  <span class="cn-scheda__img"><img src="../assets/img/foto/{s}-560.webp" alt="" loading="lazy" width="560" height="700"></span>
  <code>T-{i + 1:02d}</code><b>{BY[s]['nav']}</b><span>{_prezzo(BY[s])}</span>
</a></li>''' for i, s in enumerate(ORDINE))
    passi = "".join(f'<li><code>{i + 1:02d}</code><b>{t}</b><p>{d}</p></li>' for i, (t, d) in enumerate(PERCORSO))
    foto = ""
    for f, alt, punti in NOTE:
        pin = "".join(f'<span class="cn-nota" style="left:{x}%;top:{y}%"><i></i><span>{e}</span></span>' for x, y, e in punti)
        foto += f'<figure class="cn-foto cn-foto--{f}"><img src="../assets/img/studio/{f}.webp" alt="{alt}" loading="lazy">{pin}<figcaption>{alt}</figcaption></figure>'
    foto += ('<div class="cn-foto-testo"><code>In sede</code><p>TAC Cone Beam, panoramiche e teleradiografie digitali, '
             'laboratorio odontotecnico, sala di sterilizzazione. Un gruppo di continuità alimenta le zone operative per 2 ore '
             'se manca la corrente.</p></div>')
    persone = "".join(f'''<li><a href="../team.html"><span class="cn-ritr"><img src="../assets/img/team/{m['slug']}.webp" alt="{m['nome']}" loading="lazy" width="720" height="900"></span>
  <b>{m['nome']}</b><span>{m['ruolo'].split(' · ')[0]}</span></a></li>''' for m in TEAM[:7])
    rec = "".join(f'<figure><blockquote>{r["testo"]}</blockquote><figcaption>{r["nome"]} · Google</figcaption></figure>' for r in _recensioni(3, 200))
    corpo = f'''
<header class="cn-lato">
  <a class="cn-logo" href="../index.html">{marchio("", attivo=4)}<span>Piccardo<small>Studio odontoiatrico</small></span></a>
  <button class="cn-menu-btn" type="button" aria-expanded="false" aria-controls="cn-nav">Menu</button>
  <div class="cn-lato__corpo" id="cn-nav">
    <nav class="cn-nav" aria-label="Principale">{nav}</nav>
    <div class="cn-stato"><i></i><span data-stato>Lunedì–sabato 8:00–20:30</span></div>
    <a class="cn-btn cn-btn--pieno" href="{S['booking']}" target="_blank" rel="noopener">Prenota la prima visita</a>
    <p class="cn-lato__tel"><a href="tel:{S['tel']}">{S['tel_display']}</a><br>{S['via']}, Genova</p>
  </div>
</header>

<main id="main" class="cn-main">
<section class="cn-apertura" aria-labelledby="cn-t">
  <div class="cn-apertura__testo">
    <p class="cn-etich"><code>00</code> Studio dentistico · Genova · dal 1999</p>
    <h1 id="cn-t" class="cn-h1">Studio dentistico a Genova, con la TAC Cone Beam in sede.</h1>
    <p class="cn-lead">Diagnosi in tre dimensioni, progetto sulle immagini, protesi nel laboratorio interno. Oltre 4.000 impianti inseriti dal 1999.</p>
    <div class="cn-azioni">
      <a class="cn-btn cn-btn--pieno" href="{S['booking']}" target="_blank" rel="noopener">Prenota la prima visita {FRECCIA}</a>
      <a class="cn-btn" href="../trattamenti/implantologia.html">L'implantologia</a>
    </div>
  </div>
  <div class="cn-viewer">
    <canvas class="cn-canvas" aria-hidden="true"></canvas>
    <img class="cn-ripiego" src="../assets/img/impianto.webp" alt="Un impianto dentale: vite in titanio, moncone e corona in zirconia" width="1200" height="1320">
    <div class="cn-viewer__hud" aria-hidden="true">
      <span class="cn-hud cn-hud--a">Modello · impianto</span>
      <span class="cn-hud cn-hud--b">Vista 3D · 360°</span>
      <span class="cn-hud cn-hud--c">Sezione <b data-sezione>Corona in zirconia</b></span>
      <span class="cn-hud cn-hud--d">Piano <b data-piano>100</b>%</span>
      <i class="cn-angolo"></i><i class="cn-angolo"></i><i class="cn-angolo"></i><i class="cn-angolo"></i>
    </div>
  </div>
  <ul class="cn-misure">
    <li><code>A</code><b>4.000+</b><span>impianti dal 1999</span></li>
    <li><code>B</code><b>110 €</b><span>prima visita</span></li>
    <li><code>C</code><b>8:00–20:30</b><span>lunedì–sabato</span></li>
    <li><code>D</code><b>{S['voto']}</b><span>{S['n_recensioni']} recensioni Google</span></li>
  </ul>
</section>

<section class="cn-sez" aria-labelledby="cn-pt">
  <header class="cn-sez__t"><code>01</code><h2 id="cn-pt">Il percorso</h2></header>
  <ol class="cn-percorso">{passi}</ol>
</section>

<section class="cn-sez" aria-labelledby="cn-st">
  <header class="cn-sez__t"><code>02</code><h2 id="cn-st">La strumentazione, in studio</h2></header>
  <div class="cn-foto-g">{foto}</div>
</section>

<section class="cn-sez" aria-labelledby="cn-tt">
  <header class="cn-sez__t"><code>03</code><h2 id="cn-tt">Trattamenti</h2><a class="cn-link" href="../prezzi.html">Tariffario completo {FRECCIA}</a></header>
  <ul class="cn-schede">{schede}</ul>
</section>

<section class="cn-sez" aria-labelledby="cn-et">
  <header class="cn-sez__t"><code>04</code><h2 id="cn-et">Équipe</h2><span class="cn-nota-t">5 odontoiatri, 2 igienisti</span></header>
  <ul class="cn-persone">{persone}</ul>
</section>

<section class="cn-sez" aria-labelledby="cn-rt">
  <header class="cn-sez__t"><code>05</code><h2 id="cn-rt">{S['voto']} su {S['n_recensioni']} recensioni</h2><a class="cn-link" href="../recensioni.html">Tutte {FRECCIA}</a></header>
  <div class="cn-rec">{rec}</div>
</section>
</main>

<footer class="cn-piede">
  <dl>
    <div><dt>Studio</dt><dd>{S['ragione_sociale']}<br>{S['via']}, {S['cap']} Genova</dd></div>
    <div><dt>Contatti</dt><dd><a href="tel:{S['tel']}">{S['tel_display']}</a><br><a href="{wa_link()}" target="_blank" rel="noopener">WhatsApp {S['whatsapp_display']}</a><br><a href="mailto:{S['email']}">{S['email']}</a></dd></div>
    <div><dt>Orari</dt><dd>Lunedì–sabato<br>8:00–20:30</dd></div>
    <div><dt>Direzione sanitaria</dt><dd>{S['dir_san']}<br>Albo {S['albo_ds']}</dd></div>
    <div><dt>Dati societari</dt><dd>P. IVA {S['piva']} · REA {S['rea']}<br>Capitale sociale {S['capitale']}<br>Sede legale {S['sede_legale']}</dd></div>
    <div><dt>Autorizzazione</dt><dd>{S['autorizzazione']}<br><a href="../note-legali.html">Note legali e privacy</a></dd></div>
  </dl>
</footer>'''
    return _pagina("cn", "Proposta C · Scansione | Studio Piccardo",
                   "Proposta di direzione per la home dello Studio Piccardo: precisione clinica, colonna laterale, impianto come nuvola di punti.",
                   "proposte/scansione.html", "p-scansione.css", ["plexsans-normal-300-600", "plexmono-normal-400"],
                   corpo, "p-scansione.js", three=True, lettera="c")

# ═══════════════════════════════════════════════════════════════════ D · SERA
SALE = [("ingresso", "L'ingresso, su Via Maragliano"), ("sala-attesa", "La sala d'attesa"), ("reception", "La reception"),
        ("zona-operativa", "Una delle tre zone operative"), ("sala-raggi-ampia", "La sala raggi"), ("laboratorio", "Il laboratorio odontotecnico")]
MENU_IMG = ["../assets/img/foto/implantologia.webp", "../assets/img/studio/zona-operativa.webp", "../assets/img/team/uberto-piccardo.webp",
            "../assets/img/foto/estetica-del-sorriso.webp", "../assets/img/studio/ingresso.webp"]


def sera():
    menu = "".join(f'<li><a href="{h}" data-img="{MENU_IMG[i]}"><span>{i + 1:02d}</span>{n}</a></li>' for i, (h, n) in enumerate(VOCI))
    voci = "".join(f'''<li><a class="sr-voce" href="../trattamenti/{s}.html" data-img="../assets/img/foto/{s}-560.webp">
  <span class="sr-voce__n">{i + 1:02d}</span><span class="sr-voce__nome">{BY[s]['nav']}</span><span class="sr-voce__p">{_prezzo(BY[s])}</span></a></li>''' for i, s in enumerate(ORDINE))
    sale = "".join(f'<figure class="sr-sala"><span><img src="../assets/img/studio/{f}.webp" alt="{d}" loading="lazy"></span><figcaption><i>{i + 1:02d}</i>{d}</figcaption></figure>'
                   for i, (f, d) in enumerate(SALE))
    r = _recensioni(5, 200)[1]
    corpo = f'''
<header class="sr-testa">
  <button class="sr-menu-btn" type="button" aria-expanded="false" aria-controls="sr-menu"><span aria-hidden="true"></span>Menu</button>
  <a class="sr-logo" href="../index.html">Piccardo</a>
  <a class="sr-prenota" href="{S['booking']}" target="_blank" rel="noopener">Prenota</a>
</header>
<div class="sr-menu" id="sr-menu" hidden>
  <ol class="sr-menu__voci">{menu}</ol>
  <figure class="sr-menu__img" aria-hidden="true"><img src="{MENU_IMG[0]}" alt=""></figure>
  <div class="sr-menu__piede"><span>{S['via']}, Genova</span><a href="tel:{S['tel']}">{S['tel_display']}</a><span>Lunedì–sabato 8:00–20:30</span></div>
</div>

<main id="main">
<section class="sr-apertura" aria-labelledby="sr-t">
  <figure class="sr-apertura__img"><img src="../assets/img/foto/implantologia.webp" alt="Un impianto con la corona, tenuto fra due dita in un guanto" width="960" height="1200" fetchpriority="high"></figure>
  <div class="sr-apertura__testo">
    <p class="sr-sopra">Studio odontoiatrico · dal 1999</p>
    <h1 id="sr-t" class="sr-h1"><span class="sr-riga"><span>Studio</span></span><span class="sr-riga"><span>dentistico</span></span><span class="sr-riga"><span>a Genova</span></span></h1>
    <p class="sr-apertura__sub">Implantologia, Invisalign, estetica e sedazione cosciente, in Via Maragliano 5.</p>
    <a class="sr-btn" href="{S['booking']}" target="_blank" rel="noopener">Prenota la prima visita <i aria-hidden="true"></i></a>
  </div>
  <p class="sr-scorri" aria-hidden="true">Scorri</p>
</section>

<section class="sr-sez sr-intro" aria-label="Lo studio">
  <p class="sr-grande">Dal 1999 in Via Maragliano sono stati inseriti oltre 4.000 impianti. La TAC Cone Beam e il laboratorio odontotecnico
  sono nello studio, al piano terra: la diagnosi, il progetto e la corona nascono nello stesso posto.</p>
</section>

<section class="sr-sale" aria-labelledby="sr-salt">
  <div class="sr-sale__fila">
    <div class="sr-sale__testa"><p class="sr-sopra">Lo studio</p><h2 id="sr-salt" class="sr-h2">Le sale</h2><p>Tutto al piano terra, in piano dalla strada alla poltrona.</p></div>
    {sale}
  </div>
</section>

<section class="sr-sez sr-tratt" aria-labelledby="sr-tt">
  <div class="sr-tratt__lista">
    <p class="sr-sopra">Trattamenti</p>
    <h2 id="sr-tt" class="sr-h2">10 trattamenti</h2>
    <ol>{voci}</ol>
  </div>
  <figure class="sr-tratt__img" aria-hidden="true"><img src="../assets/img/foto/implantologia-560.webp" alt=""></figure>
</section>

<section class="sr-sez sr-numeri" aria-label="Lo studio in numeri">
  <ul>
    <li><b>4.000</b><span>impianti dal 1999</span></li>
    <li><b>110 €</b><span>la prima visita, con il preventivo scritto</span></li>
    <li><b>20:30</b><span>chiusura, dal lunedì al sabato</span></li>
  </ul>
</section>

<section class="sr-sez sr-sed" aria-labelledby="sr-st">
  <p class="sr-sopra">Paura del dentista</p>
  <h2 id="sr-st" class="sr-h2">Le cure si possono fare in sedazione cosciente</h2>
  <dl>
    <div><dt>Inalatoria</dt><dd>Ossigeno e protossido d'azoto da una mascherina sul naso, per adulti e bambini.</dd></div>
    <div><dt>Per bocca</dt><dd>Una benzodiazepina prima della seduta, per le procedure brevi.</dd></div>
    <div><dt>Endovenosa</dt><dd>Per gli interventi impegnativi, con il monitoraggio dei parametri vitali.</dd></div>
  </dl>
  <a class="sr-link" href="../trattamenti/paura-del-dentista.html">Come funziona</a>
</section>

<section class="sr-sez sr-voce-paz" aria-labelledby="sr-rt">
  <p class="sr-sopra" id="sr-rt">{S['voto']} su {S['n_recensioni']} recensioni Google</p>
  <figure><blockquote>«{r['testo']}»</blockquote><figcaption>{r['nome']}</figcaption></figure>
  <a class="sr-link" href="../recensioni.html">Altre recensioni</a>
</section>

<section class="sr-sez sr-dove" aria-labelledby="sr-dt">
  <div class="sr-dove__mappa"><img src="../assets/img/mappa/base.webp" alt="Mappa del centro di Genova con lo studio e la stazione Brignole" width="1600" height="1100" loading="lazy"><i aria-hidden="true"></i></div>
  <div class="sr-dove__testo">
    <p class="sr-sopra">Dove siamo</p>
    <h2 id="sr-dt" class="sr-h2">Via Maragliano 5</h2>
    <p>Piano terra, fra la stazione Brignole e Via XX Settembre: 670 metri a piedi dalla stazione, circa 8 minuti.
    Tre posti auto gratuiti accanto allo studio, da prenotare.</p>
    <p>Lunedì–sabato, 8:00–20:30<br><a href="tel:{S['tel']}">{S['tel_display']}</a></p>
    <a class="sr-link" href="{S['gmaps']}" target="_blank" rel="noopener">Apri la mappa</a>
  </div>
</section>
</main>

<footer class="sr-piede">
  <a class="sr-piede__cta" href="{S['booking']}" target="_blank" rel="noopener"><span>Prenota la prima visita</span><b>110 €</b></a>
  <div class="sr-piede__g">
    <nav aria-label="Pagine">{"".join(f'<a href="{h}">{n}</a>' for h, n in VOCI)}<a href="../note-legali.html">Note legali</a></nav>
    <p><a href="tel:{S['tel']}">{S['tel_display']}</a><br><a href="{wa_link()}" target="_blank" rel="noopener">WhatsApp</a><br><a href="mailto:{S['email']}">{S['email']}</a></p>
    <p>{S['via']}<br>{S['cap']} Genova<br>Lunedì–sabato 8:00–20:30</p>
  </div>
  <p class="sr-piede__nome" aria-hidden="true">Piccardo</p>
  <p class="sr-piede__legale">{_legale()}</p>
</footer>'''
    return _pagina("sr", "Proposta D · Sera | Studio Piccardo",
                   "Proposta di direzione per la home dello Studio Piccardo: fondo scuro e caldo, Bodoni, fotografie a sipario.",
                   "proposte/sera.html", "p-sera.css", ["bodoni-normal-400-700", "jost-normal-300-600"],
                   corpo, "p-sera.js", lettera="d")



# ═════════════════════════════════════════════════════════════════ CONFRONTO
SCHEDE = {
    "a": [("Carattere", "Geist, un solo grottesco, titoli a due toni"), ("Colore", "Grigio chiaro, nero, viola del marchio"),
          ("Navigazione", "Barra in alto con menu a tendina, barra delle azioni sul telefono"),
          ("Movimento", "L'impianto in 3D gira e si scompone mentre si scorre"), ("Forme", "Riquadri arrotondati a griglia, foto dello studio")],
    "b": [("Carattere", "Instrument Serif per i titoli, Hanken Grotesk leggero per il testo"), ("Colore", "Madreperla che cambia, nessun colore d'accento"),
          ("Navigazione", "Una capsula di vetro sospesa al centro; menu a tutto schermo"),
          ("Movimento", "Luce che segue il cursore, titoli che emergono sfocati, testo che si accende"), ("Forme", "Cerchi, vetro smerigliato, asse centrale")],
    "c": [("Carattere", "IBM Plex Sans leggero, IBM Plex Mono per codici e misure"), ("Colore", "Bianco freddo, blu notte, un solo blu di scansione"),
          ("Navigazione", "Colonna laterale fissa con lo stato di apertura in tempo reale; sul telefono una barra che si apre"),
          ("Movimento", "Piano di scansione che attraversa l'impianto in nuvola di punti; foto che entrano come una scansione"),
          ("Forme", "Griglia millimetrata, filetti sottili, angoli di mirino, foto dello studio annotate")],
    "d": [("Carattere", "Bodoni Moda ad alto contrasto, Jost spaziato per il resto"), ("Colore", "Nero caldo, avorio, oro spento; foto virate in seppia"),
          ("Navigazione", "Testata minima con il nome al centro; menu a tutto schermo con le anteprime"),
          ("Movimento", "Fotografie che si aprono a sipario, righe che salgono, immagine fissa che cambia con il trattamento"), ("Forme", "Filetti d'oro, grandi margini, sale in fila orizzontale")],
}


def indice():
    righe = ""
    for k, nome, href, desc in PROPOSTE:
        voci = "".join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in SCHEDE[k])
        righe += f'''
<li class="pi-p">
  <a class="pi-p__img" href="{href}" aria-label="Apri la proposta {k.upper()}, {nome}"><img src="../assets/img/proposte/{k}.webp" alt="" width="1440" height="900" loading="lazy"></a>
  <div class="pi-p__testo">
    <p class="pi-p__k">{k.upper()}</p>
    <h2 class="pi-p__t">{nome}</h2>
    <p class="pi-p__d">{desc}</p>
    <dl class="pi-p__dl">{voci}</dl>
    <a class="pi-btn" href="{href}">Apri la proposta {k.upper()} {FRECCIA}</a>
  </div>
</li>'''
    corpo = f'''<main id="main" class="pi-main">
<header class="pi-testa">
  <a class="pi-marchio" href="../index.html">{marchio("", attivo=4)}<span>Piccardo</span></a>
  <p class="pi-occhiello">Studio odontoiatrico · Home · 4 direzioni</p>
  <h1 class="pi-h1">4 direzioni per la home.</h1>
  <p class="pi-sub">Quattro sistemi diversi: caratteri, colori, navigazione, forme e movimento cambiano da una all'altra.
  Restano uguali solo i contenuti e le pagine interne. Ogni proposta si apre ed è navigabile; in basso c'è la barra per passare dall'una all'altra.</p>
</header>
<ol class="pi-lista">{righe}
</ol>
</main>'''
    return _pagina("pi", "Proposte per la home | Studio Piccardo",
                   "Quattro direzioni per la home dello Studio Piccardo, da confrontare.",
                   "proposte/index.html", "p-indice.css", ["hanken-normal-300-700"], corpo, "p-indice.js")
