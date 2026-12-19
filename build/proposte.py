# -*- coding: utf-8 -*-
"""Proposte di direzione per la home, da mostrare allo studio.

Ogni proposta è un sistema visivo a sé: caratteri, colori, navigazione,
footer, componenti e movimento propri. Non carica il CSS né il JavaScript del
sito attuale; in comune ha solo i contenuti (verificati) e i link alle pagine
interne. La proposta A è la home pubblicata (`index.html`).

    A · Oggetto    pagina prodotto, impianto in 3D, Geist         ../index.html
    B · Luce       madreperla, serif, tutto centrato, vetro        luce.html
    C · Stampa     manifesto svizzero, Archivo stretto, arancio    stampa.html
    D · Plastilina giocosa, denti in plastilina 3D, pastelli       plastilina.html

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
    ("c", "Stampa", "stampa.html",
     "Un manifesto svizzero: caratteri stretti che si allargano scorrendo, arancio internazionale, tabelle e provini."),
    ("d", "Plastilina", "plastilina.html",
     "Un'arcata di denti in plastilina colorata che rimbalza, adesivi, fumetti e colori pastello."),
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


# ══════════════════════════════════════════════════════════════════ C · STAMPA
PROVINI = [("ingresso", "Ingresso su Via Maragliano"), ("reception", "Reception"), ("sala-attesa", "Sala d'attesa"),
           ("zona-operativa", "Zona operativa"), ("sala-raggi", "Sala raggi"), ("laboratorio", "Laboratorio odontotecnico"),
           ("sterilizzazione", "Sterilizzazione"), ("sedazione", "Sedazione inalatoria")]


def stampa():
    nav = "".join(f'<a href="{h}"><span>{i + 1:02d}</span>{n}</a>' for i, (h, n) in enumerate(VOCI))
    indice = "".join(f'<li><a href="{h}"><span>{i + 1:02d}</span>{n}</a></li>' for i, (h, n) in enumerate(VOCI))
    fatti = ["Studio odontoiatrico", f"{S['via']}, Genova", "Lunedì–sabato 8:00–20:30", "Prima visita 110 €",
             f"Telefono {S['tel_display']}", "Oltre 4.000 impianti dal 1999", "TAC Cone Beam e laboratorio in sede", "Tasso zero fino a 5.000 €"]
    notizie = "".join(f"<span>{f}</span>" for f in fatti) + "".join(f'<span aria-hidden="true">{f}</span>' for f in fatti)
    righe = "".join(f'''<tr>
  <td class="cs-t__n">{i + 1:02d}</td>
  <th scope="row"><a href="../trattamenti/{s}.html">{BY[s]['nav']}</a></th>
  <td class="cs-t__d">{BY[s]['breve']}</td>
  <td class="cs-t__p">{_prezzo(BY[s])}</td>
</tr>''' for i, s in enumerate(ORDINE))
    provini = "".join(f'''<figure class="cs-provino"><span class="cs-provino__img"><img src="../assets/img/studio/{f}.webp" alt="{d}" loading="lazy"></span>
  <figcaption><b>{i + 1:02d}A</b>{d}</figcaption></figure>''' for i, (f, d) in enumerate(PROVINI))
    persone = "".join(f'''<li><a href="../team.html" data-foto="../assets/img/team/{m['slug']}.webp">
  <span class="cs-p__nome">{m['nome']}</span><span class="cs-p__ruolo">{m['ruolo'].split(' · ')[0]}</span></a></li>''' for m in TEAM[:7])
    colonne = "".join(f'<blockquote><p>«{r["testo"]}»</p><cite>{r["nome"]}</cite></blockquote>' for r in _recensioni(6, 240))
    corpo = f'''
<div class="cs-notizie"><div class="cs-notizie__fila">{notizie}</div></div>
<header class="cs-testa">
  <a class="cs-logo" href="../index.html">Piccardo</a>
  <nav class="cs-nav" aria-label="Principale">{nav}</nav>
  <a class="cs-prenota-btn" href="{S['booking']}" target="_blank" rel="noopener">Prenota {FRECCIA}</a>
  <button class="cs-indice-btn" type="button" aria-expanded="false" aria-controls="cs-indice">Indice</button>
</header>
<div class="cs-indice" id="cs-indice" hidden><ol>{indice}</ol><p>{S['via']}, Genova · <a href="tel:{S['tel']}">{S['tel_display']}</a></p></div>

<main id="main">
<section class="cs-apertura" aria-labelledby="cs-t">
  <div class="cs-riga-meta"><span>N° 01</span><span>Studio odontoiatrico</span><span>Genova</span><span>Dal 1999</span></div>
  <h1 id="cs-t" class="cs-h1"><span class="cs-l" data-riga>Dentista</span><span class="cs-l" data-riga>a Genova</span><span class="cs-l cs-l--arancio" data-riga>dal 1999</span></h1>
  <div class="cs-apertura__g">
    <figure class="cs-fig cs-fig--a"><img src="../assets/img/foto/implantologia.webp" alt="Un impianto con la corona, tenuto fra due dita in un guanto" width="960" height="1200" fetchpriority="high"><figcaption>Fig. A · Implantologia</figcaption></figure>
    <div class="cs-apertura__testo">
      <p class="cs-lead">Implantologia, Invisalign, sedazione cosciente. La TAC Cone Beam e il laboratorio odontotecnico sono in studio, in {S['via']}.</p>
      <div class="cs-azioni">
        <a class="cs-btn cs-btn--pieno" href="{S['booking']}" target="_blank" rel="noopener">Prenota la prima visita {FRECCIA}</a>
        <a class="cs-btn" href="tel:{S['tel']}">{S['tel_display']}</a>
      </div>
    </div>
    <figure class="cs-fig cs-fig--b"><img src="../assets/img/foto/estetica-del-sorriso.webp" alt="La scala colori delle faccette in ceramica" width="960" height="1200"><figcaption>Fig. B · Estetica</figcaption></figure>
  </div>
</section>

<section class="cs-sez" aria-labelledby="cs-tt">
  <header class="cs-sez__testa"><span>§ 1</span><h2 id="cs-tt">Trattamenti</h2><span>10 voci · prezzi dal tariffario</span></header>
  <table class="cs-tabella">
    <thead><tr><th scope="col">N°</th><th scope="col">Trattamento</th><th scope="col">In breve</th><th scope="col">Da</th></tr></thead>
    <tbody>{righe}</tbody>
  </table>
</section>

<section class="cs-sez" aria-labelledby="cs-ct">
  <header class="cs-sez__testa"><span>§ 2</span><h2 id="cs-ct">In cifre</h2><span>Dati dello studio</span></header>
  <ul class="cs-cifre">
    <li><b data-conta="4000">4.000</b><span>impianti inseriti dal 1999</span></li>
    <li><b>110 €</b><span>la prima visita, con il preventivo scritto</span></li>
    <li><b>20:30</b><span>chiusura, dal lunedì al sabato</span></li>
    <li><b data-conta="36">36</b><span>prestazioni nel tariffario pubblico</span></li>
  </ul>
</section>

<section class="cs-sez" aria-labelledby="cs-pt">
  <header class="cs-sez__testa"><span>§ 3</span><h2 id="cs-pt">Lo studio, provini</h2><span>Piano terra · 3 zone operative</span></header>
  <div class="cs-provini">{provini}</div>
</section>

<section class="cs-sez" aria-labelledby="cs-et">
  <header class="cs-sez__testa"><span>§ 4</span><h2 id="cs-et">Équipe</h2><span>5 odontoiatri, 2 igienisti</span></header>
  <ul class="cs-persone">{persone}</ul>
  <div class="cs-ritratto" aria-hidden="true"><img alt=""></div>
</section>

<section class="cs-sez" aria-labelledby="cs-rt">
  <header class="cs-sez__testa"><span>§ 5</span><h2 id="cs-rt">Lettere dei pazienti</h2><span>{S['voto']} su {S['n_recensioni']}, Google</span></header>
  <div class="cs-colonne">{colonne}</div>
</section>

<section class="cs-sez" aria-labelledby="cs-it">
  <header class="cs-sez__testa"><span>§ 6</span><h2 id="cs-it">Informazioni</h2><span>Genova centro</span></header>
  <div class="cs-info">
    <div><h3>Prezzi</h3><p>Il tariffario è pubblico: 36 prestazioni, ognuna con il suo prezzo. La prima visita costa 110 € e comprende diagnosi e preventivo scritto. Fino a 5.000 € si rateizza a tasso zero, da 12 a 36 rate.</p><a href="../prezzi.html">Tariffario {FRECCIA}</a></div>
    <div><h3>Orari</h3><p>Dal lunedì al sabato, dalle 8:00 alle 20:30. Si prenota online, al {S['tel_display']} o su WhatsApp. Per i pazienti dello studio il dentista è reperibile anche in urgenza.</p><a href="../contatti.html">Contatti {FRECCIA}</a></div>
    <div><h3>Dove</h3><p>{S['via']}, piano terra, fra la stazione Brignole e Via XX Settembre: 670 metri a piedi dalla stazione. Accanto allo studio ci sono tre posti auto gratuiti, da prenotare.</p><a href="../contatti.html">Come arrivare {FRECCIA}</a></div>
  </div>
</section>
</main>

<footer class="cs-piede">
  <a class="cs-piede__prenota" href="{S['booking']}" target="_blank" rel="noopener"><span data-adatta>Prenota</span></a>
  <div class="cs-piede__g">
    <p><b>Piccardo</b><br>Studio odontoiatrico<br>{S['via']}, {S['cap']} Genova</p>
    <p><a href="tel:{S['tel']}">{S['tel_display']}</a><br><a href="{wa_link()}" target="_blank" rel="noopener">WhatsApp {S['whatsapp_display']}</a><br><a href="mailto:{S['email']}">{S['email']}</a></p>
    <p>{"<br>".join(f'<a href="{h}">{n}</a>' for h, n in VOCI)}<br><a href="../note-legali.html">Note legali</a></p>
    <p class="cs-piede__legale">{_legale()}</p>
  </div>
</footer>'''
    return _pagina("cs", "Proposta C · Stampa | Studio Piccardo",
                   "Proposta di direzione per la home dello Studio Piccardo: impaginazione svizzera, caratteri stretti, arancio.",
                   "proposte/stampa.html", "p-stampa.css", ["archivo-normal-100-900", "plexmono-normal-400"],
                   corpo, "p-stampa.js", lettera="c")


# ═════════════════════════════════════════════════════════════ D · PLASTILINA
COLORI = ["pomodoro", "burro", "menta", "cielo", "lilla", "rosa"]
# dente dell'arcata (0-13, da sinistra) per ogni trattamento
DENTE_TRATT = {"implantologia": 2, "invisalign-ortodonzia": 5, "paura-del-dentista": 7, "estetica-del-sorriso": 6,
               "protesi-e-corone": 11, "chirurgia-orale": 13, "igiene-e-prevenzione": 4, "cure-conservative": 3,
               "bambini": 8, "urgenze": 9}


def plastilina():
    nav = "".join(f'<a href="{h}">{n}</a>' for h, n in VOCI)
    carte = "".join(f'''<li><a class="dp-carta dp-c--{COLORI[i % 6]}" href="../trattamenti/{s}.html" data-dente="{DENTE_TRATT[s]}">
  <span class="dp-carta__n">{i + 1:02d}</span>
  <span class="dp-carta__nome">{BY[s]['nav']}</span>
  <span class="dp-carta__breve">{BY[s]['breve']}</span>
  <span class="dp-carta__p">{_prezzo(BY[s]).replace(' / mese', '<small>al mese</small>')}</span>
</a></li>''' for i, s in enumerate(ORDINE))
    tratti = json.dumps({str(DENTE_TRATT[s]): {"nome": BY[s]["nav"], "url": f"../trattamenti/{s}.html"} for s in ORDINE}, ensure_ascii=False)
    nastro = "".join(f"<span>{t}</span>" for t in ["Prima visita 110 €", "Lunedì–sabato 8:00–20:30", "Oltre 4.000 impianti dal 1999",
                                                    "TAC e laboratorio in studio", "Sedazione cosciente", "Tasso zero fino a 5.000 €"])
    bolle = "".join(f'''<li class="dp-bolla{" dp-bolla--dx" if i % 2 else ""}"><p>{r["testo"]}</p><span>{r["nome"]}</span></li>'''
                    for i, r in enumerate(_recensioni(4, 200)))
    corpo = f'''
<header class="dp-barra">
  <a class="dp-logo" href="../index.html"><span class="dp-logo__bollo">{marchio("", attivo=4)}</span>Piccardo</a>
  <nav class="dp-nav" aria-label="Principale">{nav}</nav>
  <a class="dp-btn dp-btn--pomodoro dp-barra__cta" href="{S['booking']}" target="_blank" rel="noopener">Prenota</a>
</header>
<nav class="dp-dock" aria-label="Azioni rapide">
  <a href="../trattamenti.html"><i class="dp-c--menta"></i>Cure</a>
  <a href="../prezzi.html"><i class="dp-c--burro"></i>Prezzi</a>
  <a href="tel:{S['tel']}"><i class="dp-c--cielo"></i>Chiama</a>
  <a href="{S['booking']}" target="_blank" rel="noopener"><i class="dp-c--pomodoro"></i>Prenota</a>
</nav>

<main id="main">
<section class="dp-hero" aria-labelledby="dp-t">
  <div class="dp-hero__testo">
    <p class="dp-adesivo">Genova · dal 1999</p>
    <h1 id="dp-t" class="dp-h1">Il dentista di Via Maragliano, a Genova.</h1>
    <p class="dp-lead">Implantologia, ortodonzia, cure per i bambini e sedazione per chi ha paura. TAC e laboratorio odontotecnico in studio.</p>
    <div class="dp-azioni">
      <a class="dp-btn dp-btn--pomodoro" href="{S['booking']}" target="_blank" rel="noopener">Prenota la prima visita</a>
      <a class="dp-btn" href="tel:{S['tel']}">{S['tel_display']}</a>
    </div>
  </div>
  <div class="dp-hero__3d">
    <canvas class="dp-canvas" aria-hidden="true"></canvas>
    <div class="dp-ripiego" aria-hidden="true">{marchio("", attivo=4)}</div>
    <p class="dp-suggerimento" aria-hidden="true">Tocca un dente</p>
    <div class="dp-fumetto" aria-hidden="true"></div>
  </div>
  <script type="application/json" id="dp-tratti">{tratti}</script>
</section>

<div class="dp-nastro" aria-label="In breve"><div class="dp-nastro__fila">{nastro}{nastro.replace("<span>", '<span aria-hidden="true">')}</div></div>

<section class="dp-sez" aria-labelledby="dp-tt">
  <h2 id="dp-tt" class="dp-h2">10 trattamenti</h2>
  <ul class="dp-carte">{carte}</ul>
</section>

<section class="dp-sez dp-numeri" aria-label="Lo studio in numeri">
  <ul>
    <li class="dp-c--burro"><b>4.000+</b><span>impianti dal 1999</span></li>
    <li class="dp-c--cielo"><b>110 €</b><span>la prima visita</span></li>
    <li class="dp-c--lilla"><b>{S['voto']}</b><span>su {S['n_recensioni']} recensioni</span></li>
    <li class="dp-c--menta"><b>0 %</b><span>fino a 5.000 €</span></li>
  </ul>
</section>

<section class="dp-sez dp-sed" aria-labelledby="dp-st">
  <h2 id="dp-st" class="dp-h2">Le cure si possono fare in sedazione cosciente</h2>
  <ul class="dp-sed__g">
    <li class="dp-c--cielo"><b>Inalatoria</b>Ossigeno e protossido d'azoto da una mascherina sul naso. Per adulti e bambini.</li>
    <li class="dp-c--rosa"><b>Per bocca</b>Una benzodiazepina prima della seduta, per le procedure brevi.</li>
    <li class="dp-c--burro"><b>Endovenosa</b>Per gli interventi impegnativi, con il monitoraggio dei parametri vitali.</li>
  </ul>
  <a class="dp-btn" href="../trattamenti/paura-del-dentista.html">Come funziona</a>
</section>

<section class="dp-sez dp-chat" aria-labelledby="dp-rt">
  <h2 id="dp-rt" class="dp-h2">{S['voto']} su {S['n_recensioni']} recensioni Google</h2>
  <ul class="dp-chat__g">{bolle}</ul>
  <a class="dp-btn" href="../recensioni.html">Leggi le recensioni</a>
</section>

<section class="dp-sez dp-cartolina" aria-labelledby="dp-dt">
  <div class="dp-cartolina__carta">
    <div class="dp-cartolina__mappa"><img src="../assets/img/mappa/base.webp" alt="Mappa del centro di Genova con lo studio e la stazione Brignole" width="1600" height="1100" loading="lazy"></div>
    <div class="dp-cartolina__testo">
      <span class="dp-francobollo" aria-hidden="true">{marchio("", attivo=4)}</span>
      <h2 id="dp-dt" class="dp-h2">Via Maragliano 5, piano terra</h2>
      <p>670 metri a piedi dalla stazione Brignole, circa 8 minuti. Tre posti auto gratuiti accanto allo studio, da prenotare.</p>
      <p><b>Lunedì–sabato, 8:00–20:30</b></p>
      <a class="dp-btn dp-btn--burro" href="{S['gmaps']}" target="_blank" rel="noopener">Apri la mappa</a>
    </div>
  </div>
</section>
</main>

<footer class="dp-piede">
  <svg class="dp-onda" viewBox="0 0 1440 80" preserveAspectRatio="none" aria-hidden="true"><path d="M0 40 C 120 0 240 0 360 40 S 600 80 720 40 960 0 1080 40 1320 80 1440 40 V80 H0Z"/></svg>
  <div class="dp-piede__in">
    <p class="dp-piede__nome" aria-label="Piccardo">{"".join(f'<span>{c}</span>' for c in "Piccardo")}</p>
    <nav class="dp-piede__nav" aria-label="Pagine">{nav}<a href="../note-legali.html">Note legali</a></nav>
    <p class="dp-piede__contatti"><a href="tel:{S['tel']}">{S['tel_display']}</a> · <a href="{wa_link()}" target="_blank" rel="noopener">WhatsApp</a> · <a href="mailto:{S['email']}">{S['email']}</a></p>
    <p class="dp-piede__legale">{_legale()}</p>
  </div>
</footer>'''
    return _pagina("dp", "Proposta D · Plastilina | Studio Piccardo",
                   "Proposta di direzione per la home dello Studio Piccardo: denti in plastilina in 3D, colori pastello, adesivi.",
                   "proposte/plastilina.html", "p-plastilina.css", ["bricolage-normal-200-800"],
                   corpo, "p-plastilina.js", three=True, lettera="d")


# ═════════════════════════════════════════════════════════════════ CONFRONTO
SCHEDE = {
    "a": [("Carattere", "Geist, un solo grottesco, titoli a due toni"), ("Colore", "Grigio chiaro, nero, viola del marchio"),
          ("Navigazione", "Barra in alto con menu a tendina, barra delle azioni sul telefono"),
          ("Movimento", "L'impianto in 3D gira e si scompone mentre si scorre"), ("Forme", "Riquadri arrotondati a griglia, foto dello studio")],
    "b": [("Carattere", "Instrument Serif per i titoli, Hanken Grotesk leggero per il testo"), ("Colore", "Madreperla che cambia, nessun colore d'accento"),
          ("Navigazione", "Una capsula di vetro sospesa al centro; menu a tutto schermo"),
          ("Movimento", "Luce che segue il cursore, titoli che emergono sfocati, testo che si accende"), ("Forme", "Cerchi, vetro smerigliato, asse centrale")],
    "c": [("Carattere", "Archivo a larghezza variabile, IBM Plex Mono per i dati"), ("Colore", "Carta, nero, arancio internazionale"),
          ("Navigazione", "Testata con voci numerate e striscia di notizie; indice arancio a tutto schermo"),
          ("Movimento", "Le righe del titolo si allargano scorrendo, il ritratto segue il cursore"), ("Forme", "Angoli vivi, filetti spessi, tabelle, provini a contatto")],
    "d": [("Carattere", "Bricolage Grotesque, grasso e rotondo"), ("Colore", "Sei pastelli pieni su crema, contorni neri"),
          ("Navigazione", "Barra a pillola in alto; sul telefono una barra di 4 tasti in basso"),
          ("Movimento", "Denti che cadono e rimbalzano, si schiacciano al tocco; carte lanciate come adesivi"), ("Forme", "Adesivi storti, fumetti, bollini, onde")],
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
