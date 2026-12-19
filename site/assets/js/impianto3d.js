// L'impianto in 3D: vite in titanio con filettatura elicoidale vera, moncone
// anodizzato e corona in zirconia. Tutto procedurale, luce da una mappa HDR
// di studio fotografico (Poly Haven, CC0). Lo stato si imposta con
// setProgress(0..1): l'oggetto ruota, si scompone e si ricompone.
import * as THREE from 'three';
import { RGBELoader } from './vendor/RGBELoader.js';

const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const tratto = (p, a, b) => clamp((p - a) / (b - a));
const liscio = t => t * t * (3 - 2 * t);
const lerp = (a, b, t) => a + (b - a) * t;

// ── la vite: superficie r(θ, y) con un filetto elicoidale ──────────────────
export function geometriaVite() {
  const H = 11, PASSO = .8, R = 1.95, PROF = .42;    // millimetri
  const NT = 220, NY = 420;
  const pos = [], uv = [], idx = [];
  for (let j = 0; j <= NY; j++) {
    const v = j / NY, y = -v * H;
    // corpo leggermente conico, punta arrotondata
    const cono = 1 - Math.pow(v, 2.4) * .32;
    const punta = v > .92 ? Math.sqrt(Math.max(0, 1 - Math.pow((v - .92) / .08, 2))) : 1;
    const collo = v < .08 ? 0 : (v < .13 ? (v - .08) / .05 : 1);    // colletto liscio in alto
    for (let i = 0; i <= NT; i++) {
      const u = i / NT, th = u * Math.PI * 2;
      const fase = ((-y / PASSO) - u) % 1;
      const f = fase < 0 ? fase + 1 : fase;
      // profilo del filetto: dente asimmetrico, come le viti implantari
      const dente = f < .55 ? Math.pow(Math.sin(f / .55 * Math.PI * .5), .8) : Math.pow(Math.cos((f - .55) / .45 * Math.PI * .5), 1.6);
      const r = (R * cono - PROF + PROF * dente * collo) * punta + (v < .02 ? .08 : 0);
      pos.push(Math.cos(th) * r, y, Math.sin(th) * r);
      uv.push(u, v);
    }
  }
  for (let j = 0; j < NY; j++) for (let i = 0; i < NT; i++) {
    const a = j * (NT + 1) + i, b = a + NT + 1;
    idx.push(a, b, a + 1, b, b + 1, a + 1);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  g.setIndex(idx);
  g.computeVertexNormals();
  return g;
}

// ── il moncone: profilo tornito ────────────────────────────────────────────
export function geometriaMoncone() {
  const p = [[0, 0], [1.55, 0], [1.62, .15], [1.62, .9], [1.9, 1.25], [2.05, 1.7], [2.0, 1.95],
             [1.55, 2.2], [1.4, 4.6], [1.3, 4.9], [1.05, 5.05], [0, 5.05]];
  return new THREE.LatheGeometry(p.map(([x, y]) => new THREE.Vector2(x, y)), 128);
}

// ── la corona: sfera deformata in un molare con quattro cuspidi ────────────
export function geometriaCorona() {
  const g = new THREE.SphereGeometry(1, 220, 160);
  const p = g.attributes.position, v = new THREE.Vector3();
  const cuspidi = [[.42, .38], [-.42, .38], [.42, -.4], [-.42, -.4]];
  for (let i = 0; i < p.count; i++) {
    v.fromBufferAttribute(p, i);
    // superellisse: pareti quasi verticali, angoli smussati
    const e = .55;
    const sx = Math.sign(v.x) * Math.pow(Math.abs(v.x), e), sz = Math.sign(v.z) * Math.pow(Math.abs(v.z), e);
    let x = sx * 4.6, z = sz * 4.2, y = v.y;
    // in alto piatto con le cuspidi, in basso si chiude sul moncone
    if (y > 0) {
      let h = Math.pow(y, .45) * 2.2;
      let rilievo = 0;
      for (const [cx, cz] of cuspidi) {
        const d = (sx - cx) ** 2 + (sz - cz) ** 2;
        rilievo += Math.exp(-d / .09) * .95;
      }
      const solco = Math.exp(-(sx * sx) / .006) * .55 + Math.exp(-(sz * sz) / .006) * .45;
      h += (rilievo - solco) * Math.pow(y, 2.5);
      y = h;
    } else {
      const k = Math.pow(-y, 1.6);
      x *= 1 - k * .42; z *= 1 - k * .42;
      y = y * 3.4;
    }
    p.setXYZ(i, x, y, z);
  }
  g.computeVertexNormals();
  return g;
}

export async function creaImpianto(canvas, { ridotto = false, hdri } = {}) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.0;
  renderer.outputColorSpace = THREE.SRGBColorSpace;

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(24, 1, .1, 400);
  camera.position.set(0, 0, 60);

  const pmrem = new THREE.PMREMGenerator(renderer);
  const tex = await new RGBELoader().loadAsync(hdri);
  scene.environment = pmrem.fromEquirectangular(tex).texture;
  scene.environmentRotation = new THREE.Euler(0, 1.2, 0);
  tex.dispose();

  const luce = new THREE.DirectionalLight(0xffffff, .8); luce.position.set(10, 20, 15); scene.add(luce);

  const titanioLucido = new THREE.MeshPhysicalMaterial({ color: 0xd4d7dc, metalness: 1, roughness: .18 });
  const titanioSabbiato = new THREE.MeshPhysicalMaterial({ color: 0xbfc3c9, metalness: 1, roughness: .42,
    anisotropy: .6, anisotropyRotation: Math.PI / 2 });
  const anodizzato = new THREE.MeshPhysicalMaterial({ color: 0xd9c9a3, metalness: 1, roughness: .22, iridescence: .5, iridescenceIOR: 1.8 });
  const zirconia = new THREE.MeshPhysicalMaterial({ color: 0xf1ebdf, roughness: .3, clearcoat: .8, clearcoatRoughness: .2,
    sheen: .5, sheenColor: new THREE.Color(0xfff6e8), transmission: .06, thickness: 2, ior: 2.1 });

  const vite = new THREE.Mesh(geometriaVite(), titanioSabbiato);
  const moncone = new THREE.Mesh(geometriaMoncone(), anodizzato);
  const corona = new THREE.Mesh(geometriaCorona(), zirconia);

  const oggetto = new THREE.Group();
  oggetto.add(vite, moncone, corona);
  const giro = new THREE.Group(); giro.add(oggetto); scene.add(giro);

  let progress = 0, mx = 0, tmx = 0, my = 0, tmy = 0;
  const t0 = performance.now();

  function resize() {
    const w = canvas.clientWidth, h = canvas.clientHeight;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
  }

  function pose(p, t) {
    // composizione e distanza: assemblato → esploso → dettaglio della filettatura
    const esplodi = liscio(tratto(p, .22, .46)) * (1 - liscio(tratto(p, .62, .74)));
    // sullo schermo verticale c'è più spazio in altezza: i pezzi si separano di più
    const verticale = camera.aspect < .9, sep = verticale ? 1.5 : 1;
    vite.position.y = -esplodi * 3.2 * sep;
    moncone.position.y = .6 + esplodi * 2.4 * sep;
    corona.position.y = 7.5 + esplodi * 7.5 * sep;
    corona.rotation.x = -esplodi * .12;

    const macro = liscio(tratto(p, .74, .92));
    const stretto = verticale ? 1.25 : 1;
    const dist = lerp(lerp(68, 92, esplodi) * stretto, 21, macro);
    // nel dettaglio la vite va a destra, a sinistra resta spazio per il numero
    const lato = camera.aspect > 1 ? -4.2 * macro : 0;
    camera.position.set(lato, lerp(0, -4, macro), dist);
    camera.lookAt(lato, lerp(lerp(-.5, verticale ? 2.6 : 1.8, esplodi), -5, macro), 0);

    giro.rotation.y = -.35 + p * Math.PI * 1.6 + mx * .25 + (ridotto ? 0 : t * .05);
    giro.rotation.x = lerp(.26, .04, esplodi) * (1 - macro) + my * .1;
    giro.rotation.z = lerp(-.06, 0, liscio(tratto(p, 0, .2)));
  }

  const etichette = [];
  const v3 = new THREE.Vector3(), o3 = new THREE.Vector3();
  function aggiorna() {
    const w = canvas.clientWidth, h = canvas.clientHeight;
    for (const e of etichette) {
      // il punto segue il pezzo ma non la sua rotazione: l'etichetta resta di lato
      e.obj.updateWorldMatrix(true, false);
      v3.setFromMatrixPosition(e.obj.matrixWorld).add(o3.set(...e.offset)).project(camera);
      e.el.style.transform = `translate(${(v3.x * .5 + .5) * w}px, ${(-v3.y * .5 + .5) * h}px)`;
    }
  }

  let pronto = false, attivo = true, inCoda = false;
  function frame(now) {
    inCoda = false;
    if (!attivo) return;
    const t = (now - t0) / 1000;
    mx += (tmx - mx) * .05; my += (tmy - my) * .05;
    pose(progress, t);
    renderer.render(scene, camera);
    aggiorna();
    if (!pronto) { pronto = true; canvas.classList.add('is-pronto'); }
    if (!ridotto) chiedi();
  }
  const chiedi = () => { if (!inCoda) { inCoda = true; requestAnimationFrame(frame); } };

  resize();
  addEventListener('resize', resize);
  addEventListener('pointermove', e => { tmx = e.clientX / innerWidth - .5; tmy = e.clientY / innerHeight - .5; });
  chiedi();

  return {
    setProgress(p) { progress = p; if (ridotto) chiedi(); },
    setAttivo(v) { attivo = v; if (v) chiedi(); },
    etichetta(el, parte, offset) { etichette.push({ el, obj: { vite, moncone, corona }[parte], offset }); },
  };
}
