// Proposta C · Editoriale. Testata che occupa tutta la larghezza, lettere
// che salgono, trittico che si apre come una fessura, cifre con la
// fotografia dentro, stanze in fila orizzontale, citazioni che si alternano.
const RIDOTTO = matchMedia('(prefers-reduced-motion: reduce)').matches;
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));

// la parola riempie esattamente la larghezza del suo contenitore
function adatta() {
  $$('[data-adatta]').forEach(el => {
    const cs = getComputedStyle(el.parentElement);
    const disp = el.parentElement.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
    el.style.fontSize = '100px'; el.style.display = 'inline-block';
    const larga = el.getBoundingClientRect().width;
    el.style.display = '';
    el.style.fontSize = (100 * disp / larga * .985) + 'px';
  });
}

function avvia() {
  adatta();
  addEventListener('resize', adatta);
  document.fonts?.ready.then(adatta);

  // citazioni: una alla volta
  const cit = $$('.pe-cit');
  if (cit.length > 1 && !RIDOTTO) {
    let i = 0;
    setInterval(() => { cit[i].classList.remove('is-on'); i = (i + 1) % cit.length; cit[i].classList.add('is-on'); }, 6500);
  }

  const { gsap, ScrollTrigger, Lenis } = window;
  if (!gsap || !ScrollTrigger || RIDOTTO) return;
  gsap.registerPlugin(ScrollTrigger);
  const lenis = Lenis ? new Lenis({ lerp: .09 }) : null;
  if (lenis) { lenis.on('scroll', ScrollTrigger.update); gsap.ticker.add(t => lenis.raf(t * 1000)); gsap.ticker.lagSmoothing(0); }

  // testata: le lettere salgono una dopo l'altra
  const t = $('.pe-testata');
  if (t) {
    t.innerHTML = [...t.textContent].map(c => `<span class="l">${c}</span>`).join('');
    t.style.overflow = 'hidden';
    gsap.from($$('.l', t), { yPercent: 100, duration: 1.3, ease: 'expo.out', stagger: .045, delay: .1 });
    gsap.from(['.pe-meta', '.pe-sotto'], { opacity: 0, y: 16, duration: 1, ease: 'expo.out', stagger: .1, delay: .6 });
    gsap.to(t, { yPercent: -12, ease: 'none', scrollTrigger: { trigger: '.pe-testa', start: 'top top', end: 'bottom top', scrub: true } });
  }

  // trittico: si apre come una fessura
  const f = $('.pe-fessura');
  if (f) {
    gsap.fromTo($$('figure', f), { clipPath: 'inset(46% 0% 46% 0%)' }, { clipPath: 'inset(0% 0% 0% 0%)', ease: 'none', stagger: .06,
      scrollTrigger: { trigger: f, start: 'top 95%', end: 'center 55%', scrub: .6 } });
    gsap.fromTo($$('img', f), { scale: 1.35 }, { scale: 1, ease: 'none',
      scrollTrigger: { trigger: f, start: 'top bottom', end: 'bottom top', scrub: true } });
  }

  // intestazioni di sezione: il filo si disegna
  $$('.pe-sez').forEach(s => gsap.from(s, { opacity: 0, y: 10, duration: .9, ease: 'expo.out', scrollTrigger: { trigger: s, start: 'top 90%' } }));

  // sommario: le voci entrano
  $$('.pe-voce').forEach((v, i) => gsap.from(v, { y: 50, opacity: 0, duration: 1, ease: 'expo.out', delay: (i % 5) * .04,
    scrollTrigger: { trigger: v, start: 'top 95%' } }));

  // 4.000: la fotografia scorre dentro le cifre
  const m = $('.pe-maschera__n');
  if (m) gsap.fromTo(m, { backgroundSize: '150% auto', backgroundPosition: '50% 0%' }, { backgroundSize: '105% auto', backgroundPosition: '50% 60%', ease: 'none',
    scrollTrigger: { trigger: m, start: 'top bottom', end: 'bottom top', scrub: true } });

  // stanze: fila orizzontale bloccata
  const fila = $('.pe-stanze__fila'), sez = $('.pe-stanze');
  if (fila && matchMedia('(min-width: 901px)').matches) {
    const via = () => fila.scrollWidth - innerWidth;
    gsap.to(fila, { x: () => -via(), ease: 'none',
      scrollTrigger: { trigger: sez, start: 'top top', end: () => '+=' + via(), pin: true, scrub: .8, invalidateOnRefresh: true } });
  }

  // persone: ritratti che salgono a velocità diverse
  $$('.pe-persona').forEach((p, i) => gsap.fromTo(p, { y: 60 + (i % 3) * 40 }, { y: -(i % 3) * 30, ease: 'none',
    scrollTrigger: { trigger: '.pe-persone', start: 'top bottom', end: 'bottom top', scrub: true } }));

  addEventListener('load', () => { adatta(); ScrollTrigger.refresh(); });
}

if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', avvia); else avvia();
