"""Static translations. Language availability is not a staffing claim."""
import re
from html import escape

def languages(r):
    return ('en','es','fr') if r['state'] in ('LA','ME') else ('en','es')

def switcher(r,lang):
    labels={'en':'English','es':'Español','fr':'Français'}
    links=[]
    order=list(languages(r))
    if re.search('peluquer|barber[ií]a|hispana|dominican|latino',r['name'],re.I):
        order=['es','en']+order[2:]
    for k in order:
        url='./' if k=='en' else k+'.html'
        current=' aria-current="page"' if lang==k else ''
        links.append(f'<a lang="{k}" hreflang="{k}" href="{url}"{current}>{labels[k]}</a>')
    return '<nav aria-label="Language / Idioma / Langue">'+''.join(links)+'</nav>'

def localized(r,lang,theme,art,story,link):
    if lang=='en':return art,story
    name,city,street=[escape(x) for x in (r['name'],r['city'],r['address'].split(',')[0])]
    if theme=='lacquer':
        for a,b in [('Try a finish · illustrated color study','Prueba un acabado · muestra ilustrada'),(' Cherry',' Cereza'),(' Pearl',' Perla'),(' Berry',' Mora')]:art=art.replace(a,b)
        story='''<h2>Del degradado a las puntas perladas</h2><p>En RGV, en West University Drive, la punta francesa es solo una opción. El menú del salón de Edinburg también incluye el cambio suave de tonos del ombré y el brillo de las puntas perladas.</p><p>Elige el acabado que te gusta. Pregunta qué técnica te conviene según el largo que buscas, ya sea gel, polvo de inmersión o acrílico.</p>'''+link('https://salondiscover.com/rgv-nails-spa-78539/','Ver los servicios')
    elif theme=='grove':
        story='''<h2>Una pausa en el Loop</h2><p>Cerca del cruce de McCann Road y Loop 281, los clientes descubren un rincón tranquilo de Longview. En sus reseñas de Natural Nails destacan el ambiente relajado y el tiempo dedicado a cada detalle.</p>'''+link('https://www.bestprosintown.com/tx/longview/natural-nails-/','Leer las reseñas de Longview')+'''<details open><summary>Un estilo sencillo</summary>Prueba una manicura francesa o pregunta por una pedicura.</details><details><summary>Un toque de brillo</summary>Trae una foto de referencia para un acabado cromado, con brillantina o con diseños.</details>'''
    elif theme=='postcard':
        story='''<h2>El libro que inspiró una manicura</h2><p>Una visita a Jen’s en Yuma comenzó con una idea sacada de una novela de fantasía, <em>Fourth Wing</em>. En su reseña, la persona que llevó el libro cuenta cuánto le gustó ver esa idea plasmada en sus uñas.</p><p>Otras reseñas hablan de una manicura rápida y sencilla. Las dos historias empiezan en el local B5 de South Avenue 8 E.</p>'''+link('https://www.loc8nearme.com/arizona/yuma/jens-nails/3898055/','Leer las experiencias originales')
    elif theme in ('crown','press','dinos'):
        pass
    elif lang=='fr':
        story=f'<h2>Votre visite à {city}</h2><p>Retrouvez {name} au {street}. Avant de vous déplacer, consultez les avis et contactez l’établissement pour connaître les disponibilités.</p>'+link(r['maps'],'Lire les avis')
    else:
        story=f'<h2>Tu visita en {city}</h2><p>Encontrarás {name} en {street}. Antes de ir, consulta las reseñas y pregunta por los horarios disponibles.</p>'+link(r['maps'],'Leer las opiniones de clientes')
    return art,story

def special(slug,lang,link):
    es=lang=='es'
    if slug=='barber-kings-brownsville-tx-4':
        art='''<svg viewBox="0 0 480 420" aria-hidden="true"><defs><pattern id="stripes" width="26" height="26" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><rect width="9" height="26" fill="#34332f"/></pattern></defs><rect width="480" height="420" fill="url(#stripes)"/><circle cx="240" cy="210" r="172" fill="#181917" stroke="#eabb61" stroke-width="3"/><path fill="#eabb61" d="M100 138L182 204 240 98 298 204 380 138 339 273H141Z M145 290H335V310H145Z"/><path fill="#181917" d="M240 182L262 219 240 255 218 219Z"/></svg>'''
        title='Un corte para volver' if es else 'A reason to come back'
        copy='En Boca Chica Boulevard, un cliente llegó buscando un corte y salió con ganas de volver. En su reseña de Barber Kings menciona a Orlando por la atención que recibió.' if es else 'A Brownsville customer came to Boca Chica Boulevard for a haircut and left with plans to return. Their review of Barber Kings singles out Orlando for the care he took that day.'
        src='https://www.bestprosintown.com/tx/brownsville/barbers/'
        theme='crown'
    elif slug=='classic-cuts-barbershop-las-cruces-nm-5':
        art='''<svg viewBox="0 0 400 440" aria-hidden="true"><defs><pattern id="pole" width="80" height="100" patternUnits="userSpaceOnUse" patternTransform="rotate(36)"><rect width="80" height="35" fill="#ac321f"/><rect y="50" width="80" height="35" fill="#1a415b"/></pattern></defs><circle cx="200" cy="220" r="188" fill="#e8c581"/><g stroke="#152e3d" stroke-width="7" fill="#fff8e4"><circle cx="200" cy="84" r="55"/><rect x="134" y="96" width="132" height="258"/><rect x="134" y="96" width="132" height="258" fill="url(#pole)"/><rect x="114" y="72" width="172" height="31" rx="12"/><rect x="114" y="345" width="172" height="31" rx="12"/><path d="M145 379H255L237 399H163Z"/></g></svg>'''
        title='Dos generaciones en la barbería' if es else 'Two generations in the chair'
        copy='Un abuelo recordó dos cortes en su reseña de Classic Cuts. Agradeció el trabajo de Daniel Vasquez y contó que su nieto también salió con un gran corte del local de East Lohman Avenue.' if es else 'One review of Classic Cuts remembers two haircuts. A grandfather praised barber Daniel Vasquez and added that his grandson got a great cut at the East Lohman Avenue shop too.'
        src='https://reviews.birdeye.com/classic-cuts-barbershop-170200890050470'
        theme='press'
    elif slug=='dinos-peluqueria-y-barberia-hispana-greenville-sc-587':
        art='<div class="number"><small>'+('Primer piso · Local' if es else 'First floor · Suite')+'</small>124</div>'
        title='Una recomendación para Brayan' if es else 'A shout-out for Brayan'
        copy='En una reseña en español, un cliente de Dinos recomendó a Brayan y destacó su manera de cortar el cabello. Para llegar, busca el local 124 en el primer piso de 6300 White Horse Road.' if es else 'In a Spanish-language review of Dinos, one visitor singled out Brayan for his haircut. Look for suite 124 on the first floor at 6300 White Horse Road.'
        src='https://reviews.birdeye.com/dinos-peluquera-y-barbera-hispana-171335240274069'
        theme='dinos'
    else:return None
    return theme,art,f'<h2>{title}</h2><p>{copy}</p>'+link(src,'Leer la reseña original' if es else 'Read the original review')
