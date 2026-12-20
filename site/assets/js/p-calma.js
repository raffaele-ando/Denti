// Proposta D · Calma. Calcolo della rata a tasso zero, domande frequenti che
// si aprono con calma, comparse lente.
import { $, $$, menu, testata, movimento, compari } from './p-comune-prop.js';

menu('.dc-menu-btn', '#dc-menu');

// rata a tasso zero: importo diviso per il numero di mesi
const imp = $('#dc-importo'), mesi = $('#dc-mesi');
const euro = n => {
  const [i, d] = n.toFixed(2).split('.'), s = i.replace(/\B(?=(\d{3})+(?!\d))/g, '.');
  return (d === '00' ? s : s + ',' + d) + ' €';
};
function calcola() {
  const i = +imp.value, m = +mesi.value;
  $('#dc-importo-v').textContent = euro(i);
  $('#dc-mesi-v').textContent = m;
  $('#dc-rata').textContent = euro(Math.round(i / m * 100) / 100);
}
if (imp && mesi) { imp.addEventListener('input', calcola); mesi.addEventListener('input', calcola); calcola(); }

// una domanda aperta alla volta
const faq = $$('.dc-faq');
faq.forEach(d => d.addEventListener('toggle', () => { if (d.open) faq.forEach(x => { if (x !== d) x.open = false; }); }));
if (faq[0]) faq[0].open = true;

const gsap = movimento();
if (gsap) {
  gsap.from('.dc-apertura__testo > *', { opacity: 0, y: 18, duration: 1.2, ease: 'power2.out', stagger: .1 });
  gsap.from('.dc-apertura__foto img', { opacity: 0, scale: 1.04, duration: 1.8, ease: 'power2.out' });
  gsap.from('.dc-biglietto', { opacity: 0, y: 24, duration: 1.2, ease: 'power2.out', delay: .8 });
  compari(gsap, '.dc-h2, .dc-costi__testo, .dc-rate, .dc-fine figure');
  compari(gsap, '.dc-tre li', { passo: .12, gruppo: 3 });
  compari(gsap, '.dc-medici li, .dc-voce', { passo: .1, gruppo: 2 });
}
