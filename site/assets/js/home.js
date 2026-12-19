// Home: l'impianto in 3D legato allo scorrimento (gira, si scompone con le
// didascalie, si ricompone, poi la camera entra nella filettatura), titoli che
// salgono, blocchi che entrano, immagine che segue il cursore nell'elenco dei
// trattamenti. Con il movimento ridotto l'impianto resta fermo e intero.
import { creaImpianto } from './impianto3d.js';

const RIDOTTO = matchMedia('(prefers-reduced-motion: reduce)').matches;
const PUNTATORE = matchMedia('(hover: hover) and (pointer: fine)').matches;
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const tratto = (p, a, b) => clamp((p - a) / (b - a));
const liscio = t => t * t * (3 - 2 * t);

function webglDisponibile() {
  try { const c = document.createElement('canvas'); return !!(c.getContext('webgl2') || c.getContext('webgl')); }
  catch { return false; }
}

// avvolge ogni parola in due span, per farla salire dal basso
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
  const vivo = !!(gsap && ScrollTrigger) && !RIDOTTO;

  // ── 1. l'impianto ───────────────────────────────────────────────────────
  const imp = $('.imp'), canvas = $('.imp__canvas');
  const testa = $('.imp__head'), scena3 = $('.imp__scena'), macro = $('.imp__macro'), scorri = $('.imp__scroll');
  const lbl = Object.fromEntries($$('.imp__lbl').map(e => [e.dataset.parte, e]));
  let scena = null, ultimo = 0;
  if (vivo && imp) imp.classList.add('is-live');

  if (imp && canvas && webglDisponibile()) {
    creaImpianto(canvas, { ridotto: RIDOTTO, hdri: 'assets/hdri/studio_small_09_1k.hdr' }).then(s => {
      scena = s;
      // sul telefono la corona, larga, ha la didascalia sotto, nello spazio prima del moncone
      const stretto = matchMedia('(max-width: 900px)').matches;
      const off = { corona: stretto ? [0, -4.4, 0] : [4.2, 1.2, 0], moncone: [-1.9, 2.6, 0], vite: [2.3, -5.5, 0] };
      if (stretto) lbl.corona?.classList.add('imp__lbl--sotto');
      Object.entries(lbl).forEach(([k, el]) => s.etichetta(el, k, off[k]));
      s.setProgress(vivo ? ultimo : 0);
      imp.classList.add('is-3d');
      // fuori dallo schermo non si disegna
      new IntersectionObserver(([e]) => s.setAttivo(e.isIntersecting)).observe(imp);
    }).catch(err => console.warn('Impianto 3D non disponibile:', err));
  }

  if (!vivo) return;
  gsap.registerPlugin(ScrollTrigger);

  const lenis = Lenis ? new Lenis({ lerp: .085 }) : null;
  if (lenis) {
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add(t => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
  }

  if (imp) {
    const applica = p => {
      ultimo = p;
      scena?.setProgress(p);
      const via = tratto(p, 0, .1);
      testa.style.opacity = 1 - via;
      testa.style.transform = `translateY(${-via * 60}px)`;
      testa.style.visibility = via >= 1 ? 'hidden' : '';
      scena3.style.setProperty('--k', 1 - liscio(tratto(p, 0, .16)));
      scorri.style.opacity = 1 - tratto(p, 0, .04);
      const aperto = p > .33 && p < .6;
      Object.values(lbl).forEach(e => e.classList.toggle('is-on', aperto));
      const m = liscio(tratto(p, .8, .9));
      macro.style.opacity = m;
      macro.style.transform = `translateY(${(1 - m) * 40}px)`;
    };
    ScrollTrigger.create({ trigger: imp, start: 'top top', end: 'bottom bottom', scrub: true, onUpdate: st => applica(st.progress) });
    applica(0);
    // ingresso
    gsap.from($$('.imp__head > *'), { y: 40, opacity: 0, duration: 1.2, ease: 'expo.out', stagger: .08, delay: .1 });
    gsap.from(scena3, { opacity: 0, duration: 1.6, ease: 'power2.out', delay: .2 });
  }

  // ── titoli che salgono parola per parola ────────────────────────────────
  $$('.home .sez-t, .finale__t').forEach(h => {
    const parole = dividiParole(h);
    gsap.from(parole, { yPercent: 110, duration: 1.1, ease: 'expo.out', stagger: .035,
      scrollTrigger: { trigger: h, start: 'top 88%' } });
  });

  // ── 2. blocchi ──────────────────────────────────────────────────────────
  $$('.b').forEach((b, i) => gsap.from(b, { y: 70, opacity: 0, scale: .97, duration: 1.1, ease: 'expo.out', delay: (i % 4) * .07,
    scrollTrigger: { trigger: b, start: 'top 92%' } }));
  $$('.b--foto img').forEach(img => gsap.fromTo(img, { scale: 1.15 }, { scale: 1, ease: 'none',
    scrollTrigger: { trigger: img, start: 'top bottom', end: 'bottom 40%', scrub: true } }));

  // ── 3. trattamenti: righe che entrano, immagine che segue il cursore ────
  $$('.lista__r').forEach((r, i) => gsap.from(r, { y: 40, opacity: 0, duration: .9, ease: 'expo.out', delay: i * .03,
    scrollTrigger: { trigger: r, start: 'top 95%' } }));
  const box = $('.lista__img'), img = box && $('img', box);
  if (box && PUNTATORE) {
    const x = gsap.quickTo(box, 'x', { duration: .6, ease: 'power3' }), y = gsap.quickTo(box, 'y', { duration: .6, ease: 'power3' });
    gsap.set(box, { xPercent: -50, yPercent: -50, scale: .85 });
    $$('.lista__r').forEach(r => {
      r.addEventListener('pointerenter', e => {
        if (img.getAttribute('src') !== r.dataset.img) img.src = r.dataset.img;
        gsap.to(box, { opacity: 1, scale: 1, rotate: (Math.random() - .5) * 8, duration: .45, ease: 'power3' });
      });
      r.addEventListener('pointerleave', () => gsap.to(box, { opacity: 0, scale: .85, duration: .35, ease: 'power2' }));
    });
    window.addEventListener('pointermove', e => { x(e.clientX + 40); y(e.clientY); });
  }

  // ── 4. équipe ───────────────────────────────────────────────────────────
  $$('.eq__p').forEach((p, i) => gsap.from(p, { y: 60 + (i % 2) * 30, opacity: 0, duration: 1.1, ease: 'expo.out', delay: i * .05,
    scrollTrigger: { trigger: '.eq__grid', start: 'top 88%' } }));

  // ── cursore e pulsanti magnetici ────────────────────────────────────────
  if (PUNTATORE) {
    const cur = document.createElement('div'); cur.className = 'cursore'; document.body.appendChild(cur);
    const x = gsap.quickTo(cur, 'x', { duration: .3, ease: 'power3' }), y = gsap.quickTo(cur, 'y', { duration: .3, ease: 'power3' });
    window.addEventListener('pointermove', e => { cur.classList.add('is-mosso'); x(e.clientX); y(e.clientY); });
    document.addEventListener('pointerover', e => cur.classList.toggle('is-grande', !!e.target.closest('a, button')));
    $$('[data-magnete]').forEach(b => {
      b.addEventListener('pointermove', e => {
        const r = b.getBoundingClientRect();
        gsap.to(b, { x: (e.clientX - r.left - r.width / 2) * .2, y: (e.clientY - r.top - r.height / 2) * .3, duration: .4, ease: 'power3' });
      });
      b.addEventListener('pointerleave', () => gsap.to(b, { x: 0, y: 0, duration: .7, ease: 'elastic.out(1, .4)' }));
    });
  }

  window.addEventListener('load', () => ScrollTrigger.refresh());
}

if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', avvia); else avvia();
