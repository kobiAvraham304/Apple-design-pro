/* Kavform original: small, opt-in decorative scroll-layer adapter. No network. */
(function(global){
  'use strict';
  function mount(root){
    if(!root || !root.querySelectorAll) throw new TypeError('mount requires a root element');
    const media=global.matchMedia('(prefers-reduced-motion: reduce)');
    const sections=Array.from(root.querySelectorAll('[data-kv-scroll]'));
    let frame=0,dead=false;
    function clear(){sections.forEach(el=>el.style.removeProperty('--kv-scroll-offset'));}
    function update(){
      frame=0;
      if(dead||media.matches){clear();return;}
      const height=Math.max(1,global.innerHeight);
      for(const el of sections){
        const r=el.getBoundingClientRect();
        if(r.bottom<0||r.top>height) continue;
        const progress=Math.max(0,Math.min(1,(height-r.top)/(height+r.height)));
        const limit=global.innerWidth<600?14:30;
        el.style.setProperty('--kv-scroll-offset',((progress-.5)*2*limit).toFixed(2)+'px');
      }
    }
    function schedule(){if(!dead&&!frame)frame=global.requestAnimationFrame(update);}
    function preference(){if(media.matches){if(frame)global.cancelAnimationFrame(frame);frame=0;clear();}else schedule();}
    global.addEventListener('scroll',schedule,{passive:true});
    global.addEventListener('resize',schedule,{passive:true});
    if(media.addEventListener)media.addEventListener('change',preference);else media.addListener(preference);
    schedule();
    return {destroy(){if(dead)return;dead=true;if(frame)global.cancelAnimationFrame(frame);global.removeEventListener('scroll',schedule);global.removeEventListener('resize',schedule);if(media.removeEventListener)media.removeEventListener('change',preference);else media.removeListener(preference);clear();}};
  }
  global.KavformScroll={mount};
})(window);
