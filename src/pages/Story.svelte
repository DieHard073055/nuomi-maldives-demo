<script lang="ts">
  import { reveal } from '../lib/motion';
  import LoopVideo from '../components/LoopVideo.svelte';
</script>
<div use:reveal>
<section class="hero dark">
  <LoopVideo name="story1" cls="bgv" alt="The NUOMI factory and showroom" />
  <div class="shade"></div>
  <div class="wrap copy"><p class="eyebrow">Our story</p><h1>A home's taste is built <span class="serif">in its details.</span></h1></div>
</section>
<section class="wrap band stats">
  <div class="rv"><span class="n">2005</span><p>NUOMI began making kitchen and wardrobe hardware.</p></div>
  <div class="rv"><span class="n">143,000 m²</span><p>of factory floor where every slide and basket is made.</p></div>
  <div class="rv"><span class="n">80,000</span><p>open-and-close cycles: the European SGS test NUOMI guide rails pass.</p></div>
  <p class="ph rv" style="grid-column:1/-1;justify-self:start">figures from NUOMI's brand film and product pages, to confirm with NUOMI China</p>
</section>
<section class="dark band duo">
  <div class="wrap dg">
    <div class="rv"><h2>Made to be <span class="serif">touched</span> every day.</h2><p class="lead" style="margin-top:16px">NUOMI Maldives brings the full range to Malé: the same model codes, finishes and soft-close mechanisms sold in NUOMI showrooms in China, chosen for compact island homes and humid sea air.</p><a class="btn light" href="#showrooms" style="margin-top:24px">Visit a showroom</a></div>
    <div class="v rv"><LoopVideo name="story3" alt="A hand opens a drawer of pots, a copper handle detail" /></div>
  </div>
</section>
</div>
<style>
  .hero{position:relative;height:80vh;min-height:520px;margin-top:-68px;overflow:hidden;display:flex;align-items:flex-end}
  .hero :global(.bgv){position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
  .shade{position:absolute;inset:0;background:linear-gradient(0deg,rgba(12,12,13,.85),rgba(12,12,13,.1) 60%,rgba(12,12,13,.5))}
  .copy{position:relative;padding-bottom:72px;width:100%}
  .copy h1{max-width:14ch}
  .stats{display:grid;grid-template-columns:repeat(3,1fr);gap:40px}
  .n{font-size:clamp(44px,6vw,88px);font-weight:200;letter-spacing:-.03em;display:block}
  .stats p{color:var(--muted);max-width:30ch}
  @media(max-width:800px){.stats{grid-template-columns:1fr}}
  .dg{display:grid;grid-template-columns:1fr 1.2fr;gap:60px;align-items:center}
  .v{border-radius:24px;overflow:hidden;aspect-ratio:16/10}
  .v :global(video){width:100%;height:100%;object-fit:cover}
  @media(max-width:900px){.dg{grid-template-columns:1fr}}
</style>
