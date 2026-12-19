#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mappa statica dello studio, disegnata dai dati di OpenStreetMap.

Al posto dell'iframe di Google Maps, che carica cookie di terze parti prima di
qualunque consenso e non si può stilizzare, il sito mostra una mappa disegnata
con i colori dello studio: edifici, strade, ferrovia e verde vengono dai dati
OpenStreetMap (licenza ODbL, attribuzione nella didascalia), il percorso a piedi
dalla stazione Brignole viene dal motore di instradamento pedonale FOSSGIS.

Il fondo è un raster (site/assets/img/mappa/base.webp, 1600×1100, il doppio
della dimensione di visualizzazione); punti, percorso ed etichette sono un SVG
sovrapposto con lo stesso viewBox, così il testo usa il carattere del sito e
resta nitido. Le coordinate dello sovrapposto finiscono in
build/dati/mappa.json, che componenti.py legge al momento della generazione.

    python3 build/mappa.py [cartella-cache]

La cache (osm.json, percorso.json) non va nel repository: se manca, lo script
riscarica i dati.
"""
import json, math, sys, urllib.parse, urllib.request
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
CACHE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/mappa-cache")
CACHE.mkdir(parents=True, exist_ok=True)
OUT_IMG = ROOT / "site/assets/img/mappa/base.webp"
OUT_JSON = ROOT / "build/dati/mappa.json"

# Punti verificati con Nominatim (OpenStreetMap).
STUDIO = (44.4040376, 8.9404579)          # Via Anton Maria Maragliano 5
USCITA_BRIGNOLE = (44.40640, 8.94590)     # piazzale davanti alla stazione
VITTORIA = (44.40307, 8.94499)            # Piazza della Vittoria

W, H = 1600, 1100
CENTRO = (44.40525, 8.94320)
ZOOM = 17.35
SS = 2  # sovracampionamento per l'antialias

BBOX = (44.4005, 8.9350, 44.4090, 8.9510)
UA = {"User-Agent": "static-map-builder/1.0"}


def scarica(url, data=None):
    req = urllib.request.Request(url, data=data, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def dati_osm():
    f = CACHE / "osm.json"
    if not f.exists():
        s, w, n, e = BBOX
        b = f"({s},{w},{n},{e})"
        q = ("[out:json][timeout:60];("
             f'way["highway"]{b};way["building"]{b};way["railway"]{b};'
             f'way["leisure"~"park|garden|pitch"]{b};way["landuse"~"grass|railway"]{b};'
             f'way["place"="square"]{b};way["area:highway"]{b};);out geom;')
        for host in ("https://overpass-api.de/api/interpreter",
                     "https://maps.mail.ru/osm/tools/overpass/api/interpreter"):
            try:
                f.write_bytes(scarica(host, urllib.parse.urlencode({"data": q}).encode()))
                json.loads(f.read_text())
                break
            except Exception as ex:  # prova il server successivo
                print("overpass:", host, ex)
    return json.loads(f.read_text())["elements"]


def percorso():
    f = CACHE / "percorso.json"
    if not f.exists():
        a, b = USCITA_BRIGNOLE, STUDIO
        url = ("https://routing.openstreetmap.de/routed-foot/route/v1/driving/"
               f"{a[1]},{a[0]};{b[1]},{b[0]}?overview=full&geometries=geojson")
        f.write_bytes(scarica(url))
    r = json.loads(f.read_text())["routes"][0]
    return r["geometry"]["coordinates"], r["distance"], r["duration"]


# ── proiezione Web Mercator ──────────────────────────────────────────────
def merc(lat, lon):
    s = 256 * 2 ** ZOOM
    x = (lon + 180) / 360 * s
    y = (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * s
    return x, y


CX, CY = merc(*CENTRO)


def px(lat, lon, k=1):
    x, y = merc(lat, lon)
    return ((x - CX) + W / 2) * k, ((y - CY) + H / 2) * k


def metri_per_px():
    return 156543.03392 * math.cos(math.radians(CENTRO[0])) / 2 ** ZOOM


# ── stile ────────────────────────────────────────────────────────────────
FONDO = (238, 240, 243)
VERDE = (221, 230, 224)
FERROVIA_AREA = (231, 233, 237)
PIAZZA = (246, 247, 249)
EDIFICIO = (225, 228, 233)
EDIFICIO_BORDO = (211, 215, 222)
STRADA = (255, 255, 255)
BORDO = (210, 214, 221)
BINARI = (170, 176, 186)

LARGHEZZE = {  # pixel a 1600 di larghezza
    "primary": 15, "primary_link": 11, "secondary": 13, "tertiary": 11,
    "unclassified": 8, "residential": 8, "living_street": 7,
    "pedestrian": 7, "service": 4,
}


def main():
    el = dati_osm()
    k = SS
    img = Image.new("RGB", (W * k, H * k), FONDO)
    d = ImageDraw.Draw(img)

    def pts(e):
        return [px(g["lat"], g["lon"], k) for g in e.get("geometry", [])]

    def chiuso(e):
        g = e.get("geometry", [])
        return len(g) > 3 and g[0] == g[-1]

    # aree
    for e in el:
        t = e.get("tags", {})
        if not chiuso(e):
            continue
        if t.get("leisure") in ("park", "garden", "pitch") or t.get("landuse") == "grass":
            d.polygon(pts(e), fill=VERDE)
        elif t.get("landuse") == "railway":
            d.polygon(pts(e), fill=FERROVIA_AREA)
        elif t.get("place") == "square" or t.get("area:highway") or (
                t.get("highway") in ("pedestrian", "footway") and t.get("area") == "yes"):
            d.polygon(pts(e), fill=PIAZZA)
    for e in el:
        if "building" in e.get("tags", {}) and chiuso(e):
            d.polygon(pts(e), fill=EDIFICIO, outline=EDIFICIO_BORDO)

    # ferrovia
    for e in el:
        if e.get("tags", {}).get("railway") == "rail":
            d.line(pts(e), fill=BINARI, width=3 * k)

    strade = [e for e in el if e.get("tags", {}).get("highway") in LARGHEZZE
              and e.get("tags", {}).get("area") != "yes"]
    ordine = sorted(strade, key=lambda e: LARGHEZZE[e["tags"]["highway"]])
    for e in ordine:  # bordo
        w = LARGHEZZE[e["tags"]["highway"]]
        d.line(pts(e), fill=BORDO, width=(w + 3) * k, joint="curve")
    for e in ordine:  # riempimento
        w = LARGHEZZE[e["tags"]["highway"]]
        d.line(pts(e), fill=STRADA, width=w * k, joint="curve")

    img = img.resize((W, H), Image.LANCZOS)
    OUT_IMG.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT_IMG, "WEBP", quality=80, method=6)

    # ── sovrapposto ──────────────────────────────────────────────────────
    coords, dist, dur = percorso()
    linea = [px(lat, lon) for lon, lat in coords]
    linea[-1] = px(*STUDIO)

    def etichetta(nome, verso=None, lung=380):
        """Tratto di strada attorno al centro della via, per un textPath."""
        best = []
        for e in strade:
            if e["tags"].get("name") == nome:
                p = [px(g["lat"], g["lon"]) for g in e["geometry"]]
                p = [q for q in p if 40 < q[0] < W - 40 and 40 < q[1] < H - 40]
                if len(p) > len(best) or (len(p) == len(best) and p and
                                          math.dist(p[0], p[-1]) > math.dist(best[0], best[-1])):
                    best = p
        if len(best) < 2:
            return None
        if best[0][0] > best[-1][0]:
            best = best[::-1]
        return " ".join(f"{x:.0f},{y:.0f}" for x, y in best)

    vie = {}
    for nome, mostra in [("Via Venti Settembre", "Via XX Settembre"),
                         ("Via Fiume", "Via Fiume"),
                         ]:
        p = etichetta(nome)
        if p:
            vie[mostra] = p

    dati = {
        "w": W, "h": H,
        "studio": [round(v) for v in px(*STUDIO)],
        "brignole": [round(v) for v in px(*USCITA_BRIGNOLE)],
        "vittoria": [round(v) for v in px(*VITTORIA)],
        "percorso": " ".join(f"{x:.0f},{y:.0f}" for x, y in linea),
        "metri": int(round(dist, -1)),
        "minuti": max(1, round(dist / 80)),  # 4,8 km/h
        "vie": vie,
        "metri_per_px": metri_per_px(),
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(dati, ensure_ascii=False, indent=1))
    print("mappa:", OUT_IMG, OUT_IMG.stat().st_size // 1024, "KB ·", dati["metri"], "m ·",
          dati["minuti"], "min")


if __name__ == "__main__":
    main()
