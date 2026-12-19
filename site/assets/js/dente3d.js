// Il dente in 3D della home: un molare sezionato, a lastre.
// Lo smalto, la dentina con le radici, la polpa e l'impianto sono oggetti
// separati, così lo scorrimento può aprirli, sostituire la radice con
// l'impianto e richiuderli. Lo stato si imposta con setProgress(0..1).
import * as THREE from 'three';
import { RoomEnvironment } from './vendor/RoomEnvironment.js';
import { FORME } from './dente-forme.js';

const lerp = (a, b, t) => a + (b - a) * t;
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const tratto = (p, a, b) => clamp((p - a) / (b - a));
const morbido = t => t * t * (3 - 2 * t);

function forma(punti, buchi = []) {
  const s = new THREE.Shape(punti.map(([x, y]) => new THREE.Vector2(x, y)));
  for (const b of buchi) s.holes.push(new THREE.Path(b.map(([x, y]) => new THREE.Vector2(x, y))));
  return s;
}

function lastra(shape, spessore, bevel, materiale) {
  const g = new THREE.ExtrudeGeometry(shape, {
    depth: spessore, bevelEnabled: true, bevelThickness: bevel, bevelSize: bevel * .8,
    bevelSegments: 6, curveSegments: 24, steps: 1,
  });
  g.translate(0, 0, -spessore / 2);
  g.computeVertexNormals();
  const m = new THREE.Mesh(g, materiale);
  m.castShadow = m.receiveShadow = true;
  return m;
}

function vite() {
  // profilo della vite: un tronco di cono con la filettatura
  const pts = [];
  const H = 50, R = 8.4;
  pts.push(new THREE.Vector2(0, 0));
  for (let i = 0; i <= 120; i++) {
    const y = -i / 120 * H;
    const rastr = 1 - Math.pow(i / 120, 3) * .45;            // si stringe in punta
    const filetto = (Math.sin(i / 120 * H / 4.2 * Math.PI * 2) * .5 + .5) * 1.6;
    pts.push(new THREE.Vector2(R * rastr - 1.6 + filetto, y));
  }
  pts.push(new THREE.Vector2(0, -H - 1));
  const g = new THREE.LatheGeometry(pts, 96);
  return g;
}

export function creaScena(canvas, { ridotto = false } = {}) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;
  renderer.outputColorSpace = THREE.SRGBColorSpace;

  const scene = new THREE.Scene();
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), .04).texture;
  scene.environmentIntensity = .55;

  const camera = new THREE.PerspectiveCamera(30, 1, 1, 2000);
  camera.position.set(0, 0, 330);

  // luci: una chiave calda, un controluce nel colore segnale
  const chiave = new THREE.DirectionalLight(0xfff4ea, 2.4); chiave.position.set(160, 180, 160); scene.add(chiave);
  const riempi = new THREE.DirectionalLight(0xbfc6ff, .5); riempi.position.set(-200, -40, 120); scene.add(riempi);
  const contro = new THREE.DirectionalLight(0x6d63ff, 3.2); contro.position.set(-120, 120, -260); scene.add(contro);
  const rim = new THREE.PointLight(0x5a51f2, 9000, 0, 1.6); rim.position.set(-140, 60, -160); scene.add(rim);
  const rim2 = new THREE.PointLight(0x3a2fe3, 6000, 0, 1.6); rim2.position.set(160, -80, -120); scene.add(rim2);

  const mSmalto = new THREE.MeshPhysicalMaterial({ color: 0xf2efe8, roughness: .14, clearcoat: 1, clearcoatRoughness: .05,
    sheen: .6, sheenColor: new THREE.Color(0xb9b4ff), iridescence: .25, iridescenceIOR: 1.4 });
  const mDentina = new THREE.MeshPhysicalMaterial({ color: 0xe2c48c, roughness: .5, clearcoat: .25, sheen: .3, sheenColor: new THREE.Color(0xfff1d0) });
  const mPolpa = new THREE.MeshPhysicalMaterial({ color: 0xd2453f, emissive: 0x6a0f0f, emissiveIntensity: .6,
    roughness: .35, clearcoat: .6 });
  const mTitanio = new THREE.MeshPhysicalMaterial({ color: 0xa9b1bc, metalness: 1, roughness: .26, envMapIntensity: 1.4 });
  const mCorona = mSmalto.clone();

  const dente = new THREE.Group();
  const smalto = lastra(forma(FORME.corona, [FORME.coronaDentina.map(([x, y]) => [x, Math.max(y, .6)])]), 22, 2.2, mSmalto);
  const dentina = lastra(forma(FORME.tutto, [FORME.polpa]), 20, 1.6, mDentina);
  const polpa = lastra(forma(FORME.polpa), 14, 1.2, mPolpa);
  dente.add(dentina, smalto, polpa);

  // impianto: vite, moncone e una corona uguale al dente
  const impianto = new THREE.Group();
  const v = new THREE.Mesh(vite(), mTitanio); impianto.add(v);
  const moncone = new THREE.Mesh(new THREE.CylinderGeometry(6, 8, 10, 48), mTitanio); moncone.position.y = 5; impianto.add(moncone);
  const corona = lastra(forma(FORME.corona), 24, 2.4, mCorona); corona.position.y = 0; impianto.add(corona);
  impianto.visible = false;

  const radice = new THREE.Group(); radice.add(dente); radice.add(impianto);
  // il colletto del dente è a y = 0: centriamo il molare in verticale
  radice.position.y = 2;
  const tilt = new THREE.Group(); tilt.add(radice); scene.add(tilt);

  let progress = 0, mx = 0, my = 0, tmx = 0, tmy = 0, t0 = performance.now();
  const etichette = [];   // {el, obj, offset}

  function resize() {
    const w = canvas.clientWidth, h = canvas.clientHeight;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    // su schermi stretti la camera arretra: il dente resta intero
    camera.position.z = w / h < .8 ? 600 : 340;
    camera.updateProjectionMatrix();
  }

  function pose(p) {
    // 0 → .3: il dente ruota e si presenta
    // .3 → .55: si apre in lastre (smalto avanti e su, polpa dietro)
    // .55 → .8: la radice se ne va, scende l'impianto
    // .8 → 1: l'impianto con la corona ruota, si allontana
    const apri = morbido(tratto(p, .28, .5)) * (1 - morbido(tratto(p, .55, .66)));
    smalto.position.set(apri * 4, apri * 16, apri * 58);
    polpa.position.set(-apri * 4, -apri * 4, -apri * 58);
    dentina.position.set(0, 0, 0);
    smalto.rotation.x = -apri * .18; polpa.rotation.x = apri * .14;

    const via = morbido(tratto(p, .56, .7));
    dente.position.y = -via * 160;
    dente.children.forEach(m => { m.material.transparent = true; m.material.opacity = 1 - via; });
    dente.visible = via < .99;

    const scendi = morbido(tratto(p, .64, .82));
    impianto.visible = scendi > .001;
    impianto.position.y = lerp(120, 0, scendi);
    corona.position.y = lerp(60, 2, morbido(tratto(p, .74, .9)));

    // vista di tre quarti: gli strati si separano in profondità e si leggono
    const giro = morbido(tratto(p, 0, .3)) * .9 - morbido(tratto(p, .56, .72)) * .5 + morbido(tratto(p, .82, 1)) * .7;
    radice.rotation.y = -.45 + giro;
    radice.rotation.x = .12;
    const lontano = morbido(tratto(p, .86, 1));
    // su schermo largo il dente parte a destra del titolo, poi va al centro
    const largo = camera.aspect > 1.2;
    tilt.position.x = largo ? (1 - morbido(tratto(p, .03, .26))) * 52 + lontano * 40 : 0;
    tilt.position.y = largo ? 0 : 52;
    tilt.scale.setScalar(1 - lontano * .18);
  }

  const v3 = new THREE.Vector3();
  function aggiornaEtichette() {
    const w = canvas.clientWidth, h = canvas.clientHeight;
    for (const e of etichette) {
      e.obj.updateWorldMatrix(true, false);
      v3.set(...e.offset).applyMatrix4(e.obj.matrixWorld).project(camera);
      e.el.style.transform = `translate(${(v3.x * .5 + .5) * w}px, ${(-v3.y * .5 + .5) * h}px)`;
    }
  }

  function frame(now) {
    const t = (now - t0) / 1000;
    mx += (tmx - mx) * .06; my += (tmy - my) * .06;
    tilt.rotation.y = mx * .35 + (ridotto ? 0 : Math.sin(t * .4) * .06);
    tilt.rotation.x = my * .2;
    pose(progress);
    renderer.render(scene, camera);
    aggiornaEtichette();
    if (!ridotto) requestAnimationFrame(frame);
  }

  resize();
  window.addEventListener('resize', resize);
  window.addEventListener('pointermove', e => {
    tmx = (e.clientX / window.innerWidth - .5) * 2;
    tmy = (e.clientY / window.innerHeight - .5) * 2;
  });
  requestAnimationFrame(frame);

  return {
    setProgress(p) { progress = p; if (ridotto) requestAnimationFrame(frame); },
    etichetta(el, parte, offset) {
      const obj = { smalto, dentina, polpa, impianto }[parte];
      etichette.push({ el, obj, offset });
    },
    render() { requestAnimationFrame(frame); },
  };
}
