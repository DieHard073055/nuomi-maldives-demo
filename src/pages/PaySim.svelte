<script lang="ts">
  import { mvr } from '../lib/data';
  import { orders, cart, go, toast } from '../lib/state.svelte';
  const o = orders.pending;
  let busy = $state(false);
  function approve() {
    if (!o) return; busy = true;
    setTimeout(() => { o.status = 'paid'; orders.list.unshift(o); orders.pending = null; cart.lines.splice(0); go('order'); }, 1400);
  }
  function decline() { orders.pending = null; toast('Payment declined (simulated). Your cart is still here.'); go('checkout'); }
</script>
<section class="sim">
  <div class="box">
    <p class="tag"><span class="ph">Test payment · stands in for BML Connect's hosted page until merchant keys arrive</span></p>
    {#if !o}
      <p>No payment in progress.</p><a class="btn" href="#checkout">Back to checkout</a>
    {:else}
      <p class="mer">Paying NUOMI Maldives</p>
      <p class="amt">{mvr(o.total)}</p>
      <p class="mono ref">Order {o.ref}</p>
      <div class="card">
        <label class="field"><span>Card number</span><input class="input mono" value="4111 1111 1111 1111" readonly /></label>
        <div class="two"><label class="field"><span>Expiry</span><input class="input mono" value="12 / 29" readonly /></label><label class="field"><span>CVV</span><input class="input mono" value="123" readonly /></label></div>
      </div>
      <button class="btn" onclick={approve} disabled={busy} style="width:100%">{busy ? 'Approving…' : 'Approve payment'}</button>
      <div class="row"><button class="btn ghost sm" onclick={decline}>Decline</button><button class="btn ghost sm" onclick={() => { orders.pending = null; go('checkout'); }}>Cancel</button></div>
    {/if}
  </div>
</section>
<style>
  .sim{min-height:80vh;display:grid;place-items:center;padding:40px 16px;background:repeating-linear-gradient(45deg,#eef0f0 0 12px,#e7eaea 12px 24px)}
  .box{width:min(440px,100%);background:#fff;border-radius:20px;padding:28px;display:flex;flex-direction:column;gap:14px;box-shadow:0 30px 80px -30px rgba(0,0,0,.35)}
  .tag{margin-bottom:4px}
  .tag .ph{white-space:normal;line-height:1.4}
  .mer{color:var(--muted);font-size:14px}
  .amt{font-size:40px;font-weight:300}
  .ref{color:var(--muted);font-size:12px}
  .card{display:flex;flex-direction:column;gap:10px;margin-block:8px}
  .two{display:grid;grid-template-columns:1fr 1fr;gap:10px}
  .row{display:flex;gap:10px;justify-content:center}
</style>
