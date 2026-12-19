// Proposta D · Sera. Sipari sulle fotografie, righe che salgono, immagine
// fissa che cambia con il trattamento, menu a tutto schermo con le
// anteprime, sale in fila orizzontale.
const RIDOTTO = matchMedia('(prefers-reduced-motion: reduce)').matches;
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));

function avvia() {
  const testa = $('.sr-testa'), btn = $('.sr-menu-btn'), menu = $('#sr-menu');
  btn?.addEventListener('click', () => {
    const a = menu.hidden; menu.hidden = !a; btn.setAttribute('aria-expanded', String(a)); document.body.style.overflow = a ? 'hidden' : '';
    if (a && window.gsap && !RIDOTTO) gsap.from($$('.sr-menu__voci li', menu), { yPercent: 60, opacity: 0, duration: .9, ease: 'expo.out', stagger: .06 });
  });
  addEventListener('keydown', e => { if (e.key === 'Escape' && !menu.hidden) btn.click(); });
  const mimg = $('.sr-menu__img img');
  $$('.sr-menu__voci a').forEach(a => a.addEventListener('pointerenter', () => {
    if (mimg.getAttribute('src') === a.dataset.img) return;
    mimg.style.opacity = 0; setTimeout(() => { mimg.src = a.dataset.img; mimg.style.opacity = 1; }, 200);
  }));
  addEventListener('scroll', () => testa.classList.toggle('is-scuro', scrollY > 60), { passive: true });

  // trattamenti: l'immagine fissa cambia con la voce
  const fig = $('.sr-tratt__img'), img = fig && $('img', fig);
  let attesa;
  $$('.sr-voce').forEach(v => v.addEventListener('pointerenter', () => {
    if (img.getAttribute('src') === v.dataset.img) return;
    fig.classList.add('is-cambio'); clearTimeout(attesa);
    attesa = setTimeout(() => { img.src = v.dataset.img; img.onload = () => fig.classList.remove('is-cambio'); }, 260);
  }));

  const { gsap, ScrollTrigger, Lenis } = window;
  if (!gsap || !ScrollTrigger || RIDOTTO) return;
  gsap.registerPlugin(ScrollTrigger);
  const lenis = Lenis ? new Lenis({ lerp: .07 }) : null;
  if (lenis) { lenis.on('scroll', ScrollTrigger.update); gsap.ticker.add(t => lenis.raf(t * 1000)); gsap.ticker.lagSmoothing(0); }

  // apertura: sipario sulla foto, righe del titolo che salgono
  const tl = gsap.timeline({ delay: .15 });
  tl.from('.sr-apertura__img', { clipPath: 'inset(0 0 100% 0)', duration: 1.6, ease: 'expo.inOut' })
    .from('.sr-apertura__img img', { scale: 1.35, duration: 2.4, ease: 'expo.out' }, '<.3')
    .from('.sr-riga > span', { yPercent: 110, duration: 1.4, ease: 'expo.out', stagger: .1 }, '<.2')
    .from(['.sr-apertura .sr-sopra', '.sr-apertura__sub', '.sr-apertura .sr-btn', '.sr-testa'], { opacity: 0, y: 14, duration: 1.2, ease: 'power3.out', stagger: .08 }, '<.5');
  gsap.to('.sr-apertura__img img', { yPercent: 12, ease: 'none', scrollTrigger: { trigger: '.sr-apertura', start: 'top top', end: 'bottom top', scrub: true } });

  // il testo lungo sale riga per riga
  $$('.sr-grande').forEach(p => {
    const parole = p.textContent.trim().split(/\s+/);
    p.innerHTML = parole.map(w => `<span class="w">${w}</span>`).join(' ');
    const righe = []; let y = null;
    $$('.w', p).forEach(w => { const top = w.offsetTop; if (top !== y) { righe.push([]); y = top; } righe[righe.length - 1].push(w.textContent); });
    p.innerHTML = righe.map(r => `<span class="rl"><span>${r.join(' ')}</span></span>`).join('');
    gsap.from($$('.rl > span', p), { yPercent: 105, duration: 1.3, ease: 'expo.out', stagger: .08, scrollTrigger: { trigger: p, start: 'top 80%' } });
  });

  // sale in fila orizzontale, con le foto che si aprono a sipario
  const fila = $('.sr-sale__fila');
  if (fila && matchMedia('(min-width: 901px)').matches) {
    const via = () => fila.scrollWidth - innerWidth;
    gsap.to(fila, { x: () => -via(), ease: 'none', scrollTrigger: { trigger: '.sr-sale', start: 'top top', end: () => '+=' + via(), pin: true, scrub: 1, invalidateOnRefresh: true } });
  }
  $$('.sr-sala span').forEach(s => gsap.from(s, { clipPath: 'inset(100% 0 0 0)', duration: 1.4, ease: 'expo.inOut', scrollTrigger: { trigger: '.sr-sale', start: 'top 60%' } }));

  $$('.sr-h2').forEach(h => gsap.from(h, { y: 40, opacity: 0, duration: 1.3, ease: 'expo.out', scrollTrigger: { trigger: h, start: 'top 88%' } }));
  gsap.from('.sr-voce', { opacity: 0, y: 24, duration: 1, ease: 'expo.out', stagger: .05, scrollTrigger: { trigger: '.sr-tratt ol', start: 'top 85%' } });
  gsap.from('.sr-tratt__img', { clipPath: 'inset(0 100% 0 0)', duration: 1.6, ease: 'expo.inOut', scrollTrigger: { trigger: '.sr-tratt', start: 'top 70%' } });
  gsap.from('.sr-numeri li', { opacity: 0, y: 40, duration: 1.2, ease: 'expo.out', stagger: .12, scrollTrigger: { trigger: '.sr-numeri', start: 'top 85%' } });
  gsap.from('.sr-dove__mappa', { clipPath: 'inset(0 0 0 100%)', duration: 1.6, ease: 'expo.inOut', scrollTrigger: { trigger: '.sr-dove', start: 'top 75%' } });
  gsap.from('.sr-piede__nome', { yPercent: 40, opacity: 0, duration: 1.8, ease: 'expo.out', scrollTrigger: { trigger: '.sr-piede', start: 'top 70%' } });
  addEventListener('load', () => ScrollTrigger.refresh());
}

if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', avvia); else avvia();
