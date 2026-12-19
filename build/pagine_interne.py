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

    # ── fa per te?
    si = "".join(f'<li>{x}</li>' for x in t["fit_yes"])
    no = "".join(f'<li>{x}</li>' for x in t["fit_no"])
    out += f'''
<section class="section">
  <div class="wrap">
    <div class="section-head" data-reveal>
      <span class="eyebrow">Onestamente</span>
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
      <span class="eyebrow">Le prove</span>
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
    <h1 class="mt-4" data-reveal style="--d:60ms">Dalla seduta di igiene alla riabilitazione su impianti</h1>
    <p class="lead mt-6" data-reveal style="--d:120ms">Dieci schede, una per disciplina: che cosa
    comporta il trattamento, quanto dura, quale clinico lo esegue e quanto costa a tariffario.
    La prima visita costa 110 euro in tutti i casi.</p>
  </div>
</section>
<section class="section" style="padding-top:0"><div class="wrap">{sezioni}</div></section>'''
    out += blocco_convenzioni(d)
    out += cta_finale(d)
    out += '</main>' + footer(d)
    return out


# ══════════════════════════════════════════════════════════════ LO STUDIO
STUDIO_SEZIONI = [
    dict(id="tecnologia", occhiello="Diagnosi", titolo="La TAC per l'impianto si fa nella stessa visita",
         testo="""<p>Sala raggi interna con <b>TAC Cone Beam 3D</b>, ortopantomografo con braccio tele e teleradiografo, tutti digitali.
         Consente radiografie tridimensionali delle ossa facciali, panoramiche anche pediatriche, teleradiografie del cranio per l'ortodonzia, radiografie dei seni mascellari, dell'articolazione temporo-mandibolare e del carpo.</p>
         <p>Tutti i sistemi radiografici sono digitali, con un <b>abbattimento superiore all'80% della dose</b> rispetto alla pellicola tradizionale.
         Le radiografie e la TAC si fanno in questa stanza, e la diagnosi si chiude nella stessa seduta.</p>""",
         dati=[("TAC 3D", "Cone Beam, ossa facciali"), ("−80%", "dose radiante"), ("Scanner", "niente paste da impronta")],
         foto=("sala-raggi-ampia", "La sala raggi dello studio, con la TAC Cone Beam e l'ortopantomografo",
               "La sala raggi. Le radiografie e la TAC si eseguono qui, nella stessa seduta della visita.",
               720, 362)),
    dict(id="sterilizzazione", occhiello="Sicurezza biologica", titolo="Ogni strumento arriva da te <span class='accent-i'>sigillato e datato</span>",
         testo="""<p>Sala di sterilizzazione separata, con pareti in smalto lavabile e disinfettabile
         certificate <b>HACCP UNI 11021:2002</b>. Due autoclavi di classe B, protocolli ISO 9001, e ogni kit
         imbustato ed etichettato con tracciabilità individuale.</p>
         <p>A ogni cambio paziente si sostituiscono le pellicole protettive su maniglie, lampada e tastiere,
         si disinfettano le superfici e le componenti idriche del riunito. Il monouso, cioè tovaglioli, aspirasaliva,
         guanti e puntali, viene smaltito a fine seduta.</p>""",
         dati=[("2", "autoclavi classe B"), ("135 °C", "2 atm · 15 min"), ("ISO 9001", "tracciabilità")],
         diagramma="sterilizzazione",
         foto=("sterilizzazione", "Un'autoclave nella sala di sterilizzazione dello studio, con il protocollo appeso accanto",
               "La sala di sterilizzazione: una delle due autoclavi di classe B.", 460, 358)),
    dict(id="laboratorio", occhiello="Protesi", titolo="I ritocchi alla protesi si fanno mentre aspetti",
         testo="""<p>Laboratorio odontotecnico interno <b>iscritto al Ministero della Salute</b>, dove si realizzano
         protesi mobili, riparazioni immediate e tutte le protesi fisse in zirconia o composito con tecnologia CAD-CAM.</p>
         <p>In pratica: le prove si fanno mentre sei sulla poltrona, i ritocchi cromatici si eseguono sul momento
         e una protesi rotta si ripara <b>in giornata</b>, senza spedizioni e senza attese.</p>""",
         dati=[("CAD-CAM", "zirconia e composito"), ("Stesso giorno", "riparazioni"), ("Min. Salute", "lab. iscritto")],
         foto=("laboratorio", "Il banco del laboratorio odontotecnico interno, con gli strumenti in uso",
               "Il banco del laboratorio, dentro lo studio. Le corone in zirconia nascono qui.",
               454, 303)),
    dict(id="sicurezza", occhiello="Emergenze mediche", titolo="Attrezzati come un ambulatorio di emergenza",
         testo="""<p>Defibrillatore automatico, ossigeno, pallone ambu e cannule orofaringee, pulsossimetro,
         misuratori di pressione da braccio e da polso, misuratore digitale della glicemia e dell'INR.</p>
         <p>Quattordici farmaci d'emergenza organizzati in scatole dedicate, una per ciascun quadro clinico:
         arresto cardiaco e respiratorio, lipotimia, angina, aritmie, infarto, crisi ipertensiva, edema polmonare,
         crisi asmatica, shock anafilattico, crisi epilettica, ictus, crisi ipoglicemica, emorragie da anticoagulanti.</p>
         <p><b>Tutto il personale è formato BLSD</b> e ogni mese si tiene una riunione con esercitazione pratica
         su manichino e defibrillatore trainer, perché una manovra si ricorda con le mani.</p>""",
         dati=[("DAE", "defibrillatore in sede"), ("14", "farmaci d'emergenza"), ("Ogni mese", "esercitazione")],
         foto_doppia=[("defibrillatore", "Il defibrillatore semiautomatico appeso alla parete, sotto il cartello DAE",
                       "Il defibrillatore, in sala d'attesa.", 230, 307),
                      ("carrello-emergenze", "Il carrello delle emergenze con le scatole dei farmaci",
                       "Il carrello: una scatola per ciascun quadro clinico.", 224, 204)]),
    dict(id="continuita", occhiello="Continuità", titolo="L'intervento va avanti anche se salta la corrente",
         testo="""<p>Un gruppo di continuità UPS garantisce alle tre zone operative <b>tre ore di autonomia</b>
         in caso di black-out. Significa che un intervento iniziato si porta a termine.</p>
         <p>Lo studio dispone inoltre di un piano antincendio a norma.</p>""",
         dati=[("3 ore", "di autonomia elettrica"), ("3", "zone operative protette")],
         foto=("ups", "Il gruppo di continuità dello studio", "Il gruppo di continuità.", 301, 318)),
    dict(id="accessibilita", occhiello="Accesso", titolo="Dalla strada alla poltrona <span class='accent-i'>è tutto in piano</span>",
         testo="""<p>Circa 300 mq al piano terra con accesso diretto dalla strada. L'intera struttura è stata
         progettata e realizzata ai fini del superamento e dell'eliminazione delle barriere architettoniche,
         nel rispetto del <b>D.M. 236/89</b>.</p>
         <p>Il servizio igienico è progettato per l'uso in autonomia da parte di una persona in carrozzina,
         con <b>sistema di allarme</b> e <b>mappa tattile in Braille</b>, e ha anche il fasciatoio. In sala
         d'attesa ci sono un'area gioco per i bambini, spazio di manovra e una <b>carrozzina a
         disposizione</b>. Per chi resta a casa è attivo il <b>servizio a domicilio</b>, con riunito
         portatile, anche presso case di cura.</p>""",
         dati=[("300 mq", "al piano terra"), ("236/89", "norma sulle barriere"), ("A domicilio", "su richiesta")],
         foto_doppia=[("sala-attesa", "La sala d'attesa con i diplomi alle pareti e la carrozzina a disposizione",
                       "La sala d'attesa, con la carrozzina.", 332, 394),
                      ("bagno", "Il bagno attrezzato con maniglioni e lavabo accessibile",
                       "Il bagno attrezzato.", 455, 607)]),
    dict(id="parcheggio", occhiello="Parcheggio", titolo="Parcheggi nel cortile, <span class='accent-i'>gratis</span>",
         testo="""<p>Nel cortile interno attiguo allo studio sono disponibili <b>tre posti auto riservati ai pazienti,
         gratuiti e prenotabili</b> chiamando la segreteria quando fissi l'appuntamento.</p>
         <p>In alternativa c'è il parcheggio di Piazza della Vittoria. La stazione Brignole è a 670 metri,
         e sedici linee di autobus fermano in Via XX Settembre o in Via Macaggi.</p>""",
         dati=[("3", "posti auto gratuiti"), ("670 m", "da Brignole a piedi"), ("16", "linee di autobus")],
         foto=("cortile", "Il cortile interno con il posto auto e l'ingresso dello studio",
               "Il cortile interno di Via Maragliano 5: tre posti riservati ai pazienti.",
               720, 479)),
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
      <dl class="keyfacts mt-8" style="grid-template-columns:repeat({len(s['dati'])},1fr)">{dati}</dl>
    </div>
    {media}
    {dia}
  </div>
</section>'''

    out = head(d, "Lo studio: tecnologia, sterilizzazione e sicurezza | Piccardo",
               "300 mq in Genova centro: TAC Cone Beam 3D, laboratorio odontotecnico interno, sterilizzazione ISO 9001, defibrillatore, UPS 3 ore, accesso in piano, 3 posti auto.",
               "studio.html")
    out += header(d, "studio")
    out += f'''<main id="main">
<section class="pagehero pagehero--cura">
  <span class="pagehero__mark">{ico("scan")}</span>
  <div class="wrap" style="max-width:54rem">
    {breadcrumb(d, [("Lo studio", None)])}
    <span class="eyebrow" data-reveal>Lo studio</span>
    <h1 class="mt-4" data-reveal style="--d:60ms">La sala raggi, il laboratorio e i sette clinici stanno dietro la stessa porta</h1>
    <p class="lead mt-6" data-reveal style="--d:120ms">Circa 300 metri quadri al piano terra, in
    Via Maragliano 5. Dentro ci sono la TAC Cone Beam tridimensionale, il laboratorio odontotecnico
    iscritto al Ministero della Salute, la sala di sterilizzazione separata e tre zone operative
    con un gruppo di continuità dedicato.</p>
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
          sala raggi, sterilizzazione e laboratorio sono tutti su Google Street View. In sala d'attesa
          sono appesi i diplomi di laurea, i master e le specializzazioni di tutta l'équipe, e c'è
          il wi-fi con password.</p>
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
    clinici = [m for m in TEAM if m["cv"] or m["sintesi"]]
    staff = [m for m in TEAM if not (m["cv"] or m["sintesi"])]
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
    <h1 class="mt-4" data-reveal style="--d:60ms">Chi ti curerà?</h1>
    <p class="lead mt-6" data-reveal style="--d:120ms">La Dott.ssa Gibelli fa solo ortodonzia dal
    2003. Il Dott. De Giovanni opera e pubblica: quattro lavori indicizzati su PubMed. La Dott.ssa
    Tuo si occupa dei bambini ed è referente per la Liguria della Società Italiana di Odontoiatria
    Infantile.</p>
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
        <li>{ico('check')}<span>Master II livello in <b style="color:#FFFDF9">Implantoprotesi</b>. Università di Genova, 110/110</span></li>
        <li>{ico('check')}<span>Master II livello in <b style="color:#FFFDF9">Sedazione ed emergenze</b>. Università di Padova</span></li>
        <li>{ico('check')}<span>Master II livello in <b style="color:#FFFDF9">Chirurgia orale e d'urgenza</b>. Università di Pisa</span></li>
        <li>{ico('check')}<span>Master II livello in <b style="color:#FFFDF9">Implantologia digitale</b>. Università di Padova</span></li>
        <li>{ico('check')}<span>Master II livello in <b style="color:#FFFDF9">Direzione e Management delle Aziende Sanitarie</b>. LUM Jean Monnet</span></li>
        <li>{ico('check')}<span>Specializzazione in <b style="color:#FFFDF9">Ortognatodonzia</b>. Università di Milano, 70/70</span></li>
        <li>{ico('check')}<span><b style="color:#FFFDF9">Quattro pubblicazioni</b> indicizzate del Dott. De Giovanni (J Clin Med, J Pers Med, Materials, J Prosthodont Res)</span></li>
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
  <span class="pagehero__mark">{ico("euro")}</span>
  <div class="wrap" style="max-width:54rem">
    {breadcrumb(d, [("Prezzi", None)])}
    <span class="eyebrow" data-reveal>Prezzi</span>
    <h1 class="mt-4" data-reveal style="--d:60ms">Il tariffario completo, voce per voce</h1>
    <p class="lead mt-6" data-reveal style="--d:120ms">Trentasei prestazioni con il loro costo,
    dalla prima visita alla riabilitazione su impianti. Dopo la visita il piano di cura arriva
    scritto, con le voci una per una e il totale.</p>
    <div class="hero__cta" data-reveal style="--d:180ms">
      <a class="btn btn--lg" href="#preventivo">Preventivo online gratuito</a>
      <a class="btn btn--lg btn--ghost" href="{S['booking']}" target="_blank" rel="noopener">Prenota la prima visita</a>
    </div>
  </div>
</section>

<section class="section-sm">
  <div class="wrap">
    <div class="dg-box" data-reveal>{diagramma('preventivo')}</div>
    <div class="grid g3 mt-12" data-stagger="80">
      <article class="card" data-reveal><div class="icon-box">{ico('documento')}</div>
        <h3 class="mt-6">Un preventivo scritto, voce per voce</h3>
        <p class="mt-2">Al termine della prima visita ti consegniamo un piano di cura su carta, con
        ogni lavorazione elencata singolarmente, il tempo previsto, le alternative possibili e il
        totale. Ogni voce ha la sua cifra accanto: se una dipende da un
        esame che ancora manca, te lo scriviamo e ti diciamo quando la sapremo.</p></article>
      <article class="card" data-reveal><div class="icon-box icon-box--accent">{ico('euro')}</div>
        <h3 class="mt-6">Fino a 5.000 euro puoi rateizzare a tasso zero</h3>
        <p class="mt-2">Il finanziamento arriva a trentasei rate senza interessi. Sopra i cinquemila
        euro passa a tasso agevolato, con condizioni che dipendono dall'istituto convenzionato. La
        pratica si apre in segreteria e la risposta arriva in genere in giornata. In alternativa
        c'è <b>Pagodil</b>, che dilaziona la spesa in dodici rate direttamente dal bancomat.</p></article>
      <article class="card" data-reveal><div class="icon-box">{ico('scudo')}</div>
        <h3 class="mt-6">Il 19 per cento torna con la dichiarazione</h3>
        <p class="mt-2">Le spese odontoiatriche rientrano fra gli oneri detraibili, quindi una parte
        di quanto spendi la recuperi l'anno successivo. La ricevuta fiscale riporta l'importo
        pagato ed è il documento che serve per la detrazione.</p></article>
    </div>
  </div>
</section>

<section class="section" id="finanziamenti">
  <div class="wrap">
    <div class="calc" id="calc" data-reveal>
      <div class="calc__grid">
        <div>
          <span class="eyebrow is-bare" style="color:var(--brand-200)">Calcola la rata</span>
          <h2 class="mt-4" style="color:#FFFDF9">Quanto pagheresti ogni mese</h2>
          <div class="mt-8">
            <label for="calc-importo">Importo del piano di cura</label>
            <div class="calc__amount" id="calc-importo-val">3.500 €</div>
            <input type="range" id="calc-importo" min="500" max="12000" step="100" value="3500"
                   aria-label="Importo del piano di cura in euro">
            <div class="between xs" style="color:var(--su-scuro-3)"><span>500 €</span><span>12.000 €</span></div>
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
          <p class="xs mt-6" id="calc-nota" style="color:var(--su-scuro-2)">Tasso 0. TAN 0%, importo fino a 5.000 €</p>
        </div>
      </div>
      <p class="xs mt-8" style="color:var(--su-scuro-3);border-top:1px solid rgba(255,255,255,.1);padding-top:1rem">
        Simulazione indicativa a scopo informativo, non costituisce offerta contrattuale ai sensi del
        D.lgs. 385/1993. Il tasso 0 si applica a importi fino a 5.000 €; oltre tale soglia il calcolo qui
        mostrato è una stima prudenziale su TAN 4,9%. Condizioni, TAEG e fattibilità sono determinati
        dall'istituto finanziario convenzionato. Chiedi il piano esatto in segreteria.
      </p>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0" id="tariffario-sez">
  <div class="wrap">
    <div class="section-head" data-reveal>
      <span class="eyebrow">Tariffario</span>
      <h2 class="mt-4">Ogni prestazione, con il suo prezzo</h2>
      <p class="lead">Per le prestazioni non in elenco, chiedi in segreteria.</p>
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
    <p class="xs muted mt-6">Si paga in contanti, bancomat, carta di credito, assegno, con il finanziamento o con la propria convenzione. Prezzi in euro, IVA esente ai sensi dell'art. 10 DPR 633/72. Per le prestazioni non
    elencate rivolgersi alla segreteria. I prezzi possono variare in funzione della complessità del caso:
    l'importo definitivo è quello indicato nel preventivo scritto consegnato dopo la prima visita.</p>
  </div>
</section>

<section class="section bg-paper2" id="convenzioni">
  <div class="wrap">
    <div class="section-head is-center" data-reveal>
      <span class="eyebrow is-bare">Convenzioni</span>
      <h2 class="mt-4">I fondi e le casse sanitarie convenzionate</h2>
      <p class="lead">Portane gli estremi quando prenoti: apriamo noi la pratica e prepariamo i documenti,
      e in molti casi la quota coperta viene già scalata dal preventivo.</p>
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
    out += blocco_recensioni(d, limite=99, titolo="La parola ai pazienti", occhiello="Google · Facebook")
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
               "Studio dentistico in Via Maragliano 5, Genova centro. Telefono 010 5959492, WhatsApp, prenotazione online. Aperti lunedì-sabato 8:00-20:30. Tre posti auto gratuiti.",
               "contatti.html")
    out += header(d, "contatti")
    out += f'''<main id="main">
<section class="pagehero pagehero--cura">
  <span class="pagehero__mark">{ico("pin")}</span>
  <div class="wrap" style="max-width:54rem">
    {breadcrumb(d, [("Contatti", None)])}
    <span class="eyebrow" data-reveal>Contatti</span>
    <h1 class="mt-4" data-reveal style="--d:60ms">Ci trovi dal lunedì al sabato, <span class="accent-i">fino alle 20:30</span></h1>
    <p class="lead mt-6" data-reveal style="--d:120ms">Al telefono trovi Carlotta. Su WhatsApp
    puoi scrivere anche di sera e ti richiamiamo alla prima apertura. Il calendario online
    resta aperto a qualunque ora.</p>
  </div>
</section>

<section class="section-sm">
  <div class="wrap" style="max-width:52rem">
    <div class="dg-box" data-reveal>{diagramma('orari')}</div>
  </div>
</section>

<section class="section-sm">
  <div class="wrap">
    <div class="contact-cards" data-stagger="80">
      <a class="ccard" href="tel:{S['tel']}" data-reveal>
        <div class="icon-box">{ico('telefono')}</div>
        <div class="ccard__val mt-4">{S['tel_display']}<small>Dal lunedì al sabato, 8:00-20:30. Risponde la segreteria dello studio.</small></div>
        <span class="link-arrow mt-4">Chiama adesso {ico('freccia')}</span>
      </a>
      <a class="ccard" href="{wa_link()}" target="_blank" rel="noopener" data-reveal>
        <div class="icon-box">{ico('whatsapp')}</div>
        <div class="ccard__val mt-4">{S['whatsapp_display']}<small>Scrivici quando vuoi, anche di sera. Ti rispondiamo alla prima apertura utile.</small></div>
        <span class="link-arrow mt-4">Apri WhatsApp {ico('freccia')}</span>
      </a>
      <a class="ccard" href="{S['booking']}" target="_blank" rel="noopener" data-reveal>
        <div class="icon-box icon-box--accent">{ico('calendario')}</div>
        <div class="ccard__val mt-4">Prenota online<small>Scegli tu il giorno e l'orario, ventiquattro ore su ventiquattro.</small></div>
        <span class="link-arrow mt-4">Vai al calendario {ico('freccia')}</span>
      </a>
    </div>
    <div class="ribbon mt-8" data-reveal>{ico('pronto')}<span>
      <b>Hai male adesso?</b> Chiama subito il <a href="tel:{S['tel']}" style="color:inherit;text-decoration:underline">{S['tel_display']}</a>:
      chiamare presto nella giornata aiuta a trovare spazio. <a href="trattamenti/urgenze.html" style="color:inherit;text-decoration:underline">Cosa fare nell'attesa</a>.
    </span></div>
  </div>
</section>'''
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
    <p>{S['ragione_sociale']}, {S['via']}, {S['cap']} {S['citta']} (IT).<br>
    Telefono {S['tel_display']}.<br>
    {S['autorizzazione']}.<br>
    Direttore Sanitario: {S['dir_san']}.</p>
    <p class="da-completare">{ico('info')}<span><b>Da completare:</b> partita IVA, numero REA,
    indirizzo PEC e indirizzo email. Vanno inseriti prima della pubblicazione.</span></p>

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
    <p>Questo sito non utilizza cookie di profilazione propri.</p>
    <p class="da-completare">{ico('info')}<span><b>Da completare:</b> l'elenco dei cookie tecnici e
    degli strumenti di misurazione effettivamente attivi, insieme al banner di consenso conforme alle
    Linee guida del Garante del 10 giugno 2021. Il vecchio sito usava un pixel Meta senza raccolta
    del consenso.</span></p>
    <p>Le mappe e i tour virtuali incorporati sono forniti da Google Maps: la loro visualizzazione
    comporta un collegamento ai server di Google. Si consiglia di caricarli previo consenso.</p>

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
    <p class="da-completare">{ico('info')}<span><b>Da verificare alla pubblicazione:</b> i dati della
    polizza sono ripresi dal sito attuale e vanno confermati alla data di messa online, perché la
    scadenza è annuale.</span></p>

    <h3 id="informazione">Natura delle informazioni pubblicate</h3>
    <p>I contenuti di questo sito hanno finalità di informazione sanitaria ai sensi dell'art. 9 della
    Legge 24/2017 e delle linee guida della FNOMCeO. Non costituiscono in alcun caso diagnosi,
    prescrizione o sostituto della visita medica. Le immagini di casi clinici si riferiscono a pazienti
    realmente trattati presso la struttura, pubblicate previo consenso informato scritto; i risultati
    variano da paziente a paziente e non sono garantiti.</p>
  </div>
</section>'''
    out += '</main>' + footer(d)
    return out


# ═══════════════════════════════════════════════════════════════════ 404
def pagina404():
    d = 0
    out = head(d, "Pagina non trovata | Studio Piccardo",
               "Quello che cercavi si è spostato altrove. Riparti dalla home, dall'elenco dei trattamenti, oppure chiamaci allo 010 5959492.",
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
    <h1 class="mt-6">Questa pagina si è spostata</h1>
    <p class="lead mt-6">L'indirizzo non corrisponde più a nulla. Da qui si riparte dalla home
    o dall'elenco dei trattamenti; in segreteria sanno dire dov'è finita la pagina che cercavi.</p>
    <div class="hero__cta" style="justify-content:center">
      <a class="btn btn--lg" href="index.html">Torna alla home</a>
      <a class="btn btn--lg btn--ghost" href="trattamenti.html">Tutti i trattamenti</a>
      <a class="btn btn--lg btn--ghost" href="tel:{S['tel']}">{ico('telefono')} {S['tel_display']}</a>
    </div>
  </div>
</section>'''
    out += '</main>' + footer(d)
    return out
