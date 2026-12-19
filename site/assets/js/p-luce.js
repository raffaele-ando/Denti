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
  p *= .8 + uS * .04;
  vec2 q = vec2(fbm(p + vec2(0., t)), fbm(p + vec2(5.2, 1.3) - t));
  vec2 r = vec2(fbm(p + 3.2 * q + vec2(1.7, 9.2) + t * 1.4), fbm(p + 3.2 * q + vec2(8.3, 2.8) - t));
  float f = fbm(p + 2.6 * r);
  // film sottile: la tinta dipende dallo "spessore" f
  vec3 iri = .5 + .5 * cos(6.2831 * (vec3(.0, .14, .3) + f * 1.25 + r.y * .4 + uS * .1));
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
  const L = luce($('.bl-luce'));

  // menu a tutto schermo sul telefono
  const btn = $('.bl-capsula__menu'), menu = $('#bl-menu');
  btn?.addEventListener('click', () => {
    const aperto = menu.hidden; menu.hidden = !aperto; btn.setAttribute('aria-expanded', String(aperto));
    btn.textContent = aperto ? 'Chiudi' : 'Menu'; document.body.style.overflow = aperto ? 'hidden' : '';
  });

  // recensioni: una alla volta, con i punti
  const cit = $$('.bl-cit'), punti = $$('.bl-punti button');
  let k = 0, timer;
  const mostra = i => { cit[k].classList.remove('is-on'); punti[k].removeAttribute('aria-current');
    k = i; cit[k].classList.add('is-on'); punti[k].setAttribute('aria-current', 'true'); };
  const giro = () => { clearInterval(timer); if (!RIDOTTO) timer = setInterval(() => mostra((k + 1) % cit.length), 6000); };
  punti.forEach((p, i) => p.addEventListener('click', () => { mostra(i); giro(); }));
  if (cit.length) giro();

  const { gsap, ScrollTrigger, Lenis } = window;
  if (!gsap || !ScrollTrigger || RIDOTTO) return;
  gsap.registerPlugin(ScrollTrigger);
  const lenis = Lenis ? new Lenis({ lerp: .075 }) : null;
  if (lenis) { lenis.on('scroll', ScrollTrigger.update); gsap.ticker.add(t => lenis.raf(t * 1000)); gsap.ticker.lagSmoothing(0); }

  ScrollTrigger.create({ start: 0, end: 'max', onUpdate: st => L?.scorri(st.progress * 1.6) });

  // apertura: il titolo emerge sfocato, la perla si gonfia
  gsap.from('.bl-h1 span', { opacity: 0, y: 40, filter: 'blur(14px)', duration: 2, ease: 'expo.out', stagger: .18, delay: .2 });
  gsap.from(['.bl-hero .bl-sopra', '.bl-hero__sub', '.bl-azioni'], { opacity: 0, y: 16, duration: 1.4, ease: 'expo.out', stagger: .12, delay: .8 });
  gsap.from('.bl-perla', { scale: .6, opacity: 0, duration: 2.6, ease: 'expo.out' });
  gsap.from('.bl-capsula', { y: -40, opacity: 0, duration: 1.4, ease: 'expo.out', delay: .5 });
  gsap.to('.bl-perla', { yPercent: 30, scale: 1.25, opacity: 0, ease: 'none', scrollTrigger: { trigger: '.bl-hero', start: 'top top', end: 'bottom top', scrub: true } });

  // il testo si accende parola per parola, la luce si calma
  $$('.bl-accendi').forEach(p => {
    const parole = p.textContent.trim().split(/\s+/);
    p.innerHTML = parole.map(w => `<span class="pp">${w}</span>`).join(' ');
    const pp = $$('.pp', p);
    ScrollTrigger.create({ trigger: p, start: 'top 78%', end: 'bottom 40%', scrub: true,
      onUpdate: st => { const n = Math.round(st.progress * pp.length); pp.forEach((s, i) => s.classList.toggle('on', i < n)); } });
    ScrollTrigger.create({ trigger: p, start: 'top 90%', end: 'bottom top', onToggle: st => L?.calma(st.isActive ? .5 : 0) });
  });

  // titoli e blocchi che emergono sfocati
  $$('.bl-h2, .bl-numeri li, .bl-tre li, .bl-oblo').forEach(el => gsap.from(el, { opacity: 0, y: 40, filter: 'blur(10px)', duration: 1.6, ease: 'expo.out',
    scrollTrigger: { trigger: el, start: 'top 88%' } }));
  // i cerchi arrivano a onda
  gsap.from('.bl-cerchio', { opacity: 0, y: 60, scale: .85, duration: 1.4, ease: 'expo.out', stagger: { each: .06, from: 'center' },
    scrollTrigger: { trigger: '.bl-cerchi', start: 'top 85%' } });

  // cursore ad anello
  if (PUNTATORE) {
    const c = document.createElement('div'); c.className = 'bl-cursore'; document.body.appendChild(c);
    const x = gsap.quickTo(c, 'x', { duration: .5, ease: 'power3' }), y = gsap.quickTo(c, 'y', { duration: .5, ease: 'power3' });
    addEventListener('pointermove', e => { c.classList.add('is-mosso'); x(e.clientX); y(e.clientY); });
    document.addEventListener('pointerover', e => c.classList.toggle('is-grande', !!e.target.closest('a, button')));
  }
  addEventListener('load', () => ScrollTrigger.refresh());
}

if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', avvia); else avvia();
