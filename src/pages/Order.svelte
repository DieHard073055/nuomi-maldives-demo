<script lang="ts">
  import { onMount } from 'svelte';
  import { mvr, usd, byHandle } from '../lib/data';
  import { orders, toast } from '../lib/state.svelte';
  import { gsap, reduced } from '../lib/motion';
  const o = orders.list[0];
  let front: SVGGElement, stamp: HTMLElement;
  let slip = $state('');
  onMount(() => {
    if (!o || reduced()) return;
    const tl = gsap.timeline({ delay: 0.3 });
    tl.fromTo(front, { x: 120 }, { x: 0, duration: 1.4, ease: 'expo.out' })
      .fromTo(stamp, { opacity: 0, scale: 1.3, filter: 'blur(6px)' }, { opacity: 1, scale: 1, filter: 'blur(0px)', duration: 0.8, ease: 'expo.out' }, '-=0.6');
  });
</script>
<section class="wrap ord">
  {#if !o}
    <h2>No orders on this device yet.</h2><a class="btn" href="#shop" style="margin-top:20px">Start shopping</a>
  {:else}
    <svg viewBox="0 0 320 160" class="lid" aria-hidden="true">
      <rect x="40" y="30" width="240" height="100" rx="6" fill="none" stroke="#17181A" stroke-width="1.2" />
      <g bind:this={front}><rect x="40" y="30" width="240" height="100" rx="6" fill="#E9ECEC" stroke="#17181A" stroke-width="1.2" /><rect x="130" y="74" width="60" height="4" rx="2" fill="#B89A74" /></g>
    </svg>
    <p class="eyebrow" style="justify-content:center">{o.status === 'paid' ? 'Paid · thank you' : 'Order placed · awaiting transfer'}</p>
    <h1 class="mono refx" bind:this={stamp}>{o.ref}</h1>
    <p class="lead c">{o.status === 'paid' ? "We've got it. A confirmation goes to your phone, and our team calls to confirm delivery timing." : 'Transfer the total to our BML account below and upload the slip. We confirm by phone once it clears.'}</p>
    {#if o.status !== 'paid'}
      <div class="panel bank">
        <h3>BML transfer details <span class="ph">account details placeholder</span></h3>
        <dl><dt>Account name</dt><dd>NUOMI MALDIVES PVT LTD</dd><dt>Account (MVR)</dt><dd class="mono">7730 0000 00000</dd><dt>Reference</dt><dd class="mono">{o.ref}</dd><dt>Amount</dt><dd>{mvr(o.total)}</dd></dl>
        <label class="btn ghost up">{slip ? 'Slip attached: ' + slip : 'Upload transfer slip'}<input type="file" accept="image/*,.pdf" onchange={(e) => { const f = (e.currentTarget as HTMLInputElement).files?.[0]; if (f) { slip = f.name; toast('Slip received (demo). Staff would be alerted.'); } }} hidden /></label>
      </div>
    {/if}
    <div class="panel det">
      {#each o.lines as l}{@const p = byHandle.get(l.h)}<div class="ln"><span>{p?.t} <span class="mono dim">{l.code} × {l.qty}</span></span></div>{/each}
      <div class="ln"><span class="dim">{o.delivery}</span></div>
      <div class="ln tot"><span>Total</span><span>{mvr(o.total)} <small class="dim">{usd(o.total)}</small></span></div>
    </div>
    <a class="btn" href="#shop">Keep shopping</a>
  {/if}
</section>
<style>
  .ord{display:flex;flex-direction:column;align-items:center;gap:20px;padding-block:clamp(48px,7vw,110px);text-align:center;max-width:720px}
  .lid{width:min(320px,80vw)}
  .refx{font-size:clamp(28px,4vw,44px);font-weight:400}
  .c{margin-inline:auto}
  .panel{width:100%;text-align:left}
  .bank h3{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
  dl{display:grid;grid-template-columns:auto 1fr;gap:8px 20px;margin:16px 0}
  dt{color:var(--muted);font-size:14px}
  .up{cursor:pointer;width:100%}
  .ln{display:flex;justify-content:space-between;padding-block:6px;gap:10px;font-size:14.5px}
  .dim{color:var(--muted);font-size:12.5px}
  .tot{font-size:20px;border-top:1px solid var(--line);margin-top:6px;padding-top:12px}
</style>
