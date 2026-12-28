"""Public contact channels, cited feedback and selected business videos."""
from pathlib import Path
import json
from urllib.parse import quote

PHONES=json.loads(Path(__file__).with_name('phones.json').read_text())
# Review excerpts are kept separate from salon-produced work samples.
COMMENTS={
'566969507124864':('https://salondiscover.com/rgv-nails-spa-78539/',[
 ('Heidy C.','Amazing nail art.','Diseños de uñas increíbles.'),
 ('Iris Q.','Great atmosphere, great music and great service!','¡Gran ambiente, muy buena música y excelente servicio!'),
 ('Stephanie T.','my nails always come out better than I expect','mis uñas siempre quedan mejor de lo que espero')]),
'106070049213773':('https://www.bestprosintown.com/tx/longview/natural-nails-/',[
 ('','Visitors highlight the relaxing atmosphere and the technicians’ attention to detail.','Los clientes destacan el ambiente tranquilo y la atención al detalle del equipo.')]),
'1910684105867397':('https://reviews.birdeye.com/jens-nails-170102255022995',[
 ('','A reviewer appreciated the warm welcome and the creative way the salon interpreted a design idea.','Una reseña destaca la cálida bienvenida y la creatividad con que el equipo interpretó una idea de diseño.')]),
'236042656483907':('https://www.bestprosintown.com/tx/brownsville/barbers/',[
 ('','A customer praised Orlando’s service and said they planned to return.','Un cliente elogió la atención de Orlando y dijo que pensaba volver.')]),
'355706421933639':('https://reviews.birdeye.com/classic-cuts-barbershop-170200890050470',[
 ('','A grandfather praised Daniel Vasquez and was happy with his grandson’s haircut too.','Un abuelo elogió a Daniel Vasquez y también quedó contento con el corte de su nieto.')]),
'106803551573093':('https://reviews.birdeye.com/dinos-peluquera-y-barbera-hispana-171335240274069',[
 ('','A customer recommended Brayan and gave the experience a ten out of ten.','Un cliente recomendó a Brayan y le dio un diez de diez a la experiencia.')])}
REELS={
 '566969507124864':('1094036466792559','Peppermint swirl pedicure, step by step','Pedicura de menta paso a paso'),
 '106070049213773':('2097085177575928','Spooky season at Natural Nails','Halloween en Natural Nails')}
EXTRA={'566969507124864': [('1094335646350206','RGV Nails · Reel 02'),('2258712754885125','RGV Nails · Reel 03')]}

def engagement(r,lang,tr,link,fb,score,reviews,checked,e):
    key=r['facebook'].rstrip('/').split('/')[-1]
    assert key.isdigit()
    num=PHONES.get(key)
    call=''
    if num:
        phone=f'({num[:3]}) {num[3:6]}-{num[6:]}'
        call=f"""<a class="dial" href="tel:+1{num}">{tr('Call','Llamar','Appeler')} {phone}</a>"""
    message=link('https://m.me/'+key,tr('Message on Messenger','Enviar mensaje por Messenger','Contacter sur Messenger'))
    from requests_page import filename
    request=filename(lang)
    booking=tr('Request appointment','Solicitar cita','Demander un rendez-vous')
    form=tr('Contact form','Formulario de contacto','Formulaire de contact')
    if num:
        call+=link('https://wa.me/1'+num,tr('Try WhatsApp','Probar WhatsApp','Essayer WhatsApp'),'wa')
        call+='<p>'+tr('WhatsApp availability unverified.','WhatsApp sin verificar.','WhatsApp non vérifié.')+'</p>'
    call+=f'<a href="{request}#contact">{form}</a>'
    contact=tr('Contact','Contacto','Contact')
    prompt=tr('Ask about prices, opening hours and available appointments.','Pregunta por precios, horarios y citas disponibles.','Renseignez-vous sur les tarifs, les horaires et les rendez-vous disponibles.')
    contacts=f'<aside id="contact"><div><small>{e(r["name"])}</small><h2>{contact}</h2><p>{prompt}</p></div><div>{call}{message}<div>{fb}</div></div></aside>'
    rating=tr('Customer reviews','Opiniones de clientes','Avis clients')
    comments=''
    if key in COMMENTS:
        rating=tr('Selected positive reviews','Reseñas positivas seleccionadas','Sélection d’avis positifs')
        src,items=COMMENTS[key]
        label=tr('Review summary','Resumen de reseña','Résumé')
        pieces=[]
        for author,en,es in items:
            msg=e(es if lang=='es' else en)
            if author:
                msg=f'“{msg}”'
            pieces.append(f'<figure><p>{msg}</p><figcaption>{author or label}</figcaption></figure>')
        source=link(src,tr('Read the original reviews','Leer reseñas originales','Voir les avis'))
        comments='<div class="voices">'+''.join(pieces)+'</div>'+source
    feedback=f'<div id="reviews"><small>{checked} {e(r["checked"])}</small><h2>{rating}</h2><strong>{score}</strong>{comments}<div>{reviews}</div></div>'
    video=''
    if key in REELS:
        rid,en,es=REELS[key]
        caption=es if lang=='es' else en
        url='https://www.facebook.com/reel/'+rid+'/'
        watch=link(url,tr('Watch on Facebook','Ver en Facebook','Voir sur Facebook'))
        more=''.join(link('https://www.facebook.com/reel/'+id+'/',title) for id,title in EXTRA.get(key,[]))
        src='https://www.facebook.com/plugins/video.php?href='+quote('https://www.facebook.com/watch/?v='+rid,safe='')+'&show_text=false&width=320&height=568&autoplay=false'
        video=f"""<section id="video"><div><small>Facebook Reels · {e(r['name'])}</small><h2>{caption}</h2>{watch}<div>{more}</div></div>
        <iframe loading="lazy" src="{e(src)}" title="{e(caption)}" allow="fullscreen; picture-in-picture" allowfullscreen></iframe></section>"""
    title=tr('A quick introduction','Una breve presentación','En quelques secondes')
    label=tr('Illustrated preview','Presentación ilustrada','Présentation illustrée')
    film=f"""<section id="intro-film"><div><small>{label} · 0:09</small><h2>{title}</h2><p>{e(r['name'])} · {e(r['city'])}, {e(r['state'])}</p></div>
    <video controls playsinline preload="none" poster="cover.jpg" aria-label="{label} · {e(r['name'])}" src="intro.mp4"></video></section>"""
    target='video' if video else 'intro-film'
    video_label=tr('Video','Video','Vidéo')
    short=tr('Reviews','Reseñas','Avis')
    nav=f"""<div class="quick"><a class="book" href="{request}">{booking}</a><a href="{request}#contact">{contact}</a><a href="#{target}">{video_label}</a><a href="#model">3D</a><a href="#reviews">{short}</a><a href="#contact">{tr('Call or message','Llamar o escribir','Appeler ou écrire')}</a></div>"""
    return nav,video+film+feedback+contacts
