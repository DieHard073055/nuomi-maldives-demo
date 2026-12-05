<script lang="ts">
  import Lenis from 'lenis';
  import { onMount, tick } from 'svelte';
  import { DEPTS } from './lib/data';
  import { ui, cart, trade, fit, buyer, orders, save, totals } from './lib/state.svelte';
  import { gsap, ScrollTrigger, reduced } from './lib/motion';
  import CartDrawer from './components/CartDrawer.svelte';
  import Search from './components/Search.svelte';
  import Home from './pages/Home.svelte';
  import Shop from './pages/Shop.svelte';
  import ProductPage from './pages/Product.svelte';
  import Fit from './pages/Fit.svelte';
  import Trade from './pages/Trade.svelte';
  import Showrooms from './pages/Showrooms.svelte';
  import Story from './pages/Story.svelte';
  import Checkout from './pages/Checkout.svelte';
  import PaySim from './pages/PaySim.svelte';
  import OrderPage from './pages/Order.svelte';

  let lenis: Lenis | null = null;
  let main: HTMLElement;
  let scrolled = $state(false);
  const n = $derived.by(() => { cart.lines.map((l) => l.qty); return totals().n; });
  let countEl: HTMLElement;

  $effect(() => save('cart', $state.snapshot(cart)));
  $effect(() => save('trade', $state.snapshot(trade)));
  $effect(() => save('fit', $state.snapshot(fit)));
  $effect(() => save('buyer', $state.snapshot(buyer)));
  $effect(() => save('orders', $state.snapshot(orders)));
  $effect(() => { ui.bump; if (countEl && ui.bump) gsap.fromTo(countEl, { scale: 1.6 }, { scale: 1, duration: 0.6, ease: 'expo.out' }); });

  async function route() {
    const h = decodeURIComponent(location.hash.slice(1));
    ui.route = h; ui.cartOpen = false;
    await tick();
    if (lenis) lenis.scrollTo(0, { immediate: true }); else window.scrollTo(0, 0);
    ScrollTrigger.getAll().forEach((t) => t.refresh());
    if (main && !reduced()) gsap.fromTo(main, { opacity: 0, y: 18 }, { opacity: 1, y: 0, duration: 0.7, ease: 'expo.out', clearProps: 'all' });
  }
  onMount(() => {
    route();
    addEventListener('hashchange', route);
    const onS = () => (scrolled = scrollY > 40);
    addEventListener('scroll', onS, { passive: true });
    if (!reduced() && matchMedia('(pointer:fine)').matches) {
      lenis = new Lenis({ lerp: 0.11 });
      lenis.on('scroll', ScrollTrigger.update);
      gsap.ticker.add((t) => lenis!.raf(t * 1000));
      gsap.ticker.lagSmoothing(0);
    }
    return () => removeEventListener('hashchange', route);
  });
  $effect(() => { if (lenis) (ui.cartOpen || ui.searchOpen) ? lenis.stop() : lenis.start(); });

  const r = $derived(ui.route);
  const page = $derived(
    r === '' || r === 'home' ? 'home' : r.startsWith('p-') ? 'product' : r === 'shop' || r.startsWith('shop-') || r.startsWith('series-') ? 'shop' : r);
  const darkTop = $derived(page === 'home' || page === 'story' || page === 'showrooms');
</script>

<div class="demo">Demo preview for feedback. Prices and products from the current shop; items tagged <span class="ph">placeholder</span> are still to be confirmed.</div>

<nav class="top" class:solid={scrolled || !darkTop} class:onDark={darkTop && !scrolled}>
  <div class="wrap bar">
    <a href="#home" class="logo" aria-label="NUOMI Maldives home"><span class="wm">NUOMI</span><span class="mono sub">MALDIVES</span></a>
    <div class="links">
      {#each DEPTS as d}<a href={'#shop-' + d.id} class:on={r === 'shop-' + d.id}>{d.name}</a>{/each}
      <span class="sep"></span>
      <a href="#fit" class:on={r === 'fit'}>Fit Finder</a>
      <a href="#trade" class:on={r === 'trade'}>Trade{#if trade.on}<i class="dot"></i>{/if}</a>
      <a href="#showrooms" class:on={r === 'showrooms'}>Showrooms</a>
    </div>
    <div class="acts">
      <button class="ic" onclick={() => (ui.searchOpen = true)} aria-label="Search">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
      </button>
      <button class="ic cart" onclick={() => (ui.cartOpen = true)} aria-label={'Cart, ' + n + ' items'}>
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M3 12h18M10 15h4"/></svg>
        <span class="count mono" bind:this={countEl}>{n}</span>
      </button>
    </div>
  </div>
</nav>

<main bind:this={main}>
  {#key r}
    {#if page === 'home'}<Home />
    {:else if page === 'shop'}<Shop route={r} />
    {:else if page === 'product'}<ProductPage handle={r.slice(2)} />
    {:else if page === 'fit'}<Fit />
    {:else if page === 'trade'}<Trade />
    {:else if page === 'showrooms'}<Showrooms />
    {:else if page === 'story'}<Story />
    {:else if page === 'checkout'}<Checkout />
    {:else if page === 'pay-sim'}<PaySim />
    {:else if page === 'order'}<OrderPage />
    {:else}<div class="wrap band"><h2>Page not found</h2><p class="lead" style="margin-top:16px"><a href="#home" style="text-decoration:underline">Back to the home page</a></p></div>{/if}
  {/key}
</main>

<footer class="dark foot">
  <div class="wrap fgrid">
    <div class="brand">
      <span class="wm big">NUOMI</span>
      <p class="lead">Everything closes <span class="serif">softly.</span><br />NUOMI hardware, in the Maldives.</p>
    </div>
    <div><h4>Shop</h4>{#each DEPTS as d}<a href={'#shop-' + d.id}>{d.name}</a>{/each}<a href="#shop">Everything</a></div>
    <div><h4>Help</h4><a href="#fit">Fit Finder</a><a href="#checkout">Delivery by map pin</a><a href="#trade">Trade accounts</a><a href="#story">Our story</a></div>
    <div><h4>Visit</h4><a href="#showrooms">Malé · +960 731 1828</a><a href="#showrooms">Hulhumalé · +960 742 4114</a><span class="ph" style="margin-top:8px">social links pending</span></div>
  </div>
  <div class="wrap legal"><span>© 2026 NUOMI Maldives</span><span>Pay by card through BML Connect or by BML bank transfer</span></div>
</footer>

<nav class="mbar" aria-label="Quick links">
  <a href="#shop">Shop</a><a href="#fit">Fit</a><button onclick={() => (ui.searchOpen = true)}>Search</button><button onclick={() => (ui.cartOpen = true)}>Cart <span class="mono">{n}</span></button>
</nav>

<CartDrawer />
<Search />
{#if ui.toast}<div class="toast">{ui.toast}</div>{/if}

<style>
  .demo{position:relative;z-index:61;background:#fff3df;color:#6b4614;font-size:13px;text-align:center;padding:8px 16px;line-height:1.4}
  .top{position:sticky;top:0;z-index:60;transition:background 420ms var(--soft),color 420ms var(--soft),box-shadow 420ms;color:var(--graphite)}
  .top.solid{background:rgba(246,245,242,.86);backdrop-filter:saturate(1.4) blur(14px);box-shadow:0 1px 0 rgba(0,0,0,.06)}
  .top.onDark{color:#f1efe9;background:transparent}
  .bar{display:flex;align-items:center;gap:24px;height:68px}
  .logo{display:flex;align-items:baseline;gap:10px}
  .wm{font-weight:300;letter-spacing:.32em;font-size:20px}
  .sub{font-size:10.5px;letter-spacing:.24em;opacity:.7}
  .links{display:flex;gap:4px;align-items:center;margin-inline:auto;font-size:14px}
  .links a{padding:8px 11px;border-radius:999px;transition:background 220ms;position:relative;white-space:nowrap}
  .links a:hover,.links a.on{background:rgba(127,127,127,.14)}
  .sep{width:1px;height:18px;background:currentColor;opacity:.25;margin-inline:6px}
  .dot{display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--lagoon);margin-left:6px;vertical-align:middle}
  .acts{display:flex;gap:4px;margin-left:auto}
  .ic{width:44px;height:44px;border-radius:50%;display:grid;place-items:center;position:relative}
  .ic:hover{background:rgba(127,127,127,.14)}
  .count{position:absolute;right:3px;top:4px;background:var(--glow);color:var(--graphite);border-radius:999px;min-width:18px;height:18px;font-size:11px;display:grid;place-items:center;padding:0 4px}
  @media(max-width:1100px){.links{display:none}}
  main{min-height:70vh}
  .foot{padding-block:72px 28px;margin-top:0}
  .fgrid{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:40px}
  .fgrid h4{font-weight:400;color:#a7a9ad;font-size:13px;margin:0 0 12px}
  .fgrid div{display:flex;flex-direction:column;gap:8px;font-size:14.5px}
  .fgrid a:hover{color:var(--glow)}
  .big{font-size:44px;letter-spacing:.3em}
  .brand{gap:20px!important}
  .legal{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;margin-top:56px;padding-top:20px;border-top:1px solid #33363a;font-size:12.5px;color:#8b8e92}
  @media(max-width:800px){.fgrid{grid-template-columns:1fr 1fr}.brand{grid-column:1/-1}}
  .mbar{display:none}
  @media(max-width:700px){
    .mbar{display:grid;grid-template-columns:repeat(4,1fr);position:fixed;left:10px;right:10px;bottom:10px;z-index:70;background:rgba(23,24,26,.92);backdrop-filter:blur(12px);color:#f1efe9;border-radius:20px;height:58px;font-size:13.5px}
    .mbar>*{display:flex;align-items:center;justify-content:center;gap:6px}
    .foot{padding-bottom:100px}
  }
  .toast{position:fixed;left:50%;bottom:90px;transform:translateX(-50%);background:var(--graphite);color:#fff;padding:12px 20px;border-radius:999px;font-size:14px;z-index:99;animation:t 500ms var(--soft);box-shadow:0 20px 40px rgba(0,0,0,.25);max-width:90vw;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  @keyframes t{from{opacity:0;transform:translate(-50%,20px)}}
</style>
