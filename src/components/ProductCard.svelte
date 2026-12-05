<script lang="ts">
  import { type Product, img, minPrice, mvr, usd, widths, TRADE_DISCOUNT } from '../lib/data';
  import { add, fit, trade, toast } from '../lib/state.svelte';
  let { p }: { p: Product } = $props();
  const ws = $derived(widths(p));
  const fits = $derived(fit.w > 0 && ws.includes(fit.w));
  const from = $derived(minPrice(p));
  const price = $derived(trade.on ? from * (1 - TRADE_DISCOUNT) : from);
  function quick(e: MouseEvent) {
    e.preventDefault(); e.stopPropagation();
    const v = (fit.w && p.v.find((x) => x.w === fit.w && x.avail)) || p.v.find((x) => x.avail) || p.v[0];
    add(p.h, v.code, 1);
    toast(`Added ${p.t}${v.w ? ' · ' + v.w + ' mm' : ''}`);
  }
</script>
<a class="card rv" href={'#p-' + p.h} data-flip={p.h}>
  <div class="ph-img">
    {#if p.img[0]}<img src={img(p, 0)} alt={p.t} loading="lazy" />{/if}
    {#if p.img[1]}<img class="alt" src={img(p, 1)} alt="" loading="lazy" />{/if}
    {#if fits}<span class="badge fit">Fits your {fit.w} mm</span>{:else if p.series}<span class="badge">{p.series}</span>{/if}
    <button class="add" onclick={quick} aria-label={'Add ' + p.t + ' to cart'}>+</button>
  </div>
  <div class="meta">
    <span class="t">{p.t}</span>
    <span class="s">{p.type}</span>
    {#if from < Infinity}
      <span class="pr"><span>{p.v.length > 1 ? 'from ' : ''}{mvr(price)}</span><span class="u">{usd(price)}</span>{#if trade.on}<span class="u" style="color:var(--lagoon)">trade</span>{/if}</span>
    {:else}
      <span class="pr"><span class="u">Price on request</span></span>
    {/if}
    {#if ws.length}<span class="wchips">{#each ws as w}<span class:fit={w === fit.w}>{w}</span>{/each}</span>{/if}
  </div>
</a>
