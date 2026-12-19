#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Video dello studio pubblicati su YouTube e già linkati dal sito originale.

Ogni video entra nella pagina come facciata: una copertina locale e un
pulsante. L'iframe (dominio youtube-nocookie.com) si carica solo al clic,
quindi nessuna richiesta a Google prima che la persona lo chieda.

    python3 build/video.py        # scarica e converte le copertine mancanti
"""
import io, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / "site/assets/img/video"

# id: (titolo mostrato, chi parla o cosa si vede, durata se nota)
VIDEO = {
    "M9EAyvsn49o": ("La sedazione cosciente inalatoria", "Una seduta con la mascherina nasale, nello studio"),
    "6IY12oWzoFI": ("La sedazione endovenosa", "Il Dott. Piccardo durante un intervento in sedazione"),
    "E4OJmZhOll8": ("L'odontoiatria digitale", "Intervista al Dott. Uberto Piccardo, Genova3000"),
    "EBKEXe6bLp8": ("Le corone fresate in studio con il CAD-CAM", "Intervista al Dott. Uberto Piccardo nel laboratorio"),
    "j6FthrMnQho": ("L'ortodonzia invisibile e digitale", "Intervista alla Dott.ssa Francesca Gibelli, Genova3000"),
    "5Qf-iUdPihU": ("Come si usano gli allineatori Invisalign", "La Dott.ssa Francesca Gibelli in studio"),
    "vuXhQMA6HXM": ("L'odontoiatria infantile", "La Dott.ssa Ludovica Tuo con una piccola paziente, Genova3000"),
    "I5IIqaLtkd4": ("Gengive e parodontologia", "Intervista al Dott. Emanuele De Giovanni, Genova3000"),
    "WlLaTdyVj3w": ("Conservativa ed endodonzia", "Intervista al Dott. Federico Parodi Baiardi, Genova3000"),
    "wP_aYQtVPYM": ("La piorrea e l'igiene a casa", "Il Dott. Gianluca Grasso a Dal Dentista, ZenaZone"),
    "o0LtoWjgxyo": ("Estetica dentale", "Puntata di Dal Dentista, ZenaZone"),
    "2vYZJpwyPqk": ("Come si arriva allo studio", "Il percorso a piedi fino al portone di Via Maragliano 5"),
}


def scarica():
    from PIL import Image
    DIR.mkdir(parents=True, exist_ok=True)
    for vid in VIDEO:
        out = DIR / f"{vid}.webp"
        if out.exists():
            continue
        for q in ("maxresdefault", "sddefault", "hqdefault"):
            try:
                req = urllib.request.Request(f"https://i.ytimg.com/vi/{vid}/{q}.jpg",
                                             headers={"User-Agent": "Mozilla/5.0"})
                im = Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=20).read())).convert("RGB")
            except Exception:
                continue
            # via le bande nere delle copertine 4:3 che contengono un 16:9
            w, h = im.size
            if abs(w / h - 4 / 3) < .02:
                hh = round(w * 9 / 16)
                im = im.crop((0, (h - hh) // 2, w, (h - hh) // 2 + hh))
            if im.width > 960:
                im = im.resize((960, round(im.height * 960 / im.width)), Image.LANCZOS)
            im.save(out, "WEBP", quality=78, method=6)
            print(vid, q, im.size)
            break
        else:
            print("copertina non trovata:", vid, file=sys.stderr)


if __name__ == "__main__":
    scarica()
