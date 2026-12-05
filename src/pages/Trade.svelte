<script lang="ts">
  import { products, img, mvr, TRADE_DISCOUNT, type Product, type Variant } from '../lib/data';
  import { trade, add, orders, unit, toast, ui } from '../lib/state.svelte';
  import { reveal } from '../lib/motion';
  let email = $state(''); let company = $state(''); let pw = $state('');
  let text = $state('3186007 x4\n4188005 x2\n8152061 x40\n12670189 3');
  type Hit = { raw: string; qty: number; p?: Product; v?: Variant };
  const lines = $derived(text.split('\n').map((s) => s.trim()).filter(Boolean).map((raw): Hit => {
    const m = raw.match(/^([A-Za-z0-9/-]+)\s*(?:[x×*]\s*)?(\d+)?/); const code = (m?.[1] ?? '').toLowerCase(); const qty = +(m?.[2] ?? 1) || 1;
    for (const p of products) for (const v of p.v) if (v.code.toLowerCase() === code || v.code.toLowerCase().split(/[\s/]/).includes(code)) return { raw, qty, p, v };
    return { raw, qty };
  }));
  const sum = $derived(lines.reduce((s, l) => s + (l.v ? unit(l.v) * l.qty : 0), 0));
  function login(e: SubmitEvent) { e.preventDefault(); trade.on = true; trade.email = email; trade.company = company || 'Demo Carpentry'; toast('Trade prices are on'); }
  function addAll() { let n = 0; for (const l of lines) if (l.p && l.v) { add(l.p.h, l.v.code, l.qty, false); n++; } ui.cartOpen = true; toast(`${n} lines added`); }
</script>
<div use:reveal>
<section class="wrap top">
  <p class="eyebrow rv">Trade</p>
  <h1 class="rv">For carpenters, <span class="serif">contractors</span> and designers.</h1>
  <p class="lead rv">Log in to see trade prices across the whole site, paste model codes to order in seconds, and reorder past jobs. <span class="ph">trade discount {TRADE_DISCOUNT * 100}% is a placeholder</span></p>
</section>
{#if !trade.on}
  <section class="wrap tgrid">
    <form class="panel login rv" onsubmit={login}>
      <h3>Trade login</h3>
      <label class="field"><span>Work email</span><input class="input" type="email" bind:value={email} placeholder="you@company.mv" /></label>
      <label class="field"><span>Company</span><input class="input" bind:value={company} placeholder="Demo Carpentry" /></label>
      <label class="field"><span>Password</span><input class="input" type="password" bind:value={pw} /></label>
      <button class="btn" type="submit">Log in</button>
      <p class="hint">Demo: any details work. The real site uses a magic link and approves accounts by hand.</p>
    </form>
    <div class="why rv">
      {#each [['Trade prices everywhere', 'Every card, product page and cart shows your price once you are logged in.'], ['Paste a cutting list', 'Type or paste lines like "3186007 x4". We match model codes and build the cart.'], ['Quotes for big jobs', 'Villa and resort fit-outs get a written quote from the showroom.'], ['Reorder', 'Your past orders stay one tap away.']] as [t, d]}
        <div><h3>{t}</h3><p>{d}</p></div>
      {/each}
    </div>
  </section>
{:else}
  <section class="wrap qo">
    <div class="panel rv">
      <div class="hd"><h3>Quick order</h3><span class="mono dim">{trade.company} · <button class="lo" onclick={() => (trade.on = false)}>log out</button></span></div>
      <label class="field"><span>One model code per line, with quantity</span><textarea class="input" bind:value={text} rows="7"></textarea></label>
      <table>
        <thead><tr><th>Line</th><th>Product</th><th class="r">Qty</th><th class="r">Trade</th></tr></thead>
        <tbody>
          {#each lines as l}
            <tr class:miss={!l.p}>
              <td class="mono">{l.raw}</td>
              <td>{#if l.p}<span class="pp"><img src={img(l.p)} alt="" />{l.p.t}{l.v?.w ? ' · ' + l.v.w + ' mm' : ''}</span>{:else}<span class="bad">No product with that code</span>{/if}</td>
              <td class="r mono">{l.qty}</td>
              <td class="r">{l.v ? mvr(unit(l.v) * l.qty) : '—'}</td>
            </tr>
          {/each}
        </tbody>
      </table>
      <div class="acts"><span class="big">{mvr(sum)}</span><button class="btn ghost" onclick={() => toast('Quote request sent to the showroom (demo)')}>Request a quote</button><button class="btn glow" onclick={addAll}>Add all to cart</button></div>
    </div>
    <div class="panel rv">
      <h3>Past orders</h3>
      {#if !orders.list.length}<p class="hint" style="margin-top:10px">Orders you place appear here for one-tap reorder.</p>{/if}
      {#each orders.list.slice(0, 5) as o}
        <div class="po"><span class="mono">{o.ref}</span><span class="dim">{o.when}</span><span>{mvr(o.total)}</span><button class="chip" onclick={() => { for (const l of o.lines) add(l.h, l.code, l.qty, false); ui.cartOpen = true; }}>Reorder</button></div>
      {/each}
    </div>
  </section>
{/if}
</div>
<style>
  .top{padding-block:clamp(48px,6vw,96px) 36px;display:flex;flex-direction:column;gap:18px}
  .tgrid{display:grid;grid-template-columns:420px 1fr;gap:40px;padding-bottom:120px;align-items:start}
  .login{display:flex;flex-direction:column;gap:14px}
  .hint{font-size:13px;color:var(--muted)}
  .why{display:grid;grid-template-columns:1fr 1fr;gap:28px}
  .why p{color:var(--muted);margin-top:8px}
  @media(max-width:900px){.tgrid{grid-template-columns:1fr}.why{grid-template-columns:1fr}}
  .qo{display:grid;grid-template-columns:1.6fr 1fr;gap:20px;padding-bottom:120px;align-items:start}
  .qo .panel{display:flex;flex-direction:column;gap:16px}
  @media(max-width:1000px){.qo{grid-template-columns:1fr}}
  .hd{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}
  .lo{text-decoration:underline}
  .dim{color:var(--muted);font-size:12.5px}
  table{width:100%;border-collapse:collapse;font-size:14px}
  th{font-weight:400;color:var(--muted);text-align:left;padding:8px 6px;border-bottom:1px solid var(--line);font-size:13px}
  td{padding:8px 6px;border-bottom:1px solid #efefed;vertical-align:middle}
  .r{text-align:right;white-space:nowrap}
  .pp{display:flex;align-items:center;gap:10px}
  .pp img{width:36px;height:36px;border-radius:8px;object-fit:cover;background:var(--mist)}
  .bad{color:var(--red)}
  .acts{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
  .big{font-size:26px;font-weight:300;margin-right:auto}
  .po{display:grid;grid-template-columns:1fr auto;gap:4px 12px;padding:12px 0;border-bottom:1px solid var(--line);font-size:14px;align-items:center}
</style>
