<script lang="ts">
  import { tick } from 'svelte';
  import { products, img, mvr, usd, type Product, type Variant } from '../lib/data';
  import { fit, add, unit, toast } from '../lib/state.svelte';
  import { gsap, reveal, reduced } from '../lib/motion';
  const W = [300, 400, 450, 600, 700, 800, 900];
  const matches = $derived.by(() => {
    if (!fit.w) return [] as { p: Product; v: Variant; deep: number }[];
    const out: { p: Product; v: Variant; deep: number }[] = [];
    for (const p of products) {
      const v = p.v.find((x) => x.w === fit.w); if (!v) continue;
      const dim = p.dims.find((d) => Math.abs(d.w - fit.w) < 140) ?? p.dims[0];
      out.push({ p, v, deep: fit.d && dim ? dim.d - fit.d : 0 });
    }
    return out;
  });
  const near = $derived(fit.w ? products.filter((p) => p.v.some((v) => v.w) && !p.v.some((v) => v.w === fit.w)).slice(0, 6) : []);
  let res: HTMLElement;
  async function setW(w: number) {
    fit.w = w; await tick();
    if (!reduced() && res) gsap.fromTo(res.querySelectorAll('.m'), { y: 30, opacity: 0 }, { y: 0, opacity: 1, duration: 0.8, ease: 'expo.out', stagger: 0.04 });
  }

  // Kitchen Builder
  type Cab = { w: number; type: string; pick: number };
  const KINDS = ['Pull-out baskets', 'Pantry roll-outs', 'Lifters'];
  let cabs = $state<Cab[]>([{ w: 450, type: 'Pantry roll-outs', pick: 0 }, { w: 600, type: 'Pull-out baskets', pick: 0 }, { w: 800, type: 'Pull-out baskets', pick: 0 }, { w: 900, type: 'Lifters', pick: 0 }]);
  const opts = (c: Cab) => products.flatMap((p) => p.type === c.type ? p.v.filter((v) => v.w === c.w && v.price > 0).map((v) => ({ p, v })) : []);
  const chosen = $derived(cabs.map((c) => { const o = opts(c); return o.length ? o[c.pick % o.length] : null; }));
  const total = $derived(chosen.reduce((s, x) => s + (x ? unit(x.v) : 0), 0));
  const run = $derived(cabs.reduce((s, c) => s + c.w, 0));
  const shown = $state({ t: 0 });
  $effect(() => { const t = total; reduced() ? (shown.t = t) : gsap.to(shown, { t, duration: 0.9, ease: 'expo.out', overwrite: true }); });
  let elev: HTMLElement;
  async function addCab() { cabs.push({ w: 600, type: 'Pull-out baskets', pick: 0 }); await tick(); drop(cabs.length - 1); }
  function drop(i: number) { if (reduced() || !elev) return; const el = elev.querySelectorAll('.bk')[i]; if (el) gsap.fromTo(el, { y: -60, opacity: 0 }, { y: 0, opacity: 1, duration: 0.9, ease: 'expo.out' }); }
  function addSet() { let n = 0; for (const x of chosen) if (x) { add(x.p.h, x.v.code, 1, false); n++; } toast(`Added a ${n}-piece set to your cart`); }
</script>

<div use:reveal>
<section class="wrap top">
  <p class="eyebrow rv">Fit Finder</p>
  <h1 class="rv">What fits <span class="serif">my</span> cabinet?</h1>
  <p class="lead rv">NUOMI sizes baskets and lifters to the cabinet's nominal width. Pick yours; add the inside depth if you know it and we'll warn you about anything too deep.</p>
</section>

<section class="wrap finder">
  <div class="panel ctrl rv">
    <span class="lbl">Cabinet width</span>
    <div class="chips">{#each W as w}<button class="chip" class:on={fit.w === w} onclick={() => setW(w)}>{w} mm</button>{/each}</div>
    <div class="dims">
      <label class="field"><span>Inside depth, mm (optional)</span><input class="input" type="number" inputmode="numeric" bind:value={() => fit.d || null, (v) => (fit.d = Number(v) || 0)} placeholder="e.g. 520" /></label>
      <label class="field"><span>Inside height, mm (optional)</span><input class="input" type="number" inputmode="numeric" bind:value={() => fit.h || null, (v) => (fit.h = Number(v) || 0)} placeholder="e.g. 700" /></label>
    </div>
    <svg viewBox="0 0 320 120" class="cab" aria-hidden="true">
      <rect x={160 - (fit.w || 600) / 6} y="20" width={(fit.w || 600) / 3} height="80" rx="4" fill="#E9ECEC" stroke="#17181A" class="tw" />
      <line x1={160 - (fit.w || 600) / 6} y1="110" x2={160 + (fit.w || 600) / 6} y2="110" stroke="#0F7D82" class="tw" />
      <text x="160" y="66" text-anchor="middle" font-family="Geist Mono" font-size="14">{fit.w || '—'} mm</text>
    </svg>
    {#if fit.w}<button class="chip" onclick={() => { fit.w = 0; fit.d = 0; fit.h = 0; }}>Clear</button>{/if}
  </div>
  <div class="res" bind:this={res}>
    {#if !fit.w}
      <div class="empty"><p class="lead">Choose a width to see every product made for it. Your choice is remembered across the shop, so product cards show a <span class="badge-i">Fits</span> tag.</p></div>
    {:else}
      <p class="mono cnt">{matches.length} products made for a {fit.w} mm cabinet</p>
      <div class="mgrid">
        {#each matches as m (m.p.h)}
          <a class="m" href={'#p-' + m.p.h}>
            <img src={img(m.p)} alt="" />
            <div><strong>{m.p.t}</strong><span class="mono code">{m.v.code}</span>
              <span class="pr">{mvr(unit(m.v))} <small>{usd(unit(m.v))}</small></span>
              {#if m.deep > 0}<span class="warn">Too deep by {m.deep} mm</span>{:else if fit.d}<span class="ok">Depth fits</span>{/if}
            </div>
          </a>
        {/each}
      </div>
      {#if !matches.length}<p class="lead">Nothing is made for exactly {fit.w} mm. Try a neighbouring size or ask a showroom about special orders.</p>{/if}
    {/if}
  </div>
</section>

<section class="dark band builder">
  <div class="wrap">
    <div class="bh rv"><div><p class="eyebrow">Kitchen Builder</p><h2>Plan a run. <span class="serif">Buy it as one set.</span></h2></div>
      <p class="lead">Starts with a sample 2.75 m kitchen run. Change widths, swap pieces, then add the whole set to your cart.</p></div>
    <div class="elev" bind:this={elev} style={`--run:${run}`}>
      {#each cabs as c, i}
        <div class="slot" style={`flex:${c.w}`}>
          <div class="bk">{#if chosen[i]}<img src={img(chosen[i]!.p)} alt="" />{:else}<span class="mono">no match</span>{/if}</div>
          <span class="mono w">{c.w}</span>
        </div>
      {/each}
    </div>
    <p class="mono runlen">Run length {run.toLocaleString()} mm</p>
    <div class="rows">
      {#each cabs as c, i}
        {@const o = opts(c)}
        <div class="row">
          <span class="mono n">{i + 1}</span>
          <select class="input" bind:value={c.w} onchange={() => { c.pick = 0; drop(i); }} aria-label="Cabinet width">{#each W as w}<option value={w}>{w} mm</option>{/each}</select>
          <select class="input" bind:value={c.type} onchange={() => { c.pick = 0; drop(i); }} aria-label="Piece type">{#each KINDS as k}<option>{k}</option>{/each}</select>
          <div class="pk">{#if chosen[i]}<span>{chosen[i]!.p.t}</span><span class="mono dim">{chosen[i]!.v.code} · {mvr(unit(chosen[i]!.v))}</span>{:else}<span class="dim">Nothing in this size. Try another width.</span>{/if}</div>
          {#if o.length > 1}<button class="chip" onclick={() => { c.pick++; drop(i); }}>Swap ({o.length})</button>{/if}
          <button class="x" onclick={() => cabs.splice(i, 1)} aria-label="Remove cabinet">×</button>
        </div>
      {/each}
    </div>
    <div class="foot">
      <button class="chip" onclick={addCab}>+ Add a cabinet</button>
      <div class="tot"><span class="mono dim">Set total</span><span class="big">{mvr(shown.t)}</span><span class="dim">{usd(shown.t)}</span></div>
      <button class="btn glow" onclick={addSet} disabled={!chosen.some(Boolean)}>Add this set to cart</button>
    </div>
  </div>
</section>
</div>

<style>
  .top{padding-block:clamp(48px,6vw,96px) 32px;display:flex;flex-direction:column;gap:18px}
  .finder{display:grid;grid-template-columns:380px 1fr;gap:28px;padding-bottom:100px;align-items:start}
  .ctrl{position:sticky;top:90px;display:flex;flex-direction:column;gap:16px}
  .lbl{font-size:14px;color:var(--muted)}
  .dims{display:grid;grid-template-columns:1fr 1fr;gap:10px}
  .cab{width:100%;height:auto}
  .tw{transition:all 700ms var(--soft)}
  .empty{background:var(--mist);border-radius:24px;padding:40px}
  .badge-i{background:var(--lagoon);color:#fff;border-radius:999px;padding:2px 8px;font-size:13px}
  .cnt{color:var(--muted);font-size:12px;margin-bottom:14px}
  .mgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:12px}
  .m{display:grid;grid-template-columns:96px 1fr;gap:14px;padding:12px;border-radius:20px;background:#fff;border:1px solid #ebebea;transition:transform 420ms var(--soft),box-shadow 420ms}
  .m:hover{transform:translateY(-3px);box-shadow:0 20px 40px -24px rgba(0,0,0,.3)}
  .m img{width:96px;height:96px;border-radius:14px;object-fit:cover;background:var(--mist)}
  .m div{display:flex;flex-direction:column;gap:3px;font-size:14px}
  .m strong{font-weight:500}
  .code{color:var(--lagoon);font-size:12px}
  .pr small{color:var(--muted)}
  .warn{color:var(--red);font-size:13px}.ok{color:var(--lagoon);font-size:13px}
  @media(max-width:900px){.finder{grid-template-columns:1fr}.ctrl{position:static}}
  .bh{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:end;margin-bottom:48px}
  @media(max-width:900px){.bh{grid-template-columns:1fr}}
  .elev{display:flex;gap:4px;align-items:flex-end;height:240px;padding:16px;background:#202225;border-radius:24px;border:1px solid #33363a;overflow:hidden}
  .slot{display:flex;flex-direction:column;align-items:center;gap:8px;height:100%;justify-content:flex-end;transition:flex 700ms var(--soft)}
  .bk{width:100%;height:170px;border-radius:10px;background:#2c2e31;border:1px solid #44474b;overflow:hidden;display:grid;place-items:center;box-shadow:inset 0 -3px 0 rgba(255,215,161,.35)}
  .bk img{width:100%;height:100%;object-fit:cover;opacity:.92}
  .bk .mono{color:#8b8e92;font-size:11px}
  .w{font-size:11px;color:#a7a9ad}
  .runlen{color:#a7a9ad;font-size:12px;margin:10px 4px 28px}
  .rows{display:flex;flex-direction:column;gap:10px}
  .row{display:grid;grid-template-columns:28px 130px 190px 1fr auto 44px;gap:10px;align-items:center;padding:10px 14px;border-radius:18px;background:#202225}
  .row .input{height:44px}
  .n{color:#a7a9ad}
  .pk{display:flex;flex-direction:column;font-size:14px}
  .dim{color:#a7a9ad;font-size:12.5px}
  .x{width:40px;height:40px;border-radius:50%;font-size:22px}
  .x:hover{background:#33363a}
  .builder .chip{border-color:#44474b}
  @media(max-width:800px){.row{grid-template-columns:24px 1fr 1fr;}.pk{grid-column:2/-1}.row .chip{grid-column:2}.x{grid-column:3;justify-self:end}}
  .foot{display:flex;gap:20px;align-items:center;justify-content:space-between;flex-wrap:wrap;margin-top:28px}
  .tot{display:flex;align-items:baseline;gap:12px;margin-left:auto}
  .big{font-size:32px;font-weight:300;font-variant-numeric:tabular-nums}
</style>
