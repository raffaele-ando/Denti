#!/usr/bin/env python3
"""Rasterizza marchio e immagine di condivisione usando i font reali del sito."""
import sys, os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site/assets/img"
CHROME = "/opt/pw-browsers/chromium"

sys.path.insert(0, str(ROOT / "build"))
from ui import marchio

def mark(attivo=4, colore="#0C0E12", segnale="#3A2FE3"):
    return marchio("", attivo=attivo, colore=colore, segnale=segnale).replace(
        '<svg viewBox', '<svg style="width:100%;height:100%" viewBox')

BASE = os.environ.get("BASE", "http://localhost:8899")
FONTS = f'''<style>
@font-face{{font-family:Geist;src:url('{BASE}/assets/fonts/geist-latin.woff2') format('woff2');font-weight:400 700;font-display:block}}
@font-face{{font-family:'Geist Mono';src:url('{BASE}/assets/fonts/geistmono-latin.woff2') format('woff2');font-weight:400 600;font-display:block}}
*{{margin:0;box-sizing:border-box}}
'''+ '</style>'

ICON = FONTS + '''<body style="width:180px;height:180px;background:#FFFFFF;display:grid;place-items:center">
<div style="width:132px;height:132px">''' + mark() + '''</div></body>'''

OG = FONTS + '''<body style="width:1200px;height:630px;background:#FFFFFF;position:relative;overflow:hidden;font-family:Geist;color:#0C0E12">
<div style="position:absolute;right:76px;top:170px;width:320px;height:320px">''' + mark() + '''</div>
<div style="position:relative;padding:64px 80px;height:100%;display:flex;flex-direction:column;justify-content:space-between">
  <div style="display:flex;align-items:center;gap:14px">
    <div style="width:46px;height:46px">''' + mark() + '''</div>
    <div style="line-height:1">
      <div style="font-size:30px;font-weight:600;letter-spacing:-.035em">Piccardo</div>
      <div style="font-family:'Geist Mono';font-size:13px;color:#555D6B;margin-top:6px">STUDIO ODONTOIATRICO · GENOVA</div>
    </div>
  </div>
  <div style="font-size:66px;line-height:1.02;letter-spacing:-.045em;font-weight:600;max-width:640px">
    Uno studio dentistico a Genova, con il <span style="color:#3A2FE3">laboratorio</span> e la sala raggi in sede.
  </div>
  <div style="border-top:1px solid #DCE0E6;padding-top:22px;display:flex;gap:48px;font-family:'Geist Mono';font-size:17px;color:#22262E">
    <span>Prima visita 110 €</span><span>4.000+ impianti dal 1999</span><span>Via Maragliano 5 · 010 5959492</span>
  </div>
</div></body>'''

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME)
    for nome, html, w, h, scala in [("brand/icon-180", ICON, 180, 180, 1),
                                    ("brand/icon-512", ICON, 180, 180, 2.85),
                                    ("og-default", OG, 1200, 630, 1)]:
        pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=scala)
        pg.goto(BASE + "/404.html")          # stessa origine dei font
        pg.set_content(html)
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(900)
        f = OUT / f"{nome}.png"
        f.parent.mkdir(parents=True, exist_ok=True)
        pg.screenshot(path=str(f))
        print(" ", f.relative_to(ROOT), f.stat().st_size // 1024, "KB")
        pg.close()
    b.close()
