#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fotografie di repertorio per le pagine dei trattamenti.

Oggetti, materiali e mani: nessun volto di finto paziente e nessuna sala che
possa passare per quella dello studio. Licenze Pexels e Unsplash (uso
commerciale libero, attribuzione non obbligatoria); fonti e autori sono in
docs/08-crediti-immagini.md.

Tutte passano dalla stessa resa (taglio 4:5, leggera desaturazione, ombre
appena fredde e luci appena calde) perché affiancate sembrino una serie.

    python3 build/foto_stock.py cartella-sorgenti
"""
import sys
from pathlib import Path
from PIL import Image, ImageEnhance

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site/assets/img/foto"

# file di destinazione: (file sorgente, centro orizzontale del taglio 0..1, centro verticale)
SCELTE = {
    "implantologia": ("implantologia-1.jpg", .5, .5),
    "protesi-e-corone": ("protesi-e-corone-1.jpg", .5, .45),
    "invisalign-ortodonzia": ("invisalign-ortodonzia-2.jpg", .5, .5),
    "estetica-del-sorriso": ("estetica-del-sorriso-1.jpg", .5, .5),
    "igiene-e-prevenzione": ("igiene-e-prevenzione-2.jpg", .5, .5),
    "cure-conservative": ("cure-conservative-2.jpg", .5, .5),
    "chirurgia-orale": ("chirurgia-orale-1.jpg", .45, .5),
    "paura-del-dentista": ("paura-del-dentista-1.jpg", .5, .5),
    "bambini": ("bambini-1.jpg", .42, .5),
    "urgenze": ("urgenze-1.jpg", .5, .45),
    "sterilizzazione": ("sterilizzazione-1.jpg", .5, .5),
}


def resa(im):
    im = ImageEnhance.Color(im).enhance(.82)
    im = ImageEnhance.Contrast(im).enhance(1.03)
    r, g, b = im.split()
    lut = lambda k: [min(255, max(0, round(i * k[0] + (255 - i) / 255 * k[1]))) for i in range(256)]
    # ombre fredde, luci calde, in misura minima
    r = r.point(lut((1.012, -2))); g = g.point(lut((1.0, 0))); b = b.point(lut((.985, 4)))
    return Image.merge("RGB", (r, g, b))


def taglio(im, cx, cy, ar=4 / 5):
    w, h = im.size
    if w / h > ar:
        nw = round(h * ar); x = min(max(0, round(cx * w - nw / 2)), w - nw)
        return im.crop((x, 0, x + nw, h))
    nh = round(w / ar); y = min(max(0, round(cy * h - nh / 2)), h - nh)
    return im.crop((0, y, w, y + nh))


def main(src):
    OUT.mkdir(parents=True, exist_ok=True)
    for nome, (f, cx, cy) in SCELTE.items():
        im = resa(taglio(Image.open(Path(src) / f).convert("RGB"), cx, cy))
        for larg, suff in ((960, ""), (560, "-560")):
            im.resize((larg, round(larg * 5 / 4)), Image.LANCZOS).save(
                OUT / f"{nome}{suff}.webp", "WEBP", quality=80, method=6)
        print(nome)


if __name__ == "__main__":
    main(sys.argv[1])
