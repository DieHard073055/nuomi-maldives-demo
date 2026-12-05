<script lang="ts">
  import { STORES } from '../lib/data';
  import { gsap } from '../lib/motion';
  type Pt = [number, number];
  let { pick = false, lat = $bindable(0), lon = $bindable(0), zone = $bindable(''), focus = '' }: { pick?: boolean; lat?: number; lon?: number; zone?: string; focus?: string } = $props();
  const L0 = 73.474, T0 = 4.24, K = 10000;
  const X = (lo: number) => (lo - L0) * K, Y = (la: number) => (T0 - la) * K;
  // Schematic island outlines (approximate, for the demo only)
  const ISL: { id: string; name: string; deliver: boolean; pts: Pt[]; label: Pt }[] = [
    { id: 'male', name: 'Malé', deliver: true, label: [73.5095, 4.1745], pts: [[73.4996,4.1752],[73.5018,4.1783],[73.5055,4.1798],[73.5112,4.1806],[73.5168,4.1800],[73.5205,4.1786],[73.5222,4.1752],[73.5208,4.1717],[73.5160,4.1697],[73.5090,4.1692],[73.5035,4.1702],[73.5005,4.1724]] },
    { id: 'villimale', name: 'Villimalé', deliver: true, label: [73.4857, 4.1722], pts: [[73.4815,4.1722],[73.4832,4.1745],[73.4868,4.1752],[73.4895,4.1738],[73.4893,4.1706],[73.4860,4.1694],[73.4826,4.1701]] },
    { id: 'hulhule', name: 'Velana Airport', deliver: false, label: [73.5285, 4.1935], pts: [[73.5235,4.1830],[73.5262,4.1825],[73.5305,4.1960],[73.5338,4.2075],[73.5312,4.2082],[73.5268,4.1960]] },
    { id: 'hulhumale', name: 'Hulhumalé', deliver: true, label: [73.5405, 4.2235], pts: [[73.5318,4.2098],[73.5335,4.2205],[73.5352,4.2320],[73.5395,4.2345],[73.5462,4.2318],[73.5488,4.2225],[73.5470,4.2125],[73.5418,4.2075],[73.5360,4.2072]] },
  ];
  const poly = (p: Pt[]) => p.map(([a, b]) => `${X(a).toFixed(1)},${Y(b).toFixed(1)}`).join(' ');
  function inside([x, y]: Pt, vs: Pt[]) { let c = false; for (let i = 0, j = vs.length - 1; i < vs.length; j = i++) { const [xi, yi] = vs[i], [xj, yj] = vs[j]; if ((yi > y) !== (yj > y) && x < ((xj - xi) * (y - yi)) / (yj - yi) + xi) c = !c; } return c; }
  let svg: SVGSVGElement; let pin: SVGGElement;
  function place(e: PointerEvent) {
    if (!pick) return;
    const pt = svg.createSVGPoint(); pt.x = e.clientX; pt.y = e.clientY;
    const p = pt.matrixTransform(svg.getScreenCTM()!.inverse());
    lon = +(p.x / K + L0).toFixed(5); lat = +(T0 - p.y / K).toFixed(5);
    const hit = ISL.find((i) => inside([lon, lat], i.pts));
    zone = hit ? (hit.deliver ? hit.name : 'airport') : 'sea';
    requestAnimationFrame(() => pin && gsap.fromTo(pin, { y: -40, opacity: 0 }, { y: 0, opacity: 1, duration: 0.7, ease: 'expo.out' }));
  }
</script>
<div class="map" class:pick>
  <svg bind:this={svg} viewBox="30 20 760 760" onpointerdown={place} role={pick ? 'application' : 'img'} aria-label={pick ? 'Map of Malé, Villimalé and Hulhumalé. Tap to drop a delivery pin.' : 'Map of NUOMI showrooms in Malé and Hulhumalé'}>
    <defs>
      <radialGradient id="sea" cx="50%" cy="45%" r="75%"><stop offset="0" stop-color="#cfe7e4"/><stop offset="1" stop-color="#9fcfcb"/></radialGradient>
      <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#0F7D82" stroke-opacity=".08"/></pattern>
    </defs>
    <rect x="0" y="0" width="900" height="900" fill="url(#sea)"/>
    <rect x="0" y="0" width="900" height="900" fill="url(#grid)"/>
    {#each ISL as i}
      <polygon points={poly(i.pts)} fill="none" stroke="#e8f4f1" stroke-width="26" stroke-linejoin="round" opacity=".8"/>
    {/each}
    {#each ISL as i}
      <polygon points={poly(i.pts)} fill={i.deliver ? '#F6F5F2' : '#e2e2dc'} stroke="#c8c3b6" stroke-width="1.5" stroke-linejoin="round" class:hl={focus === i.id || zone === i.name}/>
      <text x={X(i.label[0])} y={Y(i.label[1]) + 4} text-anchor="middle" class="lbl">{i.name}</text>
    {/each}
    {#each STORES as s}
      <g transform={`translate(${X(s.lon)},${Y(s.lat)})`} class="store">
        <circle r="16" class="pulse"/><circle r="7" fill="#17181A" stroke="#fff" stroke-width="2.5"/>
        <text x={s.id === 'male' ? 12 : -12} y="-14" text-anchor={s.id === 'male' ? 'start' : 'end'} class="slbl">NUOMI · {s.id === 'male' ? 'Malé' : 'Hulhumalé'}</text>
      </g>
    {/each}
    {#if pick && lat}
      <g bind:this={pin} transform={`translate(${X(lon)},${Y(lat)})`}>
        <g><path d="M0 0 C-14 -20 -14 -34 0 -40 C14 -34 14 -20 0 0Z" fill="#0F7D82" stroke="#fff" stroke-width="2"/><circle cy="-27" r="5" fill="#fff"/></g>
      </g>
    {/if}
  </svg>
  <span class="note">Schematic map for the demo. Production uses a real map with satellite tiles.</span>
</div>
<style>
  .map{position:relative;border-radius:22px;overflow:hidden;background:#9fcfcb}
  svg{width:100%;height:auto;aspect-ratio:1;display:block;touch-action:manipulation}
  .pick svg{cursor:crosshair}
  .lbl{font:500 15px var(--sans);fill:#43474b;pointer-events:none}
  .slbl{font:500 13px var(--mono);fill:#17181A;pointer-events:none;paint-order:stroke;stroke:#F6F5F2;stroke-width:4px}
  .hl{fill:#fff;stroke:#0F7D82;stroke-width:2.5}
  .pulse{fill:#B89A74;opacity:.35;transform-box:fill-box;transform-origin:center;animation:pulse 2.6s var(--soft) infinite}
  @keyframes pulse{0%{transform:scale(.6);opacity:.5}100%{transform:scale(2);opacity:0}}
  @media (prefers-reduced-motion:reduce){.pulse{animation:none}}
  .note{position:absolute;left:12px;bottom:10px;font-size:11.5px;color:#30484a;background:rgba(246,245,242,.85);padding:4px 8px;border-radius:6px}
</style>
