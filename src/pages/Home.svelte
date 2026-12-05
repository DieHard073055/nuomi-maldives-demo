<script lang="ts">
  import { onMount } from 'svelte';
  import { DEPTS, SERIES, byHandle, featured, img, products, STORES } from '../lib/data';
  import { fit, go } from '../lib/state.svelte';
  import { gsap, ScrollTrigger, reveal, setIn, reduced } from '../lib/motion';
  import LoopVideo from '../components/LoopVideo.svelte';
  import ProductCard from '../components/ProductCard.svelte';

  let hero: HTMLElement, frame: HTMLElement, h1: HTMLElement, light: HTMLElement;
  const count = (d: string) => products.filter((p) => p.dept === d).length;
  onMount(() => {
    setIn(h1, 0.35);
    if (reduced()) return;
    gsap.from('.hero .sub, .hero .ctas, .hero .scrollcue', { opacity: 0, y: 24, duration: 1.2, ease: 'expo.out', delay: 1.1, stagger: 0.1 });
    const ctx = gsap.context(() => {
      gsap.to(frame, { clipPath: 'inset(7% 5% 9% 5% round 28px)', ease: 'none', scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom top', scrub: true } });
      gsap.to('.hero .copy', { yPercent: -30, opacity: 0, ease: 'none', scrollTrigger: { trigger: hero, start: 'top top', end: '70% top', scrub: true } });
      gsap.utils.toArray<HTMLElement>('.par').forEach((el) => gsap.fromTo(el, { yPercent: -8 }, { yPercent: 8, ease: 'none', scrollTrigger: { trigger: el.parentElement, start: 'top bottom', end: 'bottom top', scrub: true } }));
    }, hero.parentElement!);
    return () => ctx.revert();
  });
  function moveLight(e: PointerEvent) {
    const r = (e.currentTarget as HTMLElement).getBoundingClientRect();
    light.style.setProperty('--x', e.clientX - r.left + 'px'); light.style.setProperty('--y', e.clientY - r.top + 'px');
  }
  function sweep(e: PointerEvent) {
    const el = e.currentTarget as HTMLElement, r = el.getBoundingClientRect();
    el.style.setProperty('--a', Math.atan2(e.clientY - r.top - r.height / 2, e.clientX - r.left - r.width / 2) + 'rad');
  }
  const story = ['encanto-pantry-roll-out', 'ralphie-series-soft-closing-decorations-shelf-high-class-grey', 'kitchen-shelf-with-lighting'].map((h) => byHandle.get(h)!);
  const wardrobe = ['violet-pro-soft-closing-trouser-rack', 'ralphie-series-rotating-mirror', 'soft-closing-rattan-basket'].map((h) => byHandle.get(h)!);
</script>

<div use:reveal>
<section class="hero dark" bind:this={hero} onpointermove={moveLight}>
  <div class="frame" bind:this={frame}>
    <LoopVideo name="hero" cls="bgv" alt="Copper light sweeps across a NUOMI EFFIE wardrobe tray" />
    <div class="shade"></div>
    <div class="glowlayer" bind:this={light}></div>
  </div>
  <div class="copy wrap">
    <h1 bind:this={h1}>Everything closes <span class="serif">softly.</span></h1>
    <p class="sub lead">NUOMI kitchen, wardrobe and cabinet hardware, in the Maldives. Showrooms in Malé and Hulhumalé, delivered to your door.</p>
    <div class="ctas"><a class="btn light" href="#shop-kitchen">Shop the kitchen</a><a class="btn ghost" href="#fit">Find what fits my cabinet</a></div>
  </div>
  <span class="scrollcue mono">Scroll</span>
</section>

<section class="wrap band depts">
  <div class="head rv"><p class="eyebrow">Shop by room</p><h2>Five rooms, <span class="serif">one</span> standard of motion.</h2></div>
  <div class="dgrid">
    {#each DEPTS as d, i}
      {@const p = byHandle.get(d.img)}
      <a class="dept rv" class:wide={i === 0} href={'#shop-' + d.id}>
        <div class="dimg">{#if p}<img src={img(p, d.id === 'kitchen' ? 0 : 0)} alt="" loading="lazy" />{/if}</div>
        <div class="dtxt"><h3>{d.name}</h3><p>{d.line}</p><span class="mono">{count(d.id)} products →</span></div>
      </a>
    {/each}
  </div>
</section>

<section class="fitband">
  <div class="wrap fitin rv">
    <div>
      <p class="eyebrow">Fit Finder</p>
      <h2>Tell us your cabinet. <span class="serif">We'll do the maths.</span></h2>
      <p class="lead" style="margin-top:18px">Most NUOMI baskets are sized to the cabinet: 450, 600, 700, 800 or 900 mm. Pick yours once and every product shows whether it fits.</p>
    </div>
    <div class="ruler">
      <svg viewBox="0 0 600 120" aria-hidden="true">
        <line x1="20" y1="60" x2={20 + (fit.w || 600) * 0.6} y2="60" stroke="#17181A" stroke-width="1.2" class="dimline" />
        <line x1="20" y1="45" x2="20" y2="75" stroke="#17181A" /><line x1={20 + (fit.w || 600) * 0.6} y1="45" x2={20 + (fit.w || 600) * 0.6} y2="75" stroke="#17181A" class="dimline" />
        <text x={20 + (fit.w || 600) * 0.3} y="44" text-anchor="middle" class="mono" font-size="16">{fit.w || 600} mm</text>
      </svg>
      <div class="chips">
        {#each [450, 600, 700, 800, 900] as w}<button class="chip" class:on={fit.w === w} onclick={() => (fit.w = w)}>{w} mm</button>{/each}
      </div>
      <button class="btn" onclick={() => go('fit')}>{fit.w ? `See everything for ${fit.w} mm` : 'Open the Fit Finder'}</button>
    </div>
  </div>
</section>

<section class="wrap band">
  <div class="head rv"><p class="eyebrow">Finishes</p><h2>Choose a series by how it <span class="serif">feels.</span></h2></div>
  <div class="swatches">
    {#each SERIES as s}
      <a class="sw rv" href={'#series-' + s.id.toLowerCase().replace(/ /g, '-')} onpointermove={sweep}>
        <span class="disc" style={'background:' + s.tone}></span>
        <span class="sn">{s.id}</span><span class="sd">{s.note}</span>
      </a>
    {/each}
  </div>
</section>

<section class="wrap band" style="padding-top:0">
  <div class="head rv row"><div><p class="eyebrow">Most chosen</p><h2>The pieces Malé kitchens are built around.</h2></div><a class="btn ghost sm" href="#shop">Shop all {products.length}</a></div>
  <div class="grid">{#each featured as p (p.h)}<ProductCard {p} />{/each}</div>
</section>

<section class="film dark">
  <div class="fv par"><LoopVideo name="story2" alt="A pantry pull-out, a stemware rack and a lit walk-in closet" /></div>
  <div class="fshade"></div>
  <div class="wrap fcopy rv">
    <p class="eyebrow">Living with NUOMI</p>
    <h2>Small rooms, <span class="serif">reclaimed.</span></h2>
    <p class="lead">Every drawer opens all the way and closes on its own. In a 2.4 m Malé kitchen that is the difference between a cupboard and a pantry.</p>
    <div class="chips" style="margin-top:22px">{#each story as p}<a class="chip" href={'#p-' + p.h}>Shop {p.t} →</a>{/each}</div>
  </div>
</section>

<section class="wrap band wardrobe">
  <div class="wv rv"><LoopVideo name="wardrobe" alt="Cream wardrobe drawers pulling out, a lit jewellery tray" /></div>
  <div class="wc rv">
    <p class="eyebrow">Wardrobe</p>
    <h2>Lit from within, <span class="serif">quiet</span> to the touch.</h2>
    <p class="lead">Violet and Ralphie fittings turn a standard wardrobe into a dressing room: rising hangers, rotating mirrors and trouser racks that slide out and settle.</p>
    <div class="mini">{#each wardrobe as p}<ProductCard {p} />{/each}</div>
  </div>
</section>

<section class="dark visit">
  <div class="vv"><LoopVideo name="showroom" alt="A NUOMI showroom kitchen with warm under-shelf light" /></div>
  <div class="wrap vgrid">
    <div class="rv"><p class="eyebrow">Walk in</p><h2>Open the drawers <span class="serif">yourself.</span></h2><p class="lead" style="margin-top:16px">Two showrooms, no appointment needed.</p></div>
    {#each STORES as s}
      <a class="store rv" href="#showrooms"><h3>{s.name}</h3><p>{s.addr}</p><p class="mono">{s.phone}</p><p class="hrs">{s.hours[0][0]} {s.hours[0][1]} <span class="ph">hours placeholder</span></p></a>
    {/each}
  </div>
</section>

<section class="wrap band trust">
  {#each [
    ['Drop a pin, we deliver', 'Malé, Hulhumalé and Villimalé by map pin. Other islands and resorts by boat, confirmed by our team.', true],
    ['Pay by card or transfer', 'Cards and BML MobilePay through BML Connect, or a BML bank transfer with slip upload.', false],
    ['Trade accounts', 'Carpenters and contractors log in for trade prices and paste model codes to order.', false],
    ['Real NUOMI', 'Official NUOMI hardware, with the same model codes as the factory.', false],
  ] as [t, d, ph]}
    <div class="rv"><h3>{t}</h3><p>{d}</p>{#if ph}<span class="ph" style="margin-top:10px">delivery fees TBD</span>{/if}</div>
  {/each}
</section>
</div>

<style>
  .hero{position:relative;height:calc(100svh - 34px);min-height:600px;overflow:hidden;margin-top:-68px;background:#0c0c0d}
  .frame{position:absolute;inset:0;clip-path:inset(0 0 0 0 round 0px);will-change:clip-path}
  .frame :global(.bgv){position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform:scale(1.25);transform-origin:100% 100%}
  .shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,10,12,.55) 0%,rgba(10,10,12,.05) 35%,rgba(10,10,12,.2) 60%,rgba(10,10,12,.85) 100%)}
  .glowlayer{position:absolute;inset:0;background:radial-gradient(380px circle at var(--x,70%) var(--y,40%),rgba(255,190,120,.16),transparent 60%);mix-blend-mode:screen;pointer-events:none}
  .copy{position:absolute;left:0;right:0;bottom:clamp(48px,9vh,110px);display:flex;flex-direction:column;gap:22px}
  .copy h1{max-width:12ch;font-weight:300}
  .copy .lead{color:#d7d4cc;max-width:46ch}
  .ctas{display:flex;gap:12px;flex-wrap:wrap}
  @media(max-width:700px){.copy{bottom:96px}.scrollcue{display:none}.hero{min-height:640px}}
  .scrollcue{position:absolute;right:var(--pad);bottom:28px;font-size:11px;letter-spacing:.2em;color:#a7a9ad;writing-mode:vertical-rl}
  .head{margin-bottom:clamp(28px,4vw,56px);max-width:900px}
  .head.row{display:flex;justify-content:space-between;align-items:flex-end;gap:20px;max-width:none;flex-wrap:wrap}
  .dgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
  .dept{position:relative;border-radius:22px;overflow:hidden;background:var(--mist);min-height:340px;display:flex;flex-direction:column;justify-content:flex-end}
  .dept.wide{grid-row:span 2;grid-column:span 2;min-height:560px}
  .dimg{position:absolute;inset:0}
  .dimg img{width:100%;height:100%;object-fit:cover;transition:transform 900ms var(--soft)}
  .dept:hover img{transform:scale(1.05)}
  .dtxt{position:relative;padding:22px;background:linear-gradient(0deg,rgba(246,245,242,.96),rgba(246,245,242,.85) 70%,transparent);display:flex;flex-direction:column;gap:6px}
  .dtxt p{font-size:14px;color:var(--muted)}
  .dtxt .mono{font-size:12px;margin-top:4px}
  @media(max-width:900px){.dgrid{grid-template-columns:1fr 1fr}.dept.wide{grid-column:1/-1;grid-row:auto;min-height:420px}.dept{min-height:280px}}
  .fitband{background:var(--mist);padding-block:clamp(56px,7vw,110px)}
  .fitin{display:grid;grid-template-columns:1.1fr 1fr;gap:clamp(28px,5vw,80px);align-items:center}
  .ruler{display:flex;flex-direction:column;gap:22px;background:var(--paper);border-radius:24px;padding:28px}
  .ruler svg{width:100%;height:auto}
  .dimline{transition:all 700ms var(--soft)}
  @media(max-width:860px){.fitin{grid-template-columns:1fr}}
  .swatches{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:16px}
  .sw{display:flex;flex-direction:column;gap:6px;align-items:flex-start}
  .disc{width:100%;aspect-ratio:1;border-radius:50%;position:relative;overflow:hidden;box-shadow:inset 0 0 0 1px rgba(0,0,0,.1),0 18px 30px -18px rgba(0,0,0,.5);transition:transform 700ms var(--soft);margin-bottom:10px}
  .disc::after{content:"";position:absolute;inset:-20%;background:conic-gradient(from var(--a,0rad),transparent 0 20%,rgba(255,255,255,.55) 25%,transparent 32% 70%,rgba(255,255,255,.25) 75%,transparent 80%);transition:background 300ms}
  .sw:hover .disc{transform:translateY(-6px) scale(1.02)}
  .sn{font-size:16px}
  .sd{font-size:13px;color:var(--muted)}
  @media(max-width:860px){.swatches{grid-template-columns:repeat(3,1fr)}}
  .film{position:relative;min-height:88vh;overflow:hidden;display:flex;align-items:flex-end}
  .fv{position:absolute;inset:-8% 0}
  .fv :global(video){width:100%;height:100%;object-fit:cover}
  .fshade{position:absolute;inset:0;background:linear-gradient(90deg,rgba(12,12,13,.85),rgba(12,12,13,.2) 65%),linear-gradient(0deg,rgba(12,12,13,.7),transparent 40%)}
  .fcopy{position:relative;padding-block:96px;display:flex;flex-direction:column;gap:16px;max-width:var(--max)}
  .fcopy h2,.fcopy .lead{max-width:16ch}
  .fcopy .lead{max-width:48ch}
  .film .chip{border-color:rgba(255,255,255,.3);color:#f1efe9;backdrop-filter:blur(6px);background:rgba(0,0,0,.2)}
  .wardrobe{display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,5vw,80px);align-items:center}
  .wv{border-radius:28px;overflow:hidden;aspect-ratio:4/5}
  .wv :global(video){width:100%;height:100%;object-fit:cover}
  .wc{display:flex;flex-direction:column;gap:18px}
  .mini{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:12px}
  .mini :global(.wchips){display:none}
  @media(max-width:860px){.wardrobe{grid-template-columns:1fr}.wv{aspect-ratio:16/11}}
  .visit{position:relative;overflow:hidden}
  .vv{position:absolute;inset:0;opacity:.32}
  .vv :global(video){width:100%;height:100%;object-fit:cover}
  .vgrid{position:relative;display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:20px;padding-block:clamp(80px,10vw,150px);align-items:end}
  .store{background:rgba(23,24,26,.72);backdrop-filter:blur(14px);border:1px solid rgba(255,255,255,.1);border-radius:22px;padding:24px;display:flex;flex-direction:column;gap:6px;font-size:14.5px;transition:transform 420ms var(--soft),border-color 420ms}
  .store:hover{transform:translateY(-4px);border-color:rgba(255,215,161,.5)}
  .store h3{margin-bottom:6px}
  .hrs{color:#a7a9ad;margin-top:8px;display:flex;flex-wrap:wrap;gap:8px;align-items:center}
  @media(max-width:900px){.vgrid{grid-template-columns:1fr}}
  .trust{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:28px;border-top:1px solid var(--line)}
  .trust div{display:flex;flex-direction:column;gap:8px}
  .trust p{color:var(--muted);font-size:15px}
  @media(max-width:860px){.trust{grid-template-columns:1fr 1fr}}
</style>
