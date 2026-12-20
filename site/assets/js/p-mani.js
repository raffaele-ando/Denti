// Proposta B · Mani. Movimento discreto: la foto d'apertura si assesta,
// i blocchi compaiono mentre si scorre.
import { menu, testata, movimento, compari } from './p-comune-prop.js';

menu('.bm-menu-btn', '#bm-menu');
testata('.bm-testa');
const gsap = movimento();
if (gsap) {
  gsap.from('.bm-apertura__foto img', { scale: 1.08, duration: 2.2, ease: 'power2.out' });
  gsap.from('.bm-apertura__testo > *', { opacity: 0, y: 20, duration: 1, ease: 'power2.out', stagger: .08, delay: .1 });
  compari(gsap, '.bm-sez__testa, .bm-prezzi > div, .bm-dove > div');
  compari(gsap, '.bm-passo', { passo: .1, gruppo: 4 });
  compari(gsap, '.bm-persona', { passo: .08, gruppo: 4 });
  compari(gsap, '.bm-listino li', { y: 10, d: .7, passo: .05, gruppo: 6 });
  compari(gsap, '.bm-voci figure', { passo: .12, gruppo: 2 });
}
