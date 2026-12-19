// Proposta B · Luce. Uno shader di madreperla dietro tutta la pagina: rumore
// deformato su se stesso, colori a film sottile come lo smalto alla luce,
// una lente morbida dove passa il cursore. Lo scorrimento sposta la tinta.
const RIDOTTO = matchMedia('(prefers-reduced-motion: reduce)').matches;
const PUNTATORE = matchMedia('(hover: hover) and (pointer: fine)').matches;
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));

const VERT = `attribute vec2 p; void main(){ gl_Position = vec4(p, 0., 1.); }`;
const FRAG = `
precision highp float;
uniform vec2 uR; uniform float uT; uniform vec2 uM; uniform float uS; uniform float uF;
float h(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f);
  return mix(mix(h(i), h(i+vec2(1,0)), f.x), mix(h(i+vec2(0,1)), h(i+vec2(1,1)), f.x), f.y); }
float fbm(vec2 p){ float v = 0., a = .5; mat2 r = mat2(.8, .6, -.6, .8);
  for (int i = 0; i < 5; i++){ v += a * n(p); p = r * p * 2.02 + 3.1; a *= .5; } return v; }
void main(){
  vec2 p = (gl_FragCoord.xy - .5 * uR) / uR.y;
  vec2 m = (uM - .5) * vec2(uR.x / uR.y, 1.);
  float d = length(p - m);
  p -= (p - m) * .22 * exp(-d * d * 7.);           // lente
  float t = uT * .035;
  p *= .8 + uS * .15;
  vec2 q = vec2(fbm(p + vec2(0., t)), fbm(p + vec2(5.2, 1.3) - t));
  vec2 r = vec2(fbm(p + 3.2 * q + vec2(1.7, 9.2) + t * 1.4), fbm(p + 3.2 * q + vec2(8.3, 2.8) - t));
  float f = fbm(p + 2.6 * r);
  // film sottile: la tinta dipende dallo "spessore" f
  vec3 iri = .5 + .5 * cos(6.2831 * (vec3(.0, .14, .3) + f * 1.25 + r.y * .4 + uS * .25));
  iri = mix(vec3(dot(iri, vec3(.333))), iri, .8);       // tinte pallide, non sature
  vec3 perla = vec3(.957, .95, .94);
  float k = .16 + .32 * smoothstep(.38, .85, f);
  vec3 c = mix(perla, iri, k);
  c += pow(smoothstep(.6, .95, f), 2.5) * .12;          // riflesso
  c -= (1. - smoothstep(.15, .55, f)) * .035;           // ombra morbida
  float v = length((gl_FragCoord.xy / uR) - .5);
  c -= v * v * .06;                                      // vignetta
  c = mix(c, vec3(.96, .955, .945), uF);                 // più calmo sotto il testo lungo
  c += (h(gl_FragCoord.xy + fract(uT)) - .5) * .02;      // grana
  gl_FragColor = vec4(c, 1.);
}`;

function luce(canvas) {
  const gl = canvas.getContext('webgl', { antialias: false, alpha: false, preserveDrawingBuffer: false });
  if (!gl) return null;
  const sh = (t, s) => { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); return o; };
  const pr = gl.createProgram();
  gl.attachShader(pr, sh(gl.VERTEX_SHADER, VERT)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FRAG));
  gl.linkProgram(pr);
  if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) return null;
  gl.useProgram(pr);
  const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  const a = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(a); gl.vertexAttribPointer(a, 2, gl.FLOAT, false, 0, 0);
  const u = n => gl.getUniformLocation(pr, n);
  const uR = u('uR'), uT = u('uT'), uM = u('uM'), uS = u('uS'), uF = u('uF');
  // risoluzione ridotta: la luce è morbida, non servono tutti i pixel
  const scala = .5;
  const resize = () => { canvas.width = innerWidth * scala; canvas.height = innerHeight * scala; gl.viewport(0, 0, canvas.width, canvas.height); };
  resize(); addEventListener('resize', resize);
  let mx = .7, my = .55, tx = .7, ty = .55, s = 0, ts = 0, f = 0, tf = 0;
  addEventListener('pointermove', e => { tx = e.clientX / innerWidth; ty = 1 - e.clientY / innerHeight; });
  const t0 = performance.now();
  const frame = now => {
    mx += (tx - mx) * .06; my += (ty - my) * .06; s += (ts - s) * .05; f += (tf - f) * .05;
    gl.uniform2f(uR, canvas.width, canvas.height);
    gl.uniform1f(uT, RIDOTTO ? 20 : (now - t0) / 1000);
    gl.uniform2f(uM, mx, my); gl.uniform1f(uS, s); gl.uniform1f(uF, f);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    if (!RIDOTTO) requestAnimationFrame(frame);
  };
  requestAnimationFrame(frame);
  return { scorri(v) { ts = v; if (RIDOTTO) requestAnimationFrame(frame); }, calma(v) { tf = v; } };
}

function avvia() {
  const L = luce($('.pl-luce'));
  const { gsap, ScrollTrigger, Lenis } = window;
  if (!gsap || !ScrollTrigger || RIDOTTO) { $$('.pl-accendi').forEach(p => p.classList.add('tutto')); return; }
  gsap.registerPlugin(ScrollTrigger);
  const lenis = Lenis ? new Lenis({ lerp: .085 }) : null;
  if (lenis) { lenis.on('scroll', ScrollTrigger.update); gsap.ticker.add(t => lenis.raf(t * 1000)); gsap.ticker.lagSmoothing(0); }

  // la tinta della luce segue lo scorrimento di tutta la pagina
  ScrollTrigger.create({ start: 0, end: 'max', onUpdate: st => L?.scorri(st.progress * 2.2) });

  // hero: le righe salgono, la colonna e la base entrano
  $$('.pl-riga').forEach(r => { const s = document.createElement('span'); s.innerHTML = r.innerHTML; r.innerHTML = ''; r.appendChild(s); });
  gsap.from('.pl-riga > span', { yPercent: 105, duration: 1.4, ease: 'expo.out', stagger: .09, delay: .15 });
  gsap.from(['.pl-hero__col', '.pl-hero__base'], { opacity: 0, y: 20, duration: 1.2, ease: 'expo.out', stagger: .1, delay: .6 });
  gsap.to('.pl-hero__t', { yPercent: -18, opacity: .2, ease: 'none', scrollTrigger: { trigger: '.pl-hero', start: 'top top', end: 'bottom top', scrub: true } });

  // il testo si accende parola per parola, e la luce si calma
  $$('.pl-accendi').forEach(p => {
    const parole = p.textContent.trim().split(/\s+/);
    p.innerHTML = parole.map(w => `<span class="pp">${w}</span>`).join(' ');
    const pp = $$('.pp', p);
    ScrollTrigger.create({ trigger: p, start: 'top 80%', end: 'bottom 45%', scrub: true,
      onUpdate: st => { const k = Math.round(st.progress * pp.length); pp.forEach((s, i) => s.classList.toggle('on', i < k)); } });
    ScrollTrigger.create({ trigger: p, start: 'top 90%', end: 'bottom top', onToggle: st => L?.calma(st.isActive ? .55 : 0) });
  });

  // numeri: entrano dal basso, con il conteggio
  $$('.pl-num').forEach((c, i) => {
    gsap.from(c, { y: 80, opacity: 0, duration: 1.2, ease: 'expo.out', delay: i * .08, scrollTrigger: { trigger: '.pl-numeri', start: 'top 85%' } });
    const b = $('b', c), testo = b.firstChild.textContent;
    const fine = parseFloat(testo.replace('.', '').replace(':', '.'));
    if (/^\d+$/.test(testo.replace('.', ''))) {
      const o = { v: 0 };
      gsap.to(o, { v: fine, duration: 1.8, ease: 'expo.out', scrollTrigger: { trigger: '.pl-numeri', start: 'top 80%' },
        onUpdate: () => { b.firstChild.textContent = Math.round(o.v).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.'); } });
    }
  });

  // trattamenti: la fila scorre in orizzontale mentre si scende
  const fila = $('.pl-tratt__fila'), sez = $('.pl-tratt');
  if (fila && matchMedia('(min-width: 901px)').matches) {
    const via = () => fila.scrollWidth - innerWidth;
    gsap.to(fila, { x: () => -via(), ease: 'none',
      scrollTrigger: { trigger: sez, start: 'top top', end: () => '+=' + via(), pin: true, scrub: .8, invalidateOnRefresh: true } });
  }
  $$('[data-inclina]').forEach(c => {
    c.addEventListener('pointermove', e => {
      const r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
      c.style.setProperty('--ry', `${(x - .5) * 12}deg`); c.style.setProperty('--rx', `${(.5 - y) * 10}deg`);
      c.style.setProperty('--gx', `${x * 100}%`); c.style.setProperty('--gy', `${y * 100}%`);
    });
    c.addEventListener('pointerleave', () => { c.style.setProperty('--rx', '0deg'); c.style.setProperty('--ry', '0deg'); });
  });

  gsap.from('.pl-sed > *', { y: 60, opacity: 0, duration: 1.2, ease: 'expo.out', stagger: .12, scrollTrigger: { trigger: '.pl-sed', start: 'top 80%' } });
  gsap.from('.pl-fine__t', { yPercent: 40, opacity: 0, duration: 1.4, ease: 'expo.out', scrollTrigger: { trigger: '.pl-fine', start: 'top 75%' } });

  // cursore ad anello e pulsanti magnetici
  if (PUNTATORE) {
    const c = document.createElement('div'); c.className = 'pl-cursore'; document.body.appendChild(c);
    const x = gsap.quickTo(c, 'x', { duration: .45, ease: 'power3' }), y = gsap.quickTo(c, 'y', { duration: .45, ease: 'power3' });
    addEventListener('pointermove', e => { c.classList.add('is-mosso'); x(e.clientX); y(e.clientY); });
    document.addEventListener('pointerover', e => c.classList.toggle('is-grande', !!e.target.closest('a, button')));
    $$('[data-magnete]').forEach(b => {
      b.addEventListener('pointermove', e => { const r = b.getBoundingClientRect();
        gsap.to(b, { x: (e.clientX - r.left - r.width / 2) * .22, y: (e.clientY - r.top - r.height / 2) * .32, duration: .4, ease: 'power3' }); });
      b.addEventListener('pointerleave', () => gsap.to(b, { x: 0, y: 0, duration: .8, ease: 'elastic.out(1, .4)' }));
    });
  }
  addEventListener('load', () => ScrollTrigger.refresh());
}

if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', avvia); else avvia();
