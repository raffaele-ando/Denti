// Proposta C · Scansione. L'impianto come nuvola di punti, attraversato da un
// piano di scansione che sale e scende: dove il piano taglia, i punti si
// accendono di blu e il visore dice quale pezzo sta attraversando. Si ruota
// trascinando. Intorno: stato di apertura calcolato sull'ora di Genova,
// mirino con le coordinate, note sulle foto, linea del percorso.
import * as THREE from 'three';
import { geometriaVite, geometriaMoncone, geometriaCorona } from './impianto3d.js';

const RIDOTTO = matchMedia('(prefers-reduced-motion: reduce)').matches;
const PUNTATORE = matchMedia('(hover: hover) and (pointer: fine)').matches;
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));

function webgl() { try { const c = document.createElement('canvas'); return !!(c.getContext('webgl2') || c.getContext('webgl')); } catch { return false; } }

// punti distribuiti sulla superficie, in proporzione all'area dei triangoli
function campiona(geo, n, dy = 0) {
  const p = geo.attributes.position, idx = geo.index ? geo.index.array : null;
  const tri = idx ? idx.length / 3 : p.count / 3;
  const a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3(), aree = new Float32Array(tri);
  let tot = 0;
  for (let t = 0; t < tri; t++) {
    const i0 = idx ? idx[t * 3] : t * 3, i1 = idx ? idx[t * 3 + 1] : t * 3 + 1, i2 = idx ? idx[t * 3 + 2] : t * 3 + 2;
    a.fromBufferAttribute(p, i0); b.fromBufferAttribute(p, i1); c.fromBufferAttribute(p, i2);
    tot += b.sub(a).cross(c.sub(a)).length() * .5; aree[t] = tot;
  }
  const out = new Float32Array(n * 3);
  for (let k = 0; k < n; k++) {
    const r = Math.random() * tot; let lo = 0, hi = tri - 1;
    while (lo < hi) { const m = (lo + hi) >> 1; if (aree[m] < r) lo = m + 1; else hi = m; }
    const i0 = idx ? idx[lo * 3] : lo * 3, i1 = idx ? idx[lo * 3 + 1] : lo * 3 + 1, i2 = idx ? idx[lo * 3 + 2] : lo * 3 + 2;
    a.fromBufferAttribute(p, i0); b.fromBufferAttribute(p, i1); c.fromBufferAttribute(p, i2);
    let u = Math.random(), v = Math.random(); if (u + v > 1) { u = 1 - u; v = 1 - v; }
    out[k * 3] = a.x + (b.x - a.x) * u + (c.x - a.x) * v;
    out[k * 3 + 1] = a.y + (b.y - a.y) * u + (c.y - a.y) * v + dy;
    out[k * 3 + 2] = a.z + (b.z - a.z) * u + (c.z - a.z) * v;
  }
  return out;
}

function visore(canvas, onPiano) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(28, 1, .1, 200);

  const parti = [campiona(geometriaVite(), 30000), campiona(geometriaMoncone(), 9000, .6), campiona(geometriaCorona(), 20000, 7.5)];
  const pos = new Float32Array(parti.reduce((s, a) => s + a.length, 0)); let o = 0; parti.forEach(a => { pos.set(a, o); o += a.length; });
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const uni = { uP: { value: 9 }, uPx: { value: renderer.getPixelRatio() } };
  const punti = new THREE.Points(g, new THREE.ShaderMaterial({
    uniforms: uni, transparent: true, depthWrite: false,
    vertexShader: `uniform float uP; uniform float uPx; varying float vD;
      void main(){ vec4 w = modelMatrix * vec4(position, 1.); vD = w.y - uP; vec4 mv = viewMatrix * w;
        float n = exp(-vD * vD * 9.); gl_PointSize = uPx * (1.6 + 2.6 * n) * (40. / -mv.z); gl_Position = projectionMatrix * mv; }`,
    fragmentShader: `varying float vD;
      void main(){ vec2 c = gl_PointCoord - .5; if (length(c) > .5) discard;
        float n = exp(-vD * vD * 9.);
        vec3 col = mix(vec3(.05, .09, .13), vec3(.12, .36, 1.), n);
        float a = vD > 0. ? .16 : .62; a = max(a, n);
        gl_FragColor = vec4(col, a); }`,
  }));
  const gruppo = new THREE.Group(); gruppo.add(punti); scene.add(gruppo);

  // il piano: una griglia sottile che sfuma ai bordi
  const tex = (() => {
    const c = document.createElement('canvas'); c.width = c.height = 512; const x = c.getContext('2d');
    const grad = x.createRadialGradient(256, 256, 40, 256, 256, 256); grad.addColorStop(0, 'rgba(31,91,255,.22)'); grad.addColorStop(1, 'rgba(31,91,255,0)');
    x.fillStyle = grad; x.fillRect(0, 0, 512, 512);
    x.strokeStyle = 'rgba(31,91,255,.35)'; x.lineWidth = 1;
    for (let i = 0; i <= 512; i += 32) { x.beginPath(); x.moveTo(i, 0); x.lineTo(i, 512); x.stroke(); x.beginPath(); x.moveTo(0, i); x.lineTo(512, i); x.stroke(); }
    x.globalCompositeOperation = 'destination-in'; x.fillStyle = grad; x.fillRect(0, 0, 512, 512);
    return new THREE.CanvasTexture(c);
  })();
  const piano = new THREE.Mesh(new THREE.PlaneGeometry(16, 16), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, side: THREE.DoubleSide }));
  piano.rotation.x = -Math.PI / 2; scene.add(piano);
  const anello = new THREE.Mesh(new THREE.RingGeometry(7.9, 8, 96), new THREE.MeshBasicMaterial({ color: 0x1f5bff, transparent: true, opacity: .5, side: THREE.DoubleSide }));
  anello.rotation.x = -Math.PI / 2; scene.add(anello);

  let rot = .4, trot = .4, scorri = 0;
  const resize = () => { const w = canvas.clientWidth, h = canvas.clientHeight; renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); };
  resize(); addEventListener('resize', resize);
  let giu = null;
  canvas.addEventListener('pointerdown', e => { giu = e.clientX; canvas.setPointerCapture(e.pointerId); });
  canvas.addEventListener('pointermove', e => { if (giu !== null) { trot += (e.clientX - giu) * .01; giu = e.clientX; } });
  canvas.addEventListener('pointerup', () => { giu = null; });

  const t0 = performance.now();
  function frame(now) {
    const t = (now - t0) / 1000;
    if (giu === null && !RIDOTTO) trot += .0025;
    rot += (trot - rot) * .08; gruppo.rotation.y = rot;
    // il piano scende e risale; lo scorrimento lo sposta di fase
    const fase = RIDOTTO ? .35 : (Math.sin(t * .32 + scorri * 6) * .5 + .5);
    const y = 10.4 - fase * 22;
    uni.uP.value = y; piano.position.y = y; anello.position.y = y;
    const d = camera.aspect < .9 ? 62 : 48;
    camera.position.set(0, 9, d); camera.lookAt(0, .2, 0);
    renderer.render(scene, camera);
    onPiano(y, fase);
    if (!RIDOTTO) requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
  return { scorri(v) { scorri = v; } };
}

// aperto o chiuso adesso, secondo l'ora di Genova (lunedì–sabato 8:00–20:30)
function stato() {
  const el = $('[data-stato]'); if (!el) return;
  const p = Object.fromEntries(new Intl.DateTimeFormat('it-IT', { timeZone: 'Europe/Rome', weekday: 'short', hour: '2-digit', minute: '2-digit', hour12: false })
    .formatToParts(new Date()).map(x => [x.type, x.value]));
  const giorno = ['dom', 'lun', 'mar', 'mer', 'gio', 'ven', 'sab'].indexOf(p.weekday.slice(0, 3).toLowerCase());
  const min = (+p.hour % 24) * 60 + +p.minute, feriale = giorno >= 1 && giorno <= 6;
  const aperto = feriale && min >= 480 && min < 1230;
  el.textContent = aperto ? 'Aperto ora · chiude alle 20:30'
    : (feriale && min < 480 ? 'Chiuso · apre alle 8:00' : (giorno === 6 || giorno === 0 ? 'Chiuso · apre lunedì alle 8:00' : 'Chiuso · apre domani alle 8:00'));
  el.parentElement.classList.toggle('is-aperto', aperto);
}

function avvia() {
  stato(); setInterval(stato, 60000);

  const lato = $('.cn-lato'), btn = $('.cn-menu-btn');
  btn?.addEventListener('click', () => { const a = lato.classList.toggle('is-aperto'); btn.setAttribute('aria-expanded', String(a)); btn.textContent = a ? 'Chiudi' : 'Menu'; });

  const sez = $('[data-sezione]'), pia = $('[data-piano]');
  let V = null, ultimo = '';
  if (webgl()) {
    try {
      V = visore($('.cn-canvas'), y => {
        const nome = y > 4.4 ? 'Corona in zirconia' : y > .6 ? 'Moncone' : y > -11.2 ? 'Vite in titanio' : 'Sotto la vite';
        if (nome !== ultimo) { sez.textContent = nome; ultimo = nome; }
        pia.textContent = Math.round(clamp((y + 11.6) / 22) * 100);
      });
      document.body.classList.add('is-3d');
    } catch (e) { console.warn(e); }
  }

  // note sulle foto: sui dispositivi touch compaiono quando la foto entra
  if (!PUNTATORE) {
    const io = new IntersectionObserver(es => es.forEach(e => e.target.classList.toggle('is-visto', e.isIntersecting)), { threshold: .6 });
    $$('.cn-foto').forEach(f => io.observe(f));
  }

  // mirino con le coordinate
  if (PUNTATORE) {
    const m = document.createElement('div'); m.className = 'cn-mirino'; m.innerHTML = '<span></span>'; document.body.appendChild(m);
    const s = $('span', m);
    addEventListener('pointermove', e => { m.classList.add('is-mosso'); m.style.transform = `translate(${e.clientX}px, ${e.clientY}px)`;
      s.textContent = `x ${String(e.clientX).padStart(4, '0')} · y ${String(e.clientY + Math.round(scrollY)).padStart(5, '0')}`; });
    document.addEventListener('pointerleave', () => m.classList.remove('is-mosso'));
  }

  const { gsap, ScrollTrigger, Lenis } = window;
  if (!gsap || !ScrollTrigger || RIDOTTO) return;
  gsap.registerPlugin(ScrollTrigger);
  const lenis = Lenis ? new Lenis({ lerp: .1 }) : null;
  if (lenis) { lenis.on('scroll', ScrollTrigger.update); gsap.ticker.add(t => lenis.raf(t * 1000)); gsap.ticker.lagSmoothing(0); }

  ScrollTrigger.create({ trigger: '.cn-apertura', start: 'top top', end: 'bottom top', onUpdate: st => V?.scorri(st.progress) });
  gsap.from(['.cn-etich', '.cn-h1', '.cn-lead', '.cn-azioni'], { y: 24, opacity: 0, duration: 1, ease: 'power3.out', stagger: .08, delay: .1 });
  gsap.from('.cn-viewer', { clipPath: 'inset(50% 0 50% 0)', duration: 1.4, ease: 'expo.inOut', delay: .15 });
  gsap.from('.cn-misure li', { y: 20, opacity: 0, duration: .8, ease: 'power3.out', stagger: .06, delay: .5 });
  // la linea del percorso si riempie scorrendo
  const per = $('.cn-percorso');
  if (per) ScrollTrigger.create({ trigger: per, start: 'top 80%', end: 'bottom 50%', scrub: true, onUpdate: st => per.style.setProperty('--avanz', (st.progress * 100) + '%') });
  $$('.cn-percorso li').forEach((li, i) => gsap.from(li, { opacity: 0, y: 20, duration: .8, delay: i * .08, ease: 'power3.out', scrollTrigger: { trigger: per, start: 'top 80%' } }));
  $$('.cn-sez__t').forEach(h => gsap.from(h, { opacity: 0, y: 20, duration: .8, ease: 'power3.out', scrollTrigger: { trigger: h, start: 'top 90%' } }));
  // le foto entrano come una scansione: dall'alto verso il basso
  $$('.cn-foto').forEach(f => gsap.from(f, { clipPath: 'inset(0 0 100% 0)', duration: 1.1, ease: 'expo.out', scrollTrigger: { trigger: f, start: 'top 88%' } }));
  gsap.from('.cn-scheda', { opacity: 0, duration: .6, stagger: .04, ease: 'none', scrollTrigger: { trigger: '.cn-schede', start: 'top 85%' } });
  addEventListener('load', () => ScrollTrigger.refresh());
}

if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', avvia); else avvia();
