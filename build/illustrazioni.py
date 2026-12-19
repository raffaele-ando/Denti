# -*- coding: utf-8 -*-
"""Illustrazioni in sequenza delle pagine dei trattamenti.

Ogni sequenza è un elenco di quattro passi. Ogni passo ha un disegno, un
numero, un titolo e un testo: il testo è HTML, non dentro il disegno, così
su telefono resta alla grandezza normale di lettura e i passi vanno in due
colonne invece di rimpicciolirsi in una striscia.

Una sola grammatica per tutti i disegni:
- lo stesso dente (un molare, in sezione quando serve vedere smalto,
  dentina e polpa; un incisivo per il trauma e per la vista frontale);
- la stessa scena in sezione: osso sotto, gengiva al colletto;
- contorni scuri a 2,2 px su un riquadro di 200 × 170, leggibili anche a
  170 px di larghezza;
- un solo colore d'azione (il blu del marchio) e il rosso solo per la
  malattia;
- fra un passo e il successivo cambia una cosa sola, e si vede.
"""
import math

INK = "#0B1A28"
SW = 2.2
SMALTO = "#FFFFFF"
DENTINA = "#F5E7CF"
POLPA = "#EF9F95"
POLPA_MALATA = "#C4342E"
NECROSI = "#8C7B70"
GENGIVA = "#F2B7AE"
GENGIVA_SCURA = "#D98A80"
OSSO = "#EFE5D3"
OSSO_PUNTI = "#E0D0B4"
TITANIO = "#134B7A"
TITANIO_CHIARO = "#5C8DB8"
BLU = "#2A7CBF"
BLU_CHIARO = "#DBEAF7"
CARIE = "#7A5230"
CARIE_CHIARA = "#B08655"
PELLE = "#F3D3C2"
G = 92  # linea della gengiva nella scena in sezione

# ── il molare: coordinate locali, colletto a y = 46 ───────────────────────
M_TUTTO = ("M6,46 C3,34 1,20 4,10 C6,3 13,1 19,4 C24,7 27,7 30,5 C33,3 36,3 40,5 "
           "C44,7 47,1 53,3 C58,6 59,18 57,30 C56,38 55,43 54,46 C53,62 52,82 49,100 "
           "C48,106 42,106 41,100 C40,86 39,70 35,62 C33,58 27,58 25,62 C21,70 20,86 19,100 "
           "C18,106 12,106 11,100 C9,82 7,62 6,46 Z")
M_CORONA = ("M6,46 C3,34 1,20 4,10 C6,3 13,1 19,4 C24,7 27,7 30,5 C33,3 36,3 40,5 "
            "C44,7 47,1 53,3 C58,6 59,18 57,30 C56,38 55,43 54,46 Z")
M_CORONA_DENTINA = ("M10,46 C8,34 7,23 9,14 C11,9 16,9 20,11 C25,13 35,13 40,11 "
                    "C45,9 50,9 51,14 C53,23 52,34 50,46 Z")
M_RADICE = ("M6,46 L54,46 C53,62 52,82 49,100 C48,106 42,106 41,100 C40,86 39,70 35,62 "
            "C33,58 27,58 25,62 C21,70 20,86 19,100 C18,106 12,106 11,100 C9,82 7,62 6,46 Z")
M_POLPA = ("M19,30 C19,23 41,23 41,30 L41,41 C41,45 39,47 38,51 C41,66 43,83 45,97 "
           "L43,98 C39,84 36,68 33,57 L27,57 C24,68 21,84 17,98 L15,97 C17,83 19,66 22,51 "
           "C21,47 19,45 19,41 Z")
M_MONCONE = "M12,46 L15,24 Q16,19 21,19 L39,19 Q44,19 45,24 L48,46 Z"

# ── l'incisivo di profilo: colletto a y = 40 ─────────────────────────────
I_TUTTO = ("M4,40 C2,28 2,12 6,4 C9,0 17,0 20,4 C24,12 24,28 22,40 "
           "C21,62 17,86 14,98 C13,101 11,101 10,98 C8,86 5,62 4,40 Z")
I_CORONA = "M4,40 C2,28 2,12 6,4 C9,0 17,0 20,4 C24,12 24,28 22,40 Z"


def _g(x, y, s, inner, extra=""):
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{inner}</g>'
    # l'animazione CSS sostituirebbe il transform del gruppo: va su un gruppo esterno
    return f'<g{extra}>{g}</g>' if extra else g


def molare(x, gengiva=G, s=1.0, sezione=False, stato=None, polpa=None, moncone=False,
           solo_corona=False, extra=""):
    """Molare con il colletto alla quota della gengiva."""
    y = gengiva - 46 * s
    w = SW / s
    if solo_corona:
        inner = f'<path d="{M_CORONA}" fill="{SMALTO}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>'
        return _g(x, y, s, inner, extra)
    if moncone:
        inner = (f'<path d="{M_RADICE}" fill="{DENTINA}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>'
                 f'<path d="{M_MONCONE}" fill="{DENTINA}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>')
        return _g(x, y, s, inner, extra)
    if not sezione:
        inner = f'<path d="{M_TUTTO}" fill="{SMALTO}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>'
        return _g(x, y, s, inner, extra)
    col_polpa = polpa or POLPA
    inner = (f'<path d="{M_TUTTO}" fill="{DENTINA}"/>'
             f'<path d="{M_CORONA}" fill="{SMALTO}"/>'
             f'<path d="{M_CORONA_DENTINA}" fill="{DENTINA}"/>'
             f'<path d="{M_POLPA}" fill="{col_polpa}"/>')
    if stato:
        inner += stato
    inner += f'<path d="{M_TUTTO}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>'
    return _g(x, y, s, inner, extra)


def scena(denti="", sopra="", sotto_gengiva=""):
    """Osso, denti, gengiva: l'ordine conta, la gengiva copre il colletto."""
    punti = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{OSSO_PUNTI}"/>'
                    for x, y, r in [(18, 128, 2.4), (44, 150, 1.8), (92, 140, 2.2), (150, 156, 2),
                                    (176, 124, 2.6), (120, 118, 1.6), (64, 112, 1.6), (186, 150, 1.8)])
    return (f'<rect x="0" y="{G + 3}" width="200" height="{170 - G}" fill="{OSSO}"/>{punti}'
            f'{sotto_gengiva}{denti}'
            f'<path d="M0,{G - 4} Q8,{G - 7} 16,{G - 4} L200,{G - 4} L200,{G + 7} L0,{G + 7} Z" '
            f'fill="{GENGIVA}"/>'
            f'<path d="M0,{G - 4} L200,{G - 4}" stroke="{GENGIVA_SCURA}" stroke-width="1.4"/>'
            f'{sopra}')


def freccia(x1, y1, x2, y2, col=BLU, w=2.6, cls="sq-draw"):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - 9 * math.cos(a - .45), y2 - 9 * math.sin(a - .45))
    p2 = (x2 - 9 * math.cos(a + .45), y2 - 9 * math.sin(a + .45))
    return (f'<g class="{cls}"><path d="M{x1},{y1} L{x2},{y2}" stroke="{col}" stroke-width="{w}" '
            f'stroke-linecap="round" fill="none" pathLength="1"/>'
            f'<path d="M{p1[0]:.1f},{p1[1]:.1f} L{x2},{y2} L{p2[0]:.1f},{p2[1]:.1f}" stroke="{col}" '
            f'stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none"/></g>')


def spunta(x, y, r=13):
    return (f'<g class="sq-pop"><circle cx="{x}" cy="{y}" r="{r}" fill="{BLU}"/>'
            f'<path d="M{x - r * .42:.1f},{y + r * .02:.1f} l{r * .3:.1f},{r * .3:.1f} {r * .55:.1f},-{r * .58:.1f}" '
            f'stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')


def divieto(x, y, r=13):
    return (f'<g class="sq-pop"><circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{POLPA_MALATA}" stroke-width="2.6"/>'
            f'<path d="M{x - r * .66:.1f},{y - r * .66:.1f} L{x + r * .66:.1f},{y + r * .66:.1f}" stroke="{POLPA_MALATA}" '
            f'stroke-width="2.6"/></g>')


def impianto_vite(cx, top, lung=54, larg=17, cls=""):
    h = larg / 2
    corpo = (f'<path d="M{cx - h},{top} L{cx + h},{top} L{cx + h - 1.5},{top + lung - 10} '
             f'Q{cx},{top + lung + 2} {cx - h + 1.5},{top + lung - 10} Z" fill="{TITANIO}"/>')
    spire = "".join(f'<path d="M{cx - h - 2.5},{top + 6 + i * 6.5} L{cx + h + 2.5},{top + 3 + i * 6.5}" '
                    f'stroke="{TITANIO}" stroke-width="3" stroke-linecap="round"/>'
                    for i in range(int((lung - 12) / 6.5)))
    luce = f'<path d="M{cx - 2},{top + 4} L{cx - 3},{top + lung - 14}" stroke="{TITANIO_CHIARO}" stroke-width="2" stroke-linecap="round"/>'
    return f'<g class="{cls}">{corpo}{spire}{luce}</g>'


# ═════════════════════════════════════════════════════════════════ IMPIANTO
def _impianto(i):
    vicini = molare(10, s=.9) + molare(138, s=.9)
    if i == 0:
        # la TAC misura l'osso: altezza e spessore nel punto del dente mancante
        misure = (f'<g class="sq-pop"><path d="M100,{G + 10} L100,160" stroke="{BLU}" stroke-width="2" stroke-dasharray="4 4"/>'
                  f'<path d="M94,{G + 10} L106,{G + 10} M94,160 L106,160" stroke="{BLU}" stroke-width="2.4"/>'
                  f'<path d="M80,128 L120,128" stroke="{BLU}" stroke-width="2" stroke-dasharray="4 4"/>'
                  f'<path d="M80,122 L80,134 M120,122 L120,134" stroke="{BLU}" stroke-width="2.4"/></g>')
        return scena(vicini, sopra=misure)
    if i == 1:
        vite = impianto_vite(100, G + 2, cls="sq-drop")
        return scena(vicini, sotto_gengiva=vite, sopra=freccia(100, 16, 100, G - 14))
    if i == 2:
        alone = (f'<g class="sq-pop"><ellipse cx="100" cy="{G + 32}" rx="22" ry="34" fill="{BLU_CHIARO}" opacity=".9"/>'
                 + "".join(f'<circle cx="{100 + dx}" cy="{G + 32 + dy}" r="2.6" fill="{BLU}"/>'
                           for dx, dy in [(-16, -18), (15, -10), (-17, 6), (16, 14), (-12, 24), (12, 28), (0, 36)])
                 + '</g>')
        return scena(vicini, sotto_gengiva=alone + impianto_vite(100, G + 2))
    # corona sull'impianto, uguale ai denti vicini
    pil = f'<rect x="94" y="{G - 8}" width="12" height="12" fill="{TITANIO_CHIARO}"/>'
    corona = molare(73, s=.9, solo_corona=True, extra=' class="sq-drop"')
    return scena(vicini + corona, sotto_gengiva=impianto_vite(100, G + 2) + pil)


# ═════════════════════════════════════════════════════════════════════ CARIE
_LESIONI = [
    f'<path d="M26,5 Q30,3 34,5 L33,10 Q30,12 27,10 Z" fill="{CARIE}"/>',
    (f'<path d="M24,5 Q30,2 36,5 L35,12 Q37,18 36,22 Q30,25 24,22 Q23,18 25,12 Z" fill="{CARIE_CHIARA}"/>'
     f'<path d="M25,5 Q30,3 35,5 L34,11 Q30,13 26,11 Z" fill="{CARIE}"/>'),
    (f'<path d="M23,5 Q30,1 37,5 L37,13 Q40,20 39,27 L21,27 Q20,20 23,13 Z" fill="{CARIE_CHIARA}"/>'
     f'<path d="M24,5 Q30,2 36,5 L35,12 Q30,14 25,12 Z" fill="{CARIE}"/>'),
    (f'<path d="M21,5 Q30,0 39,5 L39,14 Q42,21 41,28 L19,28 Q18,21 21,14 Z" fill="{CARIE}"/>'),
]


def _carie(i):
    s = 1.25
    x = 100 - 30 * s
    polpa = [None, None, POLPA_MALATA, NECROSI][i]
    dente = molare(x, s=s, sezione=True, stato=_LESIONI[i], polpa=polpa)
    sopra = ""
    if i == 2:  # dolore: onde che si irradiano
        sopra = ('<g class="sq-pop" stroke="' + POLPA_MALATA + '" stroke-width="2.2" fill="none" stroke-linecap="round">'
                 '<path d="M152,34 q8,8 0,16"/><path d="M160,28 q12,14 0,28"/></g>')
    if i == 3:  # ascesso all'apice della radice
        ax, ay = x + 13 * s, G + (101 - 46) * s
        sopra = (f'<g class="sq-pop"><circle cx="{ax:.1f}" cy="{ay:.1f}" r="13" fill="{POLPA_MALATA}" opacity=".22"/>'
                 f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="7" fill="{POLPA_MALATA}"/></g>')
    return scena(dente, sopra=sopra)


# ═════════════════════════════════════════════════════════════════ CHIRURGIA
def _ottavo(dx=0, dy=0, rot=-62, diviso=False, cls=""):
    """Dente del giudizio inclinato, chiuso nell'osso."""
    t = f"translate({138 + dx} {128 + dy}) rotate({rot}) scale(.74) translate(-30 -52)"
    if not diviso:
        return (f'<g class="{cls}"><g transform="{t}"><path d="{M_TUTTO}" fill="{SMALTO}" stroke="{INK}" '
                f'stroke-width="{SW / .74:.2f}" stroke-linejoin="round"/></g></g>')
    # in due metà, che escono separate
    clip_a = f'<clipPath id="ott-a"><rect x="-10" y="-10" width="40" height="130"/></clipPath>'
    clip_b = f'<clipPath id="ott-b"><rect x="30" y="-10" width="40" height="130"/></clipPath>'
    a = (f'<g transform="translate(-6 -14)"><path d="{M_TUTTO}" clip-path="url(#ott-a)" fill="{SMALTO}" '
         f'stroke="{INK}" stroke-width="{SW / .74:.2f}"/><path d="M30,0 L30,106" stroke="{INK}" stroke-width="{SW / .74:.2f}" clip-path="url(#ott-a)"/></g>')
    b = (f'<g transform="translate(8 -26)"><path d="{M_TUTTO}" clip-path="url(#ott-b)" fill="{SMALTO}" '
         f'stroke="{INK}" stroke-width="{SW / .74:.2f}"/><path d="M30,0 L30,106" stroke="{INK}" stroke-width="{SW / .74:.2f}" clip-path="url(#ott-b)"/></g>')
    return f'<defs>{clip_a}{clip_b}</defs><g class="{cls}"><g transform="{t}">{a}{b}</g></g>'


def _frammenti():
    """Il dente diviso in due parti, già fuori dall'osso."""
    out = ""
    for k, (x, y, r) in enumerate([(132, 44, -16), (170, 40, 14)]):
        lato = "a" if k == 0 else "b"
        clip = (f'<clipPath id="fr-{lato}"><rect x="{-10 if k == 0 else 30}" y="-10" width="40" height="130"/></clipPath>')
        out += (f'<defs>{clip}</defs><g transform="translate({x} {y}) rotate({r}) scale(.6) translate(-30 -52)">'
                f'<path d="{M_TUTTO}" clip-path="url(#fr-{lato})" fill="{SMALTO}" stroke="{INK}" stroke-width="{SW / .6:.2f}"/>'
                f'<path d="M30,2 L30,104" stroke="{INK}" stroke-width="{SW / .6:.2f}" clip-path="url(#fr-{lato})"/></g>')
    return f'<g class="sq-rise">{out}</g>'


_NERVO = (f'<path d="M0,158 C60,150 140,152 200,160" stroke="#E2B53E" stroke-width="7" fill="none"/>'
          f'<path d="M0,158 C60,150 140,152 200,160" stroke="#F7D978" stroke-width="3.5" fill="none"/>')


def _chirurgia(i):
    secondo = molare(4, s=.9)
    if i == 0:
        scan = ('<g class="sq-pop" stroke="' + BLU + '" stroke-width="1.8" stroke-dasharray="5 4" fill="none">'
                '<rect x="86" y="84" width="104" height="82" rx="6"/></g>')
        return scena(secondo, sotto_gengiva=_NERVO + _ottavo(), sopra=scan)
    if i == 1:
        siringa = (f'<g class="sq-drop"><g transform="rotate(32 150 40)">'
                   f'<rect x="138" y="10" width="24" height="44" rx="4" fill="#fff" stroke="{INK}" stroke-width="{SW}"/>'
                   f'<rect x="142" y="26" width="16" height="24" rx="2" fill="{BLU_CHIARO}"/>'
                   f'<path d="M150,54 L150,84" stroke="{INK}" stroke-width="2"/>'
                   f'<path d="M144,10 L144,2 M156,10 L156,2 M140,2 L160,2" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>'
                   f'</g></g>')
        return scena(secondo, sotto_gengiva=_NERVO + _ottavo(), sopra=siringa)
    if i == 2:
        alveolo = f'<path d="M108,108 Q136,98 170,112 Q178,138 150,148 Q116,150 108,108 Z" fill="#D9C7A8"/>'
        lembo = (f'<path d="M104,{G - 4} L168,{G - 4} L168,{G + 7} L104,{G + 7} Z" fill="{OSSO}"/>'
                 f'<path d="M168,{G - 4} Q182,{G - 22} 192,{G - 16}" stroke="{GENGIVA_SCURA}" stroke-width="7" stroke-linecap="round" fill="none"/>')
        return scena(secondo, sotto_gengiva=_NERVO + alveolo,
                     sopra=lembo + _frammenti() + freccia(100, 64, 100, 28))
    punti = "".join(f'<path d="M{x - 5},{G - 7} L{x + 5},{G + 3} M{x + 5},{G - 7} L{x - 5},{G + 3}" '
                    f'stroke="{TITANIO}" stroke-width="2.4" stroke-linecap="round"/>' for x in (118, 136, 154))
    guarigione = "".join(f'<circle cx="{x}" cy="{y}" r="2.2" fill="{OSSO_PUNTI}"/>'
                         for x, y in [(122, 116), (138, 124), (150, 112), (130, 140), (146, 146)])
    return scena(secondo, sotto_gengiva=_NERVO + guarigione,
                 sopra=f'<g class="sq-pop">{punti}</g>' + spunta(174, 40))


# ═══════════════════════════════════════════════════════════════════ PROTESI
def _protesi(i):
    vicini = molare(6, s=.9) + molare(142, s=.9)
    centro = molare(74, s=.9, moncone=True)
    if i == 0:
        cucchiaio = (f'<g class="sq-drop"><path d="M70,46 L70,26 Q70,20 76,20 L124,20 Q130,20 130,26 L130,46 Z" fill="#9CC7E8"/>'
                     f'<path d="M66,50 L66,24 Q66,16 74,16 L126,16 Q134,16 134,24 L134,50" '
                     f'fill="none" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
                     f'<path d="M134,26 L176,26" stroke="{INK}" stroke-width="5" stroke-linecap="round"/></g>'
                     + freccia(100, 2, 100, 12, w=2.2))
        return scena(vicini + centro, sopra=cucchiaio)
    if i == 1:
        schermo = (f'<rect x="22" y="14" width="156" height="104" rx="8" fill="#fff" stroke="{INK}" stroke-width="{SW}"/>'
                   f'<path d="M84,118 L80,134 L120,134 L116,118" fill="#fff" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
                   f'<path d="M66,140 L134,140" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>')
        griglia = "".join(f'<path d="M{x},30 L{x},104" stroke="{BLU_CHIARO}" stroke-width="1"/>' for x in range(48, 160, 14))
        griglia += "".join(f'<path d="M36,{y} L164,{y}" stroke="{BLU_CHIARO}" stroke-width="1"/>' for y in range(32, 106, 14))
        moncone = f'<g transform="translate(70 50)"><path d="{M_MONCONE}" fill="{DENTINA}" stroke="{INK}" stroke-width="1.8"/></g>'
        corona = (f'<g transform="translate(70 24)"><path d="{M_CORONA}" fill="none" stroke="{BLU}" '
                  f'stroke-width="2.4" stroke-dasharray="5 4"/></g>')
        return schermo + griglia + moncone + corona
    if i == 2:
        disco = (f'<circle cx="100" cy="98" r="62" fill="#F7F4EE" stroke="{INK}" stroke-width="{SW}"/>'
                 f'<circle cx="100" cy="98" r="52" fill="none" stroke="#E6E0D4" stroke-width="1.4"/>'
                 f'<g transform="translate(70 70)"><path d="{M_CORONA}" fill="{SMALTO}" stroke="{BLU}" stroke-width="2.4"/></g>')
        fresa = (f'<g class="sq-drop"><rect x="92" y="2" width="16" height="30" rx="3" fill="{TITANIO}"/>'
                 f'<path d="M96,32 L96,50 L100,56 L104,50 L104,32 Z" fill="{TITANIO_CHIARO}" stroke="{TITANIO}" stroke-width="1.4"/></g>')
        return disco + fresa
    corona = molare(73, s=.9, solo_corona=True, extra=' class="sq-drop"')
    return scena(vicini + molare(74, s=.9, moncone=True) + corona, sopra=spunta(176, 26))


# ════════════════════════════════════════════════════════════════ ALLINEATORI
_LARG = [18, 14, 14, 12, 10, 13, 13, 10, 12, 14, 14, 18]
_PROF = [17, 14, 14, 13, 8, 9, 9, 8, 13, 14, 14, 17]
_SPOST = [(0, 0), (1, -6), (5, 12), (8, -24), (-8, 30), (5, -16), (-6, 18), (9, -28), (-5, 16), (3, -8), (-1, 6), (0, 0)]


def _punti_arcata(cx=100, top=34, a=74, b=98):
    # parabola campionata a passi di lunghezza costante
    pts = [(cx + a * t, top + b * t * t) for t in [k / 400 - 1 for k in range(801)]]
    lung = [0]
    for p, q in zip(pts, pts[1:]):
        lung.append(lung[-1] + math.dist(p, q))
    tot = lung[-1]
    k_dim = .9 * tot / (sum(_LARG) + 2.5 * (len(_LARG) - 1))
    larg = [w * k_dim for w in _LARG]
    larg_tot = sum(larg) + 2.5 * (len(larg) - 1)
    out, s = [], (tot - larg_tot) / 2
    for w in larg:
        mid = s + w / 2
        k = min(range(len(lung)), key=lambda j: abs(lung[j] - mid))
        p, q = pts[max(0, k - 1)], pts[min(len(pts) - 1, k + 1)]
        ang = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))
        out.append((pts[k][0], pts[k][1], ang, k_dim))
        s += w + 2.5
    return pts, out


def arcata(f=1.0, cx=100, top=34, a=74, b=98, scala=1.0, mascherina=False, contenzione=False):
    pts, denti = _punti_arcata(cx, top, a, b)
    path = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts[::20])
    out = f'<path d="{path}" stroke="{GENGIVA}" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    for (x, y, ang, kd), w, d, (off, rot) in zip(denti, _LARG, _PROF, _SPOST):
        w, d = w * kd, d * kd
        r = math.radians(ang + 90)
        x2, y2 = x + math.cos(r) * off * f * .6, y + math.sin(r) * off * f * .6
        out += (f'<rect x="{-w / 2}" y="{-d / 2}" width="{w}" height="{d}" rx="{min(w, d) * .38:.1f}" '
                f'transform="translate({x2:.1f} {y2:.1f}) rotate({ang + rot * f:.1f})" '
                f'fill="{SMALTO}" stroke="{INK}" stroke-width="1.9"/>')
    if mascherina:
        out += (f'<path class="sq-pop" d="{path}" stroke="{BLU}" stroke-opacity=".28" stroke-width="22" fill="none" '
                f'stroke-linecap="round" stroke-linejoin="round"/>')
    if contenzione:
        _, d = _punti_arcata(cx, top + 12, a - 12, b - 16)
        filo = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y, _, _ in d[3:9])
        out += (f'<path class="sq-draw" d="{filo}" stroke="{TITANIO}" stroke-width="2.6" fill="none" pathLength="1" '
                f'stroke-linecap="round"/>')
    if scala != 1:
        out = f'<g transform="translate({cx} {top}) scale({scala}) translate({-cx} {-top})">{out}</g>'
    return out


def _allineatori(i):
    if i == 0:
        lente = (f'<g class="sq-pop"><circle cx="128" cy="60" r="24" fill="{BLU_CHIARO}" fill-opacity=".35" '
                 f'stroke="{INK}" stroke-width="{SW}"/><path d="M145,77 L166,98" stroke="{INK}" stroke-width="5" '
                 f'stroke-linecap="round"/></g>')
        return arcata(1.0, top=28) + lente
    if i == 1:
        schermo = (f'<rect x="12" y="8" width="176" height="122" rx="8" fill="#fff" stroke="{INK}" stroke-width="{SW}"/>'
                   f'<path d="M86,130 L82,146 L118,146 L114,130" fill="#fff" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
                   f'<path d="M66,152 L134,152" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>')
        return schermo + arcata(1.0, top=26, a=60, b=78, scala=.92) + \
            f'<g class="sq-pop">{arcata(0.0, top=26, a=60, b=78, scala=.92).replace(SMALTO, "none").replace(INK, BLU).replace(GENGIVA, "none")}</g>'
    if i == 2:
        return arcata(.45, top=28, mascherina=True)
    return arcata(0.0, top=28, contenzione=True) + spunta(176, 26)


# ══════════════════════════════════════════════════════════ ESTETICA, FRONTE
_FRONTE = [("c", 22, 46), ("l", 19, 40), ("i", 25, 50), ("i", 25, 50), ("l", 19, 40), ("c", 22, 46)]


def _dente_fronte(x, y, tipo, w, h, fill=SMALTO, extra=""):
    if tipo == "c":
        d = f"M0,0 L{w},0 L{w},{h - 14} Q{w * .6},{h} {w / 2},{h} Q{w * .4},{h} 0,{h - 14} Z"
    else:
        d = f"M0,0 L{w},0 L{w},{h - 7} Q{w},{h} {w - 7},{h} L7,{h} Q0,{h} 0,{h - 7} Z"
    return (f'<path d="{d}" transform="translate({x:.1f} {y})"{extra} fill="{fill}" stroke="{INK}" '
            f'stroke-width="{SW}" stroke-linejoin="round"/>')


def fronte(colori=None, ruota=None, carie=False, gengiva_inf=False, faccetta=False):
    x = 100 - (sum(w for _, w, _ in _FRONTE) + 3 * 5) / 2
    denti, centri = "", []
    for k, (tipo, w, h) in enumerate(_FRONTE):
        fill = colori[k] if colori else SMALTO
        extra = ""
        if ruota and k == ruota[0]:
            extra = f' transform-origin="{x + w / 2:.1f} 60" style="transform:rotate({ruota[1]}deg) translate({ruota[2]}px,0)"'
            d0 = _dente_fronte(x, 40, tipo, w, h, fill)
            d0 = d0.replace(f'transform="translate({x:.1f} 40)"',
                            f'transform="rotate({ruota[1]} {x + w / 2:.1f} 60) translate({x + ruota[2]:.1f} 40)"')
            denti += d0
        else:
            denti += _dente_fronte(x, 40, tipo, w, h, fill)
        centri.append((x + w / 2, w))
        x += w + 3
    # gengiva con il margine a festoni
    bordo = "M10,20 L190,20 L190,42 "
    for cx, w in reversed(centri):
        bordo += f"L{cx + w / 2 + 1.5:.1f},46 Q{cx:.1f},34 {cx - w / 2 - 1.5:.1f},46 "
    bordo += "L10,42 Z"
    out = denti + f'<path d="{bordo}" fill="{GENGIVA}" stroke="{GENGIVA_SCURA}" stroke-width="1.4" stroke-linejoin="round"/>'
    # la fila dei denti occupa il riquadro: ingrandita attorno al centro
    if gengiva_inf:
        cx, w = centri[1]
        out += (f'<path class="sq-pop" d="M{cx - w / 2 - 1:.1f},45 Q{cx:.1f},33 {cx + w / 2 + 1:.1f},45" '
                f'stroke="{POLPA_MALATA}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    if carie:
        cx, _ = centri[3]
        out += f'<circle class="sq-pop" cx="{cx + 4:.1f}" cy="74" r="5" fill="{CARIE}"/>'
    out = f'<g transform="translate(100 0) scale(1.22) translate(-100 -8)">{out}</g>'
    return out, centri


def _estetica(i):
    if i == 0:
        f, _ = fronte(gengiva_inf=True, carie=True)
        return f
    if i == 1:
        f, c = fronte(ruota=(4, 14, 4))
        cx, _ = c[4]
        cx = 100 + (cx - 100) * 1.22
        return f + (f'<path class="sq-draw" d="M{cx + 18:.1f},128 Q{cx + 2:.1f},146 {cx - 18:.1f},132" stroke="{BLU}" '
                    f'stroke-width="2.8" fill="none" pathLength="1" stroke-linecap="round"/>'
                    f'<path class="sq-pop" d="M{cx - 11:.1f},125 L{cx - 19:.1f},132 L{cx - 10:.1f},138" stroke="{BLU}" '
                    f'stroke-width="2.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    if i == 2:
        gialli = ["#EAD9AE", "#EEDFB8", "#F3E8CA", "#FBF7EC", "#FFFFFF", "#FFFFFF"]
        f, _ = fronte(colori=gialli)
        tab = "".join(f'<rect x="{46 + k * 28}" y="124" width="22" height="26" rx="5" fill="{c}" stroke="{INK}" stroke-width="1.8"/>'
                      for k, c in enumerate(["#E6D3A2", "#EEDFB8", "#F6EED8", "#FFFFFF"]))
        return f + f'<g class="sq-pop">{tab}</g>' + freccia(50, 160, 150, 160, w=2.2)
    f, c = fronte()
    cx, w = c[3]
    cx, w = 100 + (cx - 100) * 1.22, w * 1.22
    # la faccetta, sottile, accanto al dente su cui va applicata
    gx = cx + 4
    guscio = (f'<g class="sq-slide"><path d="M{gx - w / 2:.1f},118 L{gx + w / 2:.1f},118 L{gx + w / 2:.1f},150 '
              f'Q{gx + w / 2:.1f},158 {gx + w / 2 - 8:.1f},158 L{gx - w / 2 + 8:.1f},158 Q{gx - w / 2:.1f},158 {gx - w / 2:.1f},150 Z" '
              f'fill="#EAF4FB" stroke="{BLU}" stroke-width="2.4"/></g>')
    return f + guscio + freccia(gx - w / 2 - 14, 138, cx - w / 2 - 6, 104, w=2.4)


# ═══════════════════════════════════════════════════════════ DENTE ESPULSO
def incisivo(x, y, s=1.0, rot=0, extra=""):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"{extra}>'
            f'<path d="{I_TUTTO}" fill="{DENTINA}" stroke="{INK}" stroke-width="{SW / s:.2f}"/>'
            f'<path d="{I_CORONA}" fill="{SMALTO}" stroke="{INK}" stroke-width="{SW / s:.2f}"/></g>')


def _dito(x, y, rot):
    return (f'<rect x="-8" y="-26" width="16" height="50" rx="8" transform="translate({x} {y}) rotate({rot})" '
            f'fill="{PELLE}" stroke="{INK}" stroke-width="{SW}"/>')


def _espulso(i):
    if i == 0:
        dente = incisivo(86, 22, s=1.12)
        return dente + _dito(84, 44, 0) + _dito(118, 44, 0) + spunta(160, 40) + \
            f'<g class="sq-pop"><path d="M126,108 L146,108" stroke="{INK}" stroke-width="1.4"/>' \
            f'<text x="150" y="112" class="sq-txt">radice</text>{divieto(178, 138, 12)}</g>'
    if i == 1:
        rubinetto = (f'<path d="M30,20 L96,20 Q106,20 106,30 L106,38 L94,38 L94,32 L30,32 Z" fill="#fff" stroke="{INK}" '
                     f'stroke-width="{SW}" stroke-linejoin="round"/>'
                     f'<rect x="56" y="10" width="14" height="10" rx="2" fill="#fff" stroke="{INK}" stroke-width="{SW}"/>')
        acqua = "".join(f'<path class="sq-flow" d="M{x},44 L{x},84" stroke="{BLU}" stroke-width="2.4" stroke-linecap="round" '
                        f'stroke-dasharray="6 8" style="animation-delay:{k * .2}s"/>' for k, x in enumerate((95, 100, 105)))
        spazzolino = (f'<g transform="translate(150 132) rotate(-30)"><rect x="-26" y="-4" width="52" height="8" rx="4" '
                      f'fill="#fff" stroke="{INK}" stroke-width="2"/><rect x="14" y="-12" width="14" height="8" fill="{BLU_CHIARO}" '
                      f'stroke="{INK}" stroke-width="1.6"/></g>')
        return rubinetto + acqua + incisivo(90, 88, s=.8) + spazzolino + divieto(176, 104, 11)
    if i == 2:
        bicchiere = (f'<path d="M50,30 L150,30 L140,158 Q139,164 132,164 L68,164 Q61,164 60,158 Z" fill="#fff" '
                     f'stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>')
        latte = (f'<path d="M55,70 L145,70 L140,158 Q139,164 132,164 L68,164 Q61,164 60,158 Z" fill="#FDFBF5"/>')
        dente = incisivo(88, 82, s=.95, rot=14)
        velo = (f'<path d="M55,70 L145,70 L140,158 Q139,164 132,164 L68,164 Q61,164 60,158 Z" fill="#FDFBF5" fill-opacity=".55"/>'
                f'<ellipse cx="100" cy="70" rx="45" ry="5" fill="#FFFFFF" stroke="#E8E1D2" stroke-width="1.4"/>')
        return latte + dente + velo + bicchiere.replace('fill="#fff"', 'fill="none"')
    orologio = (f'<circle cx="76" cy="92" r="58" fill="#fff" stroke="{INK}" stroke-width="{SW}"/>'
                + "".join(f'<path d="M{76 + 50 * math.sin(math.radians(a)):.1f},{92 - 50 * math.cos(math.radians(a)):.1f} '
                          f'L{76 + 44 * math.sin(math.radians(a)):.1f},{92 - 44 * math.cos(math.radians(a)):.1f}" stroke="{INK}" stroke-width="2"/>'
                          for a in range(0, 360, 30))
                + f'<path class="sq-draw" d="M76,38 A54,54 0 1 1 75.9,38" stroke="{BLU}" stroke-width="6" fill="none" '
                  f'pathLength="1" stroke-linecap="round" opacity=".55"/>'
                + f'<path d="M76,92 L76,58 M76,92 L98,104" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/>'
                + f'<circle cx="76" cy="92" r="4.5" fill="{INK}"/>')
    telefono = (f'<g class="sq-pop"><rect x="146" y="70" width="34" height="62" rx="7" fill="#fff" stroke="{INK}" stroke-width="{SW}"/>'
                f'<rect x="151" y="78" width="24" height="40" rx="2" fill="{BLU_CHIARO}"/>'
                f'<path d="M184,64 q6,7 0,14 M189,58 q10,13 0,26" stroke="{BLU}" stroke-width="2.2" fill="none" stroke-linecap="round"/></g>')
    return orologio + telefono


# ═════════════════════════════════════════════════════════════════ BAMBINI
def _poltrona(peluche=True):
    p = (f'<path d="M34,150 L166,150" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>'
         f'<rect x="92" y="118" width="16" height="32" fill="#C9D9E6" stroke="{INK}" stroke-width="{SW}"/>'
         f'<path d="M40,108 Q40,98 50,98 L132,98 Q142,98 144,106 L146,118 L44,118 Z" fill="{BLU_CHIARO}" '
         f'stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
         f'<path d="M132,100 L160,46 Q164,38 156,36 L150,35 Q144,34 142,42 L118,100 Z" fill="{BLU_CHIARO}" '
         f'stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
         f'<rect x="150" y="18" width="22" height="14" rx="7" transform="rotate(28 161 25)" fill="{BLU_CHIARO}" stroke="{INK}" stroke-width="{SW}"/>'
         f'<path d="M30,98 L30,40 Q30,30 40,30 L74,30" stroke="{INK}" stroke-width="{SW}" fill="none" stroke-linecap="round"/>'
         f'<ellipse cx="82" cy="32" rx="12" ry="7" fill="#FFF4C8" stroke="{INK}" stroke-width="{SW}"/>')
    if peluche:
        b = "#C99A6A"
        p += (f'<g class="sq-pop"><circle cx="112" cy="88" r="12" fill="{b}" stroke="{INK}" stroke-width="2"/>'
              f'<circle cx="104" cy="77" r="5" fill="{b}" stroke="{INK}" stroke-width="2"/>'
              f'<circle cx="120" cy="77" r="5" fill="{b}" stroke="{INK}" stroke-width="2"/>'
              f'<ellipse cx="96" cy="94" rx="10" ry="9" fill="{b}" stroke="{INK}" stroke-width="2"/>'
              f'<circle cx="108" cy="86" r="1.6" fill="{INK}"/><circle cx="116" cy="86" r="1.6" fill="{INK}"/></g>')
    return p


def _arcata_latte(cx, top, giu=False):
    out = ""
    for k in range(10):
        t = (k + .5) / 10 * 2 - 1
        x, y = cx + 46 * t, top + 30 * t * t
        if giu:
            y = top - 30 * t * t
        w = 12 if abs(t) > .55 else 9
        out += (f'<rect x="{x - w / 2:.1f}" y="{y - 6:.1f}" width="{w}" height="12" rx="4" fill="#fff" '
                f'stroke="{INK}" stroke-width="1.8" transform="rotate({math.degrees(math.atan(2 * 30 * t / 46)) * (-1 if giu else 1):.1f} {x:.1f} {y:.1f})"/>')
    return out


def _bambini(i):
    if i == 0:
        return _poltrona()
    if i == 1:
        return (_arcata_latte(84, 24) + _arcata_latte(84, 140, giu=True)
                + f'<g class="sq-pop"><circle cx="164" cy="84" r="22" fill="{BLU}"/>'
                  f'<text x="164" y="92" text-anchor="middle" class="sq-num">20</text></g>')
    if i == 2:
        spazzolino = (f'<g transform="translate(64 92) rotate(-62)"><rect x="-56" y="-6" width="96" height="12" rx="6" '
                      f'fill="#FFE1A6" stroke="{INK}" stroke-width="{SW}"/><rect x="40" y="-14" width="22" height="12" rx="2" '
                      f'fill="#fff" stroke="{INK}" stroke-width="2"/>'
                      + "".join(f'<path d="M{43 + k * 4},-14 L{43 + k * 4},-22" stroke="{BLU}" stroke-width="2"/>' for k in range(5))
                      + '</g>')
        biberon = (f'<g transform="translate(140 98)"><path d="M-6,-58 Q0,-70 6,-58 L8,-48 L-8,-48 Z" fill="#F6E3B4" '
                   f'stroke="{INK}" stroke-width="2"/><rect x="-16" y="-48" width="32" height="8" rx="2" fill="{BLU_CHIARO}" '
                   f'stroke="{INK}" stroke-width="2"/><rect x="-18" y="-40" width="36" height="76" rx="10" fill="#fff" '
                   f'stroke="{INK}" stroke-width="{SW}"/><rect x="-14" y="-6" width="28" height="38" rx="7" fill="#F5C26B"/></g>')
        return spazzolino + biberon + divieto(168, 140, 13)
    cal = (f'<rect x="22" y="30" width="96" height="100" rx="8" fill="#fff" stroke="{INK}" stroke-width="{SW}"/>'
           f'<path d="M22,54 L118,54" stroke="{INK}" stroke-width="{SW}"/>'
           f'<path d="M44,22 L44,38 M96,22 L96,38" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>'
           + "".join(f'<rect x="{32 + c * 20}" y="{64 + r * 20}" width="12" height="12" rx="2" fill="{BLU_CHIARO}"/>'
                     for r in range(3) for c in range(4))
           + spunta(98, 104, 12))
    occhiali = (f'<g class="sq-pop"><rect x="126" y="70" width="64" height="34" rx="12" fill="{TITANIO}" stroke="{INK}" stroke-width="{SW}"/>'
                f'<path d="M150,80 L150,94 L163,87 Z" fill="#fff"/>'
                f'<path d="M126,82 Q114,82 112,96" stroke="{INK}" stroke-width="{SW}" fill="none" stroke-linecap="round"/></g>')
    return cal + occhiali


# ═════════════════════════════════════════════════════════════════ SEDAZIONE
def _bombola(x, sigla, spalla):
    return (f'<rect x="{x}" y="58" width="34" height="96" rx="12" fill="#fff" stroke="{INK}" stroke-width="{SW}"/>'
            f'<path d="M{x},74 Q{x},58 {x + 17},56 Q{x + 34},58 {x + 34},74 Z" fill="{spalla}" stroke="{INK}" stroke-width="{SW}"/>'
            f'<rect x="{x + 11}" y="44" width="12" height="12" rx="2" fill="#C9D9E6" stroke="{INK}" stroke-width="2"/>'
            f'<text x="{x + 17}" y="118" text-anchor="middle" class="sq-lab">{sigla}</text>')


_PROFILO = ("M40,164 C42,140 30,126 32,104 C34,66 60,36 98,34 C128,32 148,50 152,72 L162,90 "
            "C164,95 160,97 156,97 L156,106 C158,109 156,113 152,113 L152,120 C152,130 142,132 128,130 L124,164 Z")


def _sedazione(i):
    if i == 0:
        cart = (f'<rect x="46" y="22" width="108" height="136" rx="8" fill="#fff" stroke="{INK}" stroke-width="{SW}"/>'
                f'<rect x="78" y="14" width="44" height="18" rx="5" fill="{BLU_CHIARO}" stroke="{INK}" stroke-width="{SW}"/>')
        righe = "".join(f'<path d="M86,{58 + k * 26} L138,{58 + k * 26}" stroke="#C9D2DA" stroke-width="5" stroke-linecap="round"/>'
                        f'<rect x="60" y="{49 + k * 26}" width="16" height="16" rx="3" fill="#fff" stroke="{INK}" stroke-width="2"/>'
                        for k in range(4))
        spunte = "".join(f'<path class="sq-pop" style="transition-delay:{.15 * k + .2}s" d="M63,{57 + k * 26} l4,4 7,-9" '
                         f'stroke="{BLU}" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                         for k in range(4))
        return cart + righe + spunte
    if i == 1:
        viso = (f'<g transform="translate(92 44) scale(.55)"><path d="{_PROFILO}" fill="#fff" stroke="{INK}" '
                f'stroke-width="{SW / .55:.2f}" stroke-linejoin="round"/></g>')
        maschera = (f'<ellipse cx="178" cy="92" rx="13" ry="10" fill="{BLU_CHIARO}" stroke="{INK}" stroke-width="{SW}"/>'
                    f'<path d="M168,86 L150,78 M168,98 L152,104" stroke="{INK}" stroke-width="1.6"/>')
        tubi = (f'<path class="sq-draw" pathLength="1" d="M176,82 C176,40 60,20 37,44" stroke="{BLU}" stroke-width="4" fill="none" stroke-linecap="round"/>'
                f'<path class="sq-draw" pathLength="1" d="M182,82 C190,30 100,26 81,44" stroke="{BLU}" stroke-width="4" fill="none" stroke-linecap="round"/>')
        return _bombola(20, "O₂", "#FFFFFF") + _bombola(64, "N₂O", "#7FA9D1") + viso + tubi + maschera
    if i == 2:
        dente = molare(60, gengiva=118, s=.95)
        gengiva = (f'<path d="M20,114 L180,114 L180,124 L20,124 Z" fill="{GENGIVA}"/>'
                   f'<rect x="20" y="124" width="160" height="40" fill="{OSSO}"/>')
        siringa = (f'<g class="sq-drop"><g transform="rotate(-36 140 70)">'
                   f'<rect x="128" y="20" width="24" height="46" rx="4" fill="#fff" stroke="{INK}" stroke-width="{SW}"/>'
                   f'<rect x="132" y="36" width="16" height="26" rx="2" fill="{BLU_CHIARO}"/>'
                   f'<path d="M140,66 L140,100" stroke="{INK}" stroke-width="2"/>'
                   f'<path d="M134,20 L134,12 M146,20 L146,12 M130,12 L150,12" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>'
                   f'</g></g>')
        return gengiva + dente + siringa
    profilo = (f'<path d="{_PROFILO}" fill="{BLU_CHIARO}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>')
    respiro = "".join(f'<circle class="sq-float" style="animation-delay:{k * .5}s" cx="{170 + (k % 2) * 10}" cy="{82 - k * 14}" r="{4 - k * .5}" '
                      f'fill="none" stroke="{BLU}" stroke-width="2"/>' for k in range(4))
    return profilo + freccia(162, 92, 186, 74) + respiro


# ═══════════════════════════════════════════════════════════════════ IGIENE
def _igiene(i):
    if i == 0:
        bicchiere = (f'<path d="M62,46 L138,46 L130,150 Q129,156 122,156 L78,156 Q71,156 70,150 Z" fill="#fff" '
                     f'stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
                     f'<path d="M66,80 L134,80 L130,150 Q129,156 122,156 L78,156 Q71,156 70,150 Z" fill="#9FD3D0"/>'
                     f'<ellipse cx="100" cy="80" rx="34" ry="4" fill="#C3E5E2"/>')
        gocce = "".join(f'<path class="sq-pop" style="transition-delay:{.15 * k}s" d="M{x},{y} q5,8 0,12 q-5,-4 0,-12 Z" fill="#9FD3D0" '
                        f'stroke="{INK}" stroke-width="1.4"/>' for k, (x, y) in enumerate([(150, 40), (162, 62), (44, 56)]))
        return bicchiere + gocce
    dente = molare(70, s=1.0)
    tartaro = (f'<g><path d="M74,84 Q78,74 86,80 Q90,86 84,90 L74,90 Z" fill="#D8C27A" stroke="{INK}" stroke-width="1.4"/>'
               f'<path d="M116,82 Q122,74 128,82 L128,90 L116,90 Z" fill="#D8C27A" stroke="{INK}" stroke-width="1.4"/></g>')
    if i == 1:
        ablatore = (f'<path d="M190,20 L150,60 Q142,68 140,80" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
                    f'<path d="M190,20 L150,60 Q142,68 140,80" stroke="#C9D9E6" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
                    f'<g class="sq-pop" stroke="{BLU}" stroke-width="2" fill="none" stroke-linecap="round">'
                    f'<path d="M132,72 q-4,6 0,12"/><path d="M126,68 q-7,10 0,20"/></g>')
        return scena(dente + tartaro, sopra=ablatore)
    if i == 2:
        macchie = "".join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="#B09A73"/>' for x, y in [(80, 56), (86, 66), (92, 52), (82, 74)])
        ugello = (f'<path d="M188,24 L156,44" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
                  f'<path d="M188,24 L156,44" stroke="#fff" stroke-width="3" stroke-linecap="round"/>')
        getto = "".join(f'<circle class="sq-flow-dot" style="animation-delay:{k * .12}s" cx="{150 - k * 7}" cy="{48 + (k % 3) * 4}" '
                        f'r="1.8" fill="{BLU}"/>' for k in range(6))
        return scena(dente + macchie, sopra=ugello + getto)
    spazzolino = (f'<g transform="translate(52 108) rotate(-12)"><rect x="-14" y="-62" width="28" height="118" rx="12" fill="#fff" '
                  f'stroke="{INK}" stroke-width="{SW}"/><circle cx="0" cy="-20" r="5" fill="{BLU}"/>'
                  f'<rect x="-6" y="-82" width="12" height="22" rx="3" fill="#fff" stroke="{INK}" stroke-width="2"/>'
                  f'<rect x="-9" y="-96" width="18" height="16" rx="4" fill="{BLU_CHIARO}" stroke="{INK}" stroke-width="2"/></g>')
    scovolino = (f'<g transform="translate(112 100) rotate(8)"><rect x="-4" y="-10" width="8" height="64" rx="4" fill="#7FA9D1" '
                 f'stroke="{INK}" stroke-width="2"/><path d="M0,-10 L0,-48" stroke="{INK}" stroke-width="1.6"/>'
                 + "".join(f'<path d="M-6,{-14 - k * 4} L6,{-14 - k * 4}" stroke="{INK}" stroke-width="1.4"/>' for k in range(8))
                 + '</g>')
    filo = (f'<path class="sq-draw" pathLength="1" d="M148,140 C140,110 176,96 160,60 C152,42 170,30 182,34" stroke="{BLU}" '
            f'stroke-width="2.4" fill="none" stroke-linecap="round"/>'
            f'<rect x="146" y="136" width="30" height="22" rx="6" fill="#fff" stroke="{INK}" stroke-width="{SW}"/>')
    return spazzolino + scovolino + filo


DISEGNI = {
    "impianto": _impianto, "carie": _carie, "chirurgia": _chirurgia, "protesi": _protesi,
    "allineatori": _allineatori, "sorriso": lambda i: (f'<g transform="translate(0 20)">{_estetica(i)}</g>' if i < 2 else _estetica(i)), "dente-espulso": _espulso,
    "bimbo": _bambini, "ansia": _sedazione, "igiene": _igiene,
}


def sequenza(tipo, passi, titolo):
    """Quattro passi, ciascuno con disegno, numero, titolo e testo."""
    disegna = DISEGNI[tipo]
    voci = ""
    for i, (t, testo) in enumerate(passi[:4]):
        voci += f'''<li class="seq__step" data-reveal style="--d:{i * 120}ms">
  <div class="seq__fig"><svg viewBox="0 0 200 170" role="img" aria-label="{t}">{disegna(i)}</svg></div>
  <div class="seq__txt"><span class="seq__n">{i + 1:02d}</span><h3>{t}</h3><p>{testo}</p></div>
</li>'''
    return f'<ol class="seq" aria-label="{titolo}">{voci}</ol>'
