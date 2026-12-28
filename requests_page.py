"""No submitted form or database. A visitor sends the reviewed message in their own app."""
from urllib.parse import urlsplit
from engagement import PHONES
from languages import switcher
import re

def filename(lang):
    return 'booking'+('' if lang=='en' else '-'+lang)+'.html'

def provider(r):
    host=urlsplit(r.get('social') or '').hostname or ''
    return any(host==s or host.endswith('.'+s) for s in (
        'booksy.com','vagaro.com','getsquire.com','square.site','squareup.com','barberly.app',
        'barberly.online','acuityscheduling.com','booking.gocheckin.net','booking.galaxyaccess.us','bookhen.com'))

def form_page(r,lang,page,e,link):
    def tr(a,b,c):return {'en':a,'es':b,'fr':c}[lang]
    nav=switcher(r,lang).replace('href="./"','href="booking.html"').replace('href="es.html"','href="booking-es.html"').replace('href="fr.html"','href="booking-fr.html"')
    home='./' if lang=='en' else lang+'.html'
    name=e(r['name'])
    key=r['facebook'].split('/')[-1]
    phone=PHONES.get(key)
    dial=''
    if phone:
        dial=f'<a href="tel:+1{phone}">{tr("Call","Llamar","Appeler")} ({phone[:3]}) {phone[3:6]}-{phone[6:]}</a>'
    ext=link(r['social'],tr('View booking provider','Ver plataforma de reservas','Voir la plateforme de réservation')) if provider(r) else ''
    back=tr('Home','Inicio','Accueil')
    book=tr('Request an appointment','Solicitar una cita','Demander un rendez-vous')
    contact=tr('Contact form','Formulario de contacto','Formulaire de contact')
    explain=tr('Choose a time in the business’s local time zone. Send your request in your messaging app and wait for the business to confirm.','Elige la hora local del negocio. Envía la solicitud en tu aplicación de mensajes y espera la confirmación del negocio.','Choisissez une heure locale du salon. Envoyez la demande dans votre messagerie et attendez la confirmation du salon.')
    notice=tr('Unofficial preview','Propuesta no oficial','Maquette non officielle')
    intro=page.split('<body ')[0]
    style=re.search('style="([^"]+)"',page.split('<body ')[1]).group(1)
    def field(key,label,kind='text',extra=''):
        return f'<label>{label}<input type="{kind}" name="{key}" data-label="{label}" required {extra}></label>'
    def form(booking):
        title=book if booking else contact
        fields=field('visitor',tr('First name','Nombre','Prénom'),'text','maxlength="48" autocomplete="given-name"')
        if booking:
            fields+=field('service',tr('Service requested','Servicio solicitado','Prestation souhaitée'),'text','maxlength="96"')
            fields+='<div class="when">'+field('date',tr('Preferred date','Fecha preferida','Date souhaitée'),'date')+field('time',tr('Preferred time','Hora preferida','Heure souhaitée'),'time')+'</div>'
        msg=tr('Notes (optional)','Notas (opcional)','Précisions (facultatif)') if booking else tr('Your message','Mensaje','Votre message')
        required='' if booking else 'required'
        fields+=f'<label>{msg}<textarea name="message" rows="3" maxlength="480" {required}></textarea></label>'
        preview=tr('Review message','Revisar mensaje','Relire le message')
        copy=tr('Copy message','Copiar mensaje','Copier le message')
        copied=tr('Copied','Copiado','Copié')
        messenger=link('https://m.me/'+key,tr('Paste in Messenger','Pegar en Messenger','Coller dans Messenger'))
        wa=''
        if phone:
            wa=f"""<a class="wa" href="https://wa.me/1{phone}" rel="noreferrer" target="_blank">{tr('Continue to WhatsApp','Continuar en WhatsApp','Continuer sur WhatsApp')} ↗</a><p>{tr('WhatsApp availability is unverified. Check the recipient before sending.','No se ha verificado WhatsApp. Comprueba el destinatario antes de enviar.','WhatsApp non vérifié. Vérifiez le destinataire avant l’envoi.')}</p>"""
        tip=tr('Nothing sent yet. Copy and paste into Messenger or use another listed option.','Aún no se ha enviado nada. Copia y pega en Messenger o usa otra opción.','Aucun envoi effectué. Copiez le texte dans Messenger ou utilisez une autre option.')
        return f"""<form id="{'book' if booking else 'contact'}" data-subject="{title} · {name}" onsubmit="return false">
        <h2>{title}</h2>{fields}<button type="submit" disabled>{preview} →</button>
        <div class="draft" hidden><p role="status">{tip}</p><pre tabindex="-1"></pre>
        <button type="button" data-done="{copied}" data-copy="{copy}">{copy}</button>{messenger}{wa}</div></form>"""
    return intro.replace('<title>','<title>'+book+' · ')+f"""<body class="request" style="{style}"><div class="notice">{notice} · Peedeefff</div>{nav}
    <main><a href="{home}">← {back}</a><h1>{name}</h1><p>{e(r['address'])}</p>{dial}{ext}{link(r['facebook'],'Facebook')}
    <p>{explain}</p><a href="#book">{book}</a><a href="#contact">{contact}</a>
    <noscript>{tr('Enable JavaScript to draft messages or use the contact links above.','Activa JavaScript o usa los enlaces de arriba.','Activez JavaScript ou utilisez les liens ci-dessus.')}</noscript>
    <div class="forms">{form(True)}{form(False)}</div></main><script src="../assets/request.js"></script></body></html>"""
