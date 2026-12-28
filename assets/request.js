for (const form of document.forms) {
  const draft=form.querySelector('.draft');
  const message=form.querySelector('pre');
  const copy=form.querySelector('[data-copy]');
  const wa=form.querySelector('.wa');
  const base=wa?.href;
  const date=form.elements.namedItem('date');
  if(date){
    const today=new Date();
    date.min=new Date(today.getTime()-today.getTimezoneOffset()*60000).toISOString().slice(0,10);
  }
  form.addEventListener('input',()=>{
    draft.hidden=true;
    copy.textContent=copy.dataset.copy;
    if(wa)wa.href=base;
    for(const field of form.querySelectorAll('[required]')){
      field.setCustomValidity(field.value && !field.value.trim() ? {en:'Enter a value.',es:'Escribe un valor.',fr:'Saisissez une valeur.'}[document.documentElement.lang] : '');
    }
  });
  form.addEventListener('submit',event=>{
    event.preventDefault();
    const lines=[form.dataset.subject];
    for(const field of form.querySelectorAll('input,textarea')){
      const value=field.value.trim();
      if(value)lines.push(field.dataset.label ? field.dataset.label+' · '+value : value);
    }
    message.textContent=lines.join('\n');
    if(wa)wa.href=base+'?text='+encodeURIComponent(message.textContent);
    draft.hidden=false;
    message.focus();
  });
  copy.addEventListener('click',async()=>{
    try {
      await navigator.clipboard.writeText(message.textContent);
      copy.textContent=copy.dataset.done;
    } catch {
      const range=document.createRange();
      range.selectNodeContents(message);
      const selection=window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      copy.textContent={en:'Select and copy',es:'Selecciona y copia',fr:'Sélectionner et copier'}[document.documentElement.lang];
    }
  });
  form.querySelector('[type=submit]').disabled=false;
}
