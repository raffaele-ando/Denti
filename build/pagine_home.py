# -*- coding: utf-8 -*-
"""Homepage."""

from content import STUDIO as S, RECENSIONI, TEMI_RECENSIONI, TEAM, CONVENZIONI
from trattamenti import TRATT_BY_SLUG
from ui import ico, stelle
from shell import (head, header, footer, cta_finale, media_slot, rating_badge,
                   rel, wa_link, video)
from componenti import (blocco_recensioni, striscia_team, prima_dopo,
                        blocco_convenzioni, mappa, tcard)


def _pilastro(media, titolo, testo, link, label):
    """Scheda con un'immagine che mostra la cosa di cui il testo parla."""
    return f'''<article class="feat" data-reveal>
  <div class="feat__media">{media}</div>
  <div class="feat__body">
    <h3>{titolo}</h3>
    <p>{testo}</p>
    <a class="link-arrow" href="{link}">{label} {ico('freccia')}</a>
  </div>
</article>'''


def _tcard(slug, depth=0):
    return tcard(TRATT_BY_SLUG[slug], depth)


INTENZIONI = [
    ("Ho paura", ["paura-del-dentista", "igiene-e-prevenzione", "bambini"]),
    ("Mi manca un dente", ["implantologia", "protesi-e-corone", "chirurgia-orale"]),
    ("Voglio un sorriso migliore", ["invisalign-ortodonzia", "estetica-del-sorriso", "protesi-e-corone"]),
    ("Ho un dolore adesso", ["urgenze", "cure-conservative", "chirurgia-orale"]),
    ("Prevenzione e famiglia", ["igiene-e-prevenzione", "bambini", "cure-conservative"]),
]


def render():
    r = ""
    out = head(
        0,
        "Dentista a Genova centro: implantologia, Invisalign, sedazione | Studio Piccardo",
        "Studio odontoiatrico in Via Maragliano 5, Genova. Implantologia, ortodonzia invisibile e cure con sedazione cosciente. Tariffario pubblico, 310 recensioni Google. Lun–sab 8:00–20:30.",
        "",
    )
    out += header(0, "home")
    out += '<main id="main">'

    # ───────────────────────────────────────────────────────────── HERO
    out += f'''
<section class="hero">
  <div class="aura aura--1"></div><div class="aura aura--2"></div>
  <div class="wrap hero__grid">
    <div>
      <div data-reveal>{rating_badge(0)}</div>
      <h1 class="display hero__title" data-reveal style="--d:80ms">
        Uno studio dentistico<br>a Genova, con il <span class="accent-i">laboratorio</span><br>e la sala raggi in sede.
      </h1>
      <p class="lead mt-6" data-reveal style="--d:160ms">
        Cinque odontoiatri e due igienisti dentali per implantologia, ortodonzia
        e Invisalign, chirurgia orale, protesi, conservativa, igiene e cure per i bambini.
        Le cure si possono fare anche in sedazione cosciente.
      </p>
      <div class="hero__cta" data-reveal style="--d:240ms">
        <a class="btn btn--lg" href="{S['booking']}" target="_blank" rel="noopener">{ico('calendario')} Prenota la prima visita</a>
        <a class="btn btn--lg btn--ghost" href="prezzi.html">Guarda il tariffario</a>
      </div>
      <div class="hero__meta" data-reveal style="--d:320ms">
        <span>{ico('pin')} {S['via']}, {S['citta']} centro</span>
        <span>{ico('orologio')} <span class="badge-live" data-open-now></span></span>
        <span>{ico('auto')} 3 posti auto gratuiti</span>
      </div>
    </div>

    <div class="portrait-card" data-reveal="scale" style="--d:200ms">
      <div class="portrait-card__frame">
        <img src="assets/img/team/uberto-piccardo.webp" width="720" height="901"
             alt="Ritratto del dottor Uberto Piccardo, direttore sanitario dello studio" fetchpriority="high">
        <span class="portrait-card__tag">Dott. Uberto Piccardo · Direttore Sanitario</span>
      </div>
      <div class="price-card">
        <div class="price-card__top">
          <span class="price-card__label">Prima visita<br>e preventivo</span>
          <span class="price-card__val">110 €</span>
        </div>
        <ul>
          <li>{ico('check')} Visita e diagnosi</li>
          <li>{ico('check')} Piano di cura scritto</li>
          <li>{ico('check')} Preventivo con le voci del tariffario</li>
        </ul>
      </div>
    </div>
  </div>
</section>'''

    # ─────────────────────────────────────────────────────── BARRA NUMERI
    numeri = [
        ("4000", "+", "impianti osteointegrati inseriti dal 1999", False),
        ("99.8", "%", "la percentuale di successo in implantologia dichiarata dallo studio", False),
        ("1997", "", "l'anno della laurea in Odontoiatria del Dott. Piccardo", True),
        ("36", "", "prestazioni con il prezzo pubblicato", False),
    ]
    celle = "".join(
        '''<div class="stat-bar__item" data-reveal style="--d:{d}ms">
        <div class="stat-n"><span data-count="{n}"{pl}>{n0}</span><span class="stat-suffix">{p}</span></div>
        <p class="stat-bar__lbl">{l}</p></div>'''.format(
            d=i * 70, n=n, p=p, l=l, pl=" data-plain" if plain else "",
            # Il numero finale è già nell'HTML: senza JavaScript, o prima che
            # il contatore parta, si legge la cifra giusta e non uno zero.
            n0=n.replace(".", ",") if plain or "." in n else f"{int(n):,}".replace(",", "."))
        for i, (n, p, l, plain) in enumerate(numeri)
    )
    out += f'<section class="stat-bar"><div class="wrap"><div class="stat-bar__grid">{celle}</div></div></section>'

    # ───────────────────────────────────────────── SELETTORE PER INTENZIONE
    tabs = "".join(
        f'<button class="intent__tab" role="tab" id="tab-{i}" aria-controls="pan-{i}" '
        f'aria-selected="{"true" if i==0 else "false"}">{nome}</button>'
        for i, (nome, _) in enumerate(INTENZIONI)
    )
    pannelli = ""
    for i, (nome, slugs) in enumerate(INTENZIONI):
        cards = "".join(_tcard(s) for s in slugs)
        pannelli += (f'<div class="intent__panel grid g3" role="tabpanel" id="pan-{i}" '
                     f'aria-labelledby="tab-{i}"{"" if i==0 else " hidden"}>{cards}</div>')
    out += f'''
<section class="section">
  <div class="wrap">
    <div class="section-head" data-reveal>
      <span class="eyebrow">Trattamenti</span>
      <h2 class="mt-4">Cosa ti porta qui?</h2>
    </div>
    <div class="intent" data-tabs data-reveal>
      <div class="intent__tabs" role="tablist" aria-label="Scegli il motivo della visita">{tabs}</div>
      {pannelli}
    </div>
    <div class="mt-8 center"><a class="btn btn--ghost" href="trattamenti.html">Tutti i trattamenti {ico('freccia')}</a></div>
  </div>
</section>'''

    # ───────────────────────────────────────────────────────── I PILASTRI
    estratto = "".join(
        f'<div class="feat__row"><span>{n}</span><b>{v} €</b></div>'
        for n, v in [("Prima visita e piano di cura", "110"), ("Igiene orale professionale", "100"),
                     ("Otturazione media", "130"), ("Impianto dentale", "770")])
    pilastri = (
        _pilastro(
            '<img src="assets/img/studio/sedazione.webp" width="438" height="540" loading="lazy" '
            'alt="L\'apparecchio per la sedazione cosciente inalatoria dello studio, con le bombole di ossigeno e protossido">',
            "Le cure si possono fare in sedazione",
            "Inalatoria, endovenosa o con la comunicazione ipnotica. Il Dott. Piccardo ha un master "
            "di secondo livello in sedazione ed emergenze all&rsquo;Università di Padova.",
            "trattamenti/paura-del-dentista.html", "Come funziona la sedazione")
        + _pilastro(
            f'<div class="feat__tariffa" aria-hidden="true">{estratto}<div class="feat__more">e altre 32 voci</div></div>',
            "Trentasei prestazioni con il prezzo pubblicato",
            "Dopo la prima visita il piano di cura arriva scritto, voce per voce. Fino a 5.000 euro "
            "si rateizza a tasso zero.",
            "prezzi.html", "Apri il tariffario")
        + _pilastro(
            '<img src="assets/img/studio/sala-raggi-ampia.webp" width="720" height="362" loading="lazy" '
            'alt="La sala raggi dello studio con la TAC Cone Beam e l\'ortopantomografo">',
            "TAC e laboratorio nello stesso studio",
            "La TAC tridimensionale si fa in sede, e le corone in zirconia si fresano nel laboratorio "
            "odontotecnico interno.",
            "studio.html", "Com&rsquo;è fatto lo studio")
    )
    out += f'''
<section class="section bg-paper2">
  <div class="wrap">
    <div class="section-head" data-reveal>
      <span class="eyebrow">Lo studio</span>
      <h2 class="mt-4">Come si lavora in Via Maragliano</h2>
    </div>
    <div class="feats" data-stagger="90">{pilastri}</div>
  </div>
</section>'''

    # ────────────────────────────────────────────────────── BLOCCO PAURA
    out += f'''
<section class="section bg-dark">
  <div class="wrap split">
    <div data-reveal="left">
      {video(0, "M9EAyvsn49o", grande=True)}
    </div>
    <div data-reveal="right">
      <span class="eyebrow">Paura del dentista</span>
      <h2 class="mt-4">Le cure si possono fare in sedazione cosciente</h2>
      <p class="lead mt-6">Durante la sedazione cosciente resti sveglio e collabori, con l'ansia
      sotto controllo. Quale tecnica usare si decide con il Dott. Piccardo, in base alla cura da fare
      e alla tua storia clinica.</p>
      <ul class="ticks mt-8">
        <li>{ico('check')}<span>Inalatoria: una miscela di ossigeno e protossido d'azoto, respirata da
        una mascherina appoggiata sul naso. È adatta alla maggior parte degli adulti e dei bambini.</span></li>
        <li>{ico('check')}<span>Ansiolisi per bocca: una benzodiazepina presa prima della seduta, per
        le procedure brevi.</span></li>
        <li>{ico('check')}<span>Endovenosa: per gli interventi più impegnativi, con il monitoraggio dei
        parametri vitali. Serve un accompagnatore.</span></li>
      </ul>
      <div class="mt-8"><a class="btn" href="trattamenti/paura-del-dentista.html">{ico('calma')} Come funziona la sedazione</a></div>
      <figure class="quote-band mt-12">
        <p class="pull pull--i">«Ero terrorizzata al solo pensiero di andare dal dentista.
        Lui mi ha fatto passare completamente la paura, mai sentito dolore.»</p>
        <figcaption class="pull-cite">Chicca Grisaffi, recensione pubblica su Google</figcaption>
      </figure>
    </div>
  </div>
</section>'''

    # ────────────────────────────────────────────────────────── PRIMA/DOPO
    out += prima_dopo(0)

    # ──────────────────────────────────────────────────────── TEAM STRIP
    out += striscia_team(0)

    # ───────────────────────────────────────────────────────── RECENSIONI
    out += blocco_recensioni(
        0, limite=6,
        titolo="310 recensioni su Google",
        occhiello="Recensioni")

    # ──────────────────────────────────────────────────────── CONVENZIONI
    out += blocco_convenzioni()

    # ────────────────────────────────────────────────────────── DOVE SIAMO
    out += mappa(0)

    out += cta_finale(0)
    out += '</main>'
    out += footer(0)
    return out
