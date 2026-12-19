# -*- coding: utf-8 -*-
"""Pagine interne: trattamenti, hub, studio, team, prezzi, recensioni, contatti."""

from content import (STUDIO as S, TARIFFARIO, CONVENZIONI, TEAM, TEAM_BY_SLUG,
                     RECENSIONI, TEMI_RECENSIONI)
from trattamenti import TRATTAMENTI, TRATT_BY_SLUG
from ui import ico, diagramma, stelle, barre_temi
from shell import (head, header, footer, cta_finale, media_slot, breadcrumb,
                   rel, wa_link, orari_lista, rating_badge, foto, video)
from componenti import (blocco_recensioni, blocco_convenzioni, mappa,
                        form_preventivo, scheda_membro, drawer_persona,
                        prima_dopo, tcard)


# Fotografie di repertorio della hero (build/foto_stock.py): testo alternativo
# e didascalia. La didascalia dice che cosa si vede, e non lascia intendere
# che l'oggetto o la stanza siano dello studio.
HERO_FOTO = {
    "paura-del-dentista": ("Poltrona odontoiatrica vuota accanto a una finestra, luce del giorno",
                           "Fotografia di repertorio."),
    "implantologia": ("Mano con guanto che tiene un impianto in titanio con la corona avvitata sopra",
                      "Un impianto con la sua corona. Fotografia di repertorio."),
    "invisalign-ortodonzia": ("Allineatore trasparente appoggiato sulle mani di un clinico",
                              "Un allineatore trasparente. Fotografia di repertorio."),
    "estetica-del-sorriso": ("Scala colori per ceramica dentale, con le sigle delle tinte",
                             "La scala colori con cui si sceglie la tinta. Fotografia di repertorio."),
    "protesi-e-corone": ("Mani di un odontotecnico che stratificano la ceramica su una corona con un pennello",
                         "Stratificazione della ceramica su una corona. Fotografia di repertorio."),
    "cure-conservative": ("Specchietto e sonda odontoiatrica su fondo chiaro",
                          "Specchietto e sonda. Fotografia di repertorio."),
    "chirurgia-orale": ("Strumenti chirurgici sterili disposti su un vassoio e su un telo",
                        "Uno strumentario chirurgico. Fotografia di repertorio."),
    "igiene-e-prevenzione": ("Spazzolini in fila su un piano di marmo chiaro",
                             "Fotografia di repertorio."),
    "bambini": ("Spazzolini per bambini in colori pastello, con palline colorate",
                "Fotografia di repertorio."),
    "urgenze": ("Mano con guanto che orienta la lampada di un riunito",
                "Fotografia di repertorio."),
}


# Un video dello studio per ciascun trattamento, dove esiste (build/video.py).
VIDEO_TRATT = {
    "paura-del-dentista": "6IY12oWzoFI", "implantologia": "E4OJmZhOll8",
    "invisalign-ortodonzia": "j6FthrMnQho", "estetica-del-sorriso": "o0LtoWjgxyo",
    "protesi-e-corone": "EBKEXe6bLp8", "cure-conservative": "WlLaTdyVj3w",
    "chirurgia-orale": "I5IIqaLtkd4", "igiene-e-prevenzione": "wP_aYQtVPYM",
    "bambini": "vuXhQMA6HXM",
}


# ══════════════════════════════════════════════════ PAGINA TRATTAMENTO
def trattamento(t):
    d = 1
    r = rel(d)
    slug = t["slug"]

    faq_schema = {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer",
                                           "text": a.replace("<b>", "").replace("</b>", "")}}
                       for q, a in t["faq"]],
    }
    bc_schema = {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": S["sito"] + "/"},
            {"@type": "ListItem", "position": 2, "name": "Trattamenti", "item": S["sito"] + "/trattamenti.html"},
            {"@type": "ListItem", "position": 3, "name": t["nav"]},
        ],
    }

    out = head(d, t["meta_title"], t["meta_desc"], f"trattamenti/{slug}.html",
               [faq_schema, bc_schema], tema_scuro=(t["gruppo"] == "Ho paura"))
    out += header(d, "trattamenti")
    out += '<main id="main">'

    # ── hero: fotografia di repertorio (oggetti e mani, mai finti pazienti)
    alt, cap = HERO_FOTO[slug]
    media = f'''<figure class="herofoto" data-reveal="scale" style="--d:140ms">
      <img src="{r}assets/img/foto/{slug}.webp" srcset="{r}assets/img/foto/{slug}-560.webp 560w, {r}assets/img/foto/{slug}.webp 960w"
           sizes="(min-width: 900px) 34vw, 92vw" width="960" height="1200" alt="{alt}" fetchpriority="high">
      <figcaption>{cap}</figcaption>
    </figure>'''
    variante = {"Ho paura": "paura", "Voglio un sorriso migliore": "valore",
                "Mi manca un dente": "valore"}.get(t["gruppo"], "cura")
    kf = "".join(
        f'<div class="keyfact"><dt>{a}</dt><dd>{b}{f"<small>{c}</small>" if c else ""}</dd></div>'
        for a, b, c in t["keyfacts"]
    )
    out += f'''
<section class="pagehero pagehero--{variante} pagehero--tratt">
  <div class="wrap hero__grid">
    <div>
      {breadcrumb(d, [("Trattamenti", "trattamenti.html"), (t["nav"], None)])}
      <span class="famiglia" data-reveal><span class="ico">{ico(t['icona'])}</span>{t['gruppo']}</span>
      <h1 class="mt-6" data-reveal style="--d:60ms">{t['h1']}</h1>
      <p class="lead mt-6" data-reveal style="--d:120ms">{t['lead']}</p>
      <div class="hero__cta" data-reveal style="--d:180ms">
        <a class="btn btn--lg" href="{S['booking']}" target="_blank" rel="noopener">{ico('calendario')} Prenota una valutazione</a>
        <a class="btn btn--lg btn--ghost" href="#prezzo">Vedi il prezzo</a>
      </div>
    </div>
    {media}
  </div>
  <div class="wrap"><dl class="keyfacts mt-12" data-reveal>{kf}</dl></div>
</section>'''

    # ── testo introduttivo, con il riepilogo a lato
    m = TEAM_BY_SLUG[t["clinico"]]
    blocchi = "".join(f'<h3>{tit}</h3><p>{txt}</p>' for tit, txt in t["intro"])
    p0 = t["prezzi"][0] if t.get("prezzi") else None
    prezzo_aside = (f'<div class="aside-card__price"><span>{p0[0]}</span><b>{p0[1]} €</b></div>'
                    if p0 else "")
    out += f'''
<section class="section">
  <div class="wrap intro-grid">
    <div class="prose" data-reveal>{blocchi}</div>
    <aside class="aside-card" data-reveal="right" aria-label="Riepilogo">
      <a class="aside-card__who" href="{r}team.html">
        <img src="{r}assets/img/team/{m['slug']}.webp" width="96" height="120" alt="" loading="lazy">
        <span><small>Se ne occupa</small><b>{m['nome']}</b><span>{m['ruolo']}</span></span>
      </a>
      {prezzo_aside}
      <a class="btn btn--block" href="{S['booking']}" target="_blank" rel="noopener">{ico('calendario')} Prenota</a>
      <a class="aside-card__tel" href="tel:{S['tel']}">{ico('telefono')} {S['tel_display']}</a>
    </aside>
  </div>
</section>'''

    # ── fotografia documentaria, dove l'archivio dello studio ne ha una
    if t.get("foto_doc"):
        fd = t["foto_doc"]
        out += f'''
<section class="section-sm">
  <div class="wrap split" style="align-items:center">
    <div data-reveal="left">{foto(1, fd["file"], fd["alt"], fd["didascalia"], fd["w"], fd["h"])}</div>
    <div data-reveal="right">
      <span class="eyebrow">{fd["occhiello"]}</span>
      <h2 class="mt-4">{fd["titolo"]}</h2>
      <p class="lead mt-6">{fd["testo"]}</p>
    </div>
  </div>
</section>'''

    # ── diagramma
    if t.get("diagramma"):
        passi = "".join(f'<div class="step"><div><h4>{a}</h4><p>{b}</p></div></div>' for a, b in t["steps"])
        out += f'''
<section class="section sec--1 bg-paper2">
  <div class="wrap">
    <div class="section-head" data-reveal>
      <span class="eyebrow">Come funziona</span>
      <h2 class="mt-4">{t['diagramma_titolo']}</h2>
      <p class="lead">{t['diagramma_sub']}</p>
    </div>
    <div data-reveal class="mb-8" style="background:var(--paper);border:1px solid var(--line-soft);border-radius:var(--r-lg);padding:clamp(1rem,3vw,2rem)">
      {diagramma(t['diagramma'])}
    </div>
    <div class="steps steps--row" data-reveal>{passi}</div>
  </div>
</section>'''
    elif t["steps"]:
        passi = "".join(f'<div class="step"><div><h4>{a}</h4><p>{b}</p></div></div>' for a, b in t["steps"])
        out += f'<section class="section bg-paper2"><div class="wrap"><div class="steps steps--row" data-reveal>{passi}</div></div></section>'

    # ── video dello studio
    if slug in VIDEO_TRATT:
        out += f'''
<section class="section-sm">
  <div class="wrap" style="max-width:52rem">
    <span class="eyebrow" data-reveal>Video</span>
    <div class="mt-6">{video(d, VIDEO_TRATT[slug], grande=True)}</div>
  </div>
</section>'''

    # ── fa per te?
    si = "".join(f'<li>{x}</li>' for x in t["fit_yes"])
    no = "".join(f'<li>{x}</li>' for x in t["fit_no"])
    out += f'''
<section class="section">
  <div class="wrap">
    <div class="section-head" data-reveal>
      <span class="eyebrow">Indicazioni</span>
      <h2 class="mt-4">{t['fit_titolo']}</h2>
    </div>
    <div class="fit" data-reveal>
      <div class="fit__col fit__col--yes"><h4>{ico('check')}{t['fit_yes_t']}</h4><ul>{si}</ul></div>
      <div class="fit__col fit__col--no"><h4>{ico('info')}{t['fit_no_t']}</h4><ul>{no}</ul></div>
    </div>
  </div>
</section>'''

    # ── caso clinico
    if t.get("caso"):
        out += prima_dopo(d, caso=t["caso"])

    # ── prove
    prove = "".join(
        f'''<article class="card" data-reveal>
        <div class="icon-box {'icon-box--accent' if i==0 else ''}">{ico(ic)}</div>
        <h3 class="mt-6">{tit}</h3><p class="mt-2">{txt}</p></article>'''
        for i, (ic, tit, txt) in enumerate(t["proofs"])
    )
    out += f'''
<section class="section bg-tint">
  <div class="wrap">
    <div class="section-head" data-reveal>
      <span class="eyebrow">In studio</span>
      <h2 class="mt-4">{t.get('prove_h2', 'Come è organizzato questo trattamento')}</h2>
    </div>
    <div class="grid g3" data-stagger="90">{prove}</div>
  </div>
</section>'''

    # ── il clinico
    cv = "".join(f'<div class="cv-item"><time>{a}</time><span>{b}</span></div>' for a, b in m["cv"][:6])
    out += f'''
<section class="section">
  <div class="wrap split">
    <div data-reveal="left" style="max-width:26rem">
      <div class="portrait-card__frame" style="border-radius:var(--r-lg)">
        <img src="{r}assets/img/team/{m['slug']}.webp" width="720" height="900" loading="lazy"
             alt="{m['nome']}, {m['ruolo']}" style="mix-blend-mode:multiply">
      </div>
    </div>
    <div data-reveal="right">
      <span class="eyebrow">Chi se ne occupa</span>
      <h2 class="mt-4">{m['nome']}</h2>
      <p class="small muted mt-2">{m['ruolo']}</p>
      <p class="lead mt-6">{m['sintesi']}</p>
      {f'<div class="cv-list mt-8">{cv}</div>' if cv else ''}
      <div class="mt-8"><a class="link-arrow" href="{r}team.html">Tutto il team {ico('freccia')}</a></div>
    </div>
  </div>
</section>'''

    # ── prezzo
    righe = "".join(
        f'<div class="tariff-row"><span class="tariff-row__n">{n}</span><span class="tariff-row__p">{p} €</span></div>'
        for n, p in t["prezzi"]
    )
    nota = f'<div class="ribbon mt-6">{ico("euro")}<span>{t["prezzo_nota"]}</span></div>' if t.get("prezzo_nota") else ""
    out += f'''
<section class="section bg-paper2" id="prezzo">
  <div class="wrap split">
    <div data-reveal="left">
      <span class="eyebrow">Prezzo</span>
      <h2 class="mt-4">Quanto costa</h2>
      <p class="lead mt-6">Dopo la prima visita ricevi un preventivo scritto con le lavorazioni
      una per una, i tempi previsti e il totale, alle cifre del tariffario pubblico.</p>
      {nota}
      <div class="mt-8 row gap-3">
        <a class="btn" href="{r}prezzi.html">Tariffario completo</a>
        <a class="btn btn--ghost" href="{r}prezzi.html#finanziamenti">Calcola la rata</a>
      </div>
    </div>
    <div data-reveal="right"><div class="tariff-table">{righe}</div>
      <p class="xs muted mt-4">IVA esente ai sensi dell'art. 10 DPR 633/72. Detraibile al 19% nella dichiarazione dei redditi.</p>
    </div>
  </div>
</section>'''

    # ── faq
    faq = "".join(f'''<div class="acc__item">
  <button class="acc__btn" aria-expanded="false">{q}<span class="acc__ico"></span></button>
  <div class="acc__panel"><div><p>{a}</p></div></div>
</div>''' for q, a in t["faq"])
    out += f'''
<section class="section">
  <div class="wrap" style="max-width:56rem">
    <div class="section-head" data-reveal>
      <span class="eyebrow">Domande frequenti</span>
      <h2 class="mt-4">Le domande che ci fanno più spesso</h2>
    </div>
    <div class="acc" data-single data-reveal>{faq}</div>
  </div>
</section>'''

    # ── correlati
    corr = "".join(tcard(TRATT_BY_SLUG[c], d) for c in t["correlati"])
    out += f'''
<section class="sec--3">
  <div class="wrap">
    <h3 class="mb-6" data-reveal>Trattamenti collegati</h3>
    <div class="grid g3" data-stagger="80">{corr}</div>
  </div>
</section>'''

    out += cta_finale(d)
    out += '</main>' + footer(d)
    return out


# ═════════════════════════════════════════════════════════ HUB TRATTAMENTI
def hub_trattamenti():
    d = 0
    gruppi = {}
    for t in TRATTAMENTI:
        gruppi.setdefault(t["gruppo"], []).append(t)

    sezioni = ""
    for g, lista in gruppi.items():
        cards = "".join(tcard(t, d) for t in lista)
        sezioni += f'''<div class="mt-16">
  <h2 class="mb-6" data-reveal>{g}</h2>
  <div class="grid g3" data-stagger="80">{cards}</div>
</div>'''

    out = head(d, "Trattamenti odontoiatrici a Genova | Studio Piccardo",
               "Tutti i trattamenti dello studio: implantologia, Invisalign, estetica, protesi, conservativa, chirurgia orale, igiene, pedodonzia, urgenze e sedazione cosciente.",
               "trattamenti.html")
    out += header(d, "trattamenti")
    out += f'''<main id="main">
<section class="pagehero pagehero--cura">
  <span class="pagehero__mark">{ico("dente")}</span>
  <div class="wrap" style="max-width:54rem">
    {breadcrumb(d, [("Trattamenti", None)])}
    <span class="eyebrow" data-reveal>Trattamenti</span>
    <h1 class="mt-4" data-reveal style="--d:60ms">I trattamenti dello studio</h1>
    <p class="lead mt-6" data-reveal style="--d:120ms">Dieci schede, una per disciplina, ordinate
    per il motivo che ti porta qui. Ognuna dice come si svolge il trattamento, chi lo esegue e
    quanto costa. La prima visita costa 110 euro.</p>
  </div>
</section>
<section class="section" style="padding-top:0"><div class="wrap">{sezioni}</div></section>'''
    out += blocco_convenzioni(d)
    out += cta_finale(d)
    out += '</main>' + footer(d)
    return out


# ══════════════════════════════════════════════════════════════ LO STUDIO
STUDIO_SEZIONI = [
    dict(id="tecnologia", occhiello="Sala raggi", titolo="Radiografie e TAC si fanno in studio",
         testo="""<p>La sala raggi ha un ortopantomografo digitale con braccio tele e una TAC Cone Beam 3D.
         Con l'ortopantomografo si fanno le panoramiche, anche per i bambini, le radiografie
         dell'articolazione temporo-mandibolare e dei seni mascellari, le teleradiografie del cranio per
         l'ortodonzia e la radiografia del carpo.</p>
         <p>La TAC mostra quantità e qualità dell'osso prima di un impianto o di un innesto, e il dentista
         la guarda con te per scegliere la terapia. I sistemi sono tutti digitali, con una dose di
         radiazioni ridotta di oltre l'80%.</p>""",
         dati=[("TAC 3D", "Cone Beam"), ("−80%", "dose di radiazioni"), ("Digitali", "tutti gli apparecchi")],
         foto=("sala-raggi-ampia", "La sala raggi dello studio, con la TAC Cone Beam e l'ortopantomografo",
               "La sala raggi.", 720, 362)),
    dict(id="zone-operative", occhiello="Zone operative", titolo="Tre poltrone operative",
         testo="""<p>Lo studio ha tre zone operative, ciascuna con il suo riunito. Il gruppo di continuità
         e la sala macchine, descritti più sotto, servono tutte e tre.</p>""",
         dati=[],
         foto=("zona-operativa", "Una delle tre zone operative, con il riunito e il monitor",
               "Una delle tre zone operative.", 456, 356)),
    dict(id="sterilizzazione", occhiello="Sterilizzazione", titolo="Come vengono sterilizzati gli strumenti",
         testo="""<p>La sala di sterilizzazione ha pareti in smalto lavabile e disinfettabile, certificate
         HACCP UNI 11021-2002. Gli strumenti passano per il prelavaggio in vasca, il lavaggio a ultrasuoni,
         la disinfezione e l'asciugatura nel Multisteril, l'imbustamento con termosigillatrice ed
         etichetta, e infine l'autoclave: vapore a 135 °C, circa due atmosfere, almeno 15 minuti. Le
         autoclavi sono due, di classe B, e i protocolli seguono la norma ISO 9001.</p>
         <p>A ogni cambio paziente si disinfettano le superfici e le componenti idriche del riunito, e si
         sostituisce la pellicola su maniglie, lampada e tastiere. Il materiale monouso esce con il
         paziente e viene smaltito come rifiuto speciale.</p>""",
         dati=[("2", "autoclavi classe B"), ("135 °C", "2 atm, 15 min"), ("ISO 9001", "protocolli")],
         diagramma="sterilizzazione",
         foto=("sterilizzazione", "Un'autoclave nella sala di sterilizzazione dello studio, con il protocollo appeso accanto",
               "La sala di sterilizzazione.", 460, 358)),
    dict(id="laboratorio", occhiello="Laboratorio", titolo="Il laboratorio odontotecnico è dentro lo studio",
         testo="""<p>Nel laboratorio interno si realizzano alcuni manufatti protesici e si riparano le
         protesi, anche subito. Alcune lavorazioni si fanno con il paziente in studio, così il dentista e
         l'odontotecnico possono controllare insieme il lavoro. Il Dott. Piccardo, prima della laurea in
         odontoiatria, si è diplomato odontotecnico.</p>""",
         dati=[("CAD-CAM", "zirconia e composito"), ("Riparazioni", "immediate")],
         foto=("laboratorio", "Il banco del laboratorio odontotecnico interno, con gli strumenti in uso",
               "Il banco del laboratorio.", 454, 303)),
    dict(id="sicurezza", occhiello="Emergenze mediche", titolo="Farmaci e strumenti per le emergenze mediche",
         testo="""<p>In studio ci sono il defibrillatore (DAE), l'ossigeno, il pallone ambu con le cannule
         orofaringee, il pulsossimetro, il misuratore di pressione da braccio e da polso e i misuratori
         digitali della glicemia e dell'INR.</p>
         <p>I farmaci d'emergenza sono divisi in scatole, una per ciascun quadro clinico: arresto cardiaco
         e respiratorio, lipotimia, angina, aritmie, infarto, crisi ipertensiva, edema polmonare, crisi
         asmatica, shock anafilattico e altri.</p>
         <p>Ogni mese tutto il personale ripassa in una riunione le linee guida della rianimazione
         cardiopolmonare e delle emergenze, con esercitazioni su manichino e defibrillatore trainer.</p>""",
         dati=[("DAE", "defibrillatore"), ("Ogni mese", "esercitazione del personale")],
         foto_doppia=[("defibrillatore", "Il defibrillatore semiautomatico appeso alla parete, sotto il cartello DAE",
                       "Il defibrillatore.", 230, 307),
                      ("carrello-emergenze", "Il carrello delle emergenze con le scatole dei farmaci",
                       "Il carrello dei farmaci.", 224, 204)]),
    dict(id="continuita", occhiello="Sala macchine", titolo="Se manca la corrente, l'UPS regge due ore",
         testo="""<p>Nella sala macchine, nelle cantine sotto lo studio, ci sono più compressori e aspiratori:
         se uno si guasta, lavora l'altro. Il gruppo di continuità UPS entra in funzione da solo in caso di
         black-out ed eroga 10 kW per due ore, il tempo per concludere qualunque intervento.</p>""",
         dati=[("2 ore", "di autonomia"), ("10 kW", "di potenza")],
         foto=("ups", "Il gruppo di continuità dello studio", "Il gruppo di continuità.", 301, 318)),
    dict(id="accessibilita", occhiello="Accesso", titolo="Dalla strada alla poltrona è tutto in piano",
         testo="""<p>Lo studio è stato progettato secondo il D.M. 236/89 sulle barriere architettoniche:
         si entra in carrozzina direttamente dalla strada e i passaggi interni sono larghi abbastanza
         per muoversi. Il bagno è attrezzato per l'uso in autonomia da parte di una persona con
         disabilità e ha il fasciatoio.</p>
         <p>La sala d'attesa ha dodici poltroncine, un angolo per i bambini, il wi-fi (la password si
         chiede in segreteria), l'aria condizionata e una carrozzina a disposizione.</p>""",
         dati=[("D.M. 236/89", "barriere architettoniche"), ("12", "posti in sala d'attesa")],
         foto_doppia=[("sala-attesa", "La sala d'attesa con i diplomi alle pareti e la carrozzina a disposizione",
                       "La sala d'attesa.", 332, 394),
                      ("bagno", "Il bagno attrezzato con maniglioni e lavabo accessibile",
                       "Il bagno attrezzato.", 455, 607)]),
    dict(id="domicilio", occhiello="A domicilio", titolo="Visite a casa e nelle case di cura",
         testo="""<p>Per chi non può muoversi, i dentisti dello studio vengono a casa o in una casa di cura,
         con il permesso della sua direzione sanitaria. Il riunito portatile ha un doppio aspiratore
         chirurgico, due trapani, la lampada per indurire le otturazioni e l'ablatore per la pulizia.
         Con il dentista viene anche un odontotecnico, per riparare o realizzare le protesi.</p>
         <p>Alle prestazioni si aggiungono 150 € per lo spostamento.</p>""",
         dati=[("150 €", "per lo spostamento")],
         foto=("unita-portatile", "Il riunito portatile nella sua valigia, aperto",
               "Il riunito portatile.", 385, 575)),
    dict(id="parcheggio", occhiello="Parcheggio", titolo="Tre posti auto gratuiti, su prenotazione",
         testo="""<p>Accanto allo studio ci sono tre posti auto gratuiti per i pazienti. Si prenotano in
         segreteria, di persona o al telefono, e la precedenza va a chi ha una disabilità o bambini piccoli.</p>
         <p>Nelle vicinanze ci sono parcheggi a pagamento in Via Maragliano, in Via Malta e in Piazza della
         Vittoria. La stazione Brignole è a 670 metri a piedi.</p>""",
         dati=[("3", "posti auto gratuiti"), ("670 m", "dalla stazione Brignole")],
         foto=("cortile", "Il cortile con il posto auto accanto allo studio",
               "I posti auto accanto allo studio.", 720, 479)),
]


def studio():
    d = 0
    nav = "".join(f'<a href="#{s["id"]}">{s["occhiello"]}</a>' for s in STUDIO_SEZIONI)

    sezioni = ""
    for s in STUDIO_SEZIONI:
        dati = "".join(f'<div class="keyfact"><dt>{b}</dt><dd>{a}</dd></div>' for a, b in s["dati"])
        media = ""
        if s.get("foto"):
            n, alt, cap, w, h = s["foto"]
            media = f'<div data-reveal="right">{foto(0, n, alt, cap, w, h)}</div>'
        elif s.get("foto_doppia"):
            coppia = "".join(foto(0, n, alt, cap, w, h) for n, alt, cap, w, h in s["foto_doppia"])
            media = f'<div data-reveal="right"><div class="docfoto-grid">{coppia}</div></div>'
        elif s.get("media"):
            k, txt, nota, ar, scena = s["media"]
            media = f'<div data-reveal="right">{media_slot(k, txt, nota, ar=ar, scena=scena)}</div>'
        dia = ""
        if s.get("diagramma"):
            dia = f'''<div class="mt-8" data-reveal style="background:var(--paper);border:1px solid var(--line-soft);border-radius:var(--r-lg);padding:clamp(1rem,3vw,2rem);grid-column:1/-1">
              {diagramma(s['diagramma'])}</div>'''
        sezioni += f'''<section class="studio-section" id="{s['id']}">
  <div class="split" style="align-items:start">
    <div data-reveal="left">
      <span class="eyebrow">{s['occhiello']}</span>
      <h2 class="mt-4">{s['titolo']}</h2>
      <div class="prose mt-6">{s['testo']}</div>
      {f'<dl class="keyfacts mt-8" style="grid-template-columns:repeat({len(s["dati"])},1fr)">{dati}</dl>' if s['dati'] else ''}
    </div>
    {media}
    {dia}
  </div>
</section>'''

    out = head(d, "Lo studio: tecnologia, sterilizzazione e sicurezza | Piccardo",
               "Via Maragliano 5, Genova: TAC Cone Beam 3D, laboratorio odontotecnico interno, sterilizzazione ISO 9001, defibrillatore, UPS, accesso in piano, 3 posti auto.",
               "studio.html")
    out += header(d, "studio")
    out += f'''<main id="main">
<section class="pagehero pagehero--cura pagehero--tratt">
  <div class="wrap hero__grid">
    <div>
    {breadcrumb(d, [("Lo studio", None)])}
    <span class="eyebrow" data-reveal>Lo studio</span>
    <h1 class="mt-4" data-reveal style="--d:60ms">Lo studio di Via Maragliano 5</h1>
    <p class="lead mt-6" data-reveal style="--d:120ms">Al piano terra, con l'ingresso sulla strada:
    tre zone operative, la sala raggi con la TAC Cone Beam, il laboratorio odontotecnico e la sala
    di sterilizzazione.</p>
    </div>
    <figure class="herofoto herofoto--wide" data-reveal="scale">
      <img src="assets/img/studio/ingresso.webp" width="409" height="310" alt="L'ingresso dello studio su Via Maragliano, con la scritta Dentista Implantologia sulla vetrina">
      <figcaption>L'ingresso su Via Maragliano.</figcaption>
    </figure>
  </div>
</section>

<section class="section" style="padding-top:clamp(2rem,4vw,3rem)">
  <div class="wrap">
    <div class="split" style="grid-template-columns:minmax(0,14rem) minmax(0,1fr);gap:clamp(2rem,4vw,4rem);align-items:start">
      <nav class="anchor-nav" aria-label="Sezioni della pagina">{nav}</nav>
      <div>{sezioni}
        <section class="studio-section" id="tour">
          <span class="eyebrow">Tour virtuale</span>
          <h2 class="mt-4">Le stanze sono su Google Street View</h2>
          <p class="lead mt-6" style="max-width:40rem">Sala d'attesa, reception, zone operative,
          sala raggi, sterilizzazione e laboratorio si possono visitare a 360° su Google Street View.</p>
          <div class="mt-8" data-reveal>
            <button type="button" class="embed-facade" data-embed="https://www.google.com/maps/embed?pb=!4v1523268454645!6m8!1m7!1sCAoSLEFGMVFpcFBqTUlxaDktbERtaUItU0lQUGx6SktwZHRzV2haN2ZSb2FKVjdk!2m2!1d44.40396939!2d8.9403753!3f218.3372179200444!4f-3.67608424969697!5f0.7820865974627469" data-embed-title="Tour virtuale dello studio su Google Street View">
              <img src="{rel(d)}assets/img/studio/sala-attesa.webp" alt="" loading="lazy">
              <span class="embed-facade__cta">{ico('pin')} Entra nel tour a 360°</span>
              <span class="embed-facade__note">Il tour si apre da Google Maps: al clic Google riceve la tua visita.</span>
            </button>
          </div>
          <div class="mt-8">{video(d, "2vYZJpwyPqk")}</div>
        </section>
      </div>
    </div>
  </div>
</section>'''
    out += mappa(d)
    out += cta_finale(d)
    out += '</main>' + footer(d)
    return out


# ══════════════════════════════════════════════════════════════════ TEAM
def team():
    d = 0
    NON_CLINICI = {"carlotta-fabiano", "erika-carbone", "virginia"}
    clinici = [m for m in TEAM if m["slug"] not in NON_CLINICI]
    staff = [m for m in TEAM if m["slug"] in NON_CLINICI]
    g1 = "".join(scheda_membro(m, d) for m in clinici)
    g2 = "".join(scheda_membro(m, d) for m in staff)

    persone_schema = [{
        "@context": "https://schema.org", "@type": "Person",
        "name": m["nome"], "jobTitle": m["ruolo"],
        "worksFor": {"@type": "Dentist", "name": S["ragione_sociale"]},
        "image": f"{S['sito']}/assets/img/team/{m['slug']}.webp",
    } for m in clinici]

    out = head(d, "Il team: sette clinici a Genova | Studio Piccardo",
               "L'équipe dello studio: chirurgo orale e implantologo, ortodonzista specialista Invisalign, parodontologo con 4 pubblicazioni, pedodonzista, due igienisti dentali laureati.",
               "team.html", persone_schema, tema_scuro=True)
    out += header(d, "team")
    out += f'''<main id="main">
<section class="pagehero pagehero--paura">
  <span class="pagehero__mark">{ico("gruppo")}</span>
  <div class="wrap" style="max-width:54rem">
    {breadcrumb(d, [("Il team", None)])}
    <span class="eyebrow" data-reveal>L'équipe</span>
    <h1 class="mt-4" data-reveal style="--d:60ms">L'équipe dello studio</h1>
    <p class="lead mt-6" data-reveal style="--d:120ms">Cinque odontoiatri e due igienisti dentali,
    ciascuno con la sua disciplina. Apri una scheda per leggere il curriculum: lauree, master e
    specializzazioni, con l'ateneo e l'anno.</p>
  </div>
</section>

<section class="section" style="padding-top:clamp(1rem,3vw,2rem)">
  <div class="wrap">
    <div class="team-grid" data-stagger="60">{g1}</div>
    <h3 class="mt-16 mb-6" data-reveal>Segreteria e assistenza</h3>
    <div class="team-grid" data-stagger="60">{g2}</div>
  </div>
</section>

<section class="section bg-dark">
  <div class="wrap split">
    <div data-reveal="left">
      <span class="eyebrow">Formazione</span>
      <h2 class="mt-4">Dove hanno studiato, e cosa hanno pubblicato</h2>
      <p class="lead mt-6">Le pubblicazioni del Dott. De Giovanni sono indicizzate su PubMed:
      l'identificativo accanto a ciascuna è il PMID e porta al testo originale.</p>
      <ul class="ticks mt-8">
        <li>{ico('check')}<span>Master II livello in Implantoprotesi. Università di Genova, 110/110</span></li>
        <li>{ico('check')}<span>Master II livello in Sedazione ed emergenze. Università di Padova</span></li>
        <li>{ico('check')}<span>Master II livello in Chirurgia orale e d'urgenza. Università di Pisa</span></li>
        <li>{ico('check')}<span>Master II livello in Implantologia digitale. Università di Padova</span></li>
        <li>{ico('check')}<span>Master II livello in Direzione e Management delle Aziende Sanitarie. LUM Jean Monnet</span></li>
        <li>{ico('check')}<span>Specializzazione in Ortognatodonzia. Università di Milano, 70/70</span></li>
        <li>{ico('check')}<span>Quattro pubblicazioni indicizzate del Dott. De Giovanni (J Clin Med, J Pers Med, Materials, J Prosthodont Res)</span></li>
      </ul>
    </div>
    <div data-reveal="right">
      {video(d, "E4OJmZhOll8", grande=True)}
    </div>
  </div>
</section>

<section class="section" id="interviste">
  <div class="wrap">
    <div class="section-head" data-reveal>
      <span class="eyebrow">Video</span>
      <h2 class="mt-4">Le interviste ai clinici</h2>
      <p class="lead">Servizi girati nello studio da Genova3000 e ZenaZone. Ciascuno parla della sua disciplina.</p>
    </div>
    <div class="vgrid">
      {video(d, "j6FthrMnQho")}
      {video(d, "I5IIqaLtkd4")}
      {video(d, "WlLaTdyVj3w")}
      {video(d, "vuXhQMA6HXM")}
      {video(d, "wP_aYQtVPYM")}
      {video(d, "EBKEXe6bLp8")}
    </div>
    <div class="mt-8 center">
      <a class="btn btn--ghost" href="{S['social']['youtube']}" target="_blank" rel="noopener">{ico('youtube')} Il canale YouTube dello studio</a>
    </div>
  </div>
</section>'''
    out += cta_finale(d)
    out += '</main>'
    out += drawer_persona()
    out += footer(d)
    return out


# ════════════════════════════════════════════════════════════════ PREZZI
def prezzi():
    d = 0
    cat_slug = lambda c: c.lower().replace(" ", "-").replace("'", "")
    chips = '<button class="pill" data-tariff-cat="tutte" aria-pressed="true">Tutte</button>' + "".join(
        f'<button class="pill" data-tariff-cat="{cat_slug(c)}" aria-pressed="false">{c}</button>'
        for c, _ in TARIFFARIO
    )
    tabella = ""
    for cat, voci in TARIFFARIO:
        cs = cat_slug(cat)
        tabella += f'<div class="tariff-cat" data-cat="{cs}">{cat}</div>'
        for nome, sotto, prezzo in voci:
            sub = f'<small>{sotto}</small>' if sotto else ""
            tabella += (f'<div class="tariff-row" data-cat="{cs}" data-nome="{nome} {sotto}">'
                        f'<span class="tariff-row__n">{nome}{sub}</span>'
                        f'<span class="tariff-row__p">{prezzo} €</span></div>')

    conv = "".join(f'<span class="pill">{c}</span>' for c in CONVENZIONI)

    out = head(d, "Prezzi e tariffario: studio dentistico Genova | Piccardo",
               "Il tariffario completo dello studio: 36 prestazioni con il prezzo pubblicato. Prima visita 110 €, impianto 770 €, igiene 100 €. Finanziamento a tasso 0 fino a 5.000 €.",
               "prezzi.html")
    out += header(d, "prezzi")
    out += f'''<main id="main">
<section class="pagehero pagehero--valore">
  <div class="wrap hero__grid">
    <div>
    {breadcrumb(d, [("Prezzi", None)])}
    <span class="eyebrow" data-reveal>Prezzi</span>
    <h1 class="mt-4" data-reveal style="--d:60ms">Il tariffario completo, voce per voce</h1>
    <p class="lead mt-6" data-reveal style="--d:120ms">Trentasei prestazioni con il loro prezzo,
    dalla prima visita agli impianti. L'importo di ogni cura è quello del preventivo scritto che
    ricevi dopo la prima visita.</p>
    <div class="hero__cta" data-reveal style="--d:180ms">
      <a class="btn btn--lg" href="#tariffario-sez">Vai al tariffario</a>
      <a class="btn btn--lg btn--ghost" href="{S['booking']}" target="_blank" rel="noopener">Prenota la prima visita</a>
    </div>
    </div>
    <div class="dg-box" data-reveal="scale">{diagramma('preventivo')}</div>
  </div>
</section>

<section class="section" style="padding-top:clamp(1.5rem,3vw,2.5rem)" id="tariffario-sez">
  <div class="wrap">
    <div class="section-head" data-reveal>
      <span class="eyebrow">Tariffario</span>
      <h2 class="mt-4">Ogni prestazione, con il suo prezzo</h2>
    </div>
    <div class="tariff-toolbar" data-reveal>
      <div class="tariff-search">{ico('cerca')}
        <input type="search" id="tariff-q" placeholder="Cerca una prestazione…" aria-label="Cerca nel tariffario">
      </div>
    </div>
    <div class="tariff-toolbar" data-reveal style="margin-bottom:1.5rem">{chips}</div>
    <div class="tariff-table" id="tariffario" data-reveal>{tabella}</div>
    <p id="tariff-empty" class="center muted mt-8" hidden>Questa voce non è in elenco.
    Per le voci non elencate rivolgiti alla segreteria: <a href="tel:{S['tel']}" style="color:var(--brand-700);font-weight:650">{S['tel_display']}</a>.</p>
    <p class="xs muted mt-6">Prezzi in euro, IVA esente ai sensi dell'art. 10 DPR 633/72. Per le
    prestazioni non elencate rivolgersi alla segreteria. I prezzi possono variare in funzione della
    complessità del caso: l'importo definitivo è quello del preventivo scritto consegnato dopo la
    prima visita. Si paga in contanti, con bancomat, carta di credito, assegno, con il finanziamento
    o con la propria convenzione.</p>
  </div>
</section>

<section class="section-sm bg-paper2">
  <div class="wrap">
    <div class="grid g3" data-stagger="80">
      <article class="card" data-reveal><div class="icon-box">{ico('documento')}</div>
        <h3 class="mt-6">Il preventivo è scritto</h3>
        <p class="mt-2">Dopo la prima visita ricevi il piano di cura con le lavorazioni elencate
        una per una, ciascuna con il suo prezzo.</p></article>
      <article class="card" data-reveal><div class="icon-box icon-box--accent">{ico('euro')}</div>
        <h3 class="mt-6">Tasso zero fino a 5.000 €</h3>
        <p class="mt-2">Fino a 5.000 € il finanziamento è a tasso zero, da 12 a 36 rate. Oltre
        questa cifra il tasso è agevolato. Alla reception c'è anche Pagodil, che divide la spesa in
        12 rate con il bancomat.</p></article>
      <article class="card" data-reveal><div class="icon-box">{ico('scudo')}</div>
        <h3 class="mt-6">Detrazione del 19%</h3>
        <p class="mt-2">Le spese odontoiatriche sono spese sanitarie detraibili nella dichiarazione
        dei redditi. La segreteria ti aiuta con le ricevute e con il recupero delle spese mediche.</p></article>
    </div>
  </div>
</section>

<section class="section" id="finanziamenti">
  <div class="wrap">
    <div class="calc" id="calc" data-reveal>
      <div class="calc__grid">
        <div>
          <span class="eyebrow is-bare" style="color:var(--brand-200)">Calcola la rata</span>
          <h2 class="mt-4" style="color:#FFFDF9">La rata a tasso zero</h2>
          <div class="mt-8">
            <label for="calc-importo">Importo del piano di cura</label>
            <div class="calc__amount" id="calc-importo-val">3.500 €</div>
            <input type="range" id="calc-importo" min="500" max="5000" step="100" value="3500"
                   aria-label="Importo del piano di cura in euro">
            <div class="between xs" style="color:var(--su-scuro-3)"><span>500 €</span><span>5.000 €</span></div>
          </div>
          <div class="mt-8">
            <label>Durata</label>
            <div class="seg">
              {"".join(f'<button data-mesi="{m}" aria-pressed="{"true" if m==36 else "false"}">{m} mesi</button>' for m in [12,18,24,30,36])}
            </div>
          </div>
        </div>
        <div class="calc__out">
          <div class="xs" style="color:var(--su-scuro-2);letter-spacing:.1em;text-transform:uppercase;font-weight:700">Rata mensile</div>
          <div class="calc__rate mt-4"><span id="calc-rata">97</span> €</div>
          <p class="xs mt-6" id="calc-nota" style="color:var(--su-scuro-2)">Tasso zero, senza acconto</p>
        </div>
      </div>
      <p class="xs mt-8" style="color:var(--su-scuro-3);border-top:1px solid rgba(255,255,255,.1);padding-top:1rem">
        Esempio calcolato come nel sito dello studio: 5.000 € senza acconto diventano 12 rate da
        416,66 € o 36 rate da 138,88 €. Non è un'offerta contrattuale ai sensi del D.lgs. 385/1993:
        condizioni e fattibilità le stabilisce l'istituto finanziario convenzionato. Sopra i 5.000 € il
        tasso è agevolato e il piano si chiede in segreteria.
      </p>
    </div>
  </div>
</section>

<section class="section bg-paper2" id="convenzioni">
  <div class="wrap">
    <div class="section-head is-center" data-reveal>
      <span class="eyebrow is-bare">Convenzioni</span>
      <h2 class="mt-4">I fondi e le casse sanitarie convenzionate</h2>
      <p class="lead">Se hai una di queste convenzioni, dillo quando prenoti: la segreteria segue
      la pratica.</p>
    </div>
    <div class="row gap-2 center-x" style="justify-content:center;max-width:56rem;margin-inline:auto" data-reveal>{conv}</div>
  </div>
</section>

<section class="section" id="preventivo">
  <div class="wrap">{form_preventivo(d)}</div>
</section>'''
    out += cta_finale(d)
    out += '</main>' + footer(d)
    return out


# ═══════════════════════════════════════════════════════════ RECENSIONI
def recensioni():
    d = 0
    out = head(d, "Recensioni dei pazienti: 310 su Google | Studio Piccardo",
               "Le recensioni dei pazienti dello studio dentistico Piccardo di Genova: 310 su Google e oltre 200 su Facebook, riportate parola per parola.",
               "recensioni.html")
    out += header(d, "recensioni")
    out += f'''<main id="main">
<section class="pagehero pagehero--valore">
  <span class="pagehero__mark">{ico("stella")}</span>
  <div class="wrap" style="max-width:54rem">
    {breadcrumb(d, [("Recensioni", None)])}
    <span class="eyebrow" data-reveal>Recensioni</span>
    <h1 class="mt-4" data-reveal style="--d:60ms">310 recensioni Google, riportate parola per parola</h1>
    <p class="lead mt-6" data-reveal style="--d:120ms">Il testo è quello pubblicato sulla scheda
    Google dello studio, dove ogni recensione resta consultabile con il nome di chi l'ha scritta
    e la data.</p>
  </div>
</section>'''
    out += blocco_recensioni(d, limite=99, titolo="Una selezione dalla scheda Google", occhiello="Recensioni")
    schede_temi = barre_temi(TEMI_RECENSIONI)
    out += f'''
<section class="section">
  <div class="wrap split">
    <div data-reveal="left">
      <span class="eyebrow">Cosa scrivono</span>
      <h2 class="mt-4">Le parole che tornano più spesso</h2>
      <p class="lead mt-6">Etichette e conteggi sono generati da Google sul testo delle recensioni.</p>
      <a class="btn mt-8" href="{S['recensioni_url']}" target="_blank" rel="noopener">{ico('stella')} Leggile tutte su Google</a>
    </div>
    <div data-reveal="right">{schede_temi}</div>
  </div>
</section>'''
    out += cta_finale(d)
    out += '</main>' + footer(d)
    return out


# ═══════════════════════════════════════════════════════════════ CONTATTI
def contatti():
    d = 0
    out = head(d, "Contatti. Via Maragliano 5, Genova | Studio Piccardo",
               "Studio dentistico in Via Maragliano 5, Genova. Telefono 010 5959492, WhatsApp 347 426 8916, prenotazione online. Lunedì-sabato 8:00-20:30, su appuntamento.",
               "contatti.html")
    out += header(d, "contatti")
    out += f'''<main id="main">
<section class="pagehero pagehero--cura pagehero--tratt">
  <div class="wrap hero__grid">
    <div>
    {breadcrumb(d, [("Contatti", None)])}
    <span class="eyebrow" data-reveal>Contatti</span>
    <h1 class="mt-4" data-reveal style="--d:60ms">Contatti e orari</h1>
    <p class="lead mt-6" data-reveal style="--d:120ms">Lo studio riceve su appuntamento dal lunedì
    al sabato, dalle 8:00 alle 20:30. Per prenotare puoi telefonare, scrivere su WhatsApp o
    scegliere un orario dal calendario online.</p>
    </div>
    <figure class="herofoto herofoto--wide" data-reveal="scale">
      <img src="assets/img/studio/reception.webp" width="454" height="569" alt="Il banco della reception dello studio">
      <figcaption>La reception.</figcaption>
    </figure>
  </div>
</section>

<section class="section-sm">
  <div class="wrap">
    <div class="contact-cards" data-stagger="80">
      <a class="ccard" href="tel:{S['tel']}" data-reveal>
        <div class="icon-box">{ico('telefono')}</div>
        <div class="ccard__val mt-4">{S['tel_display']}<small>Risponde la segreteria, dal lunedì al sabato.</small></div>
        <span class="link-arrow mt-4">Chiama {ico('freccia')}</span>
      </a>
      <a class="ccard" href="{wa_link()}" target="_blank" rel="noopener" data-reveal>
        <div class="icon-box">{ico('whatsapp')}</div>
        <div class="ccard__val mt-4">{S['whatsapp_display']}<small>Per scrivere un messaggio su WhatsApp.</small></div>
        <span class="link-arrow mt-4">Apri WhatsApp {ico('freccia')}</span>
      </a>
      <a class="ccard" href="{S['booking']}" target="_blank" rel="noopener" data-reveal>
        <div class="icon-box icon-box--accent">{ico('calendario')}</div>
        <div class="ccard__val mt-4">Prenota online<small>Il calendario dello studio su MioDottore.</small></div>
        <span class="link-arrow mt-4">Vai al calendario {ico('freccia')}</span>
      </a>
    </div>
    <p class="mt-6 small muted" data-reveal>Email: <a href="mailto:{S['email']}" style="color:var(--brand-700);font-weight:650">{S['email']}</a></p>
    <div class="ribbon mt-6" data-reveal>{ico('pronto')}<span>
      <b>Hai male adesso?</b> Per i pazienti dello studio il dentista è reperibile anche in urgenza:
      chiama il <a href="tel:{S['tel']}" style="color:inherit;text-decoration:underline">{S['tel_display']}</a>.
      <a href="trattamenti/urgenze.html" style="color:inherit;text-decoration:underline">Che cosa fare nell'attesa</a>.
    </span></div>
  </div>
</section>

<section class="section-sm">
  <div class="wrap" style="max-width:52rem">
    <h2 class="mb-6" data-reveal>Orari</h2>
    <div class="dg-box" data-reveal>{diagramma('orari')}</div>
  </div>
</section>
'''
    out += mappa(d)
    out += f'''
<section class="section">
  <div class="wrap">{form_preventivo(d, id_form="contatti-form")}</div>
</section>'''
    out += cta_finale(d)
    out += '</main>' + footer(d)
    return out


# ═════════════════════════════════════════════════════════════ NOTE LEGALI
def note_legali():
    d = 0
    out = head(d, "Note legali, privacy e cookie | Studio Piccardo",
               "Informativa privacy ai sensi del Regolamento UE 2016/679, note legali, polizza RC professionale e informativa cookie dell'Ambulatorio Dentistico Dr. Piccardo U. S.r.l.",
               "note-legali.html")
    out += header(d)
    out += f'''<main id="main">
<section class="subhero">
  <div class="wrap" style="max-width:48rem">
    {breadcrumb(d, [("Note legali", None)])}
    <h1 class="mt-4">Note legali, privacy e cookie</h1>
  </div>
</section>
<section class="section" style="padding-top:0">
  <div class="wrap prose" style="max-width:44rem">
    <h3 id="titolare">Titolare</h3>
    <p>{S['ragione_sociale']}<br>
    Sede legale {S['sede_legale']}<br>
    Partita IVA e Registro Imprese {S['piva']} · REA {S['rea']} · Capitale sociale {S['capitale']}<br>
    Telefono {S['tel_display']} · Email <a href="mailto:{S['email']}">{S['email']}</a><br>
    {S['autorizzazione']}<br>
    Direttore Sanitario: {S['dir_san']}, iscritto all'albo {S['albo_ds']}</p>
    <p>I contenuti del sito sono conformi alle linee guida dell'Ordine dei Medici.</p>

    <h3 id="privacy">Informativa privacy</h3>
    <p>I dati personali conferiti tramite i moduli presenti su questo sito sono trattati dal Titolare
    ai sensi del <b>Regolamento UE 2016/679 (GDPR)</b> e del D.lgs. 196/2003 come modificato dal D.lgs. 101/2018.</p>
    <p><b>Finalità.</b> Rispondere alle richieste di informazioni, di preventivo e di appuntamento.
    Base giuridica: esecuzione di misure precontrattuali su richiesta dell'interessato (art. 6.1.b GDPR).
    Gli eventuali dati relativi alla salute, comprese le radiografie allegate, sono <b>categorie particolari
    di dati</b> ai sensi dell'art. 9 GDPR e vengono trattati sulla base del consenso esplicito
    dell'interessato (art. 9.2.a) e per finalità di medicina preventiva e diagnosi (art. 9.2.h).</p>
    <p><b>Conservazione.</b> I dati di contatto sono conservati per il tempo necessario a dare riscontro
    alla richiesta e comunque non oltre 24 mesi. I dati sanitari relativi a pazienti in cura seguono
    i termini di conservazione della documentazione sanitaria previsti dalla normativa vigente.</p>
    <p><b>Destinatari.</b> I dati non sono diffusi. Possono essere trattati da fornitori di servizi
    informatici nominati responsabili del trattamento ai sensi dell'art. 28 GDPR.</p>
    <p><b>Diritti.</b> L'interessato può esercitare i diritti di accesso, rettifica, cancellazione,
    limitazione, portabilità e opposizione (artt. 15–22 GDPR) scrivendo al Titolare, e proporre reclamo
    al Garante per la protezione dei dati personali.</p>

    <h3 id="cookie">Cookie</h3>
    <p>Questo sito non installa cookie di profilazione e non usa strumenti di misurazione delle visite.
    Caratteri e immagini, compresa la mappa, sono ospitati sul sito stesso.</p>
    <p>I video di YouTube e il tour di Google Street View si caricano solo quando premi il pulsante
    che li avvia. Da quel momento il tuo browser si collega ai server di Google, che può installare
    i propri cookie secondo la sua informativa. I video usano il dominio youtube-nocookie.com.</p>

    <h3 id="rc">Polizza RC professionale e contenziosi</h3>
    <p>Ai sensi dell'art. 10, comma 4, della <b>Legge 24/2017</b> (Legge Gelli-Bianco), la struttura sanitaria
    è tenuta a pubblicare sul proprio sito gli estremi della polizza assicurativa per la responsabilità
    civile verso terzi e verso i prestatori d'opera, con l'indicazione della compagnia, della classe
    di rischio e dei massimali.</p>
    <div class="stat-bar mt-6" style="border-radius:var(--r-lg)"><div class="wrap" style="padding:0">
      <div class="stat-bar__grid" style="grid-template-columns:repeat(2,1fr)">
        <div class="stat-bar__item" data-reveal>
          <div class="stat-n"><span data-count="2000000" data-plain>2.000.000</span><span class="stat-suffix"> €</span></div>
          <p class="stat-bar__lbl">il massimale della polizza RC professionale</p></div>
        <div class="stat-bar__item" data-reveal style="--d:70ms">
          <div class="stat-n"><span data-plain>0</span></div>
          <p class="stat-bar__lbl">i contenziosi con i pazienti negli ultimi cinque anni</p></div>
      </div>
    </div></div>
    <ul class="ticks mt-6">
      <li>{ico('check')}<span>Polizza n. <b>2024/03/2585668</b>, <b>Reale Mutua Assicurazioni</b></span></li>
      <li>{ico('check')}<span>Decorrenza 31/12/2024, scadenza il 31/12 di ogni anno</span></li>
    </ul>
    <p class="mt-6">Ai sensi dell'art. 4, comma 3, della stessa legge, la struttura pubblica i dati
    sui risarcimenti erogati nell'ultimo quinquennio. <b>Negli ultimi cinque anni l'Ambulatorio
    Dentistico Dr. Piccardo U. S.r.l. non ha avuto contenziosi con i pazienti e non ha erogato
    risarcimenti</b>, né diretti né tramite la compagnia assicurativa.</p>

    <h3 id="informazione">Natura delle informazioni pubblicate</h3>
    <p>I contenuti di questo sito hanno finalità di informazione sanitaria ai sensi dell'art. 9 della
    Legge 24/2017 e delle linee guida della FNOMCeO. Non costituiscono in alcun caso diagnosi,
    prescrizione o sostituto della visita medica. Le immagini dei casi clinici si riferiscono a pazienti
    trattati presso la struttura; i risultati variano da paziente a paziente e non sono garantiti.</p>

    <h3 id="fesr">Cofinanziamento europeo</h3>
    <figure class="mt-4"><img src="assets/img/brand/fesr.webp" width="720" height="329" loading="lazy"
      alt="Loghi di Coesione Italia 21-27 Liguria, Unione europea, Repubblica Italiana, Regione Liguria e FESR"
      style="max-width:26rem;height:auto;background:#fff;border-radius:12px;padding:.75rem"></figure>
    <p>Progetto «Ambulatorio Dentistico Dr. Piccardo: investimenti per digitalizzare e informatizzare
    l'impresa», cofinanziato dall'Unione europea con il Fondo europeo di sviluppo regionale, PR Liguria
    FESR 2021-2027, Priorità 1, Obiettivo specifico 1.2, Azione 1.2.3 (sostenere l'introduzione di
    pratiche e tecnologie digitali nelle imprese). Investimento: acquisto di strumentazione
    informatica hardware e consulenza informatica specialistica per il digital marketing.
    Completato a ottobre 2024.</p>
  </div>
</section>'''
    out += '</main>' + footer(d)
    return out


# ═══════════════════════════════════════════════════════════════════ 404
def pagina404():
    d = 0
    out = head(d, "Pagina non trovata | Studio Piccardo",
               "La pagina richiesta non esiste. Dalla home e dall'elenco dei trattamenti si arriva a tutte le pagine del sito.",
               "404.html")
    out += header(d)
    out += f'''<main id="main">
<section class="section center" style="padding-top:calc(var(--header-h) + 6rem)">
  <div class="wrap" style="max-width:38rem">
    <svg viewBox="0 0 320 150" class="dg" role="img" aria-label="Un dente fuori dalla sua arcata"
         style="max-width:20rem;margin-inline:auto" data-reveal>
      <style>.n404{{font-family:'Fraunces',serif;font-size:64px;font-weight:600;fill:#EAE5DC}}</style>
      <text class="n404" x="18" y="104">4</text><text class="n404" x="232" y="104">4</text>
      <path d="M84 96a76 40 0 0 1 152 0" fill="none" stroke="#E9C9C4" stroke-width="10" stroke-linecap="round"/>
      <g fill="#FBFAF7" stroke="#DDD9D2" stroke-width="1.2">
        <rect x="96" y="70" width="17" height="24" rx="4" transform="rotate(-34 104 82)"/>
        <rect x="122" y="60" width="18" height="26" rx="4" transform="rotate(-19 131 73)"/>
        <rect x="186" y="60" width="18" height="26" rx="4" transform="rotate(19 195 73)"/>
        <rect x="211" y="70" width="17" height="24" rx="4" transform="rotate(34 219 82)"/>
      </g>
      <g fill="none" stroke="#B4D3EC" stroke-width="1.4" stroke-dasharray="4 4">
        <rect x="151" y="52" width="20" height="28" rx="5"/>
      </g>
      <g class="dg-pop">
        <rect x="146" y="16" width="22" height="30" rx="5" fill="#FBFAF7" stroke="#2A7CBF"
              stroke-width="1.5" transform="rotate(14 157 31)"/>
      </g>
      <path class="dg-draw" d="M162 46q6 -8 2 -14" fill="none" stroke="#2A7CBF" stroke-width="1.4"
            stroke-dasharray="20" stroke-dashoffset="20"/>
    </svg>
    <h1 class="mt-6">Pagina non trovata</h1>
    <p class="lead mt-6">L'indirizzo non corrisponde a nessuna pagina del sito. Dalla home e
    dall'elenco dei trattamenti si arriva a tutte le altre.</p>
    <div class="hero__cta" style="justify-content:center">
      <a class="btn btn--lg" href="index.html">Torna alla home</a>
      <a class="btn btn--lg btn--ghost" href="trattamenti.html">Tutti i trattamenti</a>
      <a class="btn btn--lg btn--ghost" href="tel:{S['tel']}">{ico('telefono')} {S['tel_display']}</a>
    </div>
  </div>
</section>'''
    out += '</main>' + footer(d)
    return out
