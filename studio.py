"""Compose static pages with location-specific art and sourced editorial features."""
from urllib.parse import parse_qs,urlsplit
from random import Random
from motifs import emblem
from graphics import showroom, script


def feature(slug,link):
    if slug=='rgv-nails-spa-edinburg-tx-1':
        return 'lacquer','''<script type="module" src="../assets/polish.js"></script><div class="samples"><div class="tips" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div>
        <fieldset><legend>Try a finish · illustrated color study</legend>
        <label><input type="radio" name="coat" checked> Cherry</label>
        <label><input type="radio" name="coat" id="pearl"> Pearl</label>
        <label><input type="radio" name="coat" id="berry"> Berry</label></fieldset></div>''','''<h2>From a soft fade to a pearl tip</h2>
        <p>At RGV on West University Drive, a French tip is just one way to finish a set. The Edinburg salon’s service listing pairs the soft color transitions of ombré with the crisp shine of pearl tips.</p>
        <p>Start with a finish you like. Then ask the team about gel manicures, dip powder or acrylics and how each would work with your preferred length.</p>'''+link('https://salondiscover.com/rgv-nails-spa-78539/','Explore the service listing')
    if slug=='natural-nails-longview-tx-2':
        leaves=''.join(f'<ellipse cx="{x}" cy="{y}" rx="38" ry="96" transform="rotate({a} {x} {y})" fill="{c}"/>' for x,y,a,c in [(173,410,-52,'#839676'),(315,348,45,'#b0bc96'),(145,254,-43,'#cbd2aa'),(265,185,34,'#8da585'),(175,107,-17,'#dfe3bc')])
        return 'grove',f'''<svg viewBox="0 0 460 560" aria-hidden="true"><rect width="460" height="560" fill="#234d3c"/><circle cx="328" cy="108" r="62" fill="#efc690"/>{leaves}<path d="M277 560 Q244 320 178 90 M262 471L122 367 M242 416L366 295 M226 341L104 213 M216 265L298 135" stroke="#f8eedb" stroke-width="3" fill="none"/></svg>''','''<h2>A pause on the Loop</h2><p>Near the busy corner of McCann Road and Loop 281, customers describe a quieter side of Longview. In reviews of Natural Nails, they remember the relaxed atmosphere and the time spent getting the details right.</p>'''+link('https://www.bestprosintown.com/tx/longview/natural-nails-/','Read the Longview reviews')+'''<details open><summary>Soft and simple</summary>Consider a French manicure or ask about a pedicure.</details><details><summary>Light-catching details</summary>Bring a reference for a chrome finish, glitter or nail art.</details>'''
    if slug=='jen-s-nails-yuma-az-3':
        return 'postcard','''<svg viewBox="0 0 1000 340" aria-hidden="true"><rect width="1000" height="340" fill="#ffbb78"/><circle cx="665" cy="183" r="145" fill="#ffedac"/><path fill="#dd663d" d="M0 188L120 89 237 191 320 143 544 222 751 163 890 85 1000 129V340H0Z"/><path fill="#9d3841" d="M0 232L282 193 490 288 850 172 1000 181V340H0Z"/><path fill="#41243c" d="M0 244Q315 333 565 300T1000 210V340H0Z"/><path stroke="#41243c" stroke-width="21" stroke-linecap="round" fill="none" d="M144 310V75 M144 190Q91 194 91 161V125 M144 159Q195 160 195 128V109 M864 266V168 M864 224Q827 227 827 198"/></svg>''','''<h2>The book that became a manicure</h2><p>One Yuma customer arrived at Jen’s with a different kind of reference. It was <em>Fourth Wing</em>, a fantasy novel. In a review, the reader recalls how much they loved seeing an idea from the book turn into nail art.</p><p>Other visitors write about a quick, simple manicure. Both stories start in Suite B5 on South Avenue 8 E.</p>'''+link('https://www.loc8nearme.com/arizona/yuma/jens-nails/3898055/','Read the original accounts')
    
def poster(rand,category,r):
    # Draw a custom print for each shop, with tools or polish shapes in the foreground.
    n=rand.randrange(7,23)
    petals=''.join(f'<ellipse cx="240" cy="124" rx="{290/n:.1f}" ry="106" transform="rotate({360*i/n} 240 240)"/>' for i in range(n))
    hair=category in ('Barber shop','Hair salon','Hairdresser')
    icon=('<path d="M-61 69L70 -102Q87 -72 28 3L-26 72 M61 69L-70 -102Q-87 -72 -28 3L26 72"/><circle cx="-48" cy="85" r="30"/><circle cx="48" cy="85" r="30"/>' if hair else ''.join(f'<rect x="{x-25}" y="{-80+abs(x)//2}" width="50" height="148" rx="25" transform="rotate({x/5} {x} 50)"/>' for x in (-65,0,65)))
    icon,petals=emblem(r,rand,icon,petals)
    return f'''<svg aria-hidden="true" viewBox="0 0 480 480"><g fill="var(--accent)" transform="rotate({rand.randrange(45)} 240 240)">{petals}</g><circle cx="240" cy="240" r="148" fill="var(--bg)"/><g transform="translate(240 240) rotate({rand.randrange(-38,39)})" stroke="currentColor" stroke-width="9" fill="none" stroke-linejoin="round">{icon}</g></svg>'''

from engagement import engagement
from languages import localized, special, switcher

def render(r,e,link,lang='en'):
    def tr(en,es,fr):
        return {'en':en,'es':es,'fr':fr}[lang]
    slug=r['slug']
    rand=Random(slug)
    name,city,state,cat,address=[e(r[k]) for k in ('name','city','state','category','address')]
    cat=tr(cat,{'Barber shop':'Barbería','Nail salon':'Salón de uñas','Hair salon':'Peluquería','Beauty salon':'Salón de belleza','Hairdresser':'Estilista'}[cat],{'Barber shop':'Barbier','Nail salon':'Salon de manucure','Hair salon':'Salon de coiffure','Beauty salon':'Institut de beauté','Hairdresser':'Coiffeur'}[cat])
    lat,lon=map(float,parse_qs(urlsplit(r['maps']).query)['query'][0].split(','))
    assert -90<=lat<=90 and -180<=lon<=180
    count=int(r.get('reviews') or 0)
    score=f"{r['rating']:g} / 5 · {count:,} Google reviews" if count and r.get('rating') else ''
    if score and lang!='en':
        score=score.replace('.',',').replace('Google reviews',tr('Google reviews','reseñas en Google','avis Google'))
    fb=link(r['facebook'],'Facebook')
    social=r.get('social')
    if social and social!=r['facebook']:
        fb+=link(social,{'www.instagram.com':'Instagram','www.facebook.com':tr('Facebook profile','Perfil de Facebook','Profil Facebook')}.get(urlsplit(social).hostname,tr('More from the business','Más información','En savoir plus')))
    custom=special(slug,lang,link) or feature(slug,link)
    if custom:
        theme,art,story=custom
    else:
        theme=rand.choice('broadsheet marquee seal folio ribbon spread'.split())
        art=poster(rand,r["category"],r)
        street=address.split(',')[0]
        heading=rand.choice([f'On the map in {city}',f'Local listing',f'A {city} address',f'At {street}',f'The local picture'])
        intro=rand.choice([f'The sign to look for in {city} is {name}. Find the {cat.lower()} at {street}.',f'{street} is home to {name}, a {cat.lower()} in {city}.',f'In {city}, {name} is listed as a {cat.lower()} at {street}.'])
        note=f'By {e(r["checked"])}, visitors had left {count:,} Google reviews.' if count else ''
        story=f'<h2>{heading}</h2><p>{intro} {note}</p>'+link(r['maps'],'Read customer experiences')
    art,story=localized(r,lang,theme,art,story,link)
    palette=rand.choice(['#142e32 #f6edda #ee906c','#f8ecde #382335 #b04d32','#241b35 #fceacb #caa1fc','#f4f1de #163834 #528764','#171717 #fffaf1 #f5c441','#f9dce4 #502331 #b7335b','#e4eaf8 #18274a #3751aa','#571e20 #fff1e2 #edbd79']).split()
    font=rand.choice(['Georgia,serif','system-ui,sans-serif','Arial,sans-serif','monospace'])
    style=f'--bg:{palette[0]};--ink:{palette[1]};--accent:{palette[2]};--font:{font};--weight:{rand.choice([400,700,900])};--case:{rand.choice(["none","uppercase"])};--radius:{rand.choice(["0","50%","48% 48% 0 0","16px"])}'
    find=tr('Find us','Cómo llegar','Accès')
    title=f'<div class="title"><small>{city} / {state} &nbsp; · &nbsp; {cat}</small><h1>{name}</h1><a href="#visit">{find} ↓</a></div>'
    art,extra_model=showroom(r,theme,tr,art)
    picture=f'<div class="art">{art}</div>'
    article=f'<article>{story}</article>'
    visit_title=tr('Visit','Visita','Adresse de')
    directions=f'https://www.google.com/maps/dir/?api=1&destination={lat},{lon}'
    go=link(directions,tr('Get directions','Obtener indicaciones','Itinéraire'))
    reviews=link(r['maps'],tr('Google listing & reviews','Reseñas en Google','Fiche et avis Google'))
    checked=tr('Listing checked','Ficha consultada el','Fiche consultée le')
    map_label=tr('Map','Mapa','Carte')
    visit=f"""<section id="visit"><div>{extra_model}<small>{city} · {state}</small><h2>{visit_title} {name}</h2><p>{address}</p>{go}</div>
    <iframe loading="lazy" title="{map_label} · {name} · {address}" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={lat},{lon}&amp;hl={lang}&amp;z=16&amp;output=embed" allowfullscreen></iframe></section>"""
    quick,profiles=engagement(r,lang,tr,link,fb,score,reviews,checked,e)
    parts={
      'crown':f'<header>{title}{picture}</header>{profiles}{article}{visit}',
      'press':f'{title}<header>{picture}{article}</header>{visit}{profiles}',
      'dinos':f'{title}<header>{article}{picture}</header>{profiles}{visit}',
      'lacquer':f'<header>{title}{picture}</header>{article}{profiles}{visit}',
      'grove':f'<header>{picture}<div>{title}{article}</div></header>{visit}{profiles}',
      'postcard':f'<header>{title}{picture}</header>{article}{visit}{profiles}',
      'broadsheet':f'{title}<header>{article}{picture}</header>{profiles}{visit}',
      'marquee':f'<header>{picture}{title}</header>{profiles}{article}{visit}',
      'seal':f'<header>{picture}{title}</header>{visit}{article}{profiles}',
      'folio':f'<header>{title}{picture}</header>{article}{visit}{profiles}',
      'ribbon':f'{title}{profiles}<header>{picture}{article}</header>{visit}',
      'spread':f'<header><div>{title}{article}</div>{picture}</header>{profiles}{visit}'}
    notice=tr('UNOFFICIAL DESIGN CONCEPT','PROPUESTA DE DISEÑO NO OFICIAL','MAQUETTE NON OFFICIELLE')
    footer=tr('Independent preview. Contact the business directly for appointments.','Propuesta independiente. Para reservar, contacta directamente con el negocio.','Maquette indépendante. Pour prendre rendez-vous, contactez directement le salon.')
    preview=tr('Preview','Vista previa','Aperçu')
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>{name} · {city}, {state} — {preview}</title><link rel="stylesheet" href="../assets/studio.css"></head>
<body class="{theme}" style="{e(style)}"><div class="notice">{notice} · Peedeefff</div>{switcher(r,lang)}{quick}<main>{parts[theme]}</main><footer>{name} · Peedeefff · {footer}</footer>{script()}</body></html>"""
