import { byHandle, TRADE_DISCOUNT, type Product, type Variant } from './data';

export type Line = { h: string; code: string; qty: number };
function load<T>(k: string, d: T): T { try { const s = localStorage.getItem('nm.' + k); return s ? { ...d, ...JSON.parse(s) } : d; } catch { return d; } }
export function save(k: string, v: unknown) { try { localStorage.setItem('nm.' + k, JSON.stringify(v)); } catch {} }

export const ui = $state({ route: '', cartOpen: false, searchOpen: false, toast: '', bump: 0 });
export const cart = $state(load('cart', { lines: [] as Line[] }));
export const trade = $state(load('trade', { on: false, company: '', email: '' }));
export const fit = $state(load('fit', { w: 0, d: 0, h: 0 }));
export const buyer = $state(load('buyer', { name: '', phone: '', mode: 'pin', lat: 0, lon: 0, zone: '', island: '', note: '', store: 'male', pay: 'card' }));
export const orders = $state(load('orders', { list: [] as Order[], pending: null as Order | null }));
export type Order = { ref: string; lines: Line[]; total: number; status: string; pay: string; when: string; delivery: string };

export function variantOf(l: Line): { p: Product; v: Variant } | null {
  const p = byHandle.get(l.h); if (!p) return null;
  const v = p.v.find((x) => x.code === l.code) ?? p.v[0];
  return { p, v };
}
export const unit = (v: Variant) => (trade.on ? Math.round(v.price * (1 - TRADE_DISCOUNT)) : v.price);
export function add(h: string, code: string, qty = 1, open = true) {
  const l = cart.lines.find((x) => x.h === h && x.code === code);
  if (l) l.qty += qty; else cart.lines.push({ h, code, qty });
  ui.bump++;
  if (open) ui.cartOpen = true;
}
export function totals() {
  let sub = 0, list = 0, n = 0;
  for (const l of cart.lines) { const r = variantOf(l); if (!r) continue; sub += unit(r.v) * l.qty; list += r.v.price * l.qty; n += l.qty; }
  return { sub, list, n, saved: list - sub };
}
export function toast(msg: string) { ui.toast = msg; setTimeout(() => { if (ui.toast === msg) ui.toast = ''; }, 2600); }
export function go(hash: string) { location.hash = hash; }
