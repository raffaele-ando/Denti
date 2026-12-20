# -*- coding: utf-8 -*-
"""Proposte di direzione per la home, da mostrare allo studio.

Ogni proposta è un sistema visivo a sé: caratteri, colori, navigazione,
footer, componenti e movimento propri. Non carica il CSS né il JavaScript del
sito attuale; in comune ha solo i contenuti (verificati) e i link alle pagine
interne. La proposta A è la home pubblicata (`index.html`).

    A · Oggetto  la home attuale, pagina prodotto con l'impianto 3D   ../index.html
    B · Mani     lo studio come bottega: laboratorio e persone      mani.html
    C · Genova   lo studio del centro: come arrivare, orari          genova.html
    D · Calma    per chi ha paura: sedazione, domande, rate          calma.html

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
     "La home attuale: una pagina prodotto con l'impianto in 3D."),
    ("b", "Mani", "mani.html",
     "Lo studio come bottega: dalla visita alla corona sotto lo stesso tetto, con il laboratorio odontotecnico e le persone al centro."),
    ("c", "Genova", "genova.html",
     "Lo studio del centro, dal 1999: come arrivarci a piedi da Brignole, quando è aperto, le convenzioni, chi ci lavora."),
    ("d", "Calma", "calma.html",
     "Pensata per chi ha paura del dentista: la sedazione cosciente, le domande frequenti, i costi chiari e le rate."),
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


# ═══════════════════════════════════════════════════════════════════ B · MANI
def _frase(t, n=150):
    """Prima frase di un testo, senza tagliarla a metà."""
    f = t.split(". ")[0].rstrip(".") + "."
    return f if len(f) <= n else t[:n].rsplit(" ", 1)[0] + "…"


LISTINO = [("Prima visita, diagnosi e preventivo", "110"), ("Igiene orale professionale", "100"), ("Otturazione", "da 130"),
           ("Devitalizzazione", "da 160"), ("Impianto", "770"), ("Corona in zirconia", "770")]


def mani():
    nav = "".join(f'<a href="{h}">{n}</a>' for h, n in VOCI)
    passi = [("Visita", "Visita, diagnosi e preventivo scritto con le voci del tariffario. Costa 110 €.",
              "../assets/img/rif/colloquio-800.webp", "Una dentista parla con una paziente seduta sulla poltrona"),
             ("Immagini", "Panoramica, teleradiografia o TAC Cone Beam, nella sala raggi dello studio.",
              "../assets/img/studio/sala-raggi-ampia.webp", "La sala raggi dello studio"),
             ("Laboratorio", "L'odontotecnico prepara modelli, corone e protesi nel laboratorio interno.",
              "../assets/img/foto/protesi-e-corone-560.webp", "Un odontotecnico stratifica la ceramica su una corona con un pennello"),
             ("Poltrona", "La corona si prova e si fissa in una delle tre zone operative.",
              "../assets/img/studio/zona-operativa.webp", "Una delle tre zone operative dello studio")]
    righe_passi = "".join(f'''<li class="bm-passo"><figure><img src="{img}" alt="{alt}" loading="lazy"></figure>
  <span class="bm-passo__n">{i + 1}</span><h3>{t}</h3><p>{d}</p></li>''' for i, (t, d, img, alt) in enumerate(passi))
    persone = "".join(f'''<li class="bm-persona"><a href="../team.html">
  <span class="bm-persona__img"><img src="../assets/img/team/{m['slug']}.webp" alt="{m['nome']}" loading="lazy" width="720" height="900"></span>
  <b>{m['nome']}</b><span class="bm-persona__ruolo">{m['ruolo'].split(' · ')[0]}</span>
  <span class="bm-persona__nota">{_frase(m['sintesi'])}</span></a></li>''' for m in TEAM[:7])
    listino = "".join(f'<li><span>{n}</span><i></i><b>{p} €</b></li>' for n, p in LISTINO)
    voci = [r for r in RECENSIONI if r["nome"] in ("Marco Penso", "Roberta Lungarini")]
    citaz = "".join(f'<figure><blockquote>«{r["testo"]}»</blockquote><figcaption>{r["nome"]}, recensione Google</figcaption></figure>' for r in voci)
    menu = "".join(f'<li><a href="{h}">{n}</a></li>' for h, n in VOCI)
    corpo = f'''
<header class="bm-testa">
  <a class="bm-logo" href="../index.html">{marchio("", attivo=4)}<span>Piccardo<small>Studio odontoiatrico</small></span></a>
  <nav class="bm-nav" aria-label="Principale">{nav}</nav>
  <div class="bm-testa__dx"><a class="bm-tel" href="tel:{S['tel']}">{S['tel_display']}</a>
    <a class="bm-btn bm-btn--pieno" href="{S['booking']}" target="_blank" rel="noopener">Prenota</a>
    <button class="bm-menu-btn" type="button" aria-expanded="false" aria-controls="bm-menu">Menu</button></div>
</header>
<div class="bm-menu" id="bm-menu" hidden><ul>{menu}</ul><p><a href="tel:{S['tel']}">{S['tel_display']}</a> · {S['via']}, Genova</p></div>

<main id="main">
<section class="bm-apertura" aria-labelledby="bm-t">
  <div class="bm-apertura__testo">
    <p class="bm-sopra">Genova · dal 1999</p>
    <h1 id="bm-t" class="bm-h1">Studio dentistico a Genova, con il laboratorio odontotecnico in sede.</h1>
    <p class="bm-lead">La visita, la TAC, il progetto e la corona si fanno tutti in {S['via']}. Dal 1999 lo studio ha inserito oltre 4.000 impianti.</p>
    <div class="bm-azioni">
      <a class="bm-btn bm-btn--pieno" href="{S['booking']}" target="_blank" rel="noopener">Prenota la prima visita</a>
      <a class="bm-btn" href="tel:{S['tel']}">Chiama lo {S['tel_display']}</a>
    </div>
    <p class="bm-nota">Prima visita 110 € · Lunedì–sabato, 8:00–20:30</p>
  </div>
  <figure class="bm-apertura__foto"><img src="../assets/img/rif/articolatore.webp" alt="Modelli in gesso di due arcate montati su un articolatore" width="1200" height="1800" fetchpriority="high">
    <figcaption>Modelli in gesso montati sull'articolatore</figcaption></figure>
</section>

<section class="bm-sez bm-percorso" aria-labelledby="bm-pt">
  <div class="bm-sez__testa">
    <h2 id="bm-pt" class="bm-h2">Come nasce una corona</h2>
    <p>Dalla prima visita alla poltrona, ogni passaggio avviene dentro lo studio. Il laboratorio odontotecnico è a pochi metri dalle zone operative.</p>
  </div>
  <ol class="bm-passi">{righe_passi}</ol>
</section>

<section class="bm-sez bm-equipe" aria-labelledby="bm-et">
  <div class="bm-sez__testa">
    <h2 id="bm-et" class="bm-h2">L'équipe</h2>
    <p>Cinque odontoiatri e due igienisti, ognuno con la sua disciplina: chirurgia e implantologia, ortodonzia, parodontologia, conservativa, odontoiatria infantile.</p>
  </div>
  <ul class="bm-persone">{persone}</ul>
  <a class="bm-link" href="../team.html">I curriculum completi {FRECCIA}</a>
</section>

<section class="bm-sez bm-prezzi" aria-labelledby="bm-lt">
  <div>
    <h2 id="bm-lt" class="bm-h2">Il listino è pubblico</h2>
    <p>Trentasei prestazioni, ognuna con il suo prezzo. Dopo la prima visita si riceve un preventivo scritto, voce per voce. Fino a 5.000 € si paga a tasso zero, da 12 a 36 rate.</p>
    <a class="bm-link" href="../prezzi.html">Tutto il tariffario {FRECCIA}</a>
  </div>
  <ul class="bm-listino">{listino}</ul>
</section>

<section class="bm-sez bm-voci" aria-label="Recensioni">
  <p class="bm-sopra">{S['voto']} su {S['n_recensioni']} recensioni Google</p>
  <div class="bm-voci__g">{citaz}</div>
</section>

<section class="bm-sez bm-dove" aria-labelledby="bm-dt">
  <div>
    <h2 id="bm-dt" class="bm-h2">Via Maragliano 5</h2>
    <p>Al piano terra, fra la stazione Brignole e Via XX Settembre: 670 metri a piedi dalla stazione. Accanto allo studio ci sono tre posti auto gratuiti per i pazienti, da prenotare.</p>
    <dl>
      <div><dt>Orari</dt><dd>Lunedì–sabato, 8:00–20:30</dd></div>
      <div><dt>Telefono</dt><dd><a href="tel:{S['tel']}">{S['tel_display']}</a></dd></div>
      <div><dt>WhatsApp</dt><dd><a href="{wa_link()}" target="_blank" rel="noopener">{S['whatsapp_display']}</a></dd></div>
    </dl>
    <a class="bm-link" href="{S['gmaps']}" target="_blank" rel="noopener">Indicazioni stradali {FRECCIA}</a>
  </div>
  <figure class="bm-dove__mappa"><img src="../assets/img/mappa/base.webp" alt="Mappa del centro di Genova con lo studio e la stazione Brignole" width="1600" height="1100" loading="lazy"><i aria-hidden="true"></i></figure>
</section>
</main>

<footer class="bm-piede">
  <div class="bm-piede__g">
    <p class="bm-piede__nome">Piccardo<small>Studio odontoiatrico dal 1999</small></p>
    <nav aria-label="Pagine">{nav}<a href="../note-legali.html">Note legali</a></nav>
    <p>{S['via']}, {S['cap']} Genova<br><a href="tel:{S['tel']}">{S['tel_display']}</a><br><a href="mailto:{S['email']}">{S['email']}</a></p>
  </div>
  <p class="bm-piede__legale">{_legale()}</p>
</footer>'''
    return _pagina("bm", "Proposta B · Mani | Studio Piccardo",
                   "Proposta di direzione per la home dello Studio Piccardo: il laboratorio odontotecnico e le persone al centro.",
                   "proposte/mani.html", "p-mani.css", ["newsreader-normal-300-600", "hanken-normal-300-700"],
                   corpo, "p-mani.js", lettera="b")

# ═════════════════════════════════════════════════════════════════ C · GENOVA
def _mappa_percorso():
    m = json.load(open(__import__("os").path.join(__import__("os").path.dirname(__file__), "dati", "mappa.json")))
    sx, sy = m["studio"]; bx, by = m["brignole"]
    punti = m["percorso"].split()
    d = "M" + " L".join(punti)
    return f'''<svg class="bg-mappa" viewBox="360 260 920 680" preserveAspectRatio="xMidYMid slice" role="img" aria-labelledby="bg-mt">
  <title id="bg-mt">Mappa: il percorso a piedi dalla stazione Genova Brignole allo studio in Via Maragliano 5, {m["metri"]} metri</title>
  <image href="../assets/img/mappa/base.webp" x="0" y="0" width="{m["w"]}" height="{m["h"]}"/>
  <path class="bg-mappa__ombra" d="{d}"/>
  <path class="bg-mappa__via" d="{d}" pathLength="1"/>
  <g class="bg-mappa__p" transform="translate({bx} {by})"><circle r="11"/><text x="-18" y="-16" text-anchor="end">Stazione Brignole</text></g>
  <g class="bg-mappa__p bg-mappa__p--studio" transform="translate({sx} {sy})"><circle r="15"/><text x="24" y="6">Studio · Via Maragliano 5</text></g>
</svg>'''


def _settimana():
    giorni = ["Lunedì", "Martedì", "Mercoledì", "Giovedì", "Venerdì", "Sabato", "Domenica"]
    inizio, fine = 6, 22                    # scala delle ore
    a = (8 - inizio) / (fine - inizio) * 100
    b = (20.5 - inizio) / (fine - inizio) * 100
    righe = ""
    for i, g in enumerate(giorni):
        barra = f'<span class="bg-ora__barra" style="left:{a:.2f}%;width:{b - a:.2f}%"></span>' if i < 6 else ""
        testo = "8:00–20:30" if i < 6 else "Chiuso"
        righe += f'<li data-giorno="{(i + 1) % 7}"><span class="bg-ora__g">{g}</span><span class="bg-ora__scala">{barra}<i class="bg-ora__ora"></i></span><span class="bg-ora__t">{testo}</span></li>'
    tacche = "".join(f'<span style="left:{(h - inizio) / (fine - inizio) * 100:.2f}%">{h}</span>' for h in (8, 12, 16, 20))
    return f'<ol class="bg-ora">{righe}</ol><div class="bg-ora__tacche" aria-hidden="true">{tacche}</div>'


def genova():
    nav = "".join(f'<a href="{h}">{n}</a>' for h, n in VOCI)
    menu = "".join(f'<li><a href="{h}">{n}</a></li>' for h, n in VOCI)
    tratt = "".join(f'''<li><a href="../trattamenti/{s}.html"><b>{BY[s]['nav']}</b><span>{_frase(BY[s]['breve'], 120)}</span><em>{_prezzo(BY[s])}</em></a></li>''' for s in ORDINE)
    persone = "".join(f'''<li><a href="../team.html"><span class="bg-ritratto"><img src="../assets/img/team/{m['slug']}.webp" alt="{m['nome']}" loading="lazy" width="720" height="900"></span>
  <b>{m['nome']}</b><span>{m['ruolo'].split(' · ')[0]}</span></a></li>''' for m in TEAM[:7])
    from content import CONVENZIONI
    conv = "".join(f"<li>{c}</li>" for c in CONVENZIONI)
    voci = [r for r in RECENSIONI if r["nome"] in ("Mariachiara Allasia", "Serena Gaggero", "Giancarlo Podda")]
    rec = "".join(f'<figure><blockquote>«{r["testo"]}»</blockquote><figcaption>{r["nome"]}</figcaption></figure>' for r in voci)
    corpo = f'''
<div class="bg-barra"><span data-stato>Lunedì–sabato, 8:00–20:30</span><span>{S['via']}, Genova</span><a href="tel:{S['tel']}">{S['tel_display']}</a></div>
<header class="bg-testa">
  <a class="bg-logo" href="../index.html">{marchio("", attivo=4)}<span>Piccardo</span></a>
  <nav class="bg-nav" aria-label="Principale">{nav}</nav>
  <a class="bg-btn bg-btn--pieno" href="{S['booking']}" target="_blank" rel="noopener">Prenota una visita</a>
  <button class="bg-menu-btn" type="button" aria-expanded="false" aria-controls="bg-menu">Menu</button>
</header>
<div class="bg-menu" id="bg-menu" hidden><ul>{menu}</ul><a class="bg-btn bg-btn--pieno" href="{S['booking']}" target="_blank" rel="noopener">Prenota una visita</a></div>

<main id="main">
<section class="bg-apertura" aria-labelledby="bg-t">
  <figure class="bg-apertura__foto"><img src="../assets/img/rif/porto.webp" alt="Genova vista dal mare, con il porto e le colline" width="1800" height="1202" fetchpriority="high"></figure>
  <div class="bg-apertura__scheda">
    <p class="bg-sopra">Studio odontoiatrico dal 1999</p>
    <h1 id="bg-t" class="bg-h1">Studio dentistico in Via Maragliano 5, nel centro di Genova.</h1>
    <p>Fra la stazione Brignole e Via XX Settembre, al piano terra. Implantologia, ortodonzia e Invisalign, igiene, cure per i bambini e sedazione cosciente.</p>
    <div class="bg-azioni">
      <a class="bg-btn bg-btn--pieno" href="{S['booking']}" target="_blank" rel="noopener">Prenota la prima visita, 110 €</a>
      <a class="bg-btn" href="#bg-arrivare">Come arrivare</a>
    </div>
  </div>
</section>

<section class="bg-sez bg-arrivare" id="bg-arrivare" aria-labelledby="bg-at">
  <div class="bg-arrivare__testo">
    <h2 id="bg-at" class="bg-h2">Come arrivare</h2>
    <div class="bg-schede" role="tablist" aria-label="Mezzo">
      <button role="tab" aria-selected="true" aria-controls="bg-piedi" id="bg-tab-piedi">A piedi</button>
      <button role="tab" aria-selected="false" aria-controls="bg-bus" id="bg-tab-bus">In autobus</button>
      <button role="tab" aria-selected="false" aria-controls="bg-auto" id="bg-tab-auto">In auto</button>
    </div>
    <div class="bg-pannello" id="bg-piedi" role="tabpanel" aria-labelledby="bg-tab-piedi">
      <p class="bg-grande">670 metri dalla stazione Brignole, circa 8 minuti a piedi.</p>
      <p>Il percorso è quello disegnato sulla mappa. Lo studio è al numero 5, al piano terra, con la scritta DENTISTA sulla vetrina.</p>
    </div>
    <div class="bg-pannello" id="bg-bus" role="tabpanel" aria-labelledby="bg-tab-bus" hidden>
      <p class="bg-grande">Fermate in Via XX Settembre e in Via Macaggi.</p>
      <p>Linee 14, 15, 17, 18, 19, 20, 30, 33, 36, 37, 39, 40, 42, 44, 46 e 47.</p>
    </div>
    <div class="bg-pannello" id="bg-auto" role="tabpanel" aria-labelledby="bg-tab-auto" hidden>
      <p class="bg-grande">Tre posti auto gratuiti accanto allo studio, da prenotare in segreteria.</p>
      <p>Uscita Genova Ovest, poi indicazioni per Genova Centro. Parcheggi a pagamento in Via Maragliano, in Via Malta e in Piazza della Vittoria.</p>
    </div>
    <p class="bg-accesso">Dalla strada alla poltrona è tutto in piano. Il bagno è attrezzato per persone con disabilità.</p>
  </div>
  <figure class="bg-arrivare__mappa">{_mappa_percorso()}<figcaption>Dati cartografici © OpenStreetMap contributors · percorso calcolato con OSRM</figcaption></figure>
</section>

<section class="bg-sez bg-orari" aria-labelledby="bg-ot">
  <div class="bg-orari__testa">
    <h2 id="bg-ot" class="bg-h2">Aperti dal lunedì al sabato, fino alle 20:30</h2>
    <p>Si prenota online a qualunque ora, oppure al telefono e su WhatsApp. Per i pazienti dello studio il dentista è reperibile anche in urgenza.</p>
  </div>
  {_settimana()}
</section>

<section class="bg-sez bg-studio" aria-labelledby="bg-st">
  <figure><img src="../assets/img/studio/ingresso.webp" alt="L'ingresso dello studio su Via Maragliano, con la scritta DENTISTA sulla vetrina" loading="lazy" width="409" height="310"><figcaption>L'ingresso su Via Maragliano</figcaption></figure>
  <div>
    <h2 id="bg-st" class="bg-h2">Uno studio al piano terra, con tutto dentro</h2>
    <ul class="bg-elenco">
      <li>Tre zone operative</li><li>Sala raggi con TAC Cone Beam</li><li>Laboratorio odontotecnico</li>
      <li>Sala di sterilizzazione</li><li>Defibrillatore e carrello delle emergenze</li><li>Gruppo di continuità per le zone operative</li>
    </ul>
    <a class="bg-link" href="../studio.html">Lo studio, stanza per stanza {FRECCIA}</a>
  </div>
</section>

<section class="bg-sez bg-persone" aria-labelledby="bg-pt">
  <h2 id="bg-pt" class="bg-h2">Chi ci lavora</h2>
  <ul>{persone}</ul>
</section>

<section class="bg-sez bg-tratt" aria-labelledby="bg-tt">
  <h2 id="bg-tt" class="bg-h2">Trattamenti e prezzi di partenza</h2>
  <ul>{tratt}</ul>
</section>

<section class="bg-sez bg-conv" aria-labelledby="bg-ct">
  <div><h2 id="bg-ct" class="bg-h2">Convenzioni</h2><p>Lo studio lavora con 19 fondi e casse sanitarie. La segreteria segue la pratica: basta dirlo quando si prenota.</p></div>
  <ul>{conv}</ul>
</section>

<section class="bg-sez bg-rec" aria-labelledby="bg-rt">
  <h2 id="bg-rt" class="bg-h2">{S['voto']} su {S['n_recensioni']} recensioni Google</h2>
  <div class="bg-rec__g">{rec}</div>
</section>
</main>

<footer class="bg-piede">
  <div class="bg-piede__g">
    <div><p class="bg-piede__nome">Piccardo</p><p>{S['via']}, {S['cap']} Genova<br>Lunedì–sabato, 8:00–20:30</p></div>
    <p><a href="tel:{S['tel']}">{S['tel_display']}</a><br><a href="{wa_link()}" target="_blank" rel="noopener">WhatsApp {S['whatsapp_display']}</a><br><a href="mailto:{S['email']}">{S['email']}</a></p>
    <nav aria-label="Pagine">{nav}<a href="../note-legali.html">Note legali</a></nav>
  </div>
  <p class="bg-piede__legale">{_legale()}</p>
</footer>'''
    return _pagina("bg", "Proposta C · Genova | Studio Piccardo",
                   "Proposta di direzione per la home dello Studio Piccardo: lo studio del centro di Genova, come arrivare, orari, convenzioni.",
                   "proposte/genova.html", "p-genova.css", ["schibsted-normal-400-800"], corpo, "p-genova.js", lettera="c")

# ══════════════════════════════════════════════════════════════════ D · CALMA
def calma():
    nav = "".join(f'<a href="{h}">{n}</a>' for h, n in VOCI)
    menu = "".join(f'<li><a href="{h}">{n}</a></li>' for h, n in VOCI)
    faq = "".join(f'''<details class="dc-faq"><summary>{q}<i aria-hidden="true"></i></summary><div><p>{a.replace("../studio.html", "../studio.html")}</p></div></details>'''
                  for q, a in BY["paura-del-dentista"]["faq"])
    paura = [r for r in RECENSIONI if r["nome"] in ("Tina Mamola", "Roberta Lungarini", "Maria Angela Bruzzone", "Cristina Bazzurro")]
    voci = "".join(f'<figure class="dc-voce"><blockquote>«{r["testo"]}»</blockquote><figcaption>{r["nome"]}, su Google</figcaption></figure>' for r in paura)
    p = {m["slug"]: m for m in TEAM}
    medici = "".join(f'''<li><span class="dc-ritr"><img src="../assets/img/team/{s}.webp" alt="{p[s]['nome']}" loading="lazy" width="720" height="900"></span>
  <div><b>{p[s]['nome']}</b><span class="dc-ruolo">{r}</span><p>{t}</p></div></li>''' for s, r, t in [
        ("uberto-piccardo", "Direttore sanitario, sedazionista",
         "Esegue la sedazione cosciente inalatoria, orale ed endovenosa, con un master universitario di II livello in sedazione (Padova, 2014/15)."),
        ("ludovica-tuo", "Odontoiatria infantile",
         "Con i bambini usa il protossido d'azoto e ossigeno e, con i più difficili da trattare, la comunicazione ipnotica.")])
    corpo = f'''
<header class="dc-testa">
  <a class="dc-logo" href="../index.html">{marchio("", attivo=4)}<span>Piccardo</span></a>
  <nav class="dc-nav" aria-label="Principale">{nav}</nav>
  <a class="dc-tel" href="tel:{S['tel']}"><i aria-hidden="true"></i>{S['tel_display']}</a>
  <button class="dc-menu-btn" type="button" aria-expanded="false" aria-controls="dc-menu">Menu</button>
</header>
<div class="dc-menu" id="dc-menu" hidden><ul>{menu}</ul><a class="dc-btn dc-btn--pieno" href="{S['booking']}" target="_blank" rel="noopener">Prenota la prima visita</a></div>

<main id="main">
<section class="dc-apertura" aria-labelledby="dc-t">
  <div class="dc-apertura__testo">
    <p class="dc-sopra">Studio dentistico a Genova</p>
    <h1 id="dc-t" class="dc-h1">Le cure dentali si possono fare in sedazione cosciente.</h1>
    <p class="dc-lead">La sedazione riduce l'ansia e si usa insieme all'anestesia locale. Si resta svegli, si respira da soli e si può rispondere al dentista. Si usa anche per una seduta di igiene.</p>
    <div class="dc-azioni">
      <a class="dc-btn dc-btn--pieno" href="{S['booking']}" target="_blank" rel="noopener">Prenota la prima visita</a>
      <a class="dc-btn" href="#dc-domande">Le domande frequenti</a>
    </div>
  </div>
  <figure class="dc-apertura__foto">
    <img src="../assets/img/rif/riposo.webp" alt="Una paziente distesa sulla poltrona, con gli occhi chiusi" width="1800" height="1200" fetchpriority="high">
    <figcaption class="dc-biglietto"><q>Oggi vado tranquilla dal Dr. Piccardo e per me questo è già un enorme successo.</q><span>Tina Mamola, su Google</span></figcaption>
  </figure>
</section>

<section class="dc-sez dc-tre" aria-labelledby="dc-tt">
  <h2 id="dc-tt" class="dc-h2">La sedazione cosciente, in 3 modi</h2>
  <ol>
    <li><span class="dc-n">1</span><h3>Inalatoria</h3><p>Ossigeno e protossido d'azoto da una mascherina sul naso. Adatta ad adulti e bambini, anche per l'igiene e per le impronte.</p></li>
    <li><span class="dc-n">2</span><h3>Per bocca</h3><p>Una benzodiazepina presa prima della seduta, per le procedure brevi.</p></li>
    <li><span class="dc-n">3</span><h3>Endovenosa</h3><p>Per gli interventi più impegnativi negli adulti, con il monitoraggio dei parametri vitali. Serve un accompagnatore per il ritorno a casa.</p></li>
  </ol>
</section>

<section class="dc-sez dc-domande" id="dc-domande" aria-labelledby="dc-qt">
  <div class="dc-domande__testa">
    <h2 id="dc-qt" class="dc-h2">Domande frequenti</h2>
    <p>Per qualsiasi altro dubbio si può chiamare la segreteria prima di prenotare: <a href="tel:{S['tel']}">{S['tel_display']}</a>.</p>
  </div>
  <div class="dc-faq-g">{faq}</div>
</section>

<section class="dc-sez dc-medici" aria-labelledby="dc-mt">
  <h2 id="dc-mt" class="dc-h2">Chi esegue la sedazione</h2>
  <ul>{medici}</ul>
</section>

<section class="dc-sez dc-costi" aria-labelledby="dc-ct">
  <div class="dc-costi__testo">
    <h2 id="dc-ct" class="dc-h2">Costi chiari, prima di cominciare</h2>
    <p>La prima visita costa 110 € e comprende la diagnosi e il preventivo scritto, voce per voce. Il costo della sedazione si chiede in segreteria.</p>
    <p>Fino a 5.000 € il preventivo si può pagare a rate, a tasso zero, da 12 a 36 mesi.</p>
    <a class="dc-link" href="../prezzi.html">Il tariffario completo {FRECCIA}</a>
  </div>
  <form class="dc-rate" aria-labelledby="dc-rt" onsubmit="return false">
    <p id="dc-rt" class="dc-rate__t">Esempio di rata</p>
    <label for="dc-importo">Importo del preventivo <output id="dc-importo-v">2.000 €</output></label>
    <input id="dc-importo" type="range" min="300" max="5000" step="50" value="2000">
    <label for="dc-mesi">Numero di rate <output id="dc-mesi-v">24</output></label>
    <input id="dc-mesi" type="range" min="12" max="36" step="1" value="24">
    <p class="dc-rate__esito"><output id="dc-rata">83,33 €</output><span>al mese, tasso zero</span></p>
    <p class="dc-rate__nota">Calcolo indicativo. Il piano si concorda in segreteria, con il finanziamento.</p>
  </form>
</section>

<section class="dc-sez dc-voci" aria-labelledby="dc-vt">
  <h2 id="dc-vt" class="dc-h2">Recensioni di pazienti che avevano paura</h2>
  <div class="dc-voci__g">{voci}</div>
</section>

<section class="dc-sez dc-fine" aria-labelledby="dc-ft">
  <figure><img src="../assets/img/rif/colloquio.webp" alt="Una dentista seduta che parla con una paziente prima della cura" loading="lazy" width="1800" height="1200"></figure>
  <div>
    <h2 id="dc-ft" class="dc-h2">Si comincia con una visita</h2>
    <p>Visita, diagnosi e preventivo scritto: 110 €. In prima visita si raccoglie la storia clinica e si escludono le controindicazioni alla sedazione.</p>
    <p>{S['via']}, Genova · lunedì–sabato, 8:00–20:30</p>
    <div class="dc-azioni">
      <a class="dc-btn dc-btn--pieno" href="{S['booking']}" target="_blank" rel="noopener">Prenota online</a>
      <a class="dc-btn" href="tel:{S['tel']}">{S['tel_display']}</a>
      <a class="dc-btn" href="{wa_link()}" target="_blank" rel="noopener">WhatsApp</a>
    </div>
  </div>
</section>
</main>

<footer class="dc-piede">
  <div class="dc-piede__g">
    <div><p class="dc-piede__nome">Piccardo</p><p>Studio odontoiatrico<br>{S['via']}, {S['cap']} Genova</p></div>
    <p><a href="tel:{S['tel']}">{S['tel_display']}</a><br><a href="mailto:{S['email']}">{S['email']}</a><br>Lunedì–sabato, 8:00–20:30</p>
    <nav aria-label="Pagine">{nav}<a href="../note-legali.html">Note legali</a></nav>
  </div>
  <p class="dc-piede__legale">{_legale()}</p>
</footer>'''
    return _pagina("dc", "Proposta D · Calma | Studio Piccardo",
                   "Proposta di direzione per la home dello Studio Piccardo: per chi ha paura del dentista, la sedazione cosciente e i costi chiari.",
                   "proposte/calma.html", "p-calma.css", ["figtree-normal-300-700"], corpo, "p-calma.js", lettera="d")





# ═════════════════════════════════════════════════════════════════ CONFRONTO
SCHEDE = {
    "a": [("Idea", "Una pagina prodotto con l'impianto in 3D"), ("Carattere", "Geist"), ("Colore", "Grigio chiaro, nero, viola del marchio"),
          ("Fotografia", "Foto dello studio e oggetti di repertorio")],
    "b": [("Idea", "Lo studio come bottega: dalla visita alla corona sotto lo stesso tetto"),
          ("Carattere", "Newsreader per i titoli, Hanken Grotesk per il testo"), ("Colore", "Carta calda, grafite, un terracotta"),
          ("Fotografia", "Mani e laboratorio; l'équipe vera, grande"), ("Momento interattivo", "Nessuno: il percorso della corona in quattro passi")],
    "c": [("Idea", "Lo studio del centro: utile prima di tutto"), ("Carattere", "Schibsted Grotesk"),
          ("Colore", "Calce, ardesia, blu mare"), ("Fotografia", "Genova, l'ingresso su Via Maragliano, l'équipe"),
          ("Momento interattivo", "Il percorso da Brignole che si disegna sulla mappa; gli orari della settimana con l'ora di adesso")],
    "d": [("Idea", "Per chi ha paura del dentista"), ("Carattere", "Figtree, grande e leggibile"),
          ("Colore", "Latte, verde salvia, sabbia"), ("Fotografia", "Pazienti tranquilli, colloquio prima della cura"),
          ("Momento interattivo", "Il calcolo della rata a tasso zero; le domande frequenti")],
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
  <p class="pi-sub">A è la home attuale. B, C e D partono ciascuna da un'idea diversa dello studio: il laboratorio, il centro di Genova,
  chi ha paura del dentista. Le foto di persone e di Genova sono di repertorio (Pexels) e indicano lo stile del servizio fotografico da fare in studio;
  i ritratti dell'équipe e le foto delle stanze sono quelli veri.</p>
</header>
<ol class="pi-lista">{righe}
</ol>
</main>'''
    return _pagina("pi", "Proposte per la home | Studio Piccardo",
                   "Quattro direzioni per la home dello Studio Piccardo, da confrontare.",
                   "proposte/index.html", "p-indice.css", ["hanken-normal-300-700"], corpo, "p-indice.js")
