# -*- coding: utf-8 -*-
"""Libreria visiva: icone SVG originali, diagrammi animati, componenti."""

# ══════════════════════════════════════════════════════════════════ ICONE
# Set disegnato per questo progetto. Griglia 24, tratto 1.6, terminali tondi.
_P = {
 "telefono": '<path d="M5.5 3.5h3l1.6 4-2 1.4a12.5 12.5 0 0 0 5.5 5.5l1.4-2 4 1.6v3a2 2 0 0 1-2.2 2A16.5 16.5 0 0 1 3.5 5.7 2 2 0 0 1 5.5 3.5Z"/>',
 "whatsapp": '<path d="M3.8 20.2 5 16.4A7.9 7.9 0 1 1 7.9 19l-4.1 1.2Z"/><path d="M9 9.2c0 3 2.3 5.2 5.1 5.4.7 0 1.4-.5 1.5-1.1l-1.8-.9-.8.9a5.4 5.4 0 0 1-2.4-2.4l.9-.8-.9-1.8c-.7.1-1.6.6-1.6 1.3"/>',
 "calendario": '<rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 9.8h17M8 3v4M16 3v4"/><circle cx="8.4" cy="14" r="1.1" fill="currentColor" stroke="none"/>',
 "freccia": '<path d="M4 12h15m-5.5-5.5L19.5 12l-6 5.5"/>',
 "frecciasu": '<path d="M12 19V5m-5.5 5.5L12 5l5.5 5.5"/>',
 "scambio": '<path d="M8 7 4.5 10.5 8 14M16 10 19.5 13.5 16 17"/>',
 "check": '<path d="M4.5 12.5 9.5 17.5 19.5 6.5"/>',
 "chevron": '<path d="M6 9.5 12 15.5l6-6"/>',
 "chiudi": '<path d="M6 6l12 12M18 6 6 18"/>',
 "piu": '<path d="M12 5v14M5 12h14"/>',
 "cerca": '<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4 4"/>',
 "pin": '<path d="M12 21s7-6.2 7-11a7 7 0 1 0-14 0c0 4.8 7 11 7 11Z"/><circle cx="12" cy="10" r="2.6"/>',
 "orologio": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5.4l3.4 2"/>',
 "auto": '<path d="M4 16.5v2.2M20 16.5v2.2M3 16.5h18v-4l-1.6-.6-2-4.4H7.6l-2 4.4-2.6.6Z"/><circle cx="7.5" cy="16.5" r="0" /><path d="M5.6 11.9h12.8"/>',
 "scudo": '<path d="M12 3 5 5.8v5.4c0 4.3 2.9 7.9 7 9.8 4.1-1.9 7-5.5 7-9.8V5.8Z"/><path d="m9 12 2.2 2.2L15.4 10"/>',
 "dente": '<path d="M12 3.5c-2.7 0-4.6 1.7-4.6 4.4 0 1.7.5 3.1.8 4.8.3 1.6.2 3.2.5 4.8.2 1.1.6 2.2 1.4 2.2s1-1.1 1.2-2.3c.2-1 .3-2.1.7-2.1s.5 1 .7 2.1c.2 1.2.4 2.3 1.2 2.3s1.2-1.1 1.4-2.2c.3-1.6.2-3.2.5-4.8.3-1.7.8-3.1.8-4.8 0-2.7-1.9-4.4-4.6-4.4Z"/>',
 "impianto": '<path d="M12 3v3.5"/><path d="M9 6.5h6l-.7 3H9.7Z"/><path d="M10 9.5h4l-.5 3.5h-3Z"/><path d="M10.7 13h2.6l-.6 4.5a.7.7 0 0 1-1.4 0Z"/><path d="M8.6 8h6.8M9 11h6"/>',
 "mascherina": '<path d="M4 9.5c0-2.4 3.6-4 8-4s8 1.6 8 4c0 3.6-2.4 8.5-4.4 8.5-1.2 0-1.4-1.6-3.6-1.6s-2.4 1.6-3.6 1.6C6.4 18 4 13.1 4 9.5Z"/><path d="M7.5 8.6h9"/>',
 "scintilla": '<path d="M12 3.5 13.7 9l5.5 1.7-5.5 1.7L12 18l-1.7-5.6L4.8 10.7 10.3 9Z"/><path d="M18.6 4.2v2.6M17.3 5.5h2.6"/>',
 "corona": '<path d="M12 4.2c-3 0-5.2 1.9-5.2 4.7 0 2.3 1 3.6 1.4 5.9.3 1.6.4 4 1.6 4 1 0 1.1-1.9 1.3-3.1.2-.9.4-1.6.9-1.6s.7.7.9 1.6c.2 1.2.3 3.1 1.3 3.1 1.2 0 1.3-2.4 1.6-4 .4-2.3 1.4-3.6 1.4-5.9 0-2.8-2.2-4.7-5.2-4.7Z"/><path d="M7.5 10.2c1.6-1.2 7.4-1.2 9 0"/>',
 "bisturi": '<path d="m4 20 4.8-4.8"/><path d="M9.4 14.6 19 5V3h-2l-9.6 9.6a1.5 1.5 0 0 0 0 2.1 1.5 1.5 0 0 0 2 0Z"/><path d="M14.5 7.5 16.8 9.8"/>',
 "foglia": '<path d="M5 19c0-8 5-13 14-13 0 9-4.4 13-9.5 13A4.5 4.5 0 0 1 5 19Z"/><path d="M8.5 15.5C10.5 12 13.5 9.8 17 8.6"/>',
 "bimbo": '<circle cx="12" cy="8" r="4.2"/><path d="M4.8 20.5a7.2 7.2 0 0 1 14.4 0"/><path d="M10.3 7.6h.01M13.7 7.6h.01"/><path d="M10.6 10c.9.7 1.9.7 2.8 0"/>',
 "pronto": '<path d="M2.8 12.2h4l1.7-3.6 2.9 7.6 2.2-5.2 1.4 2.4h6.2"/><path d="M20.5 15.6a5 5 0 0 1-.8 1c-1.4 1.5-4.6 4.2-7.7 6.1"/>',
 "calma": '<path d="M4.2 19.8 9 15"/><path d="M6.6 17.4C3.9 14.7 4.4 9.4 8 5.8c3.1-3.1 7.3-3.6 10.4-2.2 1.4 3.1.9 7.3-2.2 10.4-3.6 3.6-8.9 4.1-11.6 1.4Z"/><path d="M15.4 5.2 8.9 11.7M12.8 7.1h3.6M10.6 9.3h3.4M8.6 11.5h3.2"/>',
 "goccia": '<path d="M12 3.5S5.8 10 5.8 14.2a6.2 6.2 0 0 0 12.4 0C18.2 10 12 3.5 12 3.5Z"/><path d="M9.2 15.2a2.9 2.9 0 0 0 2.6 2.6"/>',
 "onda": '<path d="M2.5 12c2-4 3.8-4 5.8 0s3.8 4 5.8 0 3.8-4 5.8 0"/><path d="M2.5 17c2-2.6 3.8-2.6 5.8 0s3.8 2.6 5.8 0 3.8-2.6 5.8 0" opacity=".45"/><path d="M2.5 7c2-2.6 3.8-2.6 5.8 0s3.8 2.6 5.8 0 3.8-2.6 5.8 0" opacity=".45"/>',
 "grafico": '<path d="M4 20V9M9.3 20V4.5M14.7 20v-8M20 20V7"/>',
 "scan": '<path d="M3.5 8V5.5a2 2 0 0 1 2-2H8M16 3.5h2.5a2 2 0 0 1 2 2V8M20.5 16v2.5a2 2 0 0 1-2 2H16M8 20.5H5.5a2 2 0 0 1-2-2V16"/><path d="M3.5 12h17"/>',
 "libro": '<path d="M4 4.5h6a3 3 0 0 1 2 2.6v12a2.4 2.4 0 0 0-2-1.6H4Z"/><path d="M20 4.5h-6a3 3 0 0 0-2 2.6v12a2.4 2.4 0 0 1 2-1.6h6Z"/>',
 "euro": '<circle cx="12" cy="12" r="8.5"/><path d="M15.6 8.4a4.4 4.4 0 0 0-6.6 3.6 4.4 4.4 0 0 0 6.6 3.6M7.6 10.8h5.2M7.6 13.2h5.2"/>',
 "stella": '<path d="m12 3.8 2.6 5.3 5.9.9-4.3 4.1 1 5.9-5.2-2.8-5.2 2.8 1-5.9L3.5 10l5.9-.9Z"/>',
 "gruppo": '<circle cx="9" cy="8.4" r="3.4"/><path d="M2.6 19.6a6.4 6.4 0 0 1 12.8 0"/><path d="M16.4 5.4a3.4 3.4 0 0 1 0 6.1M17.6 14.2a6.4 6.4 0 0 1 3.8 5.4"/>',
 "cuore": '<path d="M12 20.3S3.8 15.6 3.8 9.7a4.5 4.5 0 0 1 8.2-2.6 4.5 4.5 0 0 1 8.2 2.6c0 5.9-8.2 10.6-8.2 10.6Z"/>',
 "occhio": '<path d="M2.5 12S6 5.8 12 5.8 21.5 12 21.5 12 18 18.2 12 18.2 2.5 12 2.5 12Z"/><circle cx="12" cy="12" r="3"/>',
 "info": '<circle cx="12" cy="12" r="8.5"/><path d="M12 11v5.2M12 7.9h.01"/>',
 "upload": '<path d="M4.5 15.5v3a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2v-3"/><path d="M12 3.5v11M7.8 7.7 12 3.5l4.2 4.2"/>',
 "play": '<circle cx="12" cy="12" r="8.5"/><path d="m10 8.6 6 3.4-6 3.4Z"/>',
 "camera": '<path d="M3.5 8.5h3l1.5-2.4h8l1.5 2.4h3a1 1 0 0 1 1 1v8.5a1.5 1.5 0 0 1-1.5 1.5H4a1.5 1.5 0 0 1-1.5-1.5V9.5a1 1 0 0 1 1-1Z"/><circle cx="12" cy="13.2" r="3.4"/>',
 "video": '<rect x="2.8" y="6" width="12.6" height="12" rx="2.4"/><path d="m15.4 12.6 5.8 3.4V8l-5.8 3.4Z"/>',
 "accessibile": '<circle cx="12" cy="4.6" r="1.8"/><path d="M7.5 8.2h9M12 8v5h3.6l2.4 6.4M12 13c-2.4 0-4.4 2-4.4 4.4A4.4 4.4 0 0 0 14 21.4"/>',
 "treno": '<rect x="5.5" y="3.5" width="13" height="12.5" rx="3"/><path d="M5.5 10.5h13M8.4 19.5l-2 2M15.6 19.5l2 2M8.5 16.5h.01M15.5 16.5h.01"/>',
 "bus": '<rect x="4" y="4" width="16" height="12.5" rx="2.5"/><path d="M4 11h16M8 19.5v1.5M16 19.5V21M7.5 14h.01M16.5 14h.01"/><path d="M6.5 16.5v3M17.5 16.5v3"/>',
 "battito": '<path d="M20.4 12h-4l-1.6 4.6-4-11.2L9.2 12H3.6"/>',
 "documento": '<path d="M13.5 3.5H7a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V9Z"/><path d="M13.5 3.5V9H19M8.6 13.4h6.8M8.6 16.6h4.4"/>',
 "virgolette": '<path d="M9.5 6C6.5 7.4 5 9.8 5 13.2V18h5.5v-5.6H8.2c0-1.9.7-3.3 2.1-4.2ZM19.5 6C16.5 7.4 15 9.8 15 13.2V18h5.5v-5.6h-2.3c0-1.9.7-3.3 2.1-4.2Z"/>',
 "instagram": '<rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17" cy="7" r="1" fill="currentColor" stroke="none"/>',
 "facebook": '<path d="M14.5 21v-8h2.7l.5-3.2h-3.2V7.7c0-.9.3-1.6 1.7-1.6h1.7V3.2A22 22 0 0 0 15.3 3c-2.6 0-4.3 1.6-4.3 4.4v2.4H8v3.2h3V21Z"/>',
 "youtube": '<rect x="2.5" y="5.5" width="19" height="13" rx="4"/><path d="m10.3 9.5 5 2.5-5 2.5Z"/>',
 "linkedin": '<rect x="3.5" y="3.5" width="17" height="17" rx="3"/><path d="M8 10.5V17M8 7.4h.01M12 17v-3.6c0-1.6 2.4-1.7 2.4 0V17M12 10.5V17"/>',
 "x": '<path d="m4 4 7.6 9.6L4.4 20M20 4l-7.4 8.2L20 20h-3.6L4 4h3.6Z"/>',
}

_FILL = {"stella", "virgolette", "facebook", "x", "dente"}


def ico(nome, cls="", size=None):
    """Restituisce un'icona SVG inline."""
    p = _P.get(nome)
    if p is None:
        raise KeyError(f"icona sconosciuta: {nome}")
    riempita = nome in _FILL
    stile = 'fill="currentColor" stroke="none"' if riempita else \
            'fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"'
    dim = f' width="{size}" height="{size}"' if size else ""
    c = f' class="{cls}"' if cls else ""
    return f'<svg viewBox="0 0 24 24" aria-hidden="true"{dim}{c} {stile}>{p}</svg>'


# ── Il marchio: un'arcata ────────────────────────────────────────────────
# Nove denti disposti a U, come nello schema che il dentista compila alla
# prima visita. Uno solo è acceso, nel colore segnale: è il dente di cui la
# pagina parla. In home e nelle pagine generali è l'incisivo centrale; nelle
# pagine dei trattamenti si sposta sul dente che quel trattamento riguarda.
import math as _m

def _arcata_marchio():
    """Arcata a ferro di cavallo: nove denti a distanza costante lungo la curva.

    La curva è un'ellisse aperta in alto; i denti sono rettangoli arrotondati
    orientati sulla tangente, stretti al centro (incisivi) e larghi ai lati
    (molari), come in uno schema dentale visto dall'alto.
    """
    CX, CY, RX, RY = 20, 10, 14.2, 19.5
    larg = [6.0, 5.4, 4.9, 4.4, 4.2, 4.4, 4.9, 5.4, 6.0]     # lungo la curva
    prof = [6.4, 6.0, 5.7, 5.4, 5.6, 5.4, 5.7, 6.0, 6.4]     # verso l'interno
    gap = 1.35
    # campiona la curva
    pts = []
    for k in range(2001):
        th = _m.radians(-100 + 200 * k / 2000)
        pts.append((CX + RX * _m.sin(th), CY + RY * _m.cos(th), th))
    lung = [0.0]
    for p, q in zip(pts, pts[1:]):
        lung.append(lung[-1] + _m.dist(p[:2], q[:2]))
    tot = sum(larg) + gap * 8
    k_dim = .97 * lung[-1] / tot          # i denti riempiono l'arco
    larg = [w * k_dim for w in larg]
    prof = [d * k_dim * .92 for d in prof]
    gap *= k_dim
    tot = sum(larg) + gap * 8
    s0 = (lung[-1] - tot) / 2
    pezzi, pos = [], s0
    for w, d in zip(larg, prof):
        mid = pos + w / 2
        k = min(range(len(lung)), key=lambda j: abs(lung[j] - mid))
        x, y, th = pts[k]
        ang = _m.degrees(_m.atan2(-RY * _m.sin(th), RX * _m.cos(th)))
        pezzi.append((x, y, ang, w, d))
        pos += w + gap
    return pezzi


ARCATA = _arcata_marchio()


def marchio(cls="brand__mark", attivo=4, colore=None, segnale=None):
    """attivo: indice del dente acceso (0-8), una lista di indici, o None."""
    acc = set(attivo if isinstance(attivo, (list, tuple, set)) else ([] if attivo is None else [attivo]))
    out = ""
    for i, (x, y, ang, w, d) in enumerate(ARCATA):
        c = "a" if i in acc else "b"
        fill = (f' fill="{segnale}"' if (c == "a" and segnale) else
                (f' fill="{colore}"' if (c == "b" and colore) else ""))
        out += (f'<rect class="t{c}" x="{-w / 2:.2f}" y="{-d / 2:.2f}" width="{w:.2f}" height="{d:.2f}" rx="1.6" '
                f'transform="translate({x:.2f} {y:.2f}) rotate({ang:.1f})"{fill}/>')
    c = f' class="{cls}"' if cls else ""
    return f'<svg{c} viewBox="0 0 40 40" aria-hidden="true">{out}</svg>'


# Il dente acceso nel marchio, pagina per pagina
DENTE_PAGINA = {
    "implantologia": 1, "protesi-e-corone": 2, "chirurgia-orale": 0, "cure-conservative": 6,
    "estetica-del-sorriso": 4, "invisalign-ortodonzia": [3, 4, 5], "bambini": 5,
    "igiene-e-prevenzione": [0, 1, 2, 3, 4, 5, 6, 7, 8], "urgenze": 3, "paura-del-dentista": 4,
}


def stelle(n=5, cls=""):
    return f'<span class="stars {cls}" aria-hidden="true">' + ico("stella") * n + '</span>'


# ═══════════════════════════════════════════════════════════════ DIAGRAMMI
# Illustrazioni vettoriali originali, animate all'ingresso in viewport.
# Sostituiscono i paragrafi descrittivi: è il "show, don't tell" del progetto.

_STILE_DIAG = """<style>
 .dg{font-family:'Geist',sans-serif}
 .dg-lbl{font-size:8.5px;font-weight:700;fill:#5A6B7A;letter-spacing:.04em;text-transform:uppercase}
 .dg-n{font-size:9px;font-weight:800;fill:#0C0E12}
 .dg-cap{font-size:9.5px;font-weight:600;fill:#0C0E12}
 .dg-bone{fill:#EAE5DC;stroke:#DCE0E6;stroke-width:.8}
 .dg-gum{fill:#E9C9C4}
 .dg-tooth{fill:#FFFFFF;stroke:#DCE0E6;stroke-width:.8}
 .dg-metal{fill:#0C0E12}
 .dg-line{stroke:#DCE0E6;stroke-width:1;stroke-dasharray:3 3}
 .dg-acc{fill:#3A2FE3}
 [data-reveal].is-in .dg-draw{stroke-dashoffset:0}
 .dg-draw{stroke-dasharray:400;stroke-dashoffset:400;transition:stroke-dashoffset 1.6s cubic-bezier(.22,1,.36,1) .2s}
 .dg-pop{opacity:0;transform:scale(.7);transform-origin:center;transition:opacity .5s cubic-bezier(.22,1,.36,1),transform .5s cubic-bezier(.22,1,.36,1)}
 [data-reveal].is-in .dg-pop{opacity:1;transform:none}
 [data-reveal].is-in .dg-pop:nth-of-type(2){transition-delay:.15s}
 [data-reveal].is-in .dg-pop:nth-of-type(3){transition-delay:.3s}
 [data-reveal].is-in .dg-pop:nth-of-type(4){transition-delay:.45s}
 .dg-grow{transform:scaleY(0);transform-origin:bottom;transition:transform .9s cubic-bezier(.22,1,.36,1)}
 [data-reveal].is-in .dg-grow{transform:none}
 .dg-barra{transform:scaleX(0);transform-origin:left center;transition:transform .8s cubic-bezier(.22,1,.36,1) var(--dd,0s)}
 [data-reveal].is-in .dg-barra{transform:none}
 @media(prefers-reduced-motion:reduce){.dg-draw{stroke-dashoffset:0}.dg-pop{opacity:1;transform:none}.dg-grow,.dg-barra{transform:none}}
</style>"""


def diagramma(tipo):
    """Restituisce il markup SVG del diagramma richiesto."""

    if tipo == "sterilizzazione":
        passi = ["Pre-lavaggio", "Ultrasuoni", "Multisteril", "Imbustamento", "Autoclave B", "Stoccaggio"]
        det = ["vasca", "lavaggio", "asciugatura", "tracciabilità", "135 °C", "ISO 9001"]
        s = '<svg class="dg" viewBox="0 0 512 116" role="img" aria-label="Il percorso di sterilizzazione dello strumentario in sei passaggi">' + _STILE_DIAG
        s += '<line x1="34" y1="40" x2="478" y2="40" stroke="#DCE0E6" stroke-width="1.4"/>'
        s += '<line class="dg-draw" x1="34" y1="40" x2="478" y2="40" stroke="#3A2FE3" stroke-width="1.8" stroke-dasharray="450" stroke-dashoffset="450"/>'
        for i in range(6):
            x = 34 + i * 88.8
            s += f'<circle class="dg-pop" cx="{x:.0f}" cy="40" r="10" fill="#FFFFFF" stroke="#3A2FE3" stroke-width="1.8" style="transition-delay:{i*.1}s"/>'
            s += f'<text class="dg-n" x="{x:.0f}" y="43.5" text-anchor="middle" font-size="8.5">{i+1}</text>'
            s += f'<text class="dg-cap" x="{x:.0f}" y="70" text-anchor="middle" font-size="8">{passi[i]}</text>'
            s += f'<text class="dg-lbl" x="{x:.0f}" y="83" text-anchor="middle" font-size="7" fill="#555D6B">{det[i]}</text>'
        s += '</svg>'
        return s

    if tipo == "preventivo":
        # Il foglio che si porta a casa. La pagina afferma che il piano di cura
        # arriva scritto voce per voce: mostrarlo costa meno parole che
        # descriverlo, e rende verificabile la promessa invece di ripeterla.
        righe = [("Igiene orale professionale", "100,00"), ("Otturazione media, 2 elementi", "260,00"),
                 ("Devitalizzazione, 2 canali", "210,00"), ("Corona in zirconia", "770,00")]
        s = ('<svg class="dg" viewBox="0 0 424 244" role="img" aria-label="Il piano di cura scritto: '
             'ogni lavorazione con il suo prezzo e il totale in fondo">' + _STILE_DIAG)
        s += '<rect x="16" y="10" width="316" height="220" rx="8" fill="#FFFFFF" stroke="#DCE0E6"/>'
        s += '<path d="M16 48h316" stroke="#DCE0E6"/>'
        s += '<path d="M16 18a8 8 0 0 1 8-8h300a8 8 0 0 1 8 8v30H16z" fill="#F4F5F7"/>'
        s += '<text class="dg-cap" x="32" y="34" font-size="12">Piano di cura · esempio</text>'
        s += '<text class="dg-lbl" x="316" y="34" text-anchor="end" font-size="8.5">Prezzo</text>'
        for i, (voce, prezzo) in enumerate(righe):
            y = 70 + i * 28
            s += (f'<g class="dg-pop" style="transition-delay:{i*.11}s">'
                  f'<text class="dg-cap" x="32" y="{y}" font-size="10.5">{voce}</text>'
                  f'<text class="dg-cap" x="316" y="{y}" text-anchor="end" font-size="10.5">{prezzo} €</text>'
                  f'<path d="M32 {y+8}h284" stroke="#EAEDF1"/></g>')
        s += '<path d="M16 190h316" stroke="#DCE0E6"/>'
        s += ('<g class="dg-pop" style="transition-delay:.55s">'
              '<rect x="160" y="196" width="156" height="26" rx="6" fill="#E6E4FE"/>'
              '<text class="dg-cap" x="174" y="213" font-size="10.5" fill="#0C0E12">Totale</text>'
              '<text class="dg-cap" x="304" y="213" text-anchor="end" font-size="12" fill="#0C0E12">1.340,00 €</text></g>')
        s += '<text class="dg-lbl" x="32" y="213" font-size="8" fill="#555D6B">Esempio</text>'
        s += ('<path class="dg-draw" d="M342 46v144" stroke="#3A2FE3" stroke-width="1.4" '
              'stroke-dasharray="150" stroke-dashoffset="150"/>')
        for k, w in enumerate(["Ogni", "voce", "separata"]):
            s += f'<text class="dg-lbl" x="350" y="{104+k*13}" font-size="8" fill="#3A2FE3">{w}</text>'
        s += '</svg>'
        return s

    return ""


def barre_temi(temi):
    """Le etichette che Google estrae dalle recensioni, in scala.

    Erano sei riquadri con un numero grande dentro. Confrontare due numeri
    scritti costringe a leggerli e a tenerli a mente; confrontare due lunghezze
    non costa nulla, ed è il motivo per cui una tabella di frequenze si disegna.
    """
    if not temi:
        return ""
    massimo = max(c for _, c in temi) or 1
    x0, larg, alt = 96, 224, 28
    s = (f'<svg class="dg" viewBox="0 0 360 {len(temi)*alt + 34}" role="img" '
         f'aria-label="Quante volte ciascun tema compare nelle recensioni">' + _STILE_DIAG)
    for i, (nome, conta) in enumerate(temi):
        y = 8 + i * alt
        w = max(18, larg * conta / massimo)
        s += f'<text class="dg-lbl" x="{x0-12}" y="{y+14}" text-anchor="end" font-size="9">{nome.lower()}</text>'
        s += (f'<rect class="dg-barra" x="{x0}" y="{y}" width="{w:.0f}" height="19" rx="9.5" '
              f'fill="#3A2FE3" fill-opacity="{0.9 - i*0.06:.2f}" style="--dd:{i*.08:.2f}s"/>')
        s += f'<text class="dg-cap" x="{x0+w+9:.0f}" y="{y+14}" font-size="11" fill="#0C0E12">{conta}</text>'
    s += (f'<text class="dg-lbl" x="{x0}" y="{len(temi)*alt+26}" font-size="8" fill="#555D6B">'
          f'Conteggi generati da Google sulle recensioni.</text>')
    s += '</svg>'
    return s
