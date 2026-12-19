#!/usr/bin/env python3
"""Test funzionali dell'interfaccia (Playwright)."""
import sys
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8899"
CHROME = "/opt/pw-browsers/chromium"
ok, ko = [], []


def check(nome, cond, extra=""):
    (ok if cond else ko).append(f"{nome} {extra}".strip())


with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME)

    # ── desktop ────────────────────────────────────────────────
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto(f"{BASE}/index.html", wait_until="networkidle")

    pg.hover(".nav__item.has-mega")
    pg.wait_for_timeout(400)
    check("mega menu si apre al passaggio", pg.locator(".mega").first.is_visible())
    check("mega menu elenca i 10 trattamenti", pg.locator(".mega__link").count() == 10,
          f"({pg.locator('.mega__link').count()})")

    pg.mouse.move(200, 860, steps=6); pg.wait_for_timeout(700)
    check("mega menu si chiude", not pg.locator(".mega").first.is_visible())

    # pagina prodotto: l'impianto 3D e le sezioni
    check("la scena 3D dell'impianto c'è", pg.locator(".imp__canvas").count() == 1)
    check("l'immagine fissa dell'impianto c'è", pg.locator(".imp__poster").count() == 1)
    check("lo scorrimento è attivo", "is-live" in (pg.locator(".imp").get_attribute("class") or ""))
    check("le 3 didascalie dei pezzi ci sono", pg.locator(".imp__lbl").count() == 3)
    check("l'elenco ha i 10 trattamenti", pg.locator(".lista__r").count() == 10,
          f"({pg.locator('.lista__r').count()})")
    check("la griglia ha 8 blocchi", pg.locator(".bento .b").count() == 8)
    check("il numero degli impianti c'è", "4.000" in pg.locator(".imp__macro").inner_text())
    check("nessun riferimento a 'Sai quanto spendi'", "Sai quanto spendi" not in pg.content())
    # a metà del racconto le didascalie sono visibili
    h = pg.evaluate("document.querySelector('.imp').offsetHeight - innerHeight")
    pg.evaluate(f"window.scrollTo(0, {int(h * .45)})"); pg.wait_for_timeout(900)
    check("a metà scorrimento le didascalie si accendono", pg.locator(".imp__lbl.is-on").count() == 3)
    pg.evaluate("window.scrollTo(0, 0)"); pg.wait_for_timeout(400)
    # l'immagine che segue il cursore sull'elenco dei trattamenti
    pg.locator(".lista__r").nth(2).scroll_into_view_if_needed(); pg.wait_for_timeout(600)
    pg.locator(".lista__r").nth(2).hover(); pg.wait_for_timeout(700)
    op = float(pg.evaluate("getComputedStyle(document.querySelector('.lista__img')).opacity"))
    check("passando su un trattamento compare la sua immagine", op > .5, f"(opacity={op})")

    # header sticky
    pg.evaluate("window.scrollTo(0, 0)"); pg.wait_for_timeout(300)
    pg.evaluate("window.scrollTo(0, 400)"); pg.wait_for_timeout(600)
    check("header diventa opaco allo scroll", "is-stuck" in (pg.locator(".header").get_attribute("class") or ""))
    pg.close()

    # ── prima/dopo, nella pagina Invisalign ──────────────────────────────
    pg = b.new_page(viewport={"width": 1366, "height": 900})
    pg.goto(f"{BASE}/trattamenti/invisalign-ortodonzia.html", wait_until="networkidle")
    ba = pg.locator(".ba").first
    ba.scroll_into_view_if_needed(); pg.wait_for_timeout(700)
    auto = pg.evaluate("getComputedStyle(document.querySelector('.ba')).getPropertyValue('--pos')")
    check("prima/dopo si muove da solo all'ingresso", auto.strip() not in ("50%", ""), f"(--pos={auto.strip()})")
    box = ba.bounding_box()
    pg.mouse.move(box["x"] + box["width"] * .8, box["y"] + box["height"] / 2)
    pg.wait_for_timeout(250)
    check("l'indicatore sparisce al primo contatto", "is-touched" in (ba.get_attribute("class") or ""))
    ba.press("ArrowLeft"); pg.wait_for_timeout(150)
    check("slider accessibile da tastiera", ba.get_attribute("aria-valuenow") is not None)
    pg.close()

    # ── prezzi ─────────────────────────────────────────────────
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto(f"{BASE}/prezzi.html", wait_until="networkidle")

    tot = pg.locator(".tariff-row").count()
    pg.fill("#tariff-q", "impianto"); pg.wait_for_timeout(300)
    vis = pg.locator(".tariff-row:not(.is-hidden)").count()
    check("ricerca nel tariffario filtra", 0 < vis < tot, f"({vis}/{tot})")
    pg.fill("#tariff-q", ""); pg.wait_for_timeout(200)
    pg.locator('[data-tariff-cat="implantologia"]').click(); pg.wait_for_timeout(300)
    check("filtro per categoria", pg.locator(".tariff-row:not(.is-hidden)").count() == 4,
          f"({pg.locator('.tariff-row:not(.is-hidden)').count()})")

    # calcolatore
    pg.locator("#calc").scroll_into_view_if_needed()
    check("rata iniziale 3.500/36 a tasso 0", pg.inner_text("#calc-rata") == "97", f"({pg.inner_text('#calc-rata')})")
    pg.locator('[data-mesi="12"]').click(); pg.wait_for_timeout(200)
    check("rata a 12 mesi", pg.inner_text("#calc-rata") == "292", f"({pg.inner_text('#calc-rata')})")
    pg.eval_on_selector("#calc-importo", "e=>{e.value=8000;e.dispatchEvent(new Event('input'))}")
    pg.wait_for_timeout(200)
    # il calcolatore copre solo il tasso zero: il cursore si ferma a 5.000 €
    check("il calcolatore si ferma a 5.000 €", pg.inner_text("#calc-rata") == "417", f"({pg.inner_text('#calc-rata')})")

    # form
    pg.locator("#form-preventivo").scroll_into_view_if_needed()
    pg.locator("#form-preventivo button[type=submit]").click(); pg.wait_for_timeout(300)
    check("il form blocca l'invio a vuoto", pg.locator(".field--error").count() >= 4,
          f"({pg.locator('.field--error').count()} campi in errore)")
    pg.fill("#form-preventivo [name=nome]", "Mario Rossi")
    pg.fill("#form-preventivo [name=tel]", "0105959492")
    pg.fill("#form-preventivo [name=email]", "non-valida")
    pg.check("#form-preventivo [name=privacy]")
    pg.locator("#form-preventivo button[type=submit]").click(); pg.wait_for_timeout(300)
    check("email non valida intercettata", pg.locator(".field--error").count() == 1)
    pg.fill("#form-preventivo [name=email]", "mario@esempio.it")
    pg.locator("#form-preventivo button[type=submit]").click(); pg.wait_for_timeout(1400)
    check("conferma di invio mostrata", pg.locator(".form-success.is-on").count() == 1)
    pg.close()

    # ── team ───────────────────────────────────────────────────
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto(f"{BASE}/team.html", wait_until="networkidle")
    pg.locator("[data-person]").first.click(); pg.wait_for_timeout(600)
    check("drawer del professionista si apre", pg.locator("#person-drawer.is-open").count() == 1)
    check("drawer contiene il CV", "Master universitario" in pg.inner_text(".person-drawer__body"))
    pg.keyboard.press("Escape"); pg.wait_for_timeout(500)
    check("drawer si chiude con Escape", pg.locator("#person-drawer.is-open").count() == 0)
    pg.close()

    # ── mobile ─────────────────────────────────────────────────
    pg = b.new_page(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    pg.goto(f"{BASE}/index.html", wait_until="networkidle")
    pg.mouse.wheel(0, 400); pg.wait_for_timeout(500)
    check("barra sticky mobile compare", "is-in" in (pg.locator(".mobile-bar").get_attribute("class") or ""))
    check("barra ha 3 azioni", pg.locator(".mobile-bar a").count() == 3)
    pg.locator(".burger").click(); pg.wait_for_timeout(500)
    check("drawer mobile si apre", pg.locator(".drawer.is-open").count() == 1)
    pg.locator(".drawer__group").nth(1).locator(".drawer__head").click(); pg.wait_for_timeout(500)
    check("accordion del drawer si espande", pg.locator(".drawer__group.is-open").count() == 1)
    larg = pg.evaluate("document.documentElement.scrollWidth")
    check("nessuno scroll orizzontale", larg <= 390, f"(scrollWidth={larg})")
    pg.close()

    # ── proposte di direzione ─────────────────────────────────────
    for u, sel in [("proposte/index.html", ".pi-p"), ("proposte/luce.html", ".bl-cerchio"),
                   ("proposte/stampa.html", ".cs-tabella tbody tr"), ("proposte/plastilina.html", ".dp-carta")]:
        pg = b.new_page(viewport={"width": 1440, "height": 900})
        errori = []
        pg.on("pageerror", lambda e: errori.append(str(e)))
        pg.goto(f"{BASE}/{u}", wait_until="networkidle"); pg.wait_for_timeout(800)
        check(f"{u}: nessun errore JavaScript", not errori, f"({errori[:1]})")
        n = pg.locator(sel).count()
        check(f"{u}: contenuti presenti", n >= 4, f"({n})")
        if u != "proposte/index.html":
            check(f"{u}: barra per cambiare proposta", pg.locator(".cambia a").count() == 5)
            check(f"{u}: fuori dai motori di ricerca", pg.locator('meta[name="robots"][content="noindex"]').count() == 1)
        if u != "proposte/index.html":
            css = pg.evaluate("Array.from(document.styleSheets).map(s => s.href || '').join(' ')")
            check(f"{u}: non usa lo stile del sito attuale", "components.css" not in css and "base.css" not in css)
        pg.close()

    # ── accessibilità di base su tutte le pagine ───────────────
    import glob, os
    for f in sorted(glob.glob("site/**/*.html", recursive=True)):
        u = f.replace("site/", "")
        pg = b.new_page(viewport={"width": 1280, "height": 800})
        pg.goto(f"{BASE}/{u}", wait_until="domcontentloaded")
        w = pg.evaluate("document.documentElement.scrollWidth")
        check(f"{u}: nessun overflow orizzontale", w <= 1280, f"({w})")
        err = pg.evaluate("""(()=>{const out=[];
          document.querySelectorAll('a[href]').forEach(a=>{
            if(!a.textContent.trim() && !a.getAttribute('aria-label') && !a.querySelector('.sr-only')) out.push(a.outerHTML.slice(0,60));});
          return out;})()""")
        check(f"{u}: nessun link senza nome accessibile", not err, str(err[:2]))
        pg.close()

    b.close()

print(f"PASSATI: {len(ok)}")
if ko:
    print(f"\nFALLITI: {len(ko)}")
    for k in ko:
        print("  ✗", k)
    sys.exit(1)
print("Tutti i test funzionali sono passati.")
