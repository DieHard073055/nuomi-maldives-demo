<script lang="ts">
  import { onMount } from 'svelte';
  import { byHandle, products, img, mvr, usd, deptName, CLIPS, TRADE_DISCOUNT } from '../lib/data';
  import { add, fit, trade, go, toast, cart } from '../lib/state.svelte';
  import { gsap, reveal, reduced } from '../lib/motion';
  import ProductCard from '../components/ProductCard.svelte';
  import LoopVideo from '../components/LoopVideo.svelte';
  let { handle }: { handle: string } = $props();
  const p = byHandle.get(handle);
  let vi = $state(0); let qty = $state(1); let gi = $state(0);
  if (p) {
    const pref = fit.w ? p.v.findIndex((v) => v.w === fit.w) : -1;
    vi = pref >= 0 ? pref : Math.max(0, p.v.findIndex((v) => v.avail));
  }
  const v = $derived(p?.v[vi]);
  const price = $derived(v ? (trade.on ? Math.round(v.price * (1 - TRADE_DISCOUNT)) : v.price) : 0);
  const finishes = $derived(p ? [...new Set(p.v.map((x) => x.finish).filter(Boolean))] : []);
  // Spec drawing
  const dim = $derived.by(() => {
    if (!p || !p.dims.length) return null;
    if (v?.w) { const m = p.dims.find((d) => Math.abs(d.w - v.w!) < 140 && d.w <= v.w!); if (m) return m; }
    return p.dims[Math.min(vi, p.dims.length - 1)];
  });
  const anim = $state({ w: 0, h: 0, d: 0, price: 0 });
  $effect(() => {
    const t = { w: dim?.w ?? 0, h: dim?.h ?? 0, d: dim?.d ?? 0, price };
    if (reduced() || !anim.price) Object.assign(anim, t);
    else gsap.to(anim, { ...t, duration: 0.8, ease: 'expo.out', overwrite: true });
  });
  const S = $derived(dim ? Math.min(290 / (dim.w + dim.d * 0.5), 140 / (dim.h + dim.d * 0.3)) : 0);
  let buy: HTMLElement; let sticky = $state(false);
  onMount(() => {
    if (!buy) return;
    const io = new IntersectionObserver(([e]) => (sticky = !e.isIntersecting && e.boundingClientRect.top < 0));
    io.observe(buy); return () => io.disconnect();
  });
  function addIt(now = false) {
    if (!p || !v) return;
    add(p.h, v.code, qty, !now);
    if (now) go('checkout'); else toast(`Added ${qty} × ${p.t}`);
  }
  const related = p ? products.filter((x) => x.h !== p.h && (x.type === p.type || (p.series && x.series === p.series))).slice(0, 4) : [];
  const fitMsg = $derived.by(() => {
    if (!fit.w || !v?.w) return null;
    if (v.w === fit.w) return { ok: true, t: `Fits your ${fit.w} mm cabinet` };
    return { ok: false, t: v.w > fit.w ? `Needs a ${v.w} mm cabinet, yours is ${fit.w} mm` : `Made for ${v.w} mm, yours is ${fit.w} mm` };
  });
</script>

{#if !p}
  <div class="wrap band"><h2>We couldn't find that product.</h2><a class="btn" style="margin-top:24px" href="#shop">Back to the shop</a></div>
{:else}
<div use:reveal>
<section class="wrap pg">
  <div class="gal">
    <div class="main">
      {#each p.img as src, i}<img src={'media/' + src} alt={p.t + ' view ' + (i + 1)} class:on={i === gi} loading={i ? 'lazy' : 'eager'} />{/each}
      {#if !p.img.length}<div class="noimg mono">Photo coming</div>{/if}
      {#if p.imgFrom[gi] === 'maldives'}<span class="ph imgph">shop photo, re-shoot planned</span>{/if}
    </div>
    {#if p.img.length > 1}
      <div class="thumbs">{#each p.img as src, i}<button class:on={i === gi} onclick={() => (gi = i)} aria-label={'Image ' + (i + 1)}><img src={'media/' + src} alt="" /></button>{/each}</div>
    {/if}
  </div>

  <div class="info">
    <nav class="crumbs mono"><a href="#shop">Shop</a> / <a href={'#shop-' + p.dept}>{deptName(p.dept)}</a> / {p.type}</nav>
    {#if p.series}<a class="series" href={'#series-' + p.series.toLowerCase().replace(/ /g, '-')}>{p.series} series</a>{/if}
    <h1 class="t">{p.t}</h1>
    {#if p.lead}<p class="lead">{p.lead}</p>{/if}

    <div class="price">
      <span class="big">{mvr(anim.price)}</span><span class="usd">{usd(anim.price)}</span>
      {#if trade.on}<span class="tr">Trade price · list {mvr(v?.price ?? 0)}</span>{/if}
    </div>
    <p class="mono code">Model {v?.code}{v?.w ? ' · ' + v.w + ' mm cabinet' : ''}{v?.finish ? ' · ' + v.finish : ''}</p>

    {#if p.v.length > 1}
      <div class="opt">
        <span class="lbl">{p.v.some((x) => x.w) ? 'Cabinet width' : finishes.length ? 'Finish and size' : 'Model'}</span>
        <div class="chips" role="radiogroup">
          {#each p.v as x, i}
            <button class="chip" class:on={i === vi} role="radio" aria-checked={i === vi} onclick={() => (vi = i)} class:na={!x.avail}>
              {x.w ? x.w + ' mm' : x.code}{x.finish ? ' · ' + x.finish : ''}{!x.avail ? ' · order in' : ''}
            </button>
          {/each}
        </div>
      </div>
    {/if}
    {#if fitMsg}<p class="fit" class:bad={!fitMsg.ok}>{fitMsg.ok ? '✓' : '!'} {fitMsg.t}</p>{/if}

    <div class="buy" bind:this={buy}>
      <div class="qty"><button onclick={() => qty > 1 && qty--} aria-label="Less">−</button><span class="mono">{qty}</span><button onclick={() => qty++} aria-label="More">+</button></div>
      <button class="btn ghost" onclick={() => addIt(false)} disabled={!v?.price}>Add to cart</button>
      <button class="btn" onclick={() => addIt(true)} disabled={!v?.price}>Buy now</button>
    </div>
    {#if v && !v.avail}<p class="note">This size is not in stock right now. Order it in and we'll confirm the lead time by phone. <span class="ph">lead times TBD</span></p>{/if}
    <ul class="perks"><li>Delivered in Malé, Hulhumalé and Villimalé: drop a pin at checkout</li><li>See it working at our Malé and Hulhumalé showrooms</li><li>Pay by card (BML Connect) or BML transfer</li></ul>

    {#if dim}
      <figure class="draw">
        <svg viewBox="0 0 420 260" aria-label={`Drawing: ${dim.w} wide, ${dim.d} deep, ${dim.h} high, in millimetres`}>
          <g transform="translate(60,40)">
            <rect x="0" y={150 - anim.h * S} width={anim.w * S} height={anim.h * S} fill="#E9ECEC" stroke="#17181A" stroke-width="1.2" />
            <path d={`M0 ${150 - anim.h * S} l${anim.d * S * 0.5} ${-anim.d * S * 0.3} h${anim.w * S} v${anim.h * S} l${-anim.d * S * 0.5} ${anim.d * S * 0.3}`} fill="#F6F5F2" stroke="#17181A" stroke-width="1.2" />
            <line x1={anim.w * S} y1={150 - anim.h * S} x2={anim.w * S + anim.d * S * 0.5} y2={150 - anim.h * S - anim.d * S * 0.3} stroke="#17181A" stroke-width="1.2" />
            <g stroke="#0F7D82" class="mono" fill="#0F7D82" font-size="12">
              <line x1="0" y1="175" x2={anim.w * S} y2="175" /><line x1="0" y1="168" x2="0" y2="182" /><line x1={anim.w * S} y1="168" x2={anim.w * S} y2="182" />
              <text x={anim.w * S / 2} y="196" text-anchor="middle" stroke="none">W {Math.round(anim.w)}</text>
              <line x1="-18" y1="150" x2="-18" y2={150 - anim.h * S} /><text x="-24" y={150 - anim.h * S / 2} text-anchor="end" stroke="none">H {Math.round(anim.h)}</text>
              <text x={anim.w * S + anim.d * S * 0.25 + 8} y={150 - anim.h * S - anim.d * S * 0.15 - 6} stroke="none">D {Math.round(anim.d)}</text>
            </g>
          </g>
        </svg>
        <figcaption class="mono">Outer size in mm · {dim.w} × {dim.d} × {dim.h}</figcaption>
      </figure>
    {/if}
    {#if p.pts.length}
      <details open class="feat"><summary>Details</summary><ul>{#each p.pts as t}<li>{t}</li>{/each}</ul></details>
    {/if}
  </div>
</section>

{#if CLIPS[p.h]}
<section class="clip dark">
  <div class="wrap cg">
    <div class="rv"><p class="eyebrow">See it move</p><h2>Opens all the way. <span class="serif">Closes on its own.</span></h2><p class="lead" style="margin-top:14px">Film from NUOMI showing this range in use.</p></div>
    <div class="cv rv"><LoopVideo name={CLIPS[p.h]} alt="NUOMI product film" /></div>
  </div>
</section>
{/if}

{#if related.length}
<section class="wrap band"><h2 class="rv" style="margin-bottom:36px">Goes well with</h2><div class="grid">{#each related as r (r.h)}<ProductCard p={r} />{/each}</div></section>
{/if}
</div>

<div class="sticky" class:show={sticky} aria-hidden={!sticky}>
  <div class="wrap sb">
    <img src={img(p)} alt="" />
    <div class="st"><strong>{p.t}</strong><span class="mono">{v?.code}{v?.w ? ' · ' + v.w + ' mm' : ''}</span></div>
    <span class="sp">{mvr(price)}</span>
    <button class="btn sm glow" onclick={() => addIt(true)}>Buy now</button>
  </div>
</div>
{/if}

<style>
  .pg{display:grid;grid-template-columns:1.15fr 1fr;gap:clamp(24px,5vw,80px);padding-block:clamp(28px,4vw,56px) 80px;align-items:start}
  .gal{position:sticky;top:90px;display:flex;flex-direction:column;gap:12px}
  .main{position:relative;aspect-ratio:1;background:var(--mist);border-radius:28px;overflow:hidden;view-transition-name:pimg}
  .main img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transform:scale(1.03);transition:opacity 700ms var(--soft),transform 900ms var(--soft)}
  .main img.on{opacity:1;transform:none}
  .noimg{position:absolute;inset:0;display:grid;place-items:center;color:var(--muted)}
  .imgph{position:absolute;left:14px;bottom:14px}
  .thumbs{display:flex;gap:8px}
  .thumbs button{width:72px;height:72px;border-radius:14px;overflow:hidden;background:var(--mist);opacity:.55;transition:opacity 220ms;box-shadow:inset 0 0 0 1px transparent}
  .thumbs button.on{opacity:1;box-shadow:0 0 0 2px var(--graphite)}
  .thumbs img{width:100%;height:100%;object-fit:cover}
  .info{display:flex;flex-direction:column;gap:18px}
  .crumbs{color:var(--muted);font-size:12px}
  .series{font-size:14px;color:var(--champ);font-weight:500}
  .t{font-size:clamp(34px,4vw,56px)}
  .price{display:flex;align-items:baseline;gap:14px;flex-wrap:wrap}
  .big{font-size:34px;font-weight:300;font-variant-numeric:tabular-nums;letter-spacing:-.01em}
  .usd{color:var(--muted)}
  .tr{font-size:13px;color:var(--lagoon)}
  .code{color:var(--muted);font-size:13px;margin-top:-10px}
  .opt{display:flex;flex-direction:column;gap:10px}
  .lbl{font-size:14px;color:var(--muted)}
  .chip.na{opacity:.6}
  .fit{font-size:14.5px;color:var(--lagoon);font-weight:500}
  .fit.bad{color:var(--red)}
  .buy{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
  .buy .btn{flex:1;min-width:140px}
  .qty{display:flex;align-items:center;gap:14px;height:52px;padding:0 8px;border:1px solid var(--line);border-radius:999px}
  .qty button{width:36px;height:36px;border-radius:50%;font-size:18px}
  .qty button:hover{background:var(--mist)}
  .note{font-size:14px;color:var(--muted)}
  .perks{list-style:none;padding:16px 0 0;margin:0;border-top:1px solid var(--line);display:flex;flex-direction:column;gap:8px;font-size:14px;color:var(--muted)}
  .perks li::before{content:"—  ";color:var(--champ)}
  .draw{margin:0;background:#fff;border-radius:22px;padding:18px;border:1px solid #ebebea}
  .draw svg{width:100%;height:auto}
  .draw figcaption{font-size:12px;color:var(--muted);margin-top:6px}
  .feat summary{cursor:pointer;font-size:18px;padding-block:10px;border-top:1px solid var(--line)}
  .feat ul{margin:6px 0 0;padding-left:18px;display:flex;flex-direction:column;gap:8px;color:#3d4044;font-size:15px}
  @media(max-width:900px){.pg{grid-template-columns:1fr}.gal{position:static}}
  .clip{padding-block:clamp(64px,8vw,120px)}
  .cg{display:grid;grid-template-columns:1fr 1.4fr;gap:clamp(24px,5vw,80px);align-items:center}
  .cv{border-radius:24px;overflow:hidden;aspect-ratio:16/9}
  .cv :global(video){width:100%;height:100%;object-fit:cover}
  @media(max-width:900px){.cg{grid-template-columns:1fr}}
  .sticky{position:fixed;left:0;right:0;bottom:0;z-index:65;background:rgba(246,245,242,.94);backdrop-filter:blur(14px);border-top:1px solid var(--line);transform:translateY(110%);transition:transform 520ms var(--soft)}
  .sticky.show{transform:none}
  .sb{display:flex;align-items:center;gap:14px;height:76px}
  .sb img{width:52px;height:52px;border-radius:10px;object-fit:cover;background:var(--mist)}
  .st{display:flex;flex-direction:column;font-size:14px;flex:1;overflow:hidden}
  .st strong{font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .st .mono{color:var(--muted);font-size:12px}
  .sp{white-space:nowrap}
  @media(max-width:700px){.sticky{bottom:76px;left:10px;right:10px;border-radius:18px;border:1px solid var(--line)}.sb{height:64px}.sp{display:none}}
</style>
