// Proposta D · Plastilina. Quattordici denti in plastilina colorata su un
// ferro di cavallo. All'apertura cadono e rimbalzano; si gira l'arcata
// trascinando; il dente sotto il dito si schiaccia, sale e dice il suo
// trattamento, e il tocco apre la pagina.
import * as THREE from 'three';
import { RGBELoader } from './vendor/RGBELoader.js';
import { RoundedBoxGeometry } from './vendor/RoundedBoxGeometry.js';

const RIDOTTO = matchMedia('(prefers-reduced-motion: reduce)').matches;
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));

const TIPI = ['m', 'm', 'p', 'p', 'c', 'l', 'i', 'i', 'l', 'c', 'p', 'p', 'm', 'm'];
const DIM = { m: [1.1, 1.05, .95], p: [.8, .88, 1.05], c: [.82, .8, 1.36], l: [.74, .56, 1.14], i: [.92, .6, 1.24] };
const PASTELLI = [0xff6b4a, 0xffd25e, 0x7fd8b6, 0xffffff, 0xbca8ff, 0xffb8cb, 0xff6b4a];

function webgl() { try { const c = document.createElement('canvas'); return !!(c.getContext('webgl2') || c.getContext('webgl')); } catch { return false; } }

function arco() {
  const A = 1.6, N = 1000, pts = [];
  for (let k = 0; k <= N; k++) { const a = -A + 2 * A * k / N; pts.push([Math.sin(a), Math.cos(a)]); }
  const L = (sx, sz) => { const l = [0]; for (let k = 1; k <= N; k++) l.push(l[k - 1] + Math.hypot((pts[k][0] - pts[k - 1][0]) * sx, (pts[k][1] - pts[k - 1][1]) * sz)); return l; };
  const somma = TIPI.reduce((s, t) => s + DIM[t][0], 0), GAP = .16;
  const s = (somma + GAP * (TIPI.length - 1)) / L(4.2, 5)[N], sx = 4.2 * s, sz = 5 * s, l = L(sx, sz);
  let pos = 0;
  return TIPI.map(t => {
    const w = DIM[t][0]; let k = l.findIndex(v => v >= pos + w / 2); if (k < 1) k = 1; pos += w + GAP;
    return { x: pts[k][0] * sx, z: pts[k][1] * sz, ang: Math.atan2(-(pts[k][1] - pts[k - 1][1]) * sz, (pts[k][0] - pts[k - 1][0]) * sx), t };
  });
}

async function crea(canvas, tratti) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(30, 1, .1, 100);
  const pmrem = new THREE.PMREMGenerator(renderer);
  const hdr = await new RGBELoader().loadAsync('../assets/hdri/studio_small_09_1k.hdr');
  scene.environment = pmrem.fromEquirectangular(hdr).texture; hdr.dispose();
  scene.environmentIntensity = .8;
  const sole = new THREE.DirectionalLight(0xffffff, 1.8); sole.position.set(-4, 12, 7); sole.castShadow = true;
  sole.shadow.mapSize.set(2048, 2048); Object.assign(sole.shadow.camera, { left: -8, right: 8, top: 8, bottom: -8 }); sole.shadow.bias = -.0005;
  scene.add(sole, new THREE.HemisphereLight(0xffffff, 0xffd9a8, .5));
  const suolo = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), new THREE.ShadowMaterial({ opacity: .28, color: 0x1c2a55 }));
  suolo.rotation.x = -Math.PI / 2; suolo.receiveShadow = true; scene.add(suolo);

  const gruppo = new THREE.Group(); scene.add(gruppo);
  const pos = arco(), cz = pos.reduce((s, p) => s + p.z, 0) / pos.length;
  const geom = {};
  const denti = pos.map((p, i) => {
    const [w, d, h] = DIM[p.t];
    const g = geom[p.t] ||= (() => { const b = new RoundedBoxGeometry(w, h, d, 6, Math.min(w, d) * .42); b.translate(0, h / 2, 0); return b; })();
    const mat = new THREE.MeshPhysicalMaterial({ color: PASTELLI[i % PASTELLI.length], roughness: .62, sheen: 1, sheenRoughness: .45,
      sheenColor: new THREE.Color(0xffffff), clearcoat: .12, clearcoatRoughness: .6 });
    const m = new THREE.Mesh(g, mat);
    m.position.set(p.x, 0, p.z - cz); m.rotation.y = p.ang; m.castShadow = true;
    // molle: quota, schiacciamento
    m.userData = { i, h, y: RIDOTTO ? 0 : 7 + i * .35, vy: 0, ritardo: RIDOTTO ? 0 : .15 + Math.abs(i - 6.5) * .07, sq: 1, vsq: 0, su: 0 };
    gruppo.add(m);
    return m;
  });

  let az = -.08, taz = -.08, sopra = -1, trascina = null, scroll = 0;
  const resize = () => { const w = canvas.clientWidth, h = canvas.clientHeight; renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); };
  resize(); addEventListener('resize', resize);

  const t0 = performance.now(); let prima = t0;
  function frame(now) {
    const t = (now - t0) / 1000, dt = Math.min(.05, (now - prima) / 1000); prima = now;
    if (!trascina && !RIDOTTO) taz += Math.sin(t * .5) * .0016;
    az += (taz - az) * .08;
    const dist = camera.aspect < .9 ? 20 : 16.5, el = .66 + scroll * .25;
    camera.position.set(Math.sin(az) * Math.cos(el) * dist, Math.sin(el) * dist, Math.cos(az) * Math.cos(el) * dist);
    camera.lookAt(0, .5, 0);
    denti.forEach(d => {
      const u = d.userData;
      // caduta con rimbalzo
      if (t > u.ritardo) {
        u.vy -= 38 * dt; u.y += u.vy * dt;
        if (u.y < 0) { u.y = 0; if (Math.abs(u.vy) > 2.5) { u.vsq -= u.vy * .09; } u.vy = -u.vy * .42; if (Math.abs(u.vy) < .8) u.vy = 0; }
      }
      // molla dello schiacciamento
      const tsq = 1;
      u.vsq += ((tsq - u.sq) * 180 - u.vsq * 9) * dt; u.sq += u.vsq * dt;
      u.su += (((d.userData.i === sopra) ? .55 : 0) - u.su) * .16;
      const ondeggia = RIDOTTO ? 0 : Math.sin(t * 2 + u.i * .7) * .03;
      d.position.y = u.y + u.su + ondeggia;
      d.scale.set(1 / Math.sqrt(u.sq), u.sq, 1 / Math.sqrt(u.sq));
    });
    renderer.render(scene, camera);
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);

  const ray = new THREE.Raycaster(), ndc = new THREE.Vector2(), v = new THREE.Vector3();
  return {
    colpisci(x, y) {
      const r = canvas.getBoundingClientRect();
      ndc.set(((x - r.left) / r.width) * 2 - 1, -((y - r.top) / r.height) * 2 + 1);
      ray.setFromCamera(ndc, camera);
      const h = ray.intersectObjects(denti, false)[0]; return h ? h.object.userData.i : -1;
    },
    sopra(i) { if (i !== sopra && i >= 0) denti[i].userData.vsq -= 6; sopra = i; },
    schiaccia(i) { if (i >= 0) denti[i].userData.vsq -= 14; },
    gira(dx) { taz += dx; },
    scorri(p) { scroll = p; },
    punto(i) {
      const d = denti[i]; v.set(0, d.userData.h + .35, 0); d.localToWorld(v); v.project(camera);
      const r = canvas.getBoundingClientRect(); return [(v.x * .5 + .5) * r.width, (-v.y * .5 + .5) * r.height];
    },
  };
}

function avvia() {
  const canvas = $('.dp-canvas'), box = $('.dp-hero__3d'), fum = $('.dp-fumetto');
  const tratti = JSON.parse($('#dp-tratti')?.textContent || '{}');
  let A = null;
  if (canvas && webgl()) {
    crea(canvas, tratti).then(a => {
      A = a; document.body.classList.add('is-3d');
      let giu = null, mosso = 0;
      box.addEventListener('pointerdown', e => { giu = e.clientX; mosso = 0; canvas.style.cursor = 'grabbing'; });
      addEventListener('pointerup', () => { giu = null; canvas.style.cursor = ''; });
      box.addEventListener('pointermove', e => {
        if (giu !== null) { const dx = e.clientX - giu; giu = e.clientX; mosso += Math.abs(dx); A.gira(-dx * .008); }
        const i = A.colpisci(e.clientX, e.clientY); A.sopra(i);
        const t = tratti[i];
        if (t) {
          fum.textContent = t.nome; const [x, y] = A.punto(i);
          fum.style.left = x + 'px'; fum.style.top = y + 'px'; fum.classList.add('is-on'); canvas.style.cursor = 'pointer';
        } else { fum.classList.remove('is-on'); if (giu === null) canvas.style.cursor = ''; }
      });
      box.addEventListener('pointerleave', () => { A.sopra(-1); fum.classList.remove('is-on'); });
      box.addEventListener('click', e => {
        if (mosso > 6) return;
        const i = A.colpisci(e.clientX, e.clientY); A.schiaccia(i);
        if (tratti[i]) setTimeout(() => { location.href = tratti[i].url; }, 260);
      });
    }).catch(e => console.warn(e));
  }

  const { gsap, ScrollTrigger, Lenis } = window;
  if (!gsap || !ScrollTrigger || RIDOTTO) return;
  gsap.registerPlugin(ScrollTrigger);
  const lenis = Lenis ? new Lenis({ lerp: .1 }) : null;
  if (lenis) { lenis.on('scroll', ScrollTrigger.update); gsap.ticker.add(t => lenis.raf(t * 1000)); gsap.ticker.lagSmoothing(0); }

  ScrollTrigger.create({ trigger: '.dp-hero', start: 'top top', end: 'bottom top', onUpdate: st => A?.scorri(st.progress) });
  // ingresso a molla
  gsap.from(['.dp-adesivo', '.dp-h1', '.dp-lead', '.dp-azioni'], { y: 50, opacity: 0, rotate: -3, duration: 1, ease: 'back.out(2.2)', stagger: .09, delay: .1 });
  gsap.from('.dp-hero__3d', { scale: .85, rotate: 4, opacity: 0, duration: 1.1, ease: 'back.out(1.8)', delay: .2 });
  gsap.from('.dp-barra', { y: -80, duration: .9, ease: 'back.out(2)' });
  // le carte arrivano come adesivi lanciati sul tavolo
  $$('.dp-carta').forEach((c, i) => gsap.from(c, { y: 120, rotate: (i % 2 ? 14 : -14), scale: .8, opacity: 0, duration: 1, ease: 'back.out(1.7)',
    delay: (i % 4) * .07, scrollTrigger: { trigger: c, start: 'top 95%' } }));
  gsap.from('.dp-numeri li', { scale: 0, rotate: -40, duration: 1, ease: 'back.out(2)', stagger: .1, scrollTrigger: { trigger: '.dp-numeri', start: 'top 80%' } });
  gsap.from('.dp-sed__g li', { y: 60, scale: .7, opacity: 0, duration: .9, ease: 'back.out(2)', stagger: .12, scrollTrigger: { trigger: '.dp-sed__g', start: 'top 85%' } });
  $$('.dp-bolla').forEach((b, i) => gsap.from(b, { x: i % 2 ? 80 : -80, scale: .6, opacity: 0, duration: .8, ease: 'back.out(2)',
    scrollTrigger: { trigger: b, start: 'top 90%' } }));
  gsap.from('.dp-cartolina__carta', { rotate: -8, y: 100, opacity: 0, duration: 1.2, ease: 'back.out(1.5)', scrollTrigger: { trigger: '.dp-cartolina', start: 'top 80%' } });
  gsap.from('.dp-piede__nome span', { yPercent: 100, rotate: 20, opacity: 0, duration: .8, ease: 'back.out(2.5)', stagger: .05, scrollTrigger: { trigger: '.dp-piede', start: 'top 85%' } });
  addEventListener('load', () => ScrollTrigger.refresh());
}

if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', avvia); else avvia();
