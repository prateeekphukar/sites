"""Original stroke icons and per-business object choices, generated with the HTML."""
from html import escape
from urllib.parse import urlsplit
import re

PATHS={
'calendar':'M5 5h14q2 0 2 2v12q0 2-2 2H5q-2 0-2-2V7q0-2 2-2ZM7 3v4m10-4v4M3 10h18M8 15l3 3 5-5',
'chat':'M4 17a9 9 0 1 1 5 3L3 22ZM8 10h8m-8 4h5',
'phone':'M5 3h3l2 5-3 2a16 16 0 0 0 7 7l2-3 5 2v3q0 3-4 2C9 19 5 15 3 7Q2 3 5 3Z',
'play':'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0ZM10 8l6 4-6 4Z',
'star':'M12 2l3 6.5 7 1-5 5 1 7-6-3.5-6 3.5 1-7-5-5 7-1Z',
'pin':'M20 10q0 5-8 12-8-7-8-12a8 8 0 1 1 16 0Zm-5 0a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z',
'route':'M3 11 21 3l-8 18-2-8Z',
'message':'M4 17a9 9 0 1 1 5 3L3 22Zm3-3 4-5 3 3 3-2-4 5-3-3Z',
'camera':'M7 3h10q4 0 4 4v10q0 4-4 4H7q-4 0-4-4V7q0-4 4-4ZM16 12a4 4 0 1 1-8 0 4 4 0 1 1 8 0Zm1-5h.2',
'wa':'M4 17a9 9 0 1 1 5 3L3 22ZM9 7l1 3-1 1q1 3 4 4l1-1 3 1q-1 3-4 2-5-2-6-7 0-2 2-3Z',
'mail':'M3 5h18v14H3ZM3 6l9 7 9-7',
'home':'M2 11 12 3l10 8M5 9v12h5v-7h4v7h5V9',
'link':'M10 14l4-4M7 12l-2 2a4 4 0 0 0 6 6l3-3m3-5 2-2a4 4 0 0 0-6-6l-3 3',
'rotate':'M4 11c1-6 12-7 16-2q5 7-8 9H6m4-4-4 4 4 4M3 7l1 4 4-1',
'check':'M3 12l6 6L21 5',
'pole':'M8 5h8v14H8ZM6 3h12M6 21h12M8 12l8-6m-8 12 8-6',
'polish':'M10 2h4v8h-4ZM7 10h10l2 3v7q0 2-2 2H7q-2 0-2-2v-7ZM8 14v4',
'shears':'M9 17a3 3 0 1 1-6 0 3 3 0 1 1 6 0Zm12 0a3 3 0 1 1-6 0 3 3 0 1 1 6 0ZM8 15 19 3M16 15 5 3',
'perfume':'M9 2h6v4H9ZM12 6v4M5 10h14l2 5-2 6H5l-2-6ZM17 4h2m2 2h1m-1-4h1'}
def icon(key):
    return f'<svg class="glyph" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"><path d="{PATHS[key]}"/></svg>'

def action(url):
    if url.startswith('tel:'):return 'phone'
    if url.endswith('#contact'):return 'mail' if url!='#contact' else 'chat'
    if 'booking' in url or url=='#book':return 'calendar'
    if url=='#model':return 'rotate'
    if url=='#visit':return 'pin'
    if url in ('#reviews',):return 'star'
    if url in ('#video','#intro-film') or '/reel/' in url:return 'play'
    if url in ('./','es.html','fr.html'):return 'home'
    host=urlsplit(url).hostname or ''
    if host=='wa.me':return 'wa'
    if host=='m.me':return 'message'
    if 'instagram.com' in host:return 'camera'
    if 'facebook.com' in host:return 'chat'
    if '/maps/dir/' in url:return 'route'
    if '/maps/' in url:return 'star'
    if any(k in host for k in ('booksy','vagaro','square','getsquire','booking.','barberly','acuity')):return 'calendar'
    return 'link'

def model(r):
    return {'Barber shop':'pole','Nail salon':'polish','Beauty salon':'perfume','Hairdresser':'shears','Hair salon':'shears'}[r['category']]

def decorate(page,r):
    def add(m):
        tag,url=m.groups()
        return tag if 'hreflang' in tag else tag+icon(action(url))
    page=re.sub(r'(<a [^>]*?href="([^"]+)"[^>]*>)',add,page)
    page=page.replace('<button type="submit" disabled>','<button type="submit" disabled>'+icon('check'))
    return page.replace('</head>',f'<link rel="icon" href="../assets/{model(r)}.svg"></head>')

def favicons(out):
    for k in ('pole','polish','perfume','shears'):
        svg=icon(k).replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" ').replace('currentColor','#ffe3a9').replace('<path','<rect width="24" height="24" rx="5" fill="#162e30" stroke="none"/><path')
        (out/'assets'/(k+'.svg')).write_text(svg)

def showroom(r,theme,tr,art):
    kind=model(r)
    monogram=escape(''.join(w[0].upper() for w in re.findall(r'\w+',r['name'])[:2]))
    label=tr('Rotate','Girar','Tourner')
    desc={'pole':tr('Barber pole','Poste de barbería','Enseigne de barbier'),
          'polish':tr('Nail lacquer','Esmalte de uñas','Vernis à ongles'),
          'perfume':tr('Perfume bottle','Frasco de perfume','Flacon de parfum'),
          'shears':tr('Styling shears','Tijeras de peluquería','Ciseaux de coiffure')}[kind]
    special=theme in ('grove','postcard','crown','press','dinos','lacquer')
    fallback=icon(kind) if special else art
    block=f"""<div id="model" class="showroom" data-model="{kind}" data-mark="{monogram}" data-seed="{int(r['slug'].split('-')[-1])}">
    <div class="stage" aria-hidden="true">{fallback}</div>
    <div class="turn" hidden><button type="button" aria-label="{label} · {desc}">{icon('rotate')}{label} 3D</button></div></div>"""
    if special:
        return art,block
    return block,''

def script():
    return '<script type="module" src="../assets/objects.js?v=2"></script>'
