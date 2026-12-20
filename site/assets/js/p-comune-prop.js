// Funzioni comuni alle proposte: menu, scorrimento morbido, comparse discrete.
export const RIDOTTO = matchMedia('(prefers-reduced-motion: reduce)').matches;
export const $ = (s, r = document) => r.querySelector(s);
export const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));

export function menu(bottone, pannello, etichette = ['Menu', 'Chiudi']) {
  const b = $(bottone), p = $(pannello); if (!b || !p) return;
  const chiudi = () => { p.hidden = true; b.setAttribute('aria-expanded', 'false'); b.textContent = etichette[0]; document.body.style.overflow = ''; };
  b.addEventListener('click', () => {
    if (!p.hidden) return chiudi();
    p.hidden = false; b.setAttribute('aria-expanded', 'true'); b.textContent = etichette[1]; document.body.style.overflow = 'hidden';
  });
  addEventListener('keydown', e => { if (e.key === 'Escape' && !p.hidden) chiudi(); });
}

export function testata(sel, classe = 'is-giu') {
  const t = $(sel); if (!t) return;
  const f = () => t.classList.toggle(classe, scrollY > 8); f(); addEventListener('scroll', f, { passive: true });
}

// GSAP + Lenis; restituisce gsap o null se il movimento è ridotto
export function movimento() {
  const { gsap, ScrollTrigger, Lenis } = window;
  if (!gsap || !ScrollTrigger || RIDOTTO) return null;
  gsap.registerPlugin(ScrollTrigger);
  const lenis = Lenis ? new Lenis({ lerp: .1 }) : null;
  if (lenis) { lenis.on('scroll', ScrollTrigger.update); gsap.ticker.add(t => lenis.raf(t * 1000)); gsap.ticker.lagSmoothing(0); }
  addEventListener('load', () => ScrollTrigger.refresh());
  return gsap;
}

// comparsa discreta: poco spostamento, nessun effetto vistoso
export function compari(gsap, selettore, opz = {}) {
  $$(selettore).forEach((el, i) => gsap.from(el, { opacity: 0, y: opz.y ?? 24, duration: opz.d ?? 1, ease: 'power2.out',
    delay: (opz.passo ?? 0) * (i % (opz.gruppo ?? 1)), scrollTrigger: { trigger: el, start: 'top 88%' } }));
}
