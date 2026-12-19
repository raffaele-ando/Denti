// Pagina di confronto: le schede entrano mentre si scorre.
const { gsap, ScrollTrigger } = window;
if (gsap && ScrollTrigger && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  gsap.registerPlugin(ScrollTrigger);
  document.querySelectorAll('.pi-p').forEach(p => gsap.from(p.children, { y: 60, opacity: 0, duration: 1.2, ease: 'expo.out', stagger: .1,
    scrollTrigger: { trigger: p, start: 'top 85%' } }));
}
