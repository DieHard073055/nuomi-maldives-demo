<script lang="ts">
  import { img, mvr, usd, STORES } from '../lib/data';
  import { cart, buyer, trade, orders, totals, unit, variantOf, go, toast, type Order } from '../lib/state.svelte';
  import IslandMap from '../components/IslandMap.svelte';
  const rows = $derived(cart.lines.map((l) => ({ l, r: variantOf(l) })).filter((x) => x.r));
  const t = $derived.by(() => { cart.lines.map((l) => l.qty); return totals(); });
  let tried = $state(false);
  const phoneOk = $derived(/^\d{7}$/.test(buyer.phone.replace(/\D/g, '')));
  const delOk = $derived(buyer.mode === 'collect' || (buyer.mode === 'pin' && !!buyer.lat && !['sea', 'airport', ''].includes(buyer.zone)) || (buyer.mode === 'island' && buyer.island.trim().length > 2));
  const ok = $derived(buyer.name.trim().length > 1 && phoneOk && delOk && rows.length > 0);
  function ref() { const d = new Date(); const p = (n: number) => String(n).padStart(2, '0'); return `NMV-${String(d.getFullYear()).slice(2)}${p(d.getMonth() + 1)}${p(d.getDate())}-${Math.random().toString(36).slice(2, 6).toUpperCase()}`; }
  function delivery() {
    if (buyer.mode === 'collect') return 'Collect from ' + STORES.find((s) => s.id === buyer.store)!.name;
    if (buyer.mode === 'island') return 'Boat delivery to ' + buyer.island;
    return `Deliver to pin in ${buyer.zone} (${buyer.lat.toFixed(4)}, ${buyer.lon.toFixed(4)})`;
  }
  function pay() {
    tried = true; if (!ok) { toast('Please complete the highlighted fields'); return; }
    const o: Order = { ref: ref(), lines: $state.snapshot(cart.lines), total: t.sub, status: buyer.pay === 'card' ? 'pending' : 'awaiting-transfer', pay: buyer.pay, when: new Date().toLocaleString('en-GB'), delivery: delivery() };
    if (buyer.pay === 'card') { orders.pending = o; go('pay-sim'); }
    else { orders.list.unshift(o); cart.lines.splice(0); go('order'); }
  }
</script>

<section class="wrap ck">
  <div class="form">
    <h1>Checkout</h1>
    <div class="panel sec">
      <h3>Contact</h3>
      <div class="two">
        <label class="field"><span>Full name</span><input class="input" class:err={tried && buyer.name.trim().length < 2} bind:value={buyer.name} autocomplete="name" /></label>
        <label class="field"><span>Mobile</span><div class="ph-in"><span class="mono">+960</span><input class="input" class:err={tried && !phoneOk} bind:value={buyer.phone} inputmode="tel" autocomplete="tel-national" placeholder="7xx xxxx" /></div></label>
      </div>
      <p class="hint">Saved on this device, so next time checkout is one tap.</p>
    </div>

    <div class="panel sec">
      <h3>Delivery</h3>
      <div class="seg">
        <button class:on={buyer.mode === 'pin'} onclick={() => (buyer.mode = 'pin')}>Drop a pin</button>
        <button class:on={buyer.mode === 'collect'} onclick={() => (buyer.mode = 'collect')}>Collect in store</button>
        <button class:on={buyer.mode === 'island'} onclick={() => (buyer.mode = 'island')}>Other island or resort</button>
      </div>
      {#if buyer.mode === 'pin'}
        <p class="hint">Tap the map where we should deliver: Malé, Villimalé or Hulhumalé.</p>
        <IslandMap pick bind:lat={buyer.lat} bind:lon={buyer.lon} bind:zone={buyer.zone} />
        <div class="zone" class:err={tried && !delOk}>
          {#if !buyer.lat}No pin yet.
          {:else if buyer.zone === 'sea'}That pin is in the lagoon. Tap on an island.
          {:else if buyer.zone === 'airport'}We can't deliver to the airport island. Choose another spot.
          {:else}<strong>Delivering to {buyer.zone}</strong> <span class="mono">{buyer.lat.toFixed(4)}, {buyer.lon.toFixed(4)}</span>{/if}
        </div>
        <label class="field"><span>Directions for the driver (optional)</span><input class="input" bind:value={buyer.note} placeholder="Building name, floor, landmark" /></label>
      {:else if buyer.mode === 'collect'}
        <div class="stores">
          {#each STORES as s}<button class="st" class:on={buyer.store === s.id} onclick={() => (buyer.store = s.id)}><strong>{s.name}</strong><span>{s.addr}</span><span class="mono">{s.hours[0][0]} {s.hours[0][1]}</span><span class="ph">hours placeholder</span></button>{/each}
        </div>
      {:else}
        <label class="field"><span>Island or resort name</span><input class="input" class:err={tried && !delOk} bind:value={buyer.island} placeholder="e.g. Maafushi, K. Atoll" /></label>
        <p class="hint">We send it with a boat or cargo service. Our team calls you to confirm the boat and the fee before we ship.</p>
      {/if}
      <p class="fee">Delivery fee: <strong>confirmed after you order</strong> <span class="ph">delivery rules pending from the shop</span></p>
    </div>

    <div class="panel sec">
      <h3>Payment</h3>
      <div class="seg">
        <button class:on={buyer.pay === 'card'} onclick={() => (buyer.pay = 'card')}>Card or MobilePay</button>
        <button class:on={buyer.pay === 'transfer'} onclick={() => (buyer.pay = 'transfer')}>BML bank transfer</button>
      </div>
      {#if buyer.pay === 'card'}
        <p class="hint">You'll pay on BML Connect's secure page, then come straight back here. <span class="ph">test mode: payment is simulated</span></p>
      {:else}
        <p class="hint">We create your order now and show our BML account details. Upload the transfer slip on the next screen or later from your order link.</p>
      {/if}
    </div>
  </div>

  <aside class="sum">
    <div class="panel">
      <h3>Order summary</h3>
      {#if !rows.length}<p class="hint" style="margin-top:12px">Your cart is empty. <a href="#shop" style="text-decoration:underline">Browse the shop</a></p>{/if}
      <ul>
        {#each rows as { l, r }}
          <li><img src={img(r!.p)} alt="" /><div><span>{r!.p.t}</span><span class="mono dim">{l.code}{r!.v.w ? ' · ' + r!.v.w + ' mm' : ''} × {l.qty}</span></div><span class="nw">{mvr(unit(r!.v) * l.qty)}</span></li>
        {/each}
      </ul>
      {#if trade.on && t.saved}<div class="ln lag"><span>Trade pricing</span><span>− {mvr(t.saved)}</span></div>{/if}
      <div class="ln"><span>Delivery</span><span class="dim">{buyer.mode === 'collect' ? 'Free' : 'To be confirmed'}</span></div>
      <div class="ln tot"><span>Total</span><span>{mvr(t.sub)}</span></div>
      <div class="ln dim"><span>Includes GST</span><span>{usd(t.sub)}</span></div>
      <button class="btn glow payb" onclick={pay} disabled={!rows.length}>{buyer.pay === 'card' ? 'Pay ' + mvr(t.sub) : 'Place order, pay by transfer'}</button>
      <p class="hint c">Questions? WhatsApp +960 731 1828</p>
    </div>
  </aside>
</section>

<style>
  .ck{display:grid;grid-template-columns:1.4fr 1fr;gap:28px;padding-block:clamp(32px,5vw,72px) 120px;align-items:start}
  .form{display:flex;flex-direction:column;gap:16px}
  .form h1{font-size:clamp(40px,5vw,64px);margin-bottom:10px}
  .sec{display:flex;flex-direction:column;gap:14px}
  .two{display:grid;grid-template-columns:1fr 1fr;gap:12px}
  @media(max-width:600px){.two{grid-template-columns:1fr}}
  .ph-in{display:flex;align-items:center;gap:8px}
  .ph-in .mono{padding:0 10px;color:var(--muted)}
  .hint{font-size:13.5px;color:var(--muted)}
  .err{border-color:var(--red)!important;color:var(--red)}
  .zone{font-size:14.5px;padding:12px 14px;border-radius:14px;background:var(--mist);display:flex;gap:10px;flex-wrap:wrap}
  .zone strong{color:var(--lagoon);font-weight:500}
  .stores{display:grid;grid-template-columns:1fr 1fr;gap:10px}
  .st{display:flex;flex-direction:column;align-items:flex-start;gap:4px;text-align:left;padding:16px;border-radius:16px;border:1px solid var(--line);font-size:14px}
  .st.on{border-color:var(--graphite);box-shadow:inset 0 0 0 1px var(--graphite)}
  .st span{color:var(--muted)}
  .fee{font-size:14px;display:flex;gap:8px;flex-wrap:wrap;align-items:center}
  .sum{position:sticky;top:90px}
  ul{list-style:none;margin:14px 0;padding:0;display:flex;flex-direction:column;gap:12px}
  li{display:grid;grid-template-columns:52px 1fr auto;gap:12px;align-items:center;font-size:14px}
  li img{width:52px;height:52px;border-radius:10px;object-fit:cover;background:var(--mist)}
  li div{display:flex;flex-direction:column}
  .dim{color:var(--muted);font-size:12.5px}
  .nw{white-space:nowrap}
  .ln{display:flex;justify-content:space-between;padding-block:6px;font-size:14.5px}
  .tot{font-size:22px;border-top:1px solid var(--line);padding-top:14px;margin-top:6px}
  .lag{color:var(--lagoon)}
  .payb{width:100%;margin-top:14px;height:58px;font-size:16px}
  .c{text-align:center;margin-top:10px}
  @media(max-width:900px){.ck{grid-template-columns:1fr}.sum{position:static}}
</style>
