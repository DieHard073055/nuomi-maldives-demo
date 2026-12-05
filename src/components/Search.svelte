<script lang="ts">
  import { products, img, mvr, minPrice } from '../lib/data';
  import { ui } from '../lib/state.svelte';
  let q = $state(''); let input: HTMLInputElement;
  const res = $derived.by(() => {
    const s = q.trim().toLowerCase(); if (!s) return products.slice(0, 6);
    const terms = s.split(/\s+/);
    return products.map((p) => {
      const hay = (p.t + ' ' + p.type + ' ' + (p.series ?? '') + ' ' + p.dept + ' ' + p.v.map((v) => v.code + ' ' + (v.w ?? '')).join(' ')).toLowerCase();
      let sc = 0; for (const t of terms) { if (!hay.includes(t)) return null; sc += p.t.toLowerCase().includes(t) ? 2 : 1; if (p.v.some((v) => v.code.toLowerCase().startsWith(t))) sc += 5; }
      return { p, sc };
    }).filter(Boolean).sort((a, b) => b!.sc - a!.sc).slice(0, 12).map((x) => x!.p);
  });
  $effect(() => { if (ui.searchOpen) setTimeout(() => input?.focus(), 60); });
  function key(e: KeyboardEvent) {
    if ((e.key === 'k' && (e.metaKey || e.ctrlKey)) || (e.key === '/' && !(e.target as HTMLElement).closest('input,textarea'))) { e.preventDefault(); ui.searchOpen = true; }
    if (e.key === 'Escape') ui.searchOpen = false;
  }
</script>
<svelte:window onkeydown={key} />
{#if ui.searchOpen}
  <div class="s" role="dialog" aria-label="Search">
    <button class="bg" onclick={() => (ui.searchOpen = false)} aria-label="Close search"></button>
    <div class="box">
      <input bind:this={input} bind:value={q} class="input" placeholder="Search products or model codes, e.g. 3186007 or lifter" />
      <ul>
        {#each res as p (p.h)}
          <li><a href={'#p-' + p.h} onclick={() => (ui.searchOpen = false)}>
            <img src={img(p)} alt="" /><span class="t">{p.t}<small class="mono">{p.v.slice(0, 3).map((v) => v.code).join(' · ')}</small></span><span class="pr">{minPrice(p) < Infinity ? mvr(minPrice(p)) : ''}</span>
          </a></li>
        {:else}<li class="none">No match. Try a model code from the label on your cabinet hardware.</li>{/each}
      </ul>
    </div>
  </div>
{/if}
<style>
  .s{position:fixed;inset:0;z-index:95;display:flex;justify-content:center;align-items:flex-start;padding:10vh 16px}
  .bg{position:absolute;inset:0;background:rgba(10,10,12,.5);backdrop-filter:blur(6px);animation:f 300ms var(--soft)}
  .box{position:relative;width:min(720px,100%);background:var(--paper);border-radius:24px;padding:14px;box-shadow:0 40px 100px rgba(0,0,0,.35);animation:d 520ms var(--soft)}
  @keyframes f{from{opacity:0}} @keyframes d{from{opacity:0;transform:translateY(-24px) scale(.98)}}
  ul{list-style:none;margin:10px 0 0;padding:0;max-height:60vh;overflow:auto}
  a{display:grid;grid-template-columns:52px 1fr auto;gap:14px;align-items:center;padding:8px;border-radius:14px}
  a:hover{background:var(--mist)}
  img{width:52px;height:52px;border-radius:10px;object-fit:cover;background:var(--mist)}
  .t{display:flex;flex-direction:column;font-size:15px}
  small{color:var(--muted);font-size:12px}
  .pr{font-size:14px;color:var(--muted);white-space:nowrap}
  .none{padding:20px;color:var(--muted)}
</style>
