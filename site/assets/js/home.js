// Home: scorrimento morbido, dente 3D legato allo scorrimento, nastro
// orizzontale, numeri che emergono, scontrino che si stampa, cursore e
// pulsanti magnetici. Con il movimento ridotto resta solo il dente fermo.
import { creaScena } from './dente3d.js';

const RIDOTTO = matchMedia('(prefers-reduced-motion: reduce)').matches;
const DESKTOP = matchMedia('(min-width: 901px)').matches;
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));

function webglDisponibile() {
  try { const c = document.createElement('canvas'); return !!(c.getContext('webgl2') || c.getContext('webgl')); }
  catch { return false; }
}

// ── parole che salgono: avvolge ogni parola in due span ────────────────────
function dividiParole(el) {
  const cammina = nodo => {
    for (const n of Array.from(nodo.childNodes)) {
      if (n.nodeType === 3) {
        const frag = document.createDocumentFragment();
        n.textContent.split(/(\s+)/).forEach(p => {
          if (!p) return;
          if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(p)); return; }
          const w = document.createElement('span'); w.className = 'w';
          const i = document.createElement('span'); i.textContent = p;
          w.appendChild(i); frag.appendChild(w);
        });
        n.replaceWith(frag);
      } else if (n.nodeType === 1 && n.tagName !== 'BR') cammina(n);
    }
  };
  cammina(el);
  return $$('.w > span', el);
}

function avvia() {
  const { gsap, ScrollTrigger, Lenis } = window;

  // ── 1. il dente ────────────────────────────────────────────────────────
  const h3d = $('.h3d');
  const canvas = $('.h3d__canvas');
  let scena = null;
  if (h3d && canvas && webglDisponibile()) {
    scena = creaScena(canvas, { ridotto: RIDOTTO });
    const off = { smalto: [26, 40, 12], dentina: [-26, -24, 10], polpa: [2, 8, -6], impianto: [10, -30, 0] };
    $$('.h3d__lbl').forEach(el => scena.etichetta(el, el.dataset.parte, off[el.dataset.parte]));
  }
  if (!gsap || !ScrollTrigger || RIDOTTO) { scena?.setProgress(.12); return; }

  gsap.registerPlugin(ScrollTrigger);
  const lenis = Lenis ? new Lenis({ lerp: .09, wheelMultiplier: 1 }) : null;
  if (lenis) {
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add(t => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
  }

  if (h3d) {
    h3d.classList.add('is-live');
    const passi = $$('.h3d__steps li', h3d);
    const lbl = Object.fromEntries($$('.h3d__lbl').map(e => [e.dataset.parte, e]));
    const intro = $('.h3d__intro', h3d), marchio = $('.h3d__wordmark', h3d);
    const finestre = [[.08, .3], [.3, .58], [.66, .97]];
    ScrollTrigger.create({
      trigger: h3d, start: 'top top', end: 'bottom bottom', scrub: true,
      onUpdate: st => {
        const p = st.progress;
        scena?.setProgress(p);
        const via = clamp(p / .07);
        intro.style.opacity = 1 - via;
        intro.style.transform = `translateY(${-via * 40}px)`;
        intro.style.pointerEvents = via > .5 ? 'none' : '';
        marchio.style.transform = `translate(-50%, -50%) scale(${1 + p * .25})`;
        marchio.style.opacity = 1 - clamp((p - .55) / .25) * .8;
        passi.forEach((li, i) => li.classList.toggle('is-on', p >= finestre[i][0] && p < finestre[i][1]));
        const aperto = p > .33 && p < .57;
        ['smalto', 'dentina', 'polpa'].forEach(k => lbl[k]?.classList.toggle('is-on', aperto));
        lbl.impianto?.classList.toggle('is-on', p > .8 && p < .99);
      },
    });
    // ingresso: le lettere del nome salgono
    gsap.from(marchio, { yPercent: 30, opacity: 0, duration: 1.6, ease: 'expo.out', delay: .1 });
    gsap.from(canvas, { opacity: 0, scale: .92, duration: 1.8, ease: 'expo.out', delay: .25 });
    gsap.from($$('.h3d__intro > *'), { y: 30, opacity: 0, duration: 1.1, ease: 'expo.out', stagger: .08, delay: .45 });
  }

  // ── titoli: parole che salgono dal basso ───────────────────────────────
  $$('.home .mega-t, .finale__t').forEach(h => {
    const parole = dividiParole(h);
    gsap.from(parole, { yPercent: 110, duration: 1.1, ease: 'expo.out', stagger: .045,
      scrollTrigger: { trigger: h, start: 'top 85%' } });
  });

  // ── 2. nastro orizzontale ───────────────────────────────────────────────
  const nastro = $('.nastro'), track = $('.nastro__track');
  if (nastro && track && DESKTOP) {
    const distanza = () => track.scrollWidth - window.innerWidth;
    gsap.to(track, {
      x: () => -distanza(), ease: 'none',
      scrollTrigger: { trigger: nastro, start: 'top top', end: () => '+=' + distanza(), pin: true, scrub: .8,
        invalidateOnRefresh: true, anticipatePin: 1 },
    });
    $$('.nastro__card', track).forEach((c, i) => gsap.from(c, { y: 60 + (i % 3) * 30, opacity: 0, duration: 1, ease: 'expo.out',
      scrollTrigger: { trigger: nastro, start: 'top 70%' }, delay: i * .05 }));
  }

  // ── 3. numeri che emergono dalla loro linea ─────────────────────────────
  $$('.numeri__r').forEach(r => {
    const n = $('.numeri__n', r);
    gsap.fromTo(n, { yPercent: 100, clipPath: 'inset(0 0 100% 0)' },
      { yPercent: 0, clipPath: 'inset(0 0 0% 0)', ease: 'none',
        scrollTrigger: { trigger: r, start: 'top 95%', end: 'top 55%', scrub: .6 } });
    gsap.from($('.numeri__l', r), { opacity: 0, x: 20, duration: .8, scrollTrigger: { trigger: r, start: 'top 70%' } });
  });

  // ── 4. lo scontrino si stampa riga per riga ─────────────────────────────
  const sc = $('.scontrino');
  if (sc) {
    sc.classList.add('is-live');
    const righe = $$('.scontrino__r', sc);
    gsap.fromTo($('.scontrino__carta', sc), { yPercent: -18, rotate: -6 }, { yPercent: 0, rotate: -2.5, ease: 'none',
      scrollTrigger: { trigger: sc, start: 'top 90%', end: 'center 50%', scrub: .6 } });
    ScrollTrigger.create({ trigger: sc, start: 'top 75%', end: 'bottom 60%', scrub: true,
      onUpdate: st => { const k = Math.round(st.progress * righe.length); righe.forEach((r, i) => r.classList.toggle('is-on', i < k)); } });
  }

  // ── 6. équipe: i ritratti salgono sfalsati ──────────────────────────────
  $$('.eq__p').forEach((p, i) => gsap.from(p, { y: 80 + (i % 2) * 40, opacity: 0, duration: 1.2, ease: 'expo.out',
    scrollTrigger: { trigger: '.eq__grid', start: 'top 85%' }, delay: i * .06 }));

  // ── cursore e pulsanti magnetici ────────────────────────────────────────
  if (matchMedia('(hover: hover) and (pointer: fine)').matches) {
    const cur = document.createElement('div'); cur.className = 'cursore'; document.body.appendChild(cur);
    const x = gsap.quickTo(cur, 'x', { duration: .35, ease: 'power3' }), y = gsap.quickTo(cur, 'y', { duration: .35, ease: 'power3' });
    window.addEventListener('pointermove', e => { x(e.clientX); y(e.clientY); });
    document.addEventListener('pointerover', e => cur.classList.toggle('is-grande', !!e.target.closest('a, button')));
    $$('[data-magnete]').forEach(b => {
      b.addEventListener('pointermove', e => {
        const r = b.getBoundingClientRect();
        gsap.to(b, { x: (e.clientX - r.left - r.width / 2) * .25, y: (e.clientY - r.top - r.height / 2) * .35, duration: .4, ease: 'power3' });
      });
      b.addEventListener('pointerleave', () => gsap.to(b, { x: 0, y: 0, duration: .7, ease: 'elastic.out(1, .4)' }));
    });
  }

  window.addEventListener('load', () => ScrollTrigger.refresh());
}

if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', avvia); else avvia();
