// Proposta D · Arcata. Quattordici denti in ceramica su un ferro di cavallo.
// Visti dall'alto sono il marchio; scorrendo si alzano, la camera scende e
// gira attorno all'arcata, e ogni trattamento accende il suo dente. Il dente
// sotto il cursore si solleva e porta alla pagina del trattamento.
import * as THREE from 'three';
import { RGBELoader } from './vendor/RGBELoader.js';
import { RoundedBoxGeometry } from './vendor/RoundedBoxGeometry.js';

const RIDOTTO = matchMedia('(prefers-reduced-motion: reduce)').matches;
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const tratto = (p, a, b) => clamp((p - a) / (b - a));
const liscio = t => t * t * (3 - 2 * t);
const lerp = (a, b, t) => a + (b - a) * t;

// larghezza lungo l'arcata, profondità, altezza
const TIPI = ['m', 'm', 'p', 'p', 'c', 'l', 'i', 'i', 'l', 'c', 'p', 'p', 'm', 'm'];
const DIM = { m: [1.1, 1.05, .95], p: [.78, .86, 1.05], c: [.8, .78, 1.38], l: [.72, .52, 1.14], i: [.9, .56, 1.26] };

function webgl() { try { const c = document.createElement('canvas'); return !!(c.getContext('webgl2') || c.getContext('webgl')); } catch { return false; } }

function arcoPosizioni() {
  // ellisse aperta dietro: davanti gli incisivi (z positivo), ai lati i molari
  const A = 1.62, N = 1200, pts = [];
  for (let k = 0; k <= N; k++) { const a = -A + 2 * A * k / N; pts.push([Math.sin(a), Math.cos(a)]); }
  const curva = (sx, sz) => { let L = [0]; for (let k = 1; k <= N; k++) L.push(L[k - 1] + Math.hypot((pts[k][0] - pts[k - 1][0]) * sx, (pts[k][1] - pts[k - 1][1]) * sz)); return L; };
  const somma = TIPI.reduce((s, t) => s + DIM[t][0], 0), GAP = .13;
  const base = curva(4.3, 5.1), s = (somma + GAP * (TIPI.length - 1)) / base[N];
  const sx = 4.3 * s, sz = 5.1 * s, L = curva(sx, sz);
  const out = []; let pos = 0;
  TIPI.forEach(t => {
    const w = DIM[t][0], meta = pos + w / 2;
    let k = L.findIndex(v => v >= meta); if (k < 1) k = 1;
    const x = pts[k][0] * sx, z = pts[k][1] * sz;
    const tx = pts[k][0] * sx - pts[k - 1][0] * sx, tz = pts[k][1] * sz - pts[k - 1][1] * sz;
    out.push({ x, z, ang: Math.atan2(-tz, tx), tipo: t });
    pos += w + GAP;
  });
  return out;
}

async function creaArcata(canvas) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(26, 1, .1, 200);
  const pmrem = new THREE.PMREMGenerator(renderer);
  const hdr = await new RGBELoader().loadAsync('../assets/hdri/studio_small_09_1k.hdr');
  scene.environment = pmrem.fromEquirectangular(hdr).texture; hdr.dispose();
  scene.environmentIntensity = .95;

  const sole = new THREE.DirectionalLight(0xffffff, 1.4);
  sole.position.set(5, 14, 9); sole.castShadow = true;
  sole.shadow.mapSize.set(2048, 2048);
  Object.assign(sole.shadow.camera, { left: -9, right: 9, top: 9, bottom: -9, near: 1, far: 40 });
  sole.shadow.radius = 8; sole.shadow.bias = -.0004;
  scene.add(sole);

  const pavimento = new THREE.Mesh(new THREE.PlaneGeometry(80, 80), new THREE.ShadowMaterial({ opacity: .13 }));
  pavimento.rotation.x = -Math.PI / 2; pavimento.receiveShadow = true; scene.add(pavimento);

  const ceramica = new THREE.MeshPhysicalMaterial({ color: 0xf5f3ee, roughness: .3, clearcoat: 1, clearcoatRoughness: .14, sheen: .6, sheenColor: new THREE.Color(0xffffff) });
  const segnale = new THREE.MeshPhysicalMaterial({ color: 0x3a2fe3, roughness: .22, clearcoat: 1, clearcoatRoughness: .1, iridescence: .35 });

  const arco = arcoPosizioni();
  const cz = arco.reduce((s, a) => s + a.z, 0) / arco.length;
  const gruppo = new THREE.Group(); gruppo.position.z = -cz; scene.add(gruppo);
  const geom = {};
  const denti = arco.map((a, i) => {
    const [w, d, h] = DIM[a.tipo];
    const g = geom[a.tipo] ||= (() => { const b = new RoundedBoxGeometry(w, h, d, 5, Math.min(w, d) * .3); b.translate(0, h / 2, 0); return b; })();
    const m = new THREE.Mesh(g, ceramica);
    m.position.set(a.x, 0, a.z); m.rotation.y = a.ang;
    m.castShadow = true; m.userData = { i, h, su: 0, tsu: 0 };
    gruppo.add(m);
    return m;
  });

  let progress = 0, attivo = -1, sopra = -1, mx = 0, tmx = 0;
  const t0 = performance.now();
  const resize = () => { const w = canvas.clientWidth, h = canvas.clientHeight; renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); };
  resize(); addEventListener('resize', resize);
  addEventListener('pointermove', e => { tmx = e.clientX / innerWidth - .5; });

  const target = new THREE.Vector3();
  function pose(p, t) {
    const verticale = camera.aspect < .9;
    const k1 = liscio(tratto(p, .1, .42)), k2 = tratto(p, .46, .9), kv = liscio(tratto(p, .44, .58)), k3 = liscio(tratto(p, .9, 1));
    let az = lerp(0, .7, k1), el = lerp(1.38, .52, k1), dist = lerp(25, 21.5, k1);
    az = lerp(az, -.7, liscio(k2)); el = lerp(el, .36, kv); dist = lerp(dist, 22.5, kv);
    az = lerp(az, 0, k3); el = lerp(el, .26, k3); dist = lerp(dist, 19, k3);
    if (verticale) dist *= 2.15;
    az += mx * .12 + (RIDOTTO ? 0 : Math.sin(t * .25) * .03);
    target.set(0, lerp(0, .55, k1), 0);
    camera.position.set(target.x + Math.sin(az) * Math.cos(el) * dist, target.y + Math.sin(el) * dist, target.z + Math.cos(az) * Math.cos(el) * dist);
    camera.lookAt(target);
    // l'arcata si sposta a destra quando c'è il testo a sinistra; sul telefono in alto o in basso
    const w = canvas.clientWidth, h = canvas.clientHeight;
    const testo = 1 - k3;
    if (verticale) camera.setViewOffset(w, h, 0, lerp(-h * .22, h * .24, kv) * testo, w, h);
    else camera.setViewOffset(w, h, -w * .17 * testo, 0, w, h);

    denti.forEach((d, i) => {
      const r = liscio(tratto(p, .1 + Math.abs(i - 6.5) * .014, .3 + Math.abs(i - 6.5) * .014));
      const u = d.userData;
      u.tsu = (i === attivo ? .45 : 0) + (i === sopra ? .3 : 0);
      u.su += (u.tsu - u.su) * .12;
      d.scale.y = lerp(.12, 1, r);
      d.position.y = u.su;
      const acceso = i === attivo || i === sopra || (p < .44 && i === 6);
      d.material = acceso ? segnale : ceramica;
    });
  }

  function frame(now) {
    const t = (now - t0) / 1000;
    mx += (tmx - mx) * .04;
    pose(progress, t);
    renderer.render(scene, camera);
    if (!RIDOTTO) requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);

  const ray = new THREE.Raycaster(), ndc = new THREE.Vector2(), v = new THREE.Vector3();
  return {
    setProgress(p) { progress = p; if (RIDOTTO) requestAnimationFrame(frame); },
    setAttivo(i) { attivo = i; },
    setSopra(i) { sopra = i; },
    colpisci(x, y) {
      const r = canvas.getBoundingClientRect();
      ndc.set(((x - r.left) / r.width) * 2 - 1, -((y - r.top) / r.height) * 2 + 1);
      ray.setFromCamera(ndc, camera);
      const hit = ray.intersectObjects(denti, false)[0];
      return hit ? hit.object.userData.i : -1;
    },
    puntoSopra(i) {
      const d = denti[i]; v.set(0, d.userData.h * d.scale.y + .2, 0); d.localToWorld(v); v.project(camera);
      const r = canvas.getBoundingClientRect();
      return [(v.x * .5 + .5) * r.width, (-v.y * .5 + .5) * r.height];
    },
  };
}

function avvia() {
  const body = document.body, canvas = $('.pa-canvas'), palco = $('.pa-palco');
  const caps = $$('.pa-cap'), voci = $$('.pa-t'), et = $('.pa-etichetta'), barra = $('.pa-avanz i');
  const perDente = Object.fromEntries(voci.map(v => [+v.dataset.dente, v]));
  const { gsap, ScrollTrigger, Lenis } = window;
  if (!webgl() || !gsap || !ScrollTrigger) return;

  body.classList.add('is-3d');
  caps[0].classList.add('is-on');
  gsap.registerPlugin(ScrollTrigger);
  const lenis = Lenis && !RIDOTTO ? new Lenis({ lerp: .085 }) : null;
  if (lenis) { lenis.on('scroll', ScrollTrigger.update); gsap.ticker.add(t => lenis.raf(t * 1000)); gsap.ticker.lagSmoothing(0); }

  let A = null, ultimo = 0, indice = -1;
  creaArcata(canvas).then(a => { A = a; A.setProgress(ultimo); }).catch(e => { console.warn(e); body.classList.remove('is-3d'); });

  const finestre = [[0, .13], [.18, .43], [.46, .91], [.93, 1.01]];
  ScrollTrigger.create({
    trigger: '.pa-scena', start: 'top top', end: 'bottom bottom', scrub: true,
    onUpdate: st => {
      const p = st.progress; ultimo = p;
      A?.setProgress(p);
      barra.style.transform = `scaleY(${p})`;
      caps.forEach((c, i) => {
        const on = p >= finestre[i][0] && p < finestre[i][1];
        c.classList.toggle('is-on', on);
        c.setAttribute('aria-hidden', String(!on && i !== 0 && i !== 2));
      });
      // fra .46 e .9 si accendono i 10 trattamenti, uno dopo l'altro
      const k = p >= .46 && p < .91 ? Math.min(9, Math.floor(tratto(p, .46, .9) * 10)) : -1;
      if (k !== indice) {
        indice = k;
        voci.forEach((v, i) => v.classList.toggle('is-on', i === k));
        A?.setAttivo(k >= 0 ? +voci[k].dataset.dente : -1);
      }
    },
  });

  // il dente sotto il cursore si solleva; il clic apre il trattamento
  let sopra = -1;
  palco.addEventListener('pointermove', e => {
    if (!A || e.target.closest('a')) { if (sopra !== -1) { sopra = -1; A?.setSopra(-1); et.classList.remove('is-on'); palco.style.cursor = ''; } return; }
    const i = A.colpisci(e.clientX, e.clientY);
    if (i !== sopra) { sopra = i; A.setSopra(i); }
    const v = perDente[i];
    if (i >= 0 && v) {
      et.textContent = v.querySelector('b').textContent;
      const [x, y] = A.puntoSopra(i);
      et.style.left = x + 'px'; et.style.top = y + 'px';
      et.classList.add('is-on'); palco.style.cursor = 'pointer';
    } else { et.classList.remove('is-on'); palco.style.cursor = ''; }
  });
  palco.addEventListener('pointerleave', () => { sopra = -1; A?.setSopra(-1); et.classList.remove('is-on'); });
  palco.addEventListener('click', e => {
    if (e.target.closest('a') || sopra < 0 || !perDente[sopra]) return;
    location.href = perDente[sopra].querySelector('a').href;
  });
  // passando sull'elenco si accende il dente corrispondente
  voci.forEach(v => {
    v.addEventListener('pointerenter', () => A?.setSopra(+v.dataset.dente));
    v.addEventListener('pointerleave', () => A?.setSopra(-1));
  });
  $('a[href="#pa-elenco"]')?.addEventListener('click', e => {
    e.preventDefault();
    const s = $('.pa-scena'), y = s.offsetTop + (s.offsetHeight - innerHeight) * .48;
    lenis ? lenis.scrollTo(y, { duration: 2.2 }) : scrollTo({ top: y, behavior: 'smooth' });
  });

  gsap.from('.pa-cap--0 > *', { y: 30, opacity: 0, duration: 1.1, ease: 'expo.out', stagger: .08, delay: .15 });
  gsap.from(canvas, { opacity: 0, duration: 1.6, ease: 'power2.out', delay: .2 });
  addEventListener('load', () => ScrollTrigger.refresh());
}

if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', avvia); else avvia();
