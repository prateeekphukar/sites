"""Elite's separate bilingual page. All listing data comes from the original snapshot."""
from html import escape
import json
from urllib.parse import quote
from engagement import PHONES
from graphics import icon
from languages import translator, switcher
from requests_page import inquiry
from profiles import FEATURES


# Keep the staging demonstration separate from appointment and contact requests.
DESK_PREVIEW = (
    'https://booking-desk-public.pdfulkar.workers.dev/book/elite-barbershop-demo'
    '?location=b1450ec1-5b4a-4111-9f26-c92ae8977498'
    '&service=2b72c242-8930-46b4-8a17-c6513d085db5&language=en'
)


def render_elite(row, config):
    if row['slug'] != 'elite-barbershop-brownsville-tx-34':
        raise ValueError('Incorrect business for the Elite preview')
    tr = translator(row)
    def t(en, es):
        return tr(en, es, '')
    record = FEATURES[row['slug']]
    # Public posts listed at facebook.com/menselitebarbershop/reels/
    clips = [('1361810929475169', 'A fresh fade', 'Un nuevo degradado'),
             (record['reels'][0], 'Behind the camera', 'Detrás de la cámara'),
             ('1314795400845478', 'World Cup cuts', 'Cortes del Mundial')]
    facebook = '<svg class="glyph" aria-hidden="true" viewBox="0 0 24 24" fill="currentColor"><path d="M14 22V13h3l.6-3.5H14V7c0-1.2.5-1.8 2-1.8h1.8V2.2L15 2c-3.5 0-5.2 1.7-5.2 5v2.5H7V13h2.8v9Z"/></svg>'
    def reel(i, key, en, es):
        url = f'https://www.facebook.com/reel/{key}/'
        src = 'https://www.facebook.com/plugins/video.php?href='+quote(url,safe='')+'&show_text=false&width=340&height=604&autoplay=false&mute=true'
        return f"""<figure><div class="player"><iframe loading="lazy" title="Elite Barbershop · {en}" src="{escape(src)}" allow="fullscreen; picture-in-picture" allowfullscreen></iframe></div>
        <figcaption>0{i} &nbsp; {t(en,es)}</figcaption><a class="reel" target="_blank" rel="noopener noreferrer" href="{url}">{facebook}{t('Open on Facebook','Abrir en Facebook')} ↗︎</a></figure>"""
    players = ''.join(reel(i,*item) for i,item in enumerate(clips,1))
    # Verbatim excerpts from Google reviews shown by the linked Birdeye listing.
    comments = [('Wayne Cunagin','en',record['quote']),
                ('Daniela Ramirez','es','Super buenas personas, amables y con mucha experiencia 10/10 en todo!!'),
                ('Wally Cisneros','en','Raymond is an awesome barber always on point')]
    reviews = ''.join(f'<figure><blockquote lang="{lang}">“{escape(body)}”</blockquote><figcaption>{name} · Google</figcaption></figure>'
                      for name,lang,body in comments)
    phone = PHONES[row['facebook'].split('/')[-1]]
    tel = 'tel:+1' + phone
    pretty = f'({phone[:3]}) {phone[3:6]}-{phone[6:]}'
    directions = 'https://www.google.com/maps/dir/?api=1&amp;destination=25.9389494,-97.50936879999999'
    maps = escape(row['maps'])
    address = escape(row['address'])
    base = 'https://prateeekphukar.github.io/sites/'
    schema = dict(name=row['name'], telephone='+1'+phone, address=row['address'],
                  hasMap=row['maps'], sameAs=[row['facebook']], image=base+'assets/work/34.jpg')
    schema.update({'@context':'https://schema.org','@type':'HairSalon'})
    form = inquiry(row, tr, phone, config)
    fields = f"""<label>{t('Phone (optional)','Teléfono (opcional)')}<input type="tel" autocomplete="tel" name="phone" maxlength="25" pattern="[0-9 +.\\(\\)\\-]{{7,25}}"></label>"""
    if not config:
        fields += f"""<label>{t('Email (optional)','Correo (opcional)')}<input type="email" autocomplete="email" name="email" maxlength="254"></label>"""
    form = form.replace('<label class="appointment">',fields+'<label class="appointment">',1)
    book = t('Book appointment','Solicitar cita')
    call = t('Call now','Llamar')
    route = t('Get directions','Cómo llegar')
    shop = t('The shop','La barbería')
    services = t('Services','Servicios')
    visit = t('Visit','Visita')
    contact = t('Contact','Contacto')
    picks = ''.join(f'<button type="button" aria-pressed="false" class="pick"><small>0{i}</small>{t(en,es)}<b aria-hidden="true">+</b></button>'
                    for i,(en,es) in enumerate([('Haircut','Corte de pelo'),('Fade','Degradado'),('Beard trim','Arreglo de barba')],1))
    crest = f'<span class="crest">{icon("shears")}</span><span class="word">Elite<small>Barbershop</small></span>'
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Elite Barbershop | Fades &amp; Beard Trims in Brownsville, TX</title>
<meta name="robots" content="noindex,nofollow">
<meta name="description" content="Plan your visit to Elite Barbershop on Central Boulevard in Brownsville, Texas. Choose a cut or beard trim, get directions and request a time.">
<meta property="og:title" content="Elite Barbershop · Brownsville, TX"><meta property="og:type" content="website">
<meta property="og:description" content="Haircuts, fades and beard trims on Central Boulevard. Plan your visit.">
<meta property="og:image" content="{base}assets/work/34.jpg"><meta property="og:url" content="{base}{row['slug']}/">
<meta name="theme-color" content="#100e0c">
<link rel="icon" href="../assets/pole.svg">
<link rel="preload" href="../assets/cinzel.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../assets/elite.css?v=3">
<script type="application/ld+json">{json.dumps(schema)}</script>
<script defer src="../assets/request.js?v=3"></script><script defer src="../assets/elite.js?v=3"></script>
</head><body id="top">
<a class="skip" href="#main">{t('Skip to content','Saltar al contenido')}</a>
<header><div class="wrap bar"><a class="brand" href="#top">{crest}</a>
<nav id="links"><a href="#services">{services}</a><a href="#reels">Reels</a><a href="#story">{shop}</a><a href="#visit">{visit}</a><a href="#contact" data-mode="question">{contact}</a></nav>
{switcher(row)}
<a class="line" href="{tel}">{icon('phone')}{pretty}</a>
<button id="menu" aria-controls="links" aria-expanded="false">{t('Menu','Menú')} ☰</button>
</div></header>
<main id="main">
<section class="hero">
<img class="chair" alt="" width="1120" height="1120" src="../assets/elite-chair.webp" srcset="../assets/elite-chair-sm.webp 560w, ../assets/elite-chair.webp 1120w" sizes="(max-width: 760px) 300px, 51vw" fetchpriority="high">
<div class="wrap hero-inner"><div class="lead">
<div class="label city">Brownsville, Texas</div>
<h1>Elite <span>Barbershop</span></h1>
<p>{t('Precision fades, classic cuts and beard trims on Central Boulevard.','Degradados precisos, cortes clásicos y arreglos de barba en Central Boulevard.')}</p>
<div class="actions"><a class="gold" href="#book" data-mode="appointment">{icon('calendar')}{book}</a>
<a class="line" href="{tel}">{icon('phone')}{call}</a></div>
<a class="maplink" href="{directions}">{icon('pin')}{route} ↗︎</a>
</div></div>
<a class="down" href="#services">↓ &nbsp; {services}</a></section>
<div class="strip"><div class="wrap"><a href="{maps}"><strong>★ {row['rating']}</strong> {int(row['reviews'])} {t('Google reviews · Dec 2026','reseñas de Google · dic 2026')}</a>
<a href="{directions}">{icon('pin')}2494 Central Blvd</a>
<a href="#reels">{icon('play')}{t('Watch Reels','Ver reels')}</a></div></div>
<section id="services" class="wrap split section">
<div><div class="label">01 &nbsp; / &nbsp; {services}</div><h2>{t('In the chair','En la silla')}</h2>
<p>{t('Select one or more services for your request. Ask the shop for prices and timing.','Elige uno o más servicios para tu solicitud. Consulta precios y duración con la barbería.')}</p>
{picks}<a href="#book" class="gold next" data-mode="appointment">{t('Request a time','Solicitar hora')} <span id="count" aria-live="polite"></span> →</a></div>
<div class="showroom" id="model" data-model="elite" data-mark="EB" data-seed="34">
<div class="stage" aria-hidden="true"><img width="112" height="260" src="../assets/elite-pole.svg" alt=""></div>
<div class="turn" hidden><button>{icon('rotate')}{t('Rotate pole','Girar poste')}</button><button id="motion" aria-pressed="true"><span class="pause">{t('Pause','Pausa')}</span><span class="resume">{t('Play','Reproducir')}</span></button></div></div></section>
<section id="reels" class="section wrap">
<div class="label">{facebook} Elite Barbershop · Facebook</div><h2>{t('From the shop','Desde la barbería')}</h2>
<div class="gallery">{players}</div>
</section>
<section id="story" class="cream"><div class="wrap split section">
<div><div class="label">02 &nbsp; / &nbsp; {shop}</div><h2>{t('Under the red tiles','Bajo las tejas rojas')}</h2>
<p>{t('Look for the red tile awning on Central Boulevard. The Elite crest hangs between the two halves of the sign, with fades and beards lettered across the windows.','Busca las tejas rojas en Central Boulevard. El emblema de Elite está al centro del letrero y las ventanas anuncian degradados y arreglos de barba.')}</p>
<div class="tools"><button id="zoom">{icon('camera')}{t('Enlarge photo','Ampliar foto')} ↗︎</button><button id="save" aria-pressed="false">♡ {t('Save photo','Guardar foto')}</button>
<a target="_blank" rel="noreferrer" href="https://wa.me/?text={quote('https://www.facebook.com/photo.php?fbid='+record['photo'],safe='')}">{icon('wa')}{t('Share','Compartir')} · WhatsApp</a></div><output id="saved"></output></div>
<figure class="front"><img loading="lazy" width="407" height="302" src="../assets/work/34.jpg" alt="Elite Barbershop · 2494 Central Blvd">
<figcaption><a href="https://www.facebook.com/photo.php?fbid={record['photo']}">{facebook}{t('Photo source','Foto original')} ↗︎</a></figcaption></figure>
</div></section>
<dialog><button id="close">{t('Close','Cerrar')} ×</button><img src="../assets/work/34.jpg" width="407" height="302" alt="Elite Barbershop · Central Boulevard"></dialog>
<section id="reviews" class="wrap section"><div class="label">{icon('star')} {t('Google reviews','Reseñas de Google')}</div>
<h2>{t('In their words','En sus palabras')}</h2>
<div class="voices">{reviews}</div>
<a href="{escape(record['review'])}">{icon('link')}{t('Read on Birdeye','Leer en Birdeye')} ↗︎</a></section>
<div class="wrap split section booking" id="book"><section id="visit"><div class="label">03 &nbsp; / &nbsp; {visit}</div>
<h2>{t('Find Elite','Encuentra Elite')}</h2><p>{address}</p>
<div class="tools"><a href="{tel}">{icon('phone')}{pretty}</a><a href="{directions}">{route} ↗︎</a></div>
<div id="map"><button id="loadmap">{icon('pin')}{t('Load Google Maps','Cargar Google Maps')}</button></div>
<aside class="desk-trial">
<div class="label">{icon('calendar')} {t('Booking demo','Demostración de reservas')}</div>
<p>{t('Explore sample times with test details only. This demo cannot reserve a chair at Elite.','Explora horarios de ejemplo con datos ficticios. Esta demostración no reserva una cita en Elite.')}</p>
<a id="desk-preview" class="line" href="{escape(DESK_PREVIEW)}" target="_blank" rel="noopener noreferrer">{t('Try the calendar','Probar el calendario')} ↗</a>
</aside>
<details><summary>{t('When is the shop open?','¿Cuándo abren?')}</summary><p>{t('Call before visiting to confirm today’s hours and walk-in availability.','Llama antes de ir para confirmar el horario de hoy y la disponibilidad sin cita.')}</p></details>
<details><summary>{t('Is my time reserved?','¿Mi hora está reservada?')}</summary><p>{t('Send your request and wait for a reply from Elite before you go.','Envía tu solicitud y espera la respuesta de Elite antes de ir.')}</p></details></section>
{form}</div></main>
<footer><div class="wrap"><a class="brand" href="#top">{crest}</a><small>{t('Independent preview','Vista previa independiente')} · Peedeefff Agency</small><a href="../claim/?shop={quote(row['name'])}&amp;preview={quote(base+row['slug']+'/')}">{t('Own this shop? Claim this website','¿Es tu negocio? Reclama este sitio web')} →</a><a href="{escape(row['social'].split('?')[0])}">{facebook}Facebook ↗︎</a><a href="https://m.me/{row['facebook'].split('/')[-1]}">{icon('message')}Messenger ↗︎</a></div></footer>
<div class="dock"><a class="gold" href="#book" data-mode="appointment">{icon('calendar')}{t('Book now','Pedir cita')}</a><a href="{tel}">{icon('phone')}{t('Call','Llamar')}</a><a href="{directions}">{icon('route')}{t('Directions','Cómo llegar')}</a></div>
</body></html>"""
