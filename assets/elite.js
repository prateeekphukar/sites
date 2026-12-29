(()=>{
  const $=s=>document.querySelector(s);
  const menu=$('#menu'), links=$('#links'), lang=$('#language');
  function toggle(open){
    menu.setAttribute('aria-expanded',String(open));
    links.classList.toggle('open',open);
  }
  menu.onclick=()=>toggle(!links.classList.contains('open'));
  links.onclick=()=>toggle(false);
  document.addEventListener('keydown',e=>{
    if(e.key==='Escape' && links.classList.contains('open')){
      toggle(false);menu.focus();
    }
  });
  const service=$('[name=service]');
  const picks=Array.from(document.querySelectorAll('.pick'));
  let automatic='';
  function update(){
    const selected=picks.filter(p=>p.getAttribute('aria-pressed')==='true');
    $('#count').textContent=selected.length?'('+selected.length+')':'';
    automatic=selected.map(p=>p.querySelector('span').textContent).join(', ');
    service.value=automatic;
    service.dispatchEvent(new Event('input',{bubbles:true}));
  }
  for(const pick of picks)pick.onclick=()=>{
    const on=pick.getAttribute('aria-pressed')!=='true';
    pick.setAttribute('aria-pressed',String(on));
    pick.querySelector('b').textContent=on?'−':'+';
    update();
  };
  service.addEventListener('input',()=>{
    if(service.value===automatic)return;
    automatic='';$('#count').textContent='';
    for(const p of picks){p.setAttribute('aria-pressed','false');p.querySelector('b').textContent='+'}
  });
  lang.addEventListener('change',()=>{
    if(automatic && service.value===automatic)update();
    $('#saved').textContent='';
  });
  const dialog=$('dialog');
  $('#zoom').onclick=()=>dialog.showModal();
  $('#close').onclick=()=>dialog.close();
  const key='elite-storefront-saved', save=$('#save');
  try{save.setAttribute('aria-pressed',String(localStorage.getItem(key)==='1'))}catch{}
  save.onclick=()=>{
    const on=save.getAttribute('aria-pressed')!=='true';
    const es=lang.value==='es';
    try{
      localStorage.setItem(key,on?'1':'0');
      save.setAttribute('aria-pressed',String(on));
      $('#saved').textContent=on?(es?'Guardada en este navegador.':'Saved in this browser.'):(es?'Eliminada de favoritos.':'Removed from favorites.');
    }catch{$('#saved').textContent=es?'Almacenamiento bloqueado.':'Browser storage blocked.'}
  };
  $('#loadmap').onclick=()=>{
    const frame=document.createElement('iframe');
    frame.title='Elite Barbershop · Google Maps';
    frame.referrerPolicy='no-referrer-when-downgrade';
    frame.src='https://www.google.com/maps?q=25.9389494,-97.5093688&z=17&output=embed';
    $('#map').replaceChildren(frame);
    frame.focus({preventScroll:true});
  };
  const film=$('video');
  film.addEventListener('error',()=>{
    const poster=new Image();
    poster.src=film.poster;
    poster.alt='Elite Barbershop · Central Boulevard';
    poster.style.width='100%';
    film.replaceWith(poster);
    $('.strip a[href="#film"]').href=$('.reel').href;
  },{once:true});
  let playOnArrival=false;
  $('.strip a[href="#film"]').onclick=()=>{
    playOnArrival=true;
    if(!('IntersectionObserver' in window)||film.getBoundingClientRect().top<innerHeight && film.getBoundingClientRect().bottom>0){
      playOnArrival=false;
      film.play().catch(()=>{});
    }
  };
  if('IntersectionObserver' in window){
    new IntersectionObserver(entries=>{
      const e=entries[entries.length-1];
      if(!e.isIntersecting)film.pause();
      else if(playOnArrival){playOnArrival=false;film.play().catch(()=>{})}
    }).observe(film);
    if(!matchMedia('(prefers-reduced-motion: reduce)').matches && !navigator.connection?.saveData &&
       (navigator.deviceMemory||8)>2 && window.top===window.self){
      const load=new IntersectionObserver(([e])=>{
        if(e.intersectionRatio>=.28){load.disconnect();import('./objects.js?v=3').catch(()=>{})}
      },{threshold:.28});
      load.observe($('.stage'));
    }
  }
})();
