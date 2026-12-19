#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Contorni del molare per la scena 3D della home.

Campiona i tracciati SVG di build/illustrazioni.py (curve di Bézier cubiche)
e li scrive come liste di punti in site/assets/js/dente-forme.js. La scena 3D
li estrude in lastre: lo smalto, la dentina con le radici, la polpa. Sono gli
stessi contorni degli schemi, così il dente 3D e i disegni coincidono.

    python3 build/forme3d.py
"""
import json, re
from pathlib import Path
from illustrazioni import M_TUTTO, M_CORONA, M_CORONA_DENTINA, M_POLPA, M_RADICE

OUT = Path(__file__).resolve().parent.parent / "site/assets/js/dente-forme.js"


def campiona(d, passi=14):
    tok = re.findall(r"[MCLZ]|-?\d+\.?\d*", d)
    pts, i, cur, cmd = [], 0, (0, 0), None
    while i < len(tok):
        t = tok[i]
        if t in "MCLZ":
            cmd = t; i += 1
            if t == "Z":
                continue
        if cmd == "M":
            cur = (float(tok[i]), float(tok[i + 1])); pts.append(cur); i += 2; cmd = "L"
        elif cmd == "L":
            cur = (float(tok[i]), float(tok[i + 1])); pts.append(cur); i += 2
        elif cmd == "C":
            p1 = (float(tok[i]), float(tok[i + 1])); p2 = (float(tok[i + 2]), float(tok[i + 3]))
            p3 = (float(tok[i + 4]), float(tok[i + 5])); i += 6
            for k in range(1, passi + 1):
                u = k / passi
                a = (1 - u) ** 3; b = 3 * (1 - u) ** 2 * u; c = 3 * (1 - u) * u * u; e = u ** 3
                pts.append((a * cur[0] + b * p1[0] + c * p2[0] + e * p3[0],
                            a * cur[1] + b * p1[1] + c * p2[1] + e * p3[1]))
            cur = p3
        else:
            i += 1
    # centra sul colletto (x = 30, y = 46) e capovolge l'asse y per three.js
    return [[round(x - 30, 2), round(46 - y, 2)] for x, y in pts]


def main():
    forme = {
        "tutto": campiona(M_TUTTO), "corona": campiona(M_CORONA),
        "coronaDentina": campiona(M_CORONA_DENTINA), "polpa": campiona(M_POLPA),
        "radice": campiona(M_RADICE),
    }
    OUT.write_text("// Generato da build/forme3d.py: non modificare a mano.\n"
                   f"export const FORME = {json.dumps(forme, separators=(',', ':'))};\n")
    print(OUT, OUT.stat().st_size, "byte")


if __name__ == "__main__":
    main()
