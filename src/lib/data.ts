import raw from '../data/products.json';

export type Variant = { code: string; w: number | null; finish: string | null; price: number; avail: boolean };
export type Product = {
  h: string; t: string; dept: string; type: string; series: string | null; v: Variant[];
  dims: { w: number; d: number; h: number }[]; lead: string; pts: string[]; img: string[]; imgFrom: string[]; conf: string;
};
export const products = raw as Product[];
export const byHandle = new Map(products.map((p) => [p.h, p]));

export const DEPTS = [
  { id: 'kitchen', name: 'Kitchen', line: 'Baskets, corners, pantries and lifters that glide shut.', img: 'multifunctional-basket-with-cutlery-tray-1' },
  { id: 'wardrobe', name: 'Wardrobe', line: 'Trouser racks, shoe carousels, rotating mirrors.', img: 'ralphie-series-rotating-mirror' },
  { id: 'hardware', name: 'Hardware', line: 'Damped slides, hinges and drawer systems.', img: 'wingless-hinge-fast-mounted' },
  { id: 'lighting', name: 'Lighting', line: 'Cabinet LED bars, strips, sensors and drivers.', img: 'kitchen-shelf-with-lighting' },
  { id: 'doors', name: 'Doors & Locks', line: 'Glass-frame doors, concealed handles, smart locks.', img: 'air-hinge-glass-door' },
] as const;

export const SERIES = [
  { id: 'Encanto', tone: 'linear-gradient(135deg,#3b3d40,#8a8e93 45%,#2a2c2f)', note: 'Aviation aluminium, high-class grey' },
  { id: 'Amethyst', tone: 'linear-gradient(135deg,#4a4550,#a59fb0 45%,#3a3540)', note: 'Soft-close, slim-sided' },
  { id: 'Champagne Rose', tone: 'linear-gradient(135deg,#7d6448,#e3c9a6 45%,#8f7252)', note: 'Champagne gold finish' },
  { id: 'Violet', tone: 'linear-gradient(135deg,#5b5a60,#cfcfd4 45%,#6b6a70)', note: 'Wardrobe, light and airy' },
  { id: 'Ralphie', tone: 'linear-gradient(135deg,#2a2a2c,#77767a 45%,#1f1f21)', note: 'Wardrobe, leather and grey' },
  { id: 'Carlow', tone: 'linear-gradient(135deg,#55595d,#d9dcdf 45%,#6f7377)', note: 'SUS304 sinks' },
];

// Placeholder business values: confirm with the shop owner before launch.
export const USD_RATE = 15.42; // MVR per USD (pegged rate, placeholder from config)
export const TRADE_DISCOUNT = 0.15; // placeholder
export const STORES = [
  { id: 'male', name: 'Malé showroom', addr: "Ma. Abharee Villa, Sayidkilegefaanu Magu, Malé", phone: '+960 731 1828', lon: 73.5135, lat: 4.1752,
    hours: [['Saturday to Thursday', '9:00 – 22:00'], ['Friday', '14:00 – 22:00']] },
  { id: 'hulhumale', name: 'Hulhumalé showroom', addr: 'Reethigas Hingun, Hulhumalé', phone: '+960 742 4114', lon: 73.5405, lat: 4.2185,
    hours: [['Saturday to Thursday', '9:00 – 22:00'], ['Friday', '14:00 – 22:00']] },
];

export const mvr = (n: number) => 'MVR ' + Math.round(n).toLocaleString('en-US');
export const usd = (n: number) => '≈ $' + Math.round(n / USD_RATE).toLocaleString('en-US');
export const minPrice = (p: Product) => Math.min(...p.v.filter((v) => v.price > 0).map((v) => v.price), Infinity);
export const widths = (p: Product) => [...new Set(p.v.map((v) => v.w).filter(Boolean))] as number[];
export const deptName = (id: string) => DEPTS.find((d) => d.id === id)?.name ?? id;
export const img = (p: Product, i = 0) => (p.img[i] ? 'media/' + p.img[i] : '');

// Clips that show a product moving
export const CLIPS: Record<string, string> = {
  'encanto-series-double-layer-lifter': 'encanto-lift',
  'dawn-series-double-layers-lifter': 'encanto-lift',
  'encanto-iner-pullout-basket-for-cutlery': 'encanto-basket',
  'inner-drawer-basket': 'encanto-basket',
  'encanto-double-layer-cutlery-tray-mulity-functional-pull-basket-new': 'encanto-basket',
  'multifunctional-basket-with-cutlery-tray-1': 'caro',
  'multifunctional-basket-with-cutlery-tray': 'caro',
  'encanto-pull-out-basket': 'caro',
  'violet-360-rotatable-multi-tier-shoes-rack': 'shoe',
  'ralphie-series-360-rotatable-multi-layer-shoes-rack': 'shoe',
  'violet-pro-soft-closing-trouser-rack': 'effie',
  'ralphie-series-soft-close-trousers-rack': 'effie',
  'soft-closing-rattan-basket': 'effie',
};

export const featured = [
  'encanto-series-double-layer-lifter', 'encanto-magic-corner', 'multifunctional-basket-with-cutlery-tray-1', 'encanto-pantry-roll-out',
  'ralphie-series-rotating-mirror', 'violet-pro-soft-closing-trouser-rack', 'carlow-series-kitchen-sink', 'kitchen-shelf-with-lighting',
].map((h) => byHandle.get(h)!).filter(Boolean);
