// Proposta C · Genova. Orario in tempo reale (ora di Genova), giorno di oggi
// e ora corrente sulla settimana, schede per il mezzo di trasporto, percorso
// da Brignole che si disegna mentre si scorre.
import { $, $$, menu, movimento, compari } from './p-comune-prop.js';

menu('.bg-menu-btn', '#bg-menu');

function adesso() {
  const p = Object.fromEntries(new Intl.DateTimeFormat('it-IT', { timeZone: 'Europe/Rome', weekday: 'short', hour: '2-digit', minute: '2-digit', hour12: false })
    .formatToParts(new Date()).map(x => [x.type, x.value]));
  const giorno = ['dom', 'lun', 'mar', 'mer', 'gio', 'ven', 'sab'].indexOf(p.weekday.slice(0, 3).toLowerCase());
  return { giorno, min: (+p.hour % 24) * 60 + +p.minute };
}
function stato() {
  const { giorno, min } = adesso(), feriale = giorno >= 1 && giorno <= 6, aperto = feriale && min >= 480 && min < 1230;
  const el = $('[data-stato]');
  if (el) {
    el.textContent = aperto ? 'Aperto ora, fino alle 20:30' : feriale && min < 480 ? 'Chiuso, apre alle 8:00'
      : giorno === 6 || giorno === 0 ? 'Chiuso, apre lunedì alle 8:00' : 'Chiuso, apre domani alle 8:00';
    el.classList.toggle('is-aperto', aperto);
  }
  $$('.bg-ora li').forEach(li => li.classList.toggle('is-oggi', +li.dataset.giorno === giorno));
  const ora = $('.bg-ora li.is-oggi .bg-ora__ora');
  if (ora) { const k = (min / 60 - 6) / 16; ora.style.display = k < 0 || k > 1 ? 'none' : ''; ora.style.left = (k * 100) + '%'; }
}
stato(); setInterval(stato, 60000);

// schede: a piedi, in autobus, in auto
const schede = $$('.bg-schede [role="tab"]');
schede.forEach(t => t.addEventListener('click', () => {
  schede.forEach(x => { const on = x === t; x.setAttribute('aria-selected', String(on)); $('#' + x.getAttribute('aria-controls')).hidden = !on; });
}));

const gsap = movimento();
if (gsap) {
  gsap.from('.bg-apertura__foto img', { scale: 1.06, duration: 2, ease: 'power2.out' });
  gsap.from('.bg-apertura__scheda', { y: 40, opacity: 0, duration: 1.1, ease: 'power3.out', delay: .2 });
  // il percorso si disegna mentre la mappa attraversa lo schermo
  const via = $('.bg-mappa__via');
  if (via) {
    via.style.setProperty('--traccia', 1);
    gsap.to(via, { '--traccia': 0, ease: 'none', scrollTrigger: { trigger: '.bg-arrivare__mappa', start: 'top 75%', end: 'center 40%', scrub: .6 } });
    gsap.from('.bg-mappa__p--studio', { scale: 0, transformOrigin: 'center', duration: .6, ease: 'back.out(2)', scrollTrigger: { trigger: '.bg-arrivare__mappa', start: 'center 45%' } });
  }
  // la settimana: le barre crescono da sinistra
  gsap.from('.bg-ora__barra', { scaleX: 0, duration: 1, ease: 'power3.out', stagger: .06, scrollTrigger: { trigger: '.bg-ora', start: 'top 80%' } });
  compari(gsap, '.bg-h2, .bg-studio figure, .bg-elenco, .bg-rec figure');
  compari(gsap, '.bg-persone li', { passo: .05, gruppo: 7 });
  compari(gsap, '.bg-tratt li', { y: 14, d: .7, passo: .04, gruppo: 10 });
}
