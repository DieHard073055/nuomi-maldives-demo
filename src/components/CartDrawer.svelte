<script lang="ts">
  import { img, mvr, usd } from '../lib/data';
  import { cart, ui, trade, totals, unit, variantOf, go } from '../lib/state.svelte';
  const t = $derived.by(() => { cart.lines.length; return totals(); });
  const rows = $derived(cart.lines.map((l, i) => ({ l, i, r: variantOf(l) })).filter((x) => x.r));
  function close() { ui.cartOpen = false; }
  function onKey(e: KeyboardEvent) { if (e.key === 'Escape') close(); }
</script>
<svelte:window onkeydown={onKey} />
<div class="scrim" class:open={ui.cartOpen} onclick={close} aria-hidden="true"></div>
<aside class="drawer" class:open={ui.cartOpen} aria-label="Cart" aria-hidden={!ui.cartOpen}>
  <header>
    <h3>Your drawer <span class="mono">({t.n})</span></h3>
    <button class="x" onclick={close} aria-label="Close cart">×</button>
  </header>
  {#if rows.length === 0}
    <div class="empty"><p>Nothing in here yet.</p><button class="btn sm light" onclick={() => { close(); go('shop'); }}>Browse the shop</button></div>
  {:else}
    <ul>
      {#each rows as { l, i, r } (l.h + l.code)}
        <li>
          <img src={img(r!.p)} alt="" />
          <div class="info">
            <a href={'#p-' + l.h} onclick={close}>{r!.p.t}</a>
            <span class="mono dim">{l.code}{r!.v.w ? ' · ' + r!.v.w + ' mm' : ''}{r!.v.finish ? ' · ' + r!.v.finish : ''}</span>
            <div class="qty">
              <button onclick={() => (l.qty > 1 ? l.qty-- : cart.lines.splice(i, 1))} aria-label="Less">−</button>
              <span class="mono">{l.qty}</span>
              <button onclick={() => l.qty++} aria-label="More">+</button>
            </div>
          </div>
          <div class="p"><span>{mvr(unit(r!.v) * l.qty)}</span><span class="dim">{usd(unit(r!.v) * l.qty)}</span></div>
        </li>
      {/each}
    </ul>
    <footer>
      {#if trade.on && t.saved > 0}<div class="row lag"><span>Trade pricing</span><span>− {mvr(t.saved)}</span></div>{/if}
      <div class="row big"><span>Subtotal</span><span>{mvr(t.sub)}</span></div>
      <div class="row dim"><span>Prices include GST. Delivery confirmed at checkout.</span><span>{usd(t.sub)}</span></div>
      <button class="btn glow" style="width:100%" onclick={() => { close(); go('checkout'); }}>Checkout</button>
      <p class="dim small">Questions? WhatsApp the Malé showroom on +960 731 1828.</p>
    </footer>
  {/if}
</aside>
<style>
  .scrim{position:fixed;inset:0;background:rgba(10,10,12,.45);opacity:0;pointer-events:none;transition:opacity 420ms var(--soft);z-index:80;backdrop-filter:blur(2px)}
  .scrim.open{opacity:1;pointer-events:auto}
  .drawer{position:fixed;top:0;right:0;bottom:0;width:min(460px,100vw);background:var(--anod);color:#f1efe9;z-index:90;display:flex;flex-direction:column;transform:translateX(104%);transition:transform 620ms var(--soft),box-shadow 620ms,visibility 0s 620ms;visibility:hidden}
  .drawer.open{transform:none;box-shadow:-30px 0 80px rgba(0,0,0,.3);visibility:visible;transition:transform 620ms var(--soft),box-shadow 620ms}
  .drawer::before{content:"";position:absolute;left:0;top:0;bottom:0;width:6px;background:linear-gradient(90deg,#3a3d41,#2A2C2F)}
  header{display:flex;justify-content:space-between;align-items:center;padding:24px 24px 16px}
  .x{width:44px;height:44px;font-size:28px;font-weight:200;border-radius:50%}
  .x:hover{background:#3a3d41}
  ul{list-style:none;margin:0;padding:0 24px;overflow:auto;flex:1;display:flex;flex-direction:column;gap:14px}
  li{display:grid;grid-template-columns:72px 1fr auto;gap:14px;align-items:start;padding-bottom:14px;border-bottom:1px solid #3a3d41}
  li img{width:72px;height:72px;border-radius:12px;object-fit:cover;background:var(--mist)}
  .info{display:flex;flex-direction:column;gap:4px;font-size:14.5px}
  .info a:hover{text-decoration:underline}
  .dim{color:#a7a9ad;font-size:12.5px}
  .p{display:flex;flex-direction:column;align-items:flex-end;font-size:14px;white-space:nowrap}
  .qty{display:flex;align-items:center;gap:12px;margin-top:4px}
  .qty button{width:30px;height:30px;border-radius:50%;border:1px solid #4a4d52}
  footer{padding:18px 24px 24px;border-top:1px solid #3a3d41;display:flex;flex-direction:column;gap:10px;background:#25272a}
  .row{display:flex;justify-content:space-between;gap:12px}
  .row.big{font-size:20px}
  .lag{color:#7fd1cf}
  .small{font-size:12.5px;text-align:center}
  .empty{padding:40px 24px;display:flex;flex-direction:column;gap:18px;align-items:flex-start;color:#a7a9ad}
</style>
