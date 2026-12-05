<script lang="ts">
  import { reduced } from '../lib/motion';
  let { name, cls = '', alt = '' }: { name: string; cls?: string; alt?: string } = $props();
  let el: HTMLVideoElement;
  $effect(() => {
    if (reduced()) return;
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) el.play().catch(() => {}); else el.pause(); }, { threshold: 0.05 });
    io.observe(el);
    return () => io.disconnect();
  });
</script>
<video bind:this={el} class={cls} src={'media/v/' + name + '.mp4'} poster={'media/v/' + name + '.jpg'} muted loop playsinline preload="metadata" aria-label={alt}></video>
