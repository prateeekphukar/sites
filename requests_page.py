"""Single contact form with optional, individually configured delivery."""
from html import escape
from urllib.parse import urlsplit
from graphics import icon

def provider(r):
    host=urlsplit(r.get('social') or '').hostname or ''
    return any(host==s or host.endswith('.'+s) for s in (
        'booksy.com','vagaro.com','getsquire.com','square.site','squareup.com','barberly.app',
        'barberly.online','acuityscheduling.com','booking.gocheckin.net','booking.galaxyaccess.us','bookhen.com'))


def inquiry(row, t, phone, config):
    endpoint = reply = ''
    if config:
        endpoint = 'https://formspree.io/f/' + config['form_id']
        reply = f"""<label>{t('Email for a reply','Correo de respuesta','E-mail de réponse')}
        <input name="email" autocomplete="email" type="email" maxlength="254" required></label>"""
        info = t('Formspree will forward your details to this business.',
                 'Formspree enviará tus datos a este negocio.',
                 'Formspree transmettra vos coordonnées à cet établissement.')
        info += f' <a href="{escape(config["privacy_url"])}" target="_blank" rel="noreferrer">{t("Privacy","Privacidad","Confidentialité")} ↗</a>'
        submit = t('Send message','Enviar mensaje','Envoyer le message')
    else:
        info = t('Preview only. Prepare a message here, then send it yourself in your messaging app.',
                 'Vista previa. Prepara tu mensaje aquí y envíalo desde tu aplicación de mensajería.',
                 'Aperçu. Préparez un message ici, puis envoyez-le dans votre messagerie.')
        submit = t('Prepare message','Preparar mensaje','Préparer le message')

    key = row['facebook'].split('/')[-1]
    wa = ''
    if phone:
        wa = f"""<a class="whatsapp" href="https://wa.me/1{phone}" target="_blank" rel="noreferrer">{icon('wa')}WhatsApp ↗</a>
        <small>{t('Check the recipient first. WhatsApp availability is unverified.',
        'Comprueba el destinatario. WhatsApp sin verificar.',
        'Vérifiez le destinataire. Disponibilité de WhatsApp non vérifiée.')}</small>"""
    draft = '' if config else f"""
    <div class="draft" hidden>
      <pre tabindex="0"></pre>
      <div class="channels">
        <button type="button" class="copy">{t('Copy','Copiar','Copier')}</button>
        <a href="https://m.me/{key}" target="_blank" rel="noreferrer">{icon('message')}Messenger ↗</a>{wa}
      </div>
    </div>"""
    return f"""
    <form id="contact" method="post" data-endpoint="{endpoint}" data-shop="{escape(row['name'])}" hidden novalidate>
      <fieldset>
        <legend>{t('Get in touch','Contacto','Contact')}</legend>
        <div class="toggle">
          <label><input type="radio" name="topic" value="appointment" checked>{t('Appointment','Cita','Rendez-vous')}</label>
          <label><input type="radio" name="topic" value="question">{t('Question','Consulta','Question')}</label>
        </div>
        <div class="fields">
          <label>{t('Your name','Tu nombre','Votre nom')}<input name="visitor" autocomplete="name" required maxlength="80"></label>
          {reply}
          <label class="appointment">{t('Service','Servicio','Prestation')}<input name="service" required maxlength="96"></label>
          <div class="pair appointment">
            <label>{t('Preferred date','Fecha preferida','Date souhaitée')}<input type="date" name="date" required></label>
            <label>{t('Preferred time','Hora preferida','Heure souhaitée')}<input type="time" name="time" required></label>
          </div>
          <small class="appointment">{t('Use local time. The business must confirm your appointment.',
          'Usa la hora local. El negocio debe confirmar tu cita.',
          'Heure locale. Le salon doit confirmer le rendez-vous.')}</small>
          <label><span class="message-label">{t('Message','Mensaje','Message')}</span>
            <span class="appointment">{t('(optional)','(opcional)','(facultatif)')}</span>
            <textarea name="message" maxlength="750" rows="3"></textarea></label>
        </div>
        <p class="info">{info}</p>
        <button class="btn primary" type="submit">{icon('chat')}{submit}</button>
      </fieldset>
      <div class="feedback" role="status" aria-live="polite" aria-atomic="true" tabindex="-1"></div>
      {draft}
    </form>"""
