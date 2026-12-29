(()=>{
  const holder=document.querySelector('.stage');
  const lab=document.querySelector('.lab');
  const buttons=[...document.querySelectorAll('[data-tint]')];
  function choose(button){
    for(const el of buttons)el.setAttribute('aria-pressed',String(el===button));
    const color=button.dataset.tint;
    lab.style.setProperty('--shade',color);
    holder.style.setProperty('--shade',color);
    holder.parentElement.style.setProperty('--shade',color);
    holder.dispatchEvent(new CustomEvent('shade',{detail:color}));
    const blob=holder.parentElement.querySelector('.liquid');
    if(!matchMedia('(prefers-reduced-motion: reduce)').matches){
      blob.animate([{transform:'scale(.8) rotate(4deg)'},{transform:'scale(1.05) rotate(-3deg)'},{transform:'scale(1)'}],{duration:650,easing:'ease-out'});
    }
  }
  for(const button of buttons)button.addEventListener('click',()=>{choose(button);const rect=holder.getBoundingClientRect();if(rect.top<0||rect.bottom>innerHeight)holder.scrollIntoView({block:'center'})});
  if(buttons.length)choose(buttons.find(b=>b.getAttribute('aria-pressed')==='true'));
  const video=document.querySelector('#film video');
  document.querySelector('.screening').addEventListener('click',()=>video.play().catch(()=>{}));
  const filmObserver=new IntersectionObserver(items=>{if(!items[0].isIntersecting && video.currentTime>0)video.pause()});
  filmObserver.observe(video);
})();
