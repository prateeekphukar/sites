"""Elite's separate bilingual page. All listing data comes from the original snapshot."""
from html import escape
import json
from urllib.parse import quote
from engagement import PHONES
from graphics import icon
from languages import translator, switcher
from requests_page import inquiry
from profiles import FEATURES


def render_elite(row, config):
    tr = translator(row)
    def t(en, es):
        return tr(en, es, '')
    record = FEATURES[row['slug']]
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
<link rel="stylesheet" href="../assets/elite.css">
<script type="application/ld+json">{json.dumps(schema)}</script>
<script defer src="../assets/request.js?v=3"></script><script defer src="../assets/elite.js"></script>
</head><body id="top">
<a class="skip" href="#main">{t('Skip to content','Saltar al contenido')}</a>
<header><div class="wrap bar"><a class="brand" href="#top">{crest}</a>
<nav id="links"><a href="#services">{services}</a><a href="#story">{shop}</a><a href="#visit">{visit}</a><a href="#contact" data-mode="question">{contact}</a></nav>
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
<a href="#film">{icon('play')}{t('Watch the shop film','Ver el video')} · 0:09</a></div></div>
<section id="services" class="wrap split section">
<div><div class="label">01 &nbsp; / &nbsp; {services}</div><h2>{t('In the chair','En la silla')}</h2>
<p>{t('Select one or more services for your request. Ask the shop for prices and timing.','Elige uno o más servicios para tu solicitud. Consulta precios y duración con la barbería.')}</p>
{picks}<a href="#book" class="gold next" data-mode="appointment">{t('Request a time','Solicitar hora')} <span id="count" aria-live="polite"></span> →</a></div>
<div class="showroom" id="model" data-model="pole" data-mark="EB" data-seed="34">
<div class="stage" aria-hidden="true"><img width="112" height="260" src="../assets/elite-pole.svg" alt=""></div>
<div class="turn" hidden><button>{icon('rotate')}{t('Rotate pole','Girar poste')}</button></div></div></section>
<section id="story" class="cream"><div class="wrap split section">
<div><div class="label">02 &nbsp; / &nbsp; {shop}</div><h2>{t('Under the red tiles','Bajo las tejas rojas')}</h2>
<p>{t('Look for the red tile awning on Central Boulevard. The Elite crest hangs between the two halves of the sign, with fades and beards lettered across the windows.','Busca las tejas rojas en Central Boulevard. El emblema de Elite está al centro del letrero y las ventanas anuncian degradados y arreglos de barba.')}</p>
<div class="tools"><button id="zoom">{t('Enlarge photo','Ampliar foto')} ↗︎</button><button id="save" aria-pressed="false">♡ {t('Save photo','Guardar foto')}</button>
<a target="_blank" rel="noreferrer" href="https://wa.me/?text={quote('https://www.facebook.com/photo.php?fbid='+record['photo'],safe='')}">{t('Share','Compartir')} · WhatsApp</a></div><output id="saved"></output></div>
<figure id="film"><video controls playsinline muted preload="none" width="896" height="640" poster="../assets/work/34.jpg" src="../assets/films/34.mp4" aria-label="Elite Barbershop"></video>
<figcaption>{t('Storefront photo film','Video de la fachada')} · 0:09 &nbsp; / &nbsp; <a href="https://www.facebook.com/photo.php?fbid={record['photo']}">{t('Photo source','Foto original')} ↗︎</a></figcaption>
<a class="reel" href="https://www.facebook.com/reel/{record['reels'][0]}/">{icon('play')}{t('Watch Elite’s Reel on Facebook','Ver el reel de Elite en Facebook')} ↗︎</a></figure>
</div></section>
<dialog><button id="close">{t('Close','Cerrar')} ×</button><img src="../assets/work/34.jpg" width="407" height="302" alt="Elite Barbershop · Central Boulevard"></dialog>
<section id="reviews" class="wrap section"><div class="label">{t('From a customer','De un cliente')}</div>
<blockquote lang="en">“{escape(record['quote'])}”</blockquote><div>Wayne Cunagin · Google</div><a href="{escape(record['review'])}">{t('Read on Birdeye','Leer en Birdeye')} ↗︎</a></section>
<div class="wrap split section booking" id="book"><section id="visit"><div class="label">03 &nbsp; / &nbsp; {visit}</div>
<h2>{t('Find Elite','Encuentra Elite')}</h2><p>{address}</p>
<div class="tools"><a href="{tel}">{icon('phone')}{pretty}</a><a href="{directions}">{route} ↗︎</a></div>
<div id="map"><button id="loadmap">{icon('pin')}{t('Load Google Maps','Cargar Google Maps')}</button></div>
<details><summary>{t('When is the shop open?','¿Cuándo abren?')}</summary><p>{t('Call before visiting to confirm today’s hours and walk-in availability.','Llama antes de ir para confirmar el horario de hoy y la disponibilidad sin cita.')}</p></details>
<details><summary>{t('Is my time reserved?','¿Mi hora está reservada?')}</summary><p>{t('Send your request and wait for a reply from Elite before you go.','Envía tu solicitud y espera la respuesta de Elite antes de ir.')}</p></details></section>
{form}</div></main>
<footer><div class="wrap"><a class="brand" href="#top">{crest}</a><small>{t('Independent preview','Vista previa independiente')} · Peedeefff Agency</small><a href="{escape(row['social'].split('?')[0])}">Facebook ↗︎</a><a href="https://m.me/{row['facebook'].split('/')[-1]}">Messenger ↗︎</a></div></footer>
<div class="dock"><a class="gold" href="#book" data-mode="appointment">{icon('calendar')}{t('Book now','Pedir cita')}</a><a href="{tel}">{icon('phone')}{t('Call','Llamar')}</a><a href="{directions}">{icon('route')}{t('Directions','Cómo llegar')}</a></div>
</body></html>"""
