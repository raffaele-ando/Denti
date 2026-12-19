# -*- coding: utf-8 -*-
"""Homepage, costruita come una pagina prodotto.

1. L'impianto in 3D (site/assets/js/impianto3d.js): vite in titanio,
   moncone, corona in zirconia. Scorrendo ruota, si scompone con le
   didascalie, poi la camera entra nella filettatura.
2. Una griglia a blocchi con i fatti dello studio.
3. I trattamenti in un elenco tipografico, con l'immagine che segue il cursore.
4. Équipe, recensioni, convenzioni, mappa, prenotazione.

Senza JavaScript o WebGL ogni sezione resta leggibile.
"""

from content import STUDIO as S, RECENSIONI, TEAM
from trattamenti import TRATTAMENTI
from ui import ico, stelle
from shell import head, header, footer, wa_link
from componenti import mappa, blocco_convenzioni

ORDINE = ["implantologia", "invisalign-ortodonzia", "paura-del-dentista", "estetica-del-sorriso",
          "protesi-e-corone", "chirurgia-orale", "igiene-e-prevenzione", "cure-conservative",
          "bambini", "urgenze"]


def _prezzo(t):
    p = t["prezzi"][0] if t.get("prezzi") else None
    if not p:
        return ""
    v = p[1].replace(",00", "")
    if "/" in v:
        return v.replace(" /", " € /") if "€" not in v else v
    return v if "€" in v else v + " €"


def render():
    out = head(
        0,
        "Dentista a Genova centro: implantologia, Invisalign, sedazione | Studio Piccardo",
        "Studio odontoiatrico in Via Maragliano 5, Genova. Oltre 4.000 impianti dal 1999, laboratorio odontotecnico e TAC 3D in sede, sedazione cosciente, tariffario pubblico.",
        "",
    )
    out = out.replace('<body class="">', '<body class="pagina-home">', 1)
    out = out.replace('</head>', '<link rel="preload" href="assets/hdri/studio_small_09_1k.hdr" as="fetch" crossorigin>\n'
                                  '<link rel="stylesheet" href="assets/css/home.css">\n</head>', 1)
    out += header(0, "home")
    out += '<main id="main" class="home">'

    # ─────────────────────────────────────────────────────── 1. L'IMPIANTO
    out += f'''
<section class="imp" aria-labelledby="imp-t">
  <div class="imp__stage">
    <div class="imp__head">
      <p class="imp__eyebrow">Implantologia · Studio Piccardo, Genova</p>
      <h1 id="imp-t" class="imp__t">Titanio, zirconia<br>e 4.000 impianti<br>dal 1999.</h1>
      <p class="imp__sub">La TAC si fa in studio, l'impianto si progetta su quelle immagini e la corona
      si fresa nel laboratorio odontotecnico dello studio.</p>
      <div class="imp__cta">
        <a class="pill-btn" href="{S['booking']}" target="_blank" rel="noopener">Prenota la prima visita</a>
        <a class="pill-btn pill-btn--link" href="trattamenti/implantologia.html">Come funziona {ico('freccia')}</a>
      </div>
    </div>
    <div class="imp__scena">
      <img class="imp__poster" src="assets/img/impianto.webp" alt="Un impianto dentale: vite in titanio, moncone e corona in zirconia" width="1200" height="1320" fetchpriority="high">
      <canvas class="imp__canvas" aria-hidden="true"></canvas>
      <div class="imp__labels" aria-hidden="true">
        <span class="imp__lbl" data-parte="corona"><i></i><span><b>Corona in zirconia</b>fresata nel laboratorio dello studio</span></span>
        <span class="imp__lbl imp__lbl--sx" data-parte="moncone"><i></i><span><b>Moncone</b>unisce la corona alla vite</span></span>
        <span class="imp__lbl" data-parte="vite"><i></i><span><b>Vite in titanio</b>l'osso le cresce attorno</span></span>
      </div>
    </div>
    <p class="imp__scroll" aria-hidden="true">Scorri per scomporlo</p>
    <div class="imp__macro">
      <p class="imp__big">4.000<span>+</span></p>
      <p class="imp__macro-t">impianti inseriti dal 1999.<br>Successo dichiarato dallo studio: 99,8%.</p>
    </div>
  </div>
</section>'''

    # ────────────────────────────────────────────────────────── 2. BLOCCHI
    voci = "".join(f'<li><span>{n}</span><i></i><b>{p} €</b></li>' for n, p in [
        ("Prima visita e piano di cura", "110"), ("Igiene orale professionale", "100"),
        ("Otturazione media", "130"), ("Impianto", "770"), ("Corona in zirconia", "770")])
    out += f'''
<section class="bento" aria-labelledby="bento-t">
  <div class="wrap">
    <h2 id="bento-t" class="sez-t">Diagnosi, cure e laboratorio.<br><span class="g">Nello stesso indirizzo, in Via Maragliano 5.</span></h2>
    <div class="bento__grid">
      <article class="b b--foto b--a">
        <img src="assets/img/studio/sala-raggi-ampia.webp" alt="La sala raggi dello studio con la TAC Cone Beam" loading="lazy" width="720" height="362">
        <div><p class="b__k">Sala raggi</p><h3>TAC 3D in studio.</h3><p>Panoramiche, teleradiografie e TAC Cone Beam, tutte digitali.</p></div>
      </article>
      <article class="b b--num b--b">
        <p class="b__k">Prima visita</p><p class="b__n">110<span> €</span></p><p>Visita, diagnosi e preventivo scritto.</p>
      </article>
      <article class="b b--scuro b--c">
        <p class="b__k">Orari</p><p class="b__n">20:30</p><p>Dal lunedì al sabato, dalle 8:00.</p>
      </article>
      <article class="b b--foto b--d">
        <img src="assets/img/studio/laboratorio.webp" alt="Il banco del laboratorio odontotecnico dello studio" loading="lazy" width="454" height="303">
        <div><p class="b__k">Laboratorio</p><h3>Corone e protesi fatte qui.</h3></div>
      </article>
      <article class="b b--num b--e">
        <p class="b__k">Recensioni Google</p><p class="b__n">{S['voto']}</p><div class="b__stelle">{stelle()}</div><p>{S['n_recensioni']} recensioni.</p>
      </article>
      <article class="b b--foto b--f">
        <img src="assets/img/studio/sedazione.webp" alt="L'apparecchio per la sedazione cosciente inalatoria, con le bombole" loading="lazy" width="438" height="540">
        <div><p class="b__k">Sedazione cosciente</p><h3>Inalatoria, per bocca o endovenosa.</h3>
        <a class="b__l" href="trattamenti/paura-del-dentista.html">Come funziona {ico('freccia')}</a></div>
      </article>
      <article class="b b--num b--g">
        <p class="b__k">Finanziamento</p><p class="b__n">0<span>%</span></p><p>Tasso zero fino a 5.000 €, da 12 a 36 rate.</p>
      </article>
      <article class="b b--h">
        <div><p class="b__k">Tariffario</p><h3>36 prestazioni con il prezzo pubblicato.</h3>
        <a class="b__l" href="prezzi.html">Apri il tariffario {ico('freccia')}</a></div>
        <ul class="b__prezzi">{voci}</ul>
      </article>
    </div>
  </div>
</section>'''

    # ────────────────────────────────────────────────────── 3. TRATTAMENTI
    by = {t["slug"]: t for t in TRATTAMENTI}
    righe = "".join(f'''<li><a class="lista__r" href="trattamenti/{s}.html" data-img="assets/img/foto/{s}-560.webp">
  <span class="lista__n">{i + 1:02d}</span><span class="lista__nome">{by[s]['nav']}</span><span class="lista__p">{_prezzo(by[s])}</span>
</a></li>''' for i, s in enumerate(ORDINE))
    out += f'''
<section class="lista" aria-labelledby="lista-t">
  <div class="wrap">
    <h2 id="lista-t" class="sez-t">I trattamenti.</h2>
    <ol class="lista__ol">{righe}</ol>
  </div>
  <div class="lista__img" aria-hidden="true"><img alt=""></div>
</section>'''

    # ─────────────────────────────────────────────────────────── 4. ÉQUIPE
    persone = "".join(f'''<a class="eq__p" href="team.html">
  <span class="eq__img"><img src="assets/img/team/{m['slug']}.webp" alt="{m['nome']}" loading="lazy" width="720" height="900"></span>
  <span class="eq__nome">{m['nome']}</span><span class="eq__ruolo">{m['ruolo'].split(' · ')[0]}</span>
</a>''' for m in TEAM[:7])
    out += f'''
<section class="eq" aria-labelledby="eq-t">
  <div class="wrap">
    <h2 id="eq-t" class="sez-t">5 odontoiatri, 2 igienisti.<br><span class="g">Ognuno con la sua disciplina.</span></h2>
    <div class="eq__grid">{persone}</div>
  </div>
</section>'''

    # ─────────────────────────────────────────────────────── 5. RECENSIONI
    brevi = [r for r in RECENSIONI if len(r["testo"]) < 230][:8]
    q = "".join(f'<figure class="rq"><blockquote class="rev__q">«{r["testo"]}»</blockquote><figcaption>{r["nome"]} · Google</figcaption></figure>'
                for r in brevi)
    out += f'''
<section class="rec" aria-labelledby="rec-t">
  <div class="wrap"><h2 id="rec-t" class="sez-t">{S['voto']} su {S['n_recensioni']} recensioni.<br><span class="g">Alcune, così come sono state scritte.</span></h2></div>
  <div class="rec__marquee"><div class="rec__track">{q}<div class="rec__dup" aria-hidden="true">{q}</div></div></div>
</section>'''

    out += blocco_convenzioni()
    out += mappa(0)

    # ─────────────────────────────────────────────────────────── 6. PRENOTA
    out += f'''
<section class="finale" aria-labelledby="fin-t">
  <div class="wrap">
    <h2 id="fin-t" class="finale__t">La prima visita<br>costa 110 €.</h2>
    <div class="finale__azioni">
      <a class="pill-btn pill-btn--xl" href="{S['booking']}" target="_blank" rel="noopener" data-magnete>Prenota online</a>
      <a class="pill-btn pill-btn--xl pill-btn--line" href="tel:{S['tel']}" data-magnete>{S['tel_display']}</a>
      <a class="pill-btn pill-btn--xl pill-btn--line" href="{wa_link()}" target="_blank" rel="noopener" data-magnete>WhatsApp</a>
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
