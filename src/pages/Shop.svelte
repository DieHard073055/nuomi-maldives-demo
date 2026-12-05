<script lang="ts">
  import { tick } from 'svelte';
  import { DEPTS, SERIES, products, minPrice, widths, deptName } from '../lib/data';
  import { fit } from '../lib/state.svelte';
  import { gsap, reveal, reduced } from '../lib/motion';
  import { Flip } from 'gsap/Flip';
  import ProductCard from '../components/ProductCard.svelte';
  gsap.registerPlugin(Flip);
  let { route }: { route: string } = $props();
  const dept = route.startsWith('shop-') ? route.slice(5) : '';
  const seriesId = route.startsWith('series-') ? SERIES.find((s) => s.id.toLowerCase().replace(/ /g, '-') === route.slice(7))?.id ?? '' : '';
  let type = $state(''); let series = $state(seriesId); let onlyFit = $state(false); let sort = $state('rec');
  const base = $derived(products.filter((p) => !dept || p.dept === dept));
  const types = $derived([...new Set(base.map((p) => p.type))]);
  const seriesHere = $derived([...new Set(base.map((p) => p.series).filter(Boolean))] as string[]);
  const list = $derived.by(() => {
    let l = base.filter((p) => (!type || p.type === type) && (!series || p.series === series) && (!onlyFit || !fit.w || widths(p).includes(fit.w)));
    if (sort === 'lo') l = [...l].sort((a, b) => minPrice(a) - minPrice(b));
    if (sort === 'hi') l = [...l].sort((a, b) => minPrice(b) - minPrice(a));
    if (sort === 'rec') l = [...l].sort((a, b) => (b.img.length && b.conf === 'high' ? 1 : 0) - (a.img.length && a.conf === 'high' ? 1 : 0));
    return l;
  });
  let grid: HTMLElement;
  async function change(fn: () => void) {
    if (reduced() || !grid) { fn(); return; }
    const st = Flip.getState(grid.querySelectorAll('.card'));
    fn(); await tick();
    grid.querySelectorAll<HTMLElement>('.card').forEach((c) => { c.style.opacity = '1'; c.style.transform = 'none'; });
    Flip.from(st, { duration: 0.7, ease: 'expo.out', absolute: true, onEnter: (e) => gsap.fromTo(e, { opacity: 0, scale: 0.96 }, { opacity: 1, scale: 1, duration: 0.6, ease: 'expo.out' }), onLeave: (e) => gsap.to(e, { opacity: 0, scale: 0.96, duration: 0.3 }) });
  }
  const d = DEPTS.find((x) => x.id === dept);
  const title = d ? d.name : seriesId ? seriesId + ' series' : 'Everything';
  const line = d ? d.line : seriesId ? SERIES.find((s) => s.id === seriesId)?.note : `All ${products.length} products in stock at NUOMI Maldives.`;
</script>

<div use:reveal>
<section class="wrap head">
  <nav class="crumbs mono"><a href="#home">Home</a> / <a href="#shop">Shop</a>{#if dept} / {deptName(dept)}{/if}</nav>
  <h1 class="rv">{title}</h1>
  <p class="lead rv">{line}</p>
  <div class="tabs rv">
    <a class="chip" class:on={!dept && !seriesId} href="#shop">All</a>
    {#each DEPTS as x}<a class="chip" class:on={dept === x.id} href={'#shop-' + x.id}>{x.name}</a>{/each}
  </div>
</section>

<section class="wrap filters">
  <div class="chips">
    <button class="chip" class:on={!type} onclick={() => change(() => (type = ''))}>All types</button>
    {#each types as t}<button class="chip" class:on={type === t} onclick={() => change(() => (type = type === t ? '' : t))}>{t}</button>{/each}
  </div>
  <div class="right">
    {#if seriesHere.length > 1}
      <select class="input sel" bind:value={series} onchange={() => change(() => {})} aria-label="Series">
        <option value="">Any series</option>{#each seriesHere as s}<option value={s}>{s}</option>{/each}
      </select>
    {/if}
    <button class="chip fitc" class:on={onlyFit} onclick={() => change(() => (onlyFit = !onlyFit))} disabled={!fit.w} title={fit.w ? '' : 'Set your cabinet width in the Fit Finder first'}>
      {fit.w ? `Fits ${fit.w} mm` : 'Fits my cabinet'}
    </button>
    <select class="input sel" bind:value={sort} onchange={() => change(() => {})} aria-label="Sort">
      <option value="rec">Recommended</option><option value="lo">Price, low to high</option><option value="hi">Price, high to low</option>
    </select>
  </div>
</section>

<section class="wrap" style="padding-bottom:120px">
  <p class="count mono">{list.length} products{#if !fit.w} · <a href="#fit">set your cabinet width</a> to see what fits{/if}</p>
  <div class="grid" bind:this={grid}>
    {#each list as p (p.h)}<ProductCard {p} />{/each}
  </div>
  {#if !list.length}<p class="lead">Nothing matches those filters. <button style="text-decoration:underline" onclick={() => change(() => { type = ''; series = ''; onlyFit = false; })}>Clear filters</button></p>{/if}
</section>
</div>

<style>
  .head{padding-top:clamp(40px,6vw,90px);padding-bottom:28px;display:flex;flex-direction:column;gap:18px}
  .crumbs{color:var(--muted);font-size:12px}
  .tabs{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
  .filters{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;padding-block:18px;border-top:1px solid var(--line);position:sticky;top:68px;background:rgba(246,245,242,.92);backdrop-filter:blur(12px);z-index:5}
  .right{display:flex;gap:8px;flex-wrap:wrap}
  .sel{height:38px;border-radius:999px;padding:0 14px;font-size:14px;width:auto;background:transparent}
  .fitc.on{background:var(--lagoon);border-color:var(--lagoon)}
  .fitc[disabled]{opacity:.5}
  .count{color:var(--muted);margin:18px 0 22px;font-size:12px}
  .count a{text-decoration:underline}
</style>
