// Proposta C · Stampa. Le righe del titolo riempiono la larghezza e, scorrendo,
// si allargano (asse wdth di Archivo, da 62 a 125) restando a filo dei
// margini. Righe della tabella che entrano, cifre che contano, ritratto che
// segue il cursore sui nomi, indice arancio a tutto schermo sul telefono.
const RIDOTTO = matchMedia('(prefers-reduced-motion: reduce)').matches;
const PUNTATORE = matchMedia('(hover: hover) and (pointer: fine)').matches;
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));

// misura una riga a 100px con una data larghezza dei caratteri
function larghezza(el, stretch) {
  el.style.fontSize = '100px'; el.style.fontStretch = stretch + '%'; el.style.display = 'inline-block';
  const w = el.getBoundingClientRect().width; el.style.display = ''; return w;
}
const righe = [];
function misura() {
  righe.length = 0;
  $$('[data-riga], [data-adatta]').forEach(el => {
    const cs = getComputedStyle(el.parentElement);
    const disp = el.parentElement.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
    righe.push({ el, disp, a: larghezza(el, 62), b: larghezza(el, 125) });
  });
  righe.forEach(r => imposta(r, r.k || 0));
}
// k da 0 (stretto) a 1 (largo): la dimensione compensa, la riga resta a filo
function imposta(r, k) {
  r.k = k;
  const st = 62 + 63 * k, w = r.a + (r.b - r.a) * k;
  r.el.style.fontStretch = st + '%';
  r.el.style.fontSize = (100 * r.disp / w * .99) + 'px';
}

function avvia() {
  misura();
  document.fonts?.ready.then(misura);
  addEventListener('resize', misura);

  const btn = $('.cs-indice-btn'), ind = $('#cs-indice');
  btn?.addEventListener('click', () => {
    const aperto = ind.hidden; ind.hidden = !aperto; btn.setAttribute('aria-expanded', String(aperto));
    btn.textContent = aperto ? 'Chiudi' : 'Indice'; document.body.style.overflow = aperto ? 'hidden' : '';
  });

  // ritratto che segue il cursore sui nomi dell'équipe
  const box = $('.cs-ritratto'), img = box && $('img', box);
  if (box && PUNTATORE) {
    let x = 0, y = 0, tx = 0, ty = 0, vis = 0, tv = 0;
    $$('.cs-persone a').forEach(a => {
      a.addEventListener('pointerenter', () => { img.src = a.dataset.foto; tv = 1; });
      a.addEventListener('pointerleave', () => { tv = 0; });
    });
    addEventListener('pointermove', e => { tx = e.clientX + 24; ty = e.clientY - 120; });
    const giro = () => { x += (tx - x) * .18; y += (ty - y) * .18; vis += (tv - vis) * .2;
      box.style.opacity = vis; box.style.transform = `translate(${x}px, ${y}px) rotate(${(tx - x) * .04}deg)`; requestAnimationFrame(giro); };
    giro();
  }

  const { gsap, ScrollTrigger, Lenis } = window;
  if (!gsap || !ScrollTrigger || RIDOTTO) return;
  gsap.registerPlugin(ScrollTrigger);
  const lenis = Lenis ? new Lenis({ lerp: .1 }) : null;
  if (lenis) { lenis.on('scroll', ScrollTrigger.update); gsap.ticker.add(t => lenis.raf(t * 1000)); gsap.ticker.lagSmoothing(0); }

  // apertura: le righe entrano larghe e si stringono; scorrendo si riallargano una dopo l'altra
  const titolo = righe.filter(r => r.el.matches('[data-riga]'));
  const o = { k: 1 };
  gsap.to(o, { k: 0, duration: 1.6, ease: 'expo.out', delay: .15, onUpdate: () => titolo.forEach(r => imposta(r, o.k)) });
  gsap.from($$('.cs-l'), { yPercent: 60, opacity: 0, duration: 1.1, ease: 'expo.out', stagger: .08 });
  titolo.forEach((r, i) => ScrollTrigger.create({ trigger: '.cs-apertura', start: `top+=${i * 90} top`, end: `top+=${i * 90 + 420} top`, scrub: true,
    onUpdate: st => imposta(r, st.progress) }));

  // footer: Prenota si allarga quando entra
  const piede = righe.find(r => r.el.matches('[data-adatta]'));
  if (piede) ScrollTrigger.create({ trigger: '.cs-piede', start: 'top bottom', end: 'top 35%', scrub: true, onUpdate: st => imposta(piede, st.progress) });

  // righe, cifre, provini
  $$('.cs-tabella tbody tr').forEach((tr, i) => gsap.from(tr, { opacity: 0, x: -40, duration: .7, ease: 'power3.out', delay: (i % 5) * .04,
    scrollTrigger: { trigger: tr, start: 'top 95%' } }));
  $$('[data-conta]').forEach(b => {
    const fine = +b.dataset.conta, v = { n: 0 };
    gsap.to(v, { n: fine, duration: 1.6, ease: 'power3.out', scrollTrigger: { trigger: b, start: 'top 85%' },
      onUpdate: () => { b.textContent = Math.round(v.n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.'); } });
  });
  gsap.from('.cs-provino', { opacity: 0, y: 30, duration: .5, ease: 'steps(4)', stagger: .07, scrollTrigger: { trigger: '.cs-provini', start: 'top 80%' } });
  $$('.cs-sez__testa h2').forEach(h => gsap.from(h, { yPercent: 100, opacity: 0, duration: .9, ease: 'expo.out', scrollTrigger: { trigger: h, start: 'top 92%' } }));

  addEventListener('load', () => { misura(); ScrollTrigger.refresh(); });
}

if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', avvia); else avvia();
