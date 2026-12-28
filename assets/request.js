'use strict';
const form = document.querySelector('#contact');
const language = document.querySelector('#language');
const labels = document.querySelectorAll('[data-es]');
const fields = form.elements;
const message = fields.namedItem('message');
const date = fields.namedItem('date');
const statusBox = form.querySelector('.feedback');
const draft = form.querySelector('.draft');
const whatsapp = draft?.querySelector('.whatsapp');
const base = whatsapp?.href;
const endpoint = form.dataset.endpoint;
const submit = form.querySelector('[type=submit]');
const strings = {
  invalid: ['Check the highlighted field.', 'Revisa el campo marcado.', 'Vérifiez le champ indiqué.'],
  draft: ['Draft ready. Nothing sent yet. Copy it into Messenger or send it in your app.',
    'Borrador listo. Aún no se ha enviado. Cópialo en Messenger o envíalo desde tu aplicación.',
    'Brouillon prêt. Rien n’a été envoyé. Copiez-le dans Messenger ou envoyez-le via votre application.'],
  copied: ['Copied. Paste into your app and send.', 'Copiado. Pégalo en tu aplicación y envíalo.', 'Copié. Collez le texte dans votre application et envoyez-le.'],
  select: ['Copy the selected text manually.', 'Copia el texto seleccionado.', 'Copiez le texte sélectionné.'],
  sending: ['Sending…', 'Enviando…', 'Envoi en cours…'],
  sent: ['Message submitted. Please wait for a reply.', 'Mensaje enviado. Espera una respuesta.', 'Message envoyé. Merci d’attendre une réponse.'],
  failed: ['Message not accepted. Check your details and try again.', 'Mensaje rechazado. Revisa tus datos e inténtalo de nuevo.', 'Message refusé. Vérifiez vos informations et réessayez.'],
  unknown: ['We couldn’t confirm submission. Your details are still here. Check before retrying.',
    'No pudimos confirmar el envío. Tus datos siguen aquí. Comprueba antes de reintentar.',
    'Envoi non confirmé. Vos informations sont conservées ici. Vérifiez avant de réessayer.']
};
let pending = false;
let revision = 0;

function feedback(key, state) {
  statusBox.className = 'feedback';
  statusBox.textContent = '';
  if (!key) return;
  const mark = document.createElement('i');
  mark.setAttribute('aria-hidden', 'true');
  const index = { en: 0, es: 1, fr: 2 }[language.value];
  statusBox.append(mark, strings[key][index]);
  statusBox.classList.add(state);
  if (state !== 'invalid') {
    statusBox.focus({preventScroll:true});
    statusBox.scrollIntoView({block:'nearest'});
  }
}

function clearResult() {
  revision++;
  feedback();
  if (draft) {
    draft.hidden = true;
    draft.querySelector('pre').textContent = '';
    if (whatsapp) whatsapp.href = base;
  }
}

function setMode(topic) {
  const appointment = topic === 'appointment';
  fields.namedItem('topic').value = topic;
  for (const block of form.querySelectorAll('.appointment')) {
    block.hidden = !appointment;
    for (const input of block.querySelectorAll('input')) input.disabled = !appointment;
  }
  message.required = !appointment;
  for (const field of form.querySelectorAll('[aria-invalid]')) field.removeAttribute('aria-invalid');
  clearResult();
}

for (const label of labels) label.dataset.en = label.textContent;
language.addEventListener('change', () => {
  document.documentElement.lang = language.value;
  revision++;
  for (const label of labels) label.textContent = label.dataset[language.value];
  if (draft && !draft.hidden) prepareDraft();
  else if (statusBox.classList.contains('sent')) feedback('sent','sent');
  else if (statusBox.classList.contains('failed')) feedback(statusBox.dataset.error,'failed');
  else clearResult();
});

for (const link of document.querySelectorAll('[data-mode]')) {
  link.addEventListener('click', event => {
    event.preventDefault();
    if (pending) return;
    setMode(link.dataset.mode);
    if (location.hash !== link.hash) history.pushState(null,'',link.hash);
    form.scrollIntoView({block:'start'});
    fields.namedItem('visitor').focus({preventScroll:true});
  });
}
window.addEventListener('hashchange', () => {
  if (!pending && ['#book','#contact'].includes(location.hash)) {
    setMode(location.hash === '#book' ? 'appointment' : 'question');
  }
});
form.addEventListener('input', event => {
  event.target.removeAttribute('aria-invalid');
  if (event.target.name === 'topic') setMode(event.target.value);
  else clearResult();
});

function prepareDraft() {
  const title = form.querySelector('input:checked + span').textContent;
  const lines = [title + ' · ' + form.dataset.shop];
  for (const input of form.querySelectorAll('input:not([type=radio]):enabled, textarea')) {
    if (input.value.trim()) lines.push(input.labels[0].querySelector('span').textContent + ': ' + input.value.trim());
  }
  const text = lines.join('\n');
  draft.querySelector('pre').textContent = text;
  if (whatsapp) whatsapp.href = base + '?text=' + encodeURIComponent(text);
  draft.hidden = false;
  feedback('draft','ready');
  draft.scrollIntoView({block:'nearest'});
}

draft?.querySelector('.copy').addEventListener('click', async () => {
  const pre = draft.querySelector('pre');
  const current = revision;
  try {
    await navigator.clipboard.writeText(pre.textContent);
    if (current === revision) feedback('copied','ready');
  } catch {
    if (current !== revision) return;
    feedback('select','ready');
    const selection = window.getSelection();
    const range = document.createRange();
    range.selectNodeContents(pre);
    selection.removeAllRanges();
    selection.addRange(range);
  }
});

function updateMinimumDate() {
  // Allow today's date anywhere in the continental US, including late evening.
  date.min = new Date(Date.now() - 8 * 3600000).toISOString().slice(0,10);
}

function checkFields() {
  updateMinimumDate();
  let first;
  for (const input of form.querySelectorAll('input:enabled,textarea')) {
    if (!input.checkValidity() || (input.required && !input.value.trim())) {
      input.setAttribute('aria-invalid','true');
      first ||= input;
    }
  }
  if (!first) return true;
  feedback('invalid','invalid');
  first.focus();
  first.reportValidity();
  return false;
}

form.addEventListener('submit', async event => {
  event.preventDefault();
  if (pending || !checkFields()) return;
  if (!endpoint) return prepareDraft();

  const data = new FormData(form);
  data.set('business',form.dataset.shop);
  data.set('language',language.value);
  pending = language.disabled = form.querySelector('fieldset').disabled = true;
  submit.setAttribute('aria-busy','true');
  feedback('sending','sending');
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), 15000);
  let result = 'unknown';
  try {
    const response = await fetch(endpoint, {
      method:'POST', body:data, headers:{Accept:'application/json'},
      credentials:'omit', redirect:'error', signal:controller.signal
    });
    if (response.ok) {
      const body = await response.json();
      if (body.ok === true && !body.error && !body.errors?.length) result = 'sent';
      else if (body.ok === false || body.error || body.errors?.length) result = 'failed';
    } else if (response.status >= 400 && response.status < 500) result = 'failed';
  } catch {
    // A lost response is not proof of rejection. Never automatically resend.
  } finally {
    clearTimeout(timer);
    pending = language.disabled = form.querySelector('fieldset').disabled = false;
    submit.removeAttribute('aria-busy');
  }
  if (result === 'sent') {
    const topic = data.get('topic');
    form.reset();
    setMode(topic);
    feedback('sent','sent');
  } else {
    statusBox.dataset.error = result;
    feedback(result,'failed');
  }
});

language.hidden = form.hidden = false;
setMode(location.hash === '#contact' ? 'question' : 'appointment');
updateMinimumDate();
