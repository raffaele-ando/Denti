# -*- coding: utf-8 -*-
"""Homepage: un racconto a scorrimento attorno a un dente in 3D.

Struttura:
1. il dente: un molare sezionato che, scorrendo, si apre in smalto, dentina
   e polpa, perde la radice e riceve un impianto (site/assets/js/dente3d.js);
2. i trattamenti in un nastro orizzontale;
3. i numeri dello studio, a tutta larghezza;
4. il preventivo che si stampa riga per riga;
5. la sedazione, con il video;
6. l'équipe;
7. le recensioni in scorrimento;
8. dove siamo e la prenotazione.

Senza JavaScript, o con il movimento ridotto, ogni sezione resta leggibile
come una pagina normale: nessun contenuto dipende dall'animazione.
"""

from content import STUDIO as S, RECENSIONI, TEAM
from trattamenti import TRATTAMENTI
from ui import ico
from shell import head, header, footer, wa_link, video
from componenti import mappa, blocco_convenzioni

ORDINE = ["implantologia", "invisalign-ortodonzia", "paura-del-dentista", "estetica-del-sorriso",
          "protesi-e-corone", "chirurgia-orale", "igiene-e-prevenzione", "cure-conservative",
          "bambini", "urgenze"]


def _nastro():
    by = {t["slug"]: t for t in TRATTAMENTI}
    out = ""
    for i, slug in enumerate(ORDINE):
        t = by[slug]
        p = t["prezzi"][0] if t.get("prezzi") else None
        prezzo = ""
        if p:
            v = p[1].replace(",00", "")
            if "/" in v:
                prezzo = v.replace(" /", " € /") if "€" not in v else v
            else:
                prezzo = v if "€" in v else v + " €"
        out += f'''<a class="nastro__card" href="trattamenti/{slug}.html">
  <span class="nastro__img"><img src="assets/img/foto/{slug}-560.webp" alt="" loading="lazy" width="560" height="700"></span>
  <span class="nastro__meta"><span class="nastro__n">{i + 1:02d}</span><span class="nastro__p">{prezzo}</span></span>
  <span class="nastro__nome">{t['nav']}</span>
  <span class="nastro__breve">{t['breve']}</span>
</a>'''
    return out


def render():
    out = head(
        0,
        "Dentista a Genova centro: implantologia, Invisalign, sedazione | Studio Piccardo",
        "Studio odontoiatrico in Via Maragliano 5, Genova. Laboratorio odontotecnico e sala raggi con TAC 3D in sede, sedazione cosciente, tariffario pubblico. Lun–sab 8:00–20:30.",
        "",
        tema_scuro=True,
    )
    out = out.replace('<body class="hero-scuro">', '<body class="hero-scuro pagina-home">', 1)
    out = out.replace('</head>', '<link rel="stylesheet" href="assets/css/home.css">\n</head>', 1)
    out += header(0, "home")
    out += '<main id="main" class="home">'

    # ─────────────────────────────────────────────────────────── 1. IL DENTE
    out += f'''
<section class="h3d" aria-label="Il dente, strato per strato">
  <div class="h3d__stage">
    <div class="h3d__glow" aria-hidden="true"></div>
    <div class="h3d__wordmark" aria-hidden="true">Piccardo</div>
    <canvas class="h3d__canvas" aria-hidden="true"></canvas>
    <div class="h3d__labels" aria-hidden="true">
      <span class="h3d__lbl" data-parte="smalto">Smalto</span>
      <span class="h3d__lbl" data-parte="dentina">Dentina</span>
      <span class="h3d__lbl" data-parte="polpa">Polpa</span>
      <span class="h3d__lbl" data-parte="impianto">Impianto in titanio</span>
    </div>

    <div class="h3d__intro">
      <p class="h3d__kicker">Studio odontoiatrico · Genova</p>
      <h1 class="h3d__title">Uno studio dentistico a Genova, con il laboratorio e la sala raggi in sede.</h1>
      <div class="h3d__cta">
        <a class="btn btn--lg" href="{S['booking']}" target="_blank" rel="noopener">{ico('calendario')} Prenota la prima visita</a>
        <a class="btn btn--lg btn--ghost" href="prezzi.html">Il tariffario</a>
      </div>
    </div>

    <ol class="h3d__steps">
      <li data-step="1"><span>01 · Diagnosi</span><b>La TAC 3D è in studio</b>
        <p>La sala raggi ha la TAC Cone Beam e l'ortopantomografo digitale. L'osso si misura prima di
        progettare la cura.</p></li>
      <li data-step="2"><span>02 · Sezione</span><b>Smalto, dentina, polpa</b>
        <p>Una carie presa nello smalto si cura con un piccolo restauro. Arrivata alla polpa serve la
        devitalizzazione.</p></li>
      <li data-step="3"><span>03 · Impianto</span><b>Oltre 4.000 impianti dal 1999</b>
        <p>Una vite in titanio al posto della radice. Sopra, la corona in zirconia fatta nel laboratorio
        dello studio.</p></li>
    </ol>

    <div class="h3d__bar">
      <span>{S['via']}, Genova</span>
      <span>Lun–sab 8:00–20:30</span>
      <a href="tel:{S['tel']}">{S['tel_display']}</a>
      <span class="h3d__scroll">Scorri <i></i></span>
    </div>
  </div>
</section>'''

    # ─────────────────────────────────────────────────── 2. NASTRO TRATTAMENTI
    out += f'''
<section class="nastro" aria-labelledby="nastro-t">
  <div class="nastro__head wrap">
    <p class="kicker">Trattamenti</p>
    <h2 id="nastro-t" class="mega-t">10 discipline,<br>un indirizzo.</h2>
  </div>
  <div class="nastro__track">{_nastro()}</div>
</section>'''

    # ─────────────────────────────────────────────────────────── 3. NUMERI
    numeri = [("4.000+", "impianti inseriti dal 1999"),
              ("99,8%", "il successo in implantologia dichiarato dallo studio"),
              ("110 €", "la prima visita, con il preventivo scritto"),
              ("20:30", "l'orario di chiusura, dal lunedì al sabato")]
    righe = "".join(f'<li class="numeri__r"><span class="numeri__n">{n}</span><span class="numeri__l">{l}</span></li>'
                    for n, l in numeri)
    out += f'''
<section class="numeri" aria-label="Lo studio in numeri">
  <ol class="numeri__list">{righe}</ol>
</section>'''

    # ─────────────────────────────────────────────────────── 4. PREVENTIVO
    voci = [("Prima visita e piano di cura", "110,00"), ("Igiene orale professionale", "100,00"),
            ("Otturazione media", "130,00"), ("Devitalizzazione, 1 canale", "160,00"),
            ("Impianto", "770,00"), ("Corona in zirconia", "770,00")]
    righe = "".join(f'<li class="scontrino__r"><span>{n}</span><b>{p} €</b></li>' for n, p in voci)
    out += f'''
<section class="prezzi-h" aria-labelledby="prezzi-t">
  <div class="wrap prezzi-h__grid">
    <div class="prezzi-h__txt">
      <p class="kicker">Prezzi</p>
      <h2 id="prezzi-t" class="mega-t">Il tariffario<br>è pubblico.</h2>
      <p class="prezzi-h__lead">Trentasei prestazioni con il loro prezzo. Dopo la prima visita ricevi un
      preventivo scritto, voce per voce. Fino a 5.000 € si rateizza a tasso zero.</p>
      <a class="btn btn--lg" href="prezzi.html">Tutto il tariffario {ico('freccia')}</a>
    </div>
    <div class="scontrino">
      <div class="scontrino__carta">
        <div class="scontrino__top"><span>Piccardo</span><span>Tariffario · estratto</span></div>
        <ol>{righe}</ol>
        <div class="scontrino__fine"><span>Prezzi in euro, IVA esente</span><span>36 voci</span></div>
      </div>
    </div>
  </div>
</section>'''

    # ───────────────────────────────────────────────────────── 5. SEDAZIONE
    out += f'''
<section class="sed" aria-labelledby="sed-t">
  <div class="wrap sed__grid">
    <div>
      <p class="kicker">Paura del dentista</p>
      <h2 id="sed-t" class="mega-t">Le cure si possono fare in sedazione.</h2>
      <ul class="sed__list">
        <li><b>Inalatoria</b><span>Ossigeno e protossido d'azoto, da una mascherina sul naso. Per adulti e bambini.</span></li>
        <li><b>Per bocca</b><span>Una benzodiazepina prima della seduta, per le procedure brevi.</span></li>
        <li><b>Endovenosa</b><span>Per gli interventi impegnativi, con il monitoraggio dei parametri vitali.</span></li>
      </ul>
      <a class="lnk" href="trattamenti/paura-del-dentista.html">Come funziona la sedazione {ico('freccia')}</a>
    </div>
    <div>{video(0, "M9EAyvsn49o", grande=True)}</div>
  </div>
</section>'''

    # ─────────────────────────────────────────────────────────── 6. ÉQUIPE
    persone = "".join(f'''<a class="eq__p" href="team.html">
  <span class="eq__img"><img src="assets/img/team/{m['slug']}.webp" alt="{m['nome']}" loading="lazy" width="720" height="900"></span>
  <span class="eq__nome">{m['nome']}</span><span class="eq__ruolo">{m['ruolo'].split(' · ')[0]}</span>
</a>''' for m in TEAM[:7])
    out += f'''
<section class="eq" aria-labelledby="eq-t">
  <div class="wrap">
    <div class="eq__head">
      <p class="kicker">L'équipe</p>
      <h2 id="eq-t" class="mega-t">5 odontoiatri,<br>2 igienisti.</h2>
    </div>
    <div class="eq__grid">{persone}</div>
    <a class="lnk" href="team.html">I curriculum completi {ico('freccia')}</a>
  </div>
</section>'''

    # ─────────────────────────────────────────────────────── 7. RECENSIONI
    brevi = [r for r in RECENSIONI if len(r["testo"]) < 230][:8]
    q = "".join(f'<figure class="rq"><blockquote class="rev__q">«{r["testo"]}»</blockquote><figcaption>{r["nome"]} · Google</figcaption></figure>'
                for r in brevi)
    out += f'''
<section class="rec" aria-labelledby="rec-t">
  <div class="wrap rec__head">
    <p class="kicker">Recensioni</p>
    <h2 id="rec-t" class="mega-t"><span class="rec__voto">{S['voto']}</span> su {S['n_recensioni']} recensioni Google.</h2>
  </div>
  <div class="rec__marquee"><div class="rec__track">{q}<div class="rec__dup" aria-hidden="true">{q}</div></div></div>
  <div class="wrap"><a class="lnk" href="recensioni.html">Tutte le recensioni {ico('freccia')}</a></div>
</section>'''

    out += blocco_convenzioni()
    out += mappa(0)

    # ─────────────────────────────────────────────────────────── 8. PRENOTA
    out += f'''
<section class="finale" aria-labelledby="fin-t">
  <div class="wrap">
    <p class="kicker">Prima visita · 110 €</p>
    <h2 id="fin-t" class="finale__t">Prenota.</h2>
    <div class="finale__azioni">
      <a class="finale__btn" href="{S['booking']}" target="_blank" rel="noopener" data-magnete>Online, a qualunque ora {ico('freccia')}</a>
      <a class="finale__btn finale__btn--2" href="tel:{S['tel']}" data-magnete>{S['tel_display']}</a>
      <a class="finale__btn finale__btn--2" href="{wa_link()}" target="_blank" rel="noopener" data-magnete>WhatsApp</a>
    </div>
  </div>
</section>'''

    out += '</main>'
    out += footer(0)
    out = out.replace('</body>', '''<script src="assets/js/vendor/gsap.min.js" defer></script>
<script src="assets/js/vendor/ScrollTrigger.min.js" defer></script>
<script src="assets/js/vendor/lenis.min.js" defer></script>
<script type="importmap">{"imports":{"three":"./assets/js/vendor/three.module.min.js"}}</script>
<script type="module" src="assets/js/home.js"></script>
</body>''', 1)
    return out
