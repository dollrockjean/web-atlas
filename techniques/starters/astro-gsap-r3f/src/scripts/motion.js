import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { SplitText } from 'gsap/SplitText';
import Lenis from 'lenis';

gsap.registerPlugin(ScrollTrigger, SplitText);

/** Smooth scroll driven by the gsap ticker. */
export function initLenis() {
  const lenis = new Lenis({ autoRaf: false });
  lenis.on('scroll', ScrollTrigger.update);
  gsap.ticker.add((t) => lenis.raf(t * 1000));
  gsap.ticker.lagSmoothing(0);
  return lenis;
}

/** Line-mask headline reveal. */
export function splitReveal(el) {
  return SplitText.create(el, {
    type: 'lines',
    mask: 'lines',
    linesClass: 'split-line',
    autoSplit: true,
    onSplit(self) {
      return gsap.from(self.lines, { yPercent: 110, duration: 1.1, ease: 'power4.out', stagger: 0.1 });
    },
  });
}

/** Scrubbed scale/rotate on scroll. */
export function scrubBox(el) {
  return gsap.fromTo(el, { scale: 0.6, rotate: -15 }, {
    scale: 1.2, rotate: 15, ease: 'none',
    scrollTrigger: { trigger: el, start: 'top bottom', end: 'bottom top', scrub: true },
  });
}

/** Everything animated lives inside matchMedia so reduced-motion users get static content. */
export function initMotion() {
  const mm = gsap.matchMedia();
  mm.add('(prefers-reduced-motion: no-preference)', () => {
    const lenis = initLenis();
    document.querySelectorAll('[data-split]').forEach(splitReveal);
    document.querySelectorAll('[data-scrub]').forEach(scrubBox);
    return () => lenis.destroy();   // cleanup when the query stops matching
  });
  return mm;
}
