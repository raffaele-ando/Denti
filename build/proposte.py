# -*- coding: utf-8 -*-
"""Proposte di direzione per la home, da mostrare allo studio.

Ogni proposta è una home completa con i contenuti veri, in `site/proposte/`.
La proposta A è la home pubblicata (`index.html`). Le pagine delle proposte
non vanno nei motori di ricerca (noindex) e non entrano nella sitemap.

    A · Oggetto      l'impianto in 3D, pagina prodotto        ../index.html
    B · Luce         madreperla in WebGL, vetro e luce          luce.html
    C · Editoriale   griglia svizzera, tipografia cinetica      editoriale.html
    D · Arcata       il marchio diventa uno spazio in 3D        arcata.html
"""

from content import STUDIO as S, RECENSIONI, TEAM
from trattamenti import TRATTAMENTI
from ui import ico, stelle, marchio
from shell import head, header, footer, wa_link, video
from componenti import mappa, blocco_convenzioni
from pagine_home import ORDINE, _prezzo

BY = {t["slug"]: t for t in TRATTAMENTI}

PROPOSTE = [
    ("a", "Oggetto", "../index.html",
     "L'impianto in 3D come in una pagina prodotto: gira, si scompone, la camera entra nella filettatura."),
    ("b", "Luce", "luce.html",
     "Una luce di madreperla generata in tempo reale dietro tutta la pagina. Vetro, trasparenze, testo che si accende."),
    ("c", "Editoriale", "editoriale.html",
     "Una rivista: griglia svizzera, caratteri enormi, fotografie che si aprono dentro le lettere."),
    ("d", "Arcata", "arcata.html",
     "Il marchio diventa uno spazio in 3D: l'arcata di denti in ceramica, da cui si sceglie il trattamento."),
]


def _testa(titolo, descrizione, css, canonical):
    out = head(1, titolo, descrizione, canonical)
    out = out.replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"', 1)
    out = out.replace('</head>', '<link rel="stylesheet" href="../assets/css/p-comune.css">\n'
                      f'<link rel="stylesheet" href="../assets/css/{css}">\n</head>', 1)
    return out


def _cambia(lettera):
    """Pillola fissa per passare da una proposta all'altra."""
    voci = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if k == lettera else ""}><b>{k.upper()}</b> {n}</a>'
        for k, n, h, _ in PROPOSTE)
    return f'<nav class="cambia" aria-label="Proposte di direzione"><a class="cambia__tutte" href="index.html">Proposte</a>{voci}</nav>'


def _script(js, three=False, extra=""):
    imp = '<script type="importmap">{"imports":{"three":"../assets/js/vendor/three.module.min.js"}}</script>\n' if three else ""
    return f'''<script src="../assets/js/vendor/gsap.min.js" defer></script>
<script src="../assets/js/vendor/ScrollTrigger.min.js" defer></script>
<script src="../assets/js/vendor/lenis.min.js" defer></script>
{imp}{extra}<script type="module" src="../assets/js/{js}"></script>
</body>'''


def _recensioni(n=8, maxlen=230):
    return [r for r in RECENSIONI if len(r["testo"]) < maxlen][:n]


# ═══════════════════════════════════════════════════════════════════ B · LUCE
def luce():
    out = _testa("Proposta B · Luce | Studio Piccardo",
                 "Proposta di direzione per la home dello Studio Piccardo: luce di madreperla in WebGL.",
                 "p-luce.css", "proposte/luce.html")
    out = out.replace('<body class="">', '<body class="pl">', 1)
    out += '<canvas class="pl-luce" aria-hidden="true"></canvas>'
    out += header(1, "home")
    out += '<main id="main">'

    out += f'''
<section class="pl-hero" aria-labelledby="pl-t">
  <p class="pl-hero__col">Implantologia<br>Invisalign e ortodonzia<br>Sedazione cosciente<br>TAC e laboratorio in sede</p>
  <h1 id="pl-t" class="pl-hero__t"><span class="pl-riga">Studio dentistico</span><span class="pl-riga">a Genova,</span><span class="pl-riga">dal 1999.</span></h1>
  <div class="pl-hero__base">
    <p>{S['via']}, Genova<br>Lunedì–sabato 8:00–20:30</p>
    <a class="pl-vetro pl-vetro--pieno" href="{S['booking']}" target="_blank" rel="noopener" data-magnete>Prenota la prima visita {ico('freccia')}</a>
    <a class="pl-vetro" href="tel:{S['tel']}" data-magnete>{S['tel_display']}</a>
  </div>
</section>

<section class="pl-manifesto" aria-label="Lo studio">
  <p class="pl-accendi">Dal 1999 in Via Maragliano 5 sono stati inseriti oltre 4.000 impianti.
  La TAC Cone Beam e il laboratorio odontotecnico sono dentro lo studio: la diagnosi, il progetto
  e la corona nascono nello stesso posto, e il preventivo è scritto con le voci di un tariffario pubblico.</p>
</section>'''

    numeri = [("4.000", "+", "impianti inseriti dal 1999"), ("110", " €", "la prima visita, con il preventivo scritto"),
              ("20:30", "", "l'ultimo orario, dal lunedì al sabato"), ("0", "%", "il tasso del finanziamento fino a 5.000 €")]
    celle = "".join(f'<li class="pl-num pl-panna"><b>{n}<small>{s}</small></b><span>{l}</span></li>' for n, s, l in numeri)
    out += f'''
<section class="pl-numeri" aria-label="Lo studio in numeri"><ul>{celle}</ul></section>'''

    carte = "".join(f'''<a class="pl-carta" href="../trattamenti/{s}.html" data-inclina>
  <span class="pl-carta__img"><img src="../assets/img/foto/{s}-560.webp" alt="" loading="lazy" width="560" height="700"></span>
  <span class="pl-carta__testo"><span class="pl-carta__n">{i + 1:02d}</span><b>{BY[s]['nav']}</b><span>{_prezzo(BY[s])}</span></span>
  <span class="pl-carta__luce" aria-hidden="true"></span>
</a>''' for i, s in enumerate(ORDINE))
    out += f'''
<section class="pl-tratt" aria-labelledby="pl-tt">
  <div class="pl-tratt__testa">
    <h2 id="pl-tt" class="pl-h2">10 trattamenti.</h2>
    <p>Ogni trattamento ha la sua pagina, con le fasi, i prezzi e il professionista che lo segue.</p>
  </div>
  <div class="pl-tratt__binario"><div class="pl-tratt__fila">{carte}</div></div>
</section>

<section class="pl-sed" aria-labelledby="pl-st">
  <div class="pl-sed__testo pl-panna">
    <h2 id="pl-st" class="pl-h2">Le cure si possono fare in sedazione cosciente.</h2>
    <ul>
      <li><b>Inalatoria</b>Ossigeno e protossido d'azoto da una mascherina sul naso. Per adulti e bambini.</li>
      <li><b>Per bocca</b>Una benzodiazepina prima della seduta, per le procedure brevi.</li>
      <li><b>Endovenosa</b>Per gli interventi impegnativi, con il monitoraggio dei parametri vitali.</li>
    </ul>
    <a class="pl-vetro" href="../trattamenti/paura-del-dentista.html">Come funziona {ico('freccia')}</a>
  </div>
  <div class="pl-sed__video">{video(1, "M9EAyvsn49o", grande=True)}</div>
</section>'''

    q = "".join(f'<figure class="pl-rq pl-panna"><blockquote>«{r["testo"]}»</blockquote><figcaption>{r["nome"]} · Google</figcaption></figure>'
                for r in _recensioni())
    out += f'''
<section class="pl-rec" aria-labelledby="pl-rt">
  <h2 id="pl-rt" class="pl-h2">{S['voto']} su {S['n_recensioni']} recensioni Google.</h2>
  <div class="pl-rec__nastro"><div class="pl-rec__fila">{q}<div class="pl-rec__dup" aria-hidden="true">{q}</div></div></div>
</section>'''
    out += '<div class="pl-carta-bianca">' + mappa(1) + '</div>'
    out += f'''
<section class="pl-fine" aria-labelledby="pl-ft">
  <h2 id="pl-ft" class="pl-fine__t">Prima visita, 110 €.</h2>
  <div class="pl-fine__azioni">
    <a class="pl-vetro pl-vetro--pieno pl-vetro--xl" href="{S['booking']}" target="_blank" rel="noopener" data-magnete>Prenota online</a>
    <a class="pl-vetro pl-vetro--xl" href="tel:{S['tel']}" data-magnete>{S['tel_display']}</a>
    <a class="pl-vetro pl-vetro--xl" href="{wa_link()}" target="_blank" rel="noopener" data-magnete>WhatsApp</a>
  </div>
</section>'''
    out += '</main>' + footer(1) + _cambia("b")
    return out.replace('</body>', _script("p-luce.js"), 1)


# ══════════════════════════════════════════════════════════════ C · EDITORIALE
STANZE = [("ingresso", "L'ingresso su Via Maragliano, al piano terra"),
          ("reception", "Il banco della reception"),
          ("sala-attesa", "La sala d'attesa"),
          ("zona-operativa", "Una delle tre zone operative"),
          ("sala-raggi", "La sala raggi, con l'ortopantomografo"),
          ("laboratorio", "Il laboratorio odontotecnico"),
          ("sterilizzazione", "La sala di sterilizzazione"),
          ("sedazione", "L'apparecchio per la sedazione inalatoria")]


def editoriale():
    out = _testa("Proposta C · Editoriale | Studio Piccardo",
                 "Proposta di direzione per la home dello Studio Piccardo: impostazione editoriale e tipografica.",
                 "p-edit.css", "proposte/editoriale.html")
    out = out.replace('<body class="">', '<body class="pe">', 1)
    out += '<div class="pe-griglia" aria-hidden="true">' + '<i></i>' * 12 + '</div>'
    out += header(1, "home")
    out += '<main id="main">'

    out += f'''
<section class="pe-testa" aria-labelledby="pe-t">
  <div class="pe-meta"><span>Studio odontoiatrico</span><span>Genova</span><span>Dal 1999</span><span>{S['via']}</span></div>
  <h1 id="pe-t" class="pe-h1"><span class="pe-testata" data-adatta>Piccardo</span>
    <span class="pe-sotto">Studio dentistico a Genova. Implantologia, Invisalign, sedazione cosciente; TAC e laboratorio in sede.</span></h1>
  <div class="pe-fessura">
    <figure><img src="../assets/img/foto/implantologia.webp" alt="Un impianto con la corona, tenuto fra due dita in un guanto" width="960" height="1200" fetchpriority="high"><figcaption>Fig. 1 · Implantologia</figcaption></figure>
    <figure><img src="../assets/img/foto/estetica-del-sorriso.webp" alt="La scala colori delle faccette in ceramica" width="960" height="1200"><figcaption>Fig. 2 · Estetica</figcaption></figure>
    <figure><img src="../assets/img/foto/invisalign-ortodonzia.webp" alt="Una mascherina trasparente nel palmo di due mani" width="960" height="1200"><figcaption>Fig. 3 · Ortodonzia</figcaption></figure>
  </div>
</section>'''

    righe = "".join(f'''<li><a class="pe-voce" href="../trattamenti/{s}.html">
  <span class="pe-voce__n">{i + 1:02d}</span>
  <span class="pe-voce__nome">{BY[s]['nav']}</span>
  <span class="pe-voce__breve">{BY[s]['breve']}</span>
  <span class="pe-voce__p">{_prezzo(BY[s])}</span>
  <span class="pe-voce__img" aria-hidden="true"><img src="../assets/img/foto/{s}-560.webp" alt="" loading="lazy" width="560" height="700"></span>
</a></li>''' for i, s in enumerate(ORDINE))
    out += f'''
<section class="pe-sommario" aria-labelledby="pe-st">
  <header class="pe-sez"><span>§ 1</span><h2 id="pe-st">Sommario dei trattamenti</h2><span>10 voci</span></header>
  <ol>{righe}</ol>
</section>

<section class="pe-maschera" aria-labelledby="pe-mt">
  <header class="pe-sez"><span>§ 2</span><h2 id="pe-mt">Implantologia</h2><span>Dal 1999</span></header>
  <p class="pe-maschera__n" aria-hidden="true">4.000</p>
  <div class="pe-maschera__testo">
    <p class="pe-grande">Oltre 4.000 impianti inseriti dal 1999. La TAC Cone Beam è nella sala raggi dello studio:
    l'impianto si progetta sulle immagini in tre dimensioni e la corona si fresa nel laboratorio odontotecnico interno.</p>
    <a class="pe-link" href="../trattamenti/implantologia.html">Leggi tutto sull'implantologia {ico('freccia')}</a>
  </div>
</section>'''

    stanze = "".join(f'''<figure class="pe-stanza"><span><img src="../assets/img/studio/{f}.webp" alt="{d}" loading="lazy"></span>
  <figcaption><b>{i + 1:02d}</b>{d}</figcaption></figure>''' for i, (f, d) in enumerate(STANZE))
    out += f'''
<section class="pe-stanze" aria-labelledby="pe-sst">
  <header class="pe-sez"><span>§ 3</span><h2 id="pe-sst">Lo studio, stanza per stanza</h2><span>Piano terra</span></header>
  <div class="pe-stanze__binario"><div class="pe-stanze__fila">
    <p class="pe-stanze__intro">Tutto lo studio è al piano terra, in piano dalla strada alla poltrona. Le zone operative sono tre,
    con la sala raggi, il laboratorio e la sterilizzazione nello stesso spazio.</p>{stanze}</div></div>
</section>'''

    persone = "".join(f'''<a class="pe-persona" href="../team.html">
  <span class="pe-persona__img"><img src="../assets/img/team/{m['slug']}.webp" alt="{m['nome']}" loading="lazy" width="720" height="900"></span>
  <span class="pe-persona__cap"><b>Fig. {i + 4}</b> {m['nome']}, {m['ruolo'].split(' · ')[0].lower()}</span>
</a>''' for i, m in enumerate(TEAM[:7]))
    out += f'''
<section class="pe-persone" aria-labelledby="pe-pt">
  <header class="pe-sez"><span>§ 4</span><h2 id="pe-pt">Le persone</h2><span>5 odontoiatri, 2 igienisti</span></header>
  <div class="pe-persone__griglia">{persone}</div>
</section>'''

    cit = "".join(f'''<figure class="pe-cit{" is-on" if i == 0 else ""}"><blockquote>{r["testo"]}</blockquote>
  <figcaption>{r["nome"]}, recensione su Google</figcaption></figure>''' for i, r in enumerate(_recensioni(5, 200)))
    out += f'''
<section class="pe-citazioni" aria-labelledby="pe-ct">
  <header class="pe-sez"><span>§ 5</span><h2 id="pe-ct">Dalle recensioni</h2><span>{S['voto']} su {S['n_recensioni']}</span></header>
  <div class="pe-citazioni__palco">{cit}</div>
</section>

<section class="pe-colonne" aria-labelledby="pe-it">
  <header class="pe-sez"><span>§ 6</span><h2 id="pe-it">Informazioni pratiche</h2><span>Genova centro</span></header>
  <div class="pe-colonne__g">
    <div><h3>Prezzi</h3><p>Il tariffario è pubblico: 36 prestazioni, ognuna con il suo prezzo. La prima visita costa 110 €
      e comprende la diagnosi e il preventivo scritto. Fino a 5.000 € si rateizza a tasso zero, da 12 a 36 rate.</p>
      <a class="pe-link" href="../prezzi.html">Il tariffario {ico('freccia')}</a></div>
    <div><h3>Orari</h3><p>Dal lunedì al sabato, dalle 8:00 alle 20:30. Si prenota online a qualunque ora, oppure al
      {S['tel_display']} e su WhatsApp. Per i pazienti dello studio il dentista è reperibile anche in urgenza.</p>
      <a class="pe-link" href="../contatti.html">Contatti {ico('freccia')}</a></div>
    <div><h3>Dove</h3><p>{S['via']}, al piano terra, fra la stazione Brignole e Via XX Settembre: 670 metri a piedi
      dalla stazione, circa 8 minuti. Accanto allo studio ci sono tre posti auto gratuiti, da prenotare.</p>
      <a class="pe-link" href="../contatti.html#dove-siamo">Come arrivare {ico('freccia')}</a></div>
  </div>
</section>

<section class="pe-colophon" aria-label="Prenota">
  <a class="pe-prenota" href="{S['booking']}" target="_blank" rel="noopener"><span data-adatta>Prenota</span></a>
  <div class="pe-colophon__r"><span>Prima visita 110 €</span><a href="tel:{S['tel']}">{S['tel_display']}</a><a href="{wa_link()}" target="_blank" rel="noopener">WhatsApp</a></div>
</section>'''
    out += '</main>' + footer(1) + _cambia("c")
    return out.replace('</body>', _script("p-edit.js"), 1)


# ═════════════════════════════════════════════════════════════════ D · ARCATA
# A quale dente dell'arcata (0-13, da sinistra a destra) corrisponde ogni trattamento
DENTE_TRATT = {"implantologia": 2, "invisalign-ortodonzia": 5, "paura-del-dentista": 7, "estetica-del-sorriso": 6,
               "protesi-e-corone": 11, "chirurgia-orale": 13, "igiene-e-prevenzione": 4, "cure-conservative": 3,
               "bambini": 8, "urgenze": 9}


def arcata():
    out = _testa("Proposta D · Arcata | Studio Piccardo",
                 "Proposta di direzione per la home dello Studio Piccardo: il marchio diventa un'arcata in 3D.",
                 "p-arcata.css", "proposte/arcata.html")
    out = out.replace('<body class="">', '<body class="pa">', 1)
    out += header(1, "home")
    out += '<main id="main">'
    dati = "".join(f'''<li class="pa-t" data-dente="{DENTE_TRATT[s]}" data-slug="{s}">
  <a href="../trattamenti/{s}.html"><span class="pa-t__n">{i + 1:02d}</span><b>{BY[s]['nav']}</b>
  <span class="pa-t__breve">{BY[s]['breve']}</span><span class="pa-t__p">{_prezzo(BY[s])}</span></a></li>''' for i, s in enumerate(ORDINE))
    out += f'''
<section class="pa-scena" aria-labelledby="pa-t">
  <div class="pa-palco">
    <canvas class="pa-canvas" aria-hidden="true"></canvas>
    <div class="pa-ripiego" aria-hidden="true">{marchio("", attivo=4)}</div>

    <div class="pa-cap pa-cap--0">
      <p class="pa-occhiello">Studio odontoiatrico · Genova · dal 1999</p>
      <h1 id="pa-t" class="pa-h1">Studio dentistico<br>in Via Maragliano 5.</h1>
      <p class="pa-sub">Implantologia, Invisalign, sedazione cosciente. La TAC Cone Beam e il laboratorio odontotecnico sono in studio.</p>
      <div class="pa-azioni">
        <a class="pa-btn" href="{S['booking']}" target="_blank" rel="noopener">Prenota la prima visita</a>
        <a class="pa-btn pa-btn--linea" href="#pa-elenco">I trattamenti {ico('freccia')}</a>
      </div>
    </div>

    <div class="pa-cap pa-cap--1" aria-hidden="true">
      <p class="pa-grande">Diagnosi, progetto e protesi<br>nello stesso studio.</p>
      <p class="pa-sub">TAC Cone Beam nella sala raggi, laboratorio odontotecnico interno, tre zone operative.</p>
    </div>

    <div class="pa-cap pa-cap--2" id="pa-elenco">
      <p class="pa-occhiello">10 trattamenti · scegli un dente</p>
      <ol class="pa-elenco">{dati}</ol>
    </div>

    <div class="pa-cap pa-cap--3" aria-hidden="true">
      <p class="pa-grande">Prima visita, 110 €.</p>
      <div class="pa-azioni">
        <a class="pa-btn" href="{S['booking']}" target="_blank" rel="noopener" tabindex="-1">Prenota online</a>
        <a class="pa-btn pa-btn--linea" href="tel:{S['tel']}" tabindex="-1">{S['tel_display']}</a>
      </div>
    </div>
    <div class="pa-etichetta" aria-hidden="true"></div>
    <div class="pa-avanz" aria-hidden="true"><i></i></div>
  </div>
</section>'''

    fatti = [("4.000+", "impianti dal 1999"), ("TAC 3D", "nella sala raggi"), ("110 €", "la prima visita"),
             ("8–20:30", "dal lunedì al sabato"), ("0 %", "fino a 5.000 €, 12–36 rate"), (S['voto'], f"su {S['n_recensioni']} recensioni")]
    righe = "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in fatti)
    out += f'''
<section class="pa-fatti" aria-label="Lo studio in breve"><ul>{righe}</ul></section>'''
    q = "".join(f'<figure class="pa-rq"><blockquote>«{r["testo"]}»</blockquote><figcaption>{r["nome"]} · Google</figcaption></figure>'
                for r in _recensioni(3, 200))
    out += f'''
<section class="pa-rec" aria-labelledby="pa-rt">
  <h2 id="pa-rt" class="pa-h2">{S['voto']} su {S['n_recensioni']} recensioni.</h2>
  <div class="pa-rec__g">{q}</div>
  <a class="pa-btn pa-btn--linea" href="../recensioni.html">Tutte le recensioni {ico('freccia')}</a>
</section>'''
    out += mappa(1)
    out += '</main>' + footer(1) + _cambia("d")
    return out.replace('</body>', _script("p-arcata.js", three=True), 1)


# ═════════════════════════════════════════════════════════════ INDICE
SCHEDE = {
    "a": [("Oggetto", "Un impianto dentale reso in 3D, fotorealistico"), ("Movimento", "Ruota, si scompone con le didascalie, la camera entra nella vite"),
          ("Carattere", "Geist, grande, titoli a due toni"), ("Colore", "Grigio chiaro, nero, viola del marchio")],
    "b": [("Oggetto", "Una luce di madreperla generata in tempo reale"), ("Movimento", "La luce segue il cursore e cambia tinta scorrendo; il testo si accende"),
          ("Carattere", "Geist sottile, molto grande"), ("Colore", "Perla, lilla, pesca, vetro smerigliato")],
    "c": [("Oggetto", "La testata di una rivista e le fotografie"), ("Movimento", "Lettere che salgono, un trittico che si apre, foto dentro le cifre"),
          ("Carattere", "Geist maiuscolo a tutta larghezza, Geist Mono per le didascalie"), ("Colore", "Carta calda, inchiostro, viola solo nei dettagli")],
    "d": [("Oggetto", "L'arcata del marchio, in ceramica, in 3D"), ("Movimento", "Dall'alto è il logo, poi i denti si alzano; ogni trattamento accende un dente"),
          ("Carattere", "Geist, Geist Mono per le etichette"), ("Colore", "Bianco ceramica, ombre morbide, un dente viola")],
}


def indice():
    out = _testa("Proposte per la home | Studio Piccardo",
                 "Quattro direzioni per la home dello Studio Piccardo, da confrontare.",
                 "p-indice.css", "proposte/index.html")
    out = out.replace('<body class="">', '<body class="pi">', 1)
    out += f'''<main id="main" class="pi-main">
<header class="pi-testa">
  <a class="pi-marchio" href="../index.html">{marchio("", attivo=4)}<span>Piccardo</span></a>
  <p class="pi-occhiello">Studio odontoiatrico · Home · 4 direzioni</p>
  <h1 class="pi-h1">4 direzioni per la home.</h1>
  <p class="pi-sub">Stessi contenuti, stesse pagine interne, quattro modi di presentarli. Ogni proposta si apre ed è navigabile:
  in basso c'è sempre la barra per passare da una all'altra.</p>
</header>
<ol class="pi-lista">'''
    for k, nome, href, desc in PROPOSTE:
        voci = "".join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in SCHEDE[k])
        out += f'''
<li class="pi-p">
  <a class="pi-p__img" href="{href}" aria-label="Apri la proposta {k.upper()}, {nome}"><img src="../assets/img/proposte/{k}.webp" alt="" width="1440" height="900" loading="lazy"></a>
  <div class="pi-p__testo">
    <p class="pi-p__k">{k.upper()}</p>
    <h2 class="pi-p__t">{nome}</h2>
    <p class="pi-p__d">{desc}</p>
    <dl class="pi-p__dl">{voci}</dl>
    <a class="pi-btn" href="{href}">Apri la proposta {k.upper()} {ico('freccia')}</a>
  </div>
</li>'''
    out += '\n</ol>\n</main>\n</body>\n</html>'
    return out
