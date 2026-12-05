import { gsap } from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
gsap.registerPlugin(ScrollTrigger);
export { gsap, ScrollTrigger };
export const reduced = () => typeof matchMedia !== 'undefined' && matchMedia('(prefers-reduced-motion: reduce)').matches;
export const SOFT = 'expo.out';

/** Svelte action: children with .rv glide in when scrolled into view (also ones added later) */
export function reveal(node: HTMLElement) {
  const show = (els: HTMLElement[]) => els.forEach((e) => { e.style.opacity = '1'; e.style.transform = 'none'; });
  const trig: ScrollTrigger[] = [];
  const scan = () => {
    const els = [...node.querySelectorAll<HTMLElement>('.rv:not([data-rv])')];
    els.forEach((e) => (e.dataset.rv = '1'));
    if (!els.length) return;
    if (reduced()) return show(els);
    trig.push(...ScrollTrigger.batch(els, { start: 'top 92%', onEnter: (b) => gsap.to(b, { opacity: 1, y: 0, duration: 1.1, ease: SOFT, stagger: 0.07, overwrite: true }) }));
    requestAnimationFrame(() => ScrollTrigger.refresh());
  };
  scan();
  const mo = new MutationObserver(() => scan());
  mo.observe(node, { childList: true, subtree: true });
  return { destroy: () => { mo.disconnect(); trig.forEach((t) => t.kill()); } };
}

/** Split text into letters and set them in */
export function setIn(node: HTMLElement, delay = 0.2) {
  if (reduced()) return;
  const walk = (el: Node) => {
    for (const c of [...el.childNodes]) {
      if (c.nodeType === 3) {
        const f = document.createDocumentFragment();
        for (const w of (c.textContent ?? '').split(/(\s+)/)) {
          if (/^\s+$/.test(w) || !w) { f.append(w); continue; }
          const ws = document.createElement('span'); ws.style.display = 'inline-block'; ws.style.whiteSpace = 'nowrap';
          for (const ch of w) { const s = document.createElement('span'); s.className = 'ch'; s.textContent = ch; s.style.display = 'inline-block'; ws.append(s); }
          f.append(ws);
        }
        c.replaceWith(f);
      } else walk(c);
    }
  };
  walk(node);
  gsap.fromTo(node.querySelectorAll('.ch'), { yPercent: 70, opacity: 0, filter: 'blur(6px)' },
    { yPercent: 0, opacity: 1, filter: 'blur(0px)', duration: 1.2, ease: SOFT, stagger: 0.028, delay });
}
