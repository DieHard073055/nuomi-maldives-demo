<script lang="ts">
  import { STORES } from '../lib/data';
  import { reveal } from '../lib/motion';
  import LoopVideo from '../components/LoopVideo.svelte';
  import IslandMap from '../components/IslandMap.svelte';
</script>
<div use:reveal>
<section class="hero dark">
  <LoopVideo name="showroom" cls="bgv" alt="Inside a NUOMI showroom kitchen" />
  <div class="shade"></div>
  <div class="wrap copy"><p class="eyebrow">Showrooms</p><h1>Walk in. <span class="serif">Pull every drawer.</span></h1><p class="lead">Two showrooms in Greater Malé. No appointment needed.</p></div>
</section>
<section class="wrap sg">
  <div class="cards">
    {#each STORES as s}
      <article class="panel rv">
        <h2>{s.name.replace(' showroom', '')}</h2>
        <p>{s.addr}</p>
        <p class="mono">{s.phone}</p>
        <dl>{#each s.hours as [d, h]}<dt>{d}</dt><dd class="mono">{h}</dd>{/each}</dl>
        <span class="ph">opening hours are placeholders</span>
        <div class="acts"><a class="btn sm" href={'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(s.addr + ', Maldives')} target="_blank" rel="noopener">Directions</a><a class="btn sm ghost" href={'#shop'}>Browse before you visit</a></div>
      </article>
    {/each}
  </div>
  <div class="rv"><IslandMap /><p class="hint">Pins are approximate. <span class="ph">exact pin locations to confirm</span></p></div>
</section>
</div>
<style>
  .hero{position:relative;height:72vh;min-height:480px;margin-top:-68px;overflow:hidden;display:flex;align-items:flex-end}
  .hero :global(.bgv){position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
  .shade{position:absolute;inset:0;background:linear-gradient(0deg,rgba(12,12,13,.85),rgba(12,12,13,.15) 60%,rgba(12,12,13,.5))}
  .copy{position:relative;padding-bottom:64px;display:flex;flex-direction:column;gap:16px;width:100%}
  .sg{display:grid;grid-template-columns:1fr 1fr;gap:28px;padding-block:72px 120px;align-items:start}
  .cards{display:flex;flex-direction:column;gap:16px}
  article{display:flex;flex-direction:column;gap:8px}
  article h2{font-size:36px;margin-bottom:6px}
  dl{display:grid;grid-template-columns:auto 1fr;gap:4px 18px;margin:10px 0 4px;font-size:14.5px}
  dt{color:var(--muted)}
  .acts{display:flex;gap:10px;margin-top:12px;flex-wrap:wrap}
  .hint{font-size:13px;color:var(--muted);margin-top:10px;display:flex;gap:8px;align-items:center;flex-wrap:wrap}
  @media(max-width:900px){.sg{grid-template-columns:1fr}}
</style>
