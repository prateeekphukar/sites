"""Business landing page. Listing facts are drawn from the supplied snapshot."""
from html import escape as e
from urllib.parse import parse_qs, urlsplit

from engagement import COMMENTS, PHONES, REELS
from graphics import icon, model, monogram, showroom
from languages import switcher, translator
from requests_page import inquiry, provider

CATEGORIES = {
    'Barber shop': ('Barber shop','Barbería','Barbier'),
    'Nail salon': ('Nail salon','Salón de uñas','Salon de manucure'),
    'Hair salon': ('Hair salon','Peluquería','Salon de coiffure'),
    'Hairdresser': ('Hairdresser','Estilista','Coiffeur'),
    'Beauty salon': ('Beauty salon','Salón de belleza','Institut de beauté'),
}


def external(url, label, glyph='', css=''):
    parsed = urlsplit(url)
    if parsed.scheme != 'https' or not parsed.hostname or parsed.username:
        return ''
    return (f'<a class="{css}" target="_blank" rel="noopener noreferrer" href="{e(url)}">'
            f'{icon(glyph) if glyph else ""}{label}<span aria-hidden="true">↗</span></a>')


def profiles(row, key, t):
    social = row.get('social') or ''
    host = urlsplit(social).hostname or ''
    fb = social if host in ('www.facebook.com','facebook.com','m.facebook.com') else row['facebook']
    links = external(fb, 'Facebook', 'chat')
    if host in ('instagram.com','www.instagram.com'):
        links += external(social.split('?')[0], 'Instagram', 'camera')
    elif provider(row):
        links += external(social,t('Booking site','Sitio de reservas','Réservation en ligne'),'calendar')
    elif host in ('linktr.ee','sites.google.com','boppr.me'):
        links += external(social,t('More links','Más enlaces','Autres liens'),'link')
    if key in REELS:
        links += external('https://www.facebook.com/reel/'+REELS[key][0],
                          t('Watch reel','Ver video','Voir la vidéo'),'play')
    return links


def render(row, config=None):
    t = translator(row)
    name, city, state, address = (e(row[k]) for k in ('name','city','state','address'))
    category = t(*CATEGORIES[row['category']])
    kind = model(row)
    key = row['facebook'].split('/')[-1]
    assert key.isdigit()
    phone = PHONES.get(key)
    contact = external('https://m.me/'+key, 'Messenger', 'message', 'btn outline')
    if phone:
        contact = f'<a class="btn outline" href="tel:+1{phone}">{icon("phone")}({phone[:3]}) {phone[3:6]}-{phone[6:]}</a>'
    query = parse_qs(urlsplit(row['maps']).query)
    lat, lon = map(float, query['query'][0].split(','))
    assert -90 <= lat <= 90 and -180 <= lon <= 180
    directions = external(f'https://www.google.com/maps/dir/?api=1&destination={lat},{lon}',
                          t('Get directions','Cómo llegar','Itinéraire'),'route','directions')
    rating = 'Google Maps'
    if row.get('rating') and row.get('reviews'):
        rating = (f'<strong>{row["rating"]:g}</strong><span class="stars" aria-hidden="true" style="--score:{float(row["rating"])*20:g}%">★★★★★</span>'
                  f'<span>{int(row["reviews"]):,} {t("Google reviews","reseñas en Google","avis Google")}</span>')
    reviews = external(row['maps'],rating,css='rating')
    quote = ''
    if key in COMMENTS:
        source, comments = COMMENTS[key]
        author, en, es = comments[0]
        credit = e(author) if author else t('Review summary','Resumen de la reseña','Résumé de l’avis')
        quote = f'<blockquote>{t(en,es,en)}<cite>{external(source,credit)}</cite></blockquote>'
    notice = t('UNOFFICIAL DESIGN CONCEPT','DISEÑO NO OFICIAL','MAQUETTE NON OFFICIELLE')
    length = max(len(row['name']), max(map(len,row['name'].split()))*2)
    size = 'compact' if length > 34 else 'medium' if length > 19 else 'large'
    book = t('Request appointment','Solicitar cita','Demander un rendez-vous')
    variant = int(row['slug'].split('-')[-1]) % 3
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<meta name="description" content="{name} · {city}, {state}. Independent preview with contact details, directions and appointment inquiries.">
<title>{name} · {city}, {state} | Preview</title>
<noscript><style>nav a[data-mode]{{display:none}}</style></noscript>
<link rel="icon" href="../assets/{kind}.svg">
<link rel="stylesheet" href="../assets/style.css?v=3">
<script src="../assets/request.js?v=3" defer></script>
<script type="module" src="../assets/objects.js?v=2"></script>
</head>
<body class="{kind} v{variant}">
<header class="wrap top">
  <div class="brand"><b aria-hidden="true">{monogram(row)}</b>{category}</div>
  <nav><a href="#visit">{t('Visit','Visita','Accès')}</a>
  <a href="#contact" data-mode="question">{t('Contact','Contacto','Contact')}</a>{switcher(row)}</nav>
</header>
<main>
  <div class="wrap hero">
    <div class="intro">
      <div class="eyebrow">{city}, {state}</div>
      <h1 class="{size}">{name}</h1>
      <div id="reviews">{reviews}</div>
      <div class="actions"><a class="btn primary" href="#book" data-mode="appointment">{icon('calendar')}{book}</a>{contact}</div>
    </div>
    {showroom(row,t)}
  </div>
  <div class="paper">
    <div id="book" class="wrap details">
      <section id="visit">
        <div class="eyebrow">{t("Location","Ubicación","Adresse")}</div>
        <h2>{t('Plan your visit','Planea tu visita','Votre visite')}</h2>
        <address>{icon('pin')}<span>{address}</span></address>
        {directions}
        <div class="channels">{profiles(row,key,t)}</div>
        {quote}
        <small>{t('Listing checked','Ficha consultada','Fiche consultée')} · {e(row['checked'])}</small>
      </section>
      {inquiry(row,t,phone,config)}
      <noscript>{external('https://m.me/'+key,'Messenger','message')} · {t('Enable JavaScript to use the form.','Activa JavaScript para usar el formulario.','Activez JavaScript pour utiliser le formulaire.')}</noscript>
    </div>
  </div>
</main>
<footer class="wrap"><span>{name}</span><span>{notice} · Peedeefff</span></footer>
</body></html>"""
