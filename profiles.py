"""Public sources are matched by slug. Never infer a staff name or a client quote."""
import json
from pathlib import Path
import re
from html import escape
from urllib.parse import urlsplit
from engagement import COMMENTS

ROOT = Path(__file__).parent
FEATURES = {key:record for path in sorted((ROOT/'profiles').glob('features-*.json'))
            for key, record in json.loads(path.read_text()).items()}

# First-hand visual descriptions and sourced editorial notes, separate from visitor quotes.
SPECIAL = {
    14: ('A fine line of gold', 'Una línea de oro', 'At NV Nails in Edinburg, each fingertip gets its own pastel shade. A fine gold curve follows the edge of each tip, tying the blue, lilac, pink and yellow together.', 'En NV Nails de Edinburg, cada punta lleva un tono pastel distinto. Una curva dorada bordea cada punta y une el azul, el lila, el rosa y el amarillo.'),
    28: ('A skyline after dark', 'Siluetas al anochecer', 'The sky changes from red to violet across this set from Lush Nails & Bar in Odessa. Look closely for a bare tree on one nail and a little ghost with two white eyes on the next.', 'En este diseño de Lush Nails & Bar en Odessa, el cielo pasa del rojo al violeta. Entre las siluetas se distinguen un árbol sin hojas y un fantasma con dos ojos blancos.'),
    31: ('Silver from every angle', 'Plata desde cada ángulo', 'A slim streak of light runs down each pointed nail in this set from Kim K Nails in Mission. The mirrored finish picks up the silver of the rings, right down to the tiny reflections.', 'Una línea de luz recorre cada uña en punta en este diseño de Kim K Nails en Mission. El acabado de espejo recoge el brillo plateado de los anillos.'),
    34: ('Under the red tiles', 'Bajo las tejas rojas', 'On Central Boulevard in Brownsville, look for the red tile awning and the Elite crest above the doors. The lettering on the front windows gives a hint of what happens inside, from fades to beard trims.', 'En Central Boulevard, en Brownsville, busca las tejas rojas y el emblema de Elite sobre la entrada. Las letras de los ventanales anuncian degradados y arreglos de barba.'),
    41: ('A welcome on Walden Road', 'Una bienvenida en Walden Road', 'At Luxx Hair Studio in Beaumont, a leafy plant spills over the dark reception counter. Two arched shelves frame a splash of color on the teal wall, a fitting welcome for a studio that specializes in custom color and balayage.', 'En Luxx Hair Studio de Beaumont, una planta cae sobre el mostrador oscuro. Dos estantes arqueados enmarcan un cuadro sobre la pared verde azulada, un guiño al trabajo de color y balayage del salón.'),

    1: ('A winter set in Edinburg', 'Un diseño de invierno en Edinburg',
        'RGV Nails & Spa tells a holiday story in a single manicure. Candy stripes run across one nail, a red bow wraps another and a tiny reindeer peeks out beside a painted tree.',
        'En RGV Nails & Spa, una manicura cuenta toda una historia navideña. Las rayas de caramelo, un lazo rojo y un pequeño reno junto a un árbol pintado se reparten entre las uñas.'),
    2: ('A twist on French tips', 'Una versión de la manicura francesa',
        'Natural Nails in Longview pairs crisp white tips with red ribbons of polish. Look closely at the softer pink nails and you’ll see a different snowflake on each one.',
        'Natural Nails en Longview combina puntas blancas con cintas de esmalte rojo. En las uñas de color rosa suave se ven copos de nieve distintos.'),
    3: ('A first manicure in Yuma', 'Una primera manicura en Yuma',
        'For one first-time visitor to Jen’s Nails, the starting point was a picture. In a review of the Yuma salon, the client recalls Jenny taking the time to recreate the design.',
        'Una clienta de Jen’s Nails llevó una foto a su primera manicura. En su reseña del salón de Yuma, recuerda la paciencia de Jenny al recrear el diseño.'),
    4: ('A return to Orlando’s chair', 'De vuelta con Orlando',
        'At Barber Kings on Boca Chica Boulevard, a Brownsville customer remembered the barber by name. The reviewer singled out Orlando’s service and planned to come back.',
        'Un cliente de Barber Kings en Boca Chica Boulevard recordó a su barbero por su nombre. En su reseña destacó la atención de Orlando y dijo que pensaba volver.'),
    5: ('Two generations in Las Cruces', 'Dos generaciones en Las Cruces',
        'One Classic Cuts review tells the story of a grandfather and grandson. The grandfather singled out Daniel Vasquez and was just as pleased with his grandson’s haircut.',
        'Una reseña de Classic Cuts cuenta la visita de un abuelo y su nieto. El abuelo destacó el trabajo de Daniel Vasquez y quedó igual de contento con el corte de su nieto.'),
    6: ('The line behind the curls', 'La línea detrás de los rizos',
        'This cut from HH9 in Odessa keeps the curls full on top. A fine line follows the curve behind the ear, just above a fade that blends into the neckline.',
        'Este corte de HH9 en Odessa mantiene el volumen de los rizos arriba. Una línea fina sigue la curva de la oreja sobre un degradado que se funde con la nuca.'),
    19: ('Light through the layers', 'Reflejos entre las capas',
         'In this Brownsville look, the New Image team mixed fine, pale highlights through a deep brown base. The loose waves bring a different strand into the light at every turn.',
         'En este estilo de Brownsville, el equipo de New Image combinó reflejos claros y finos con una base castaña oscura. Las ondas sueltas resaltan una mecha distinta en cada curva.'),
    30: ('A family tradition in Laredo', 'Una tradición familiar en Laredo',
         'One family’s connection to Nydia’s goes back a generation. A reviewer writes that her husband came here for haircuts as a boy. Now their children come to the same salon on Santa Maria Avenue.',
         'La historia de una familia con Nydia’s abarca dos generaciones. Una clienta cuenta que su esposo venía de niño a cortarse el pelo. Ahora sus hijos visitan el mismo salón de Santa Maria Avenue.'),
    47: ('A soft blonde in Brownsville', 'Un rubio suave en Brownsville',
         'Pro Beauty Studio describes its East Price Road shop as a hair and nail salon. In this example, pale blonde waves start below the crown and fall into soft, loose ends.',
         'Pro Beauty Studio presenta su local de East Price Road como un salón de cabello y uñas. En esta muestra, las ondas rubias comienzan debajo de la coronilla y terminan en puntas suaves.'),
}

# Each observation is tied to a public service description or a visitor review.
TOPIC = {
    'fade': ('The fade comes up in the shop’s reviews. How high should the blend start?', 'Las reseñas mencionan el degradado. ¿A qué altura quieres que empiece?', 'Les avis évoquent le dégradé. À quelle hauteur le souhaitez-vous ?'),
    'beard': ('Beard work is part of the story here. Bring a side view to show the shape you have in mind.', 'El arreglo de barba forma parte de la historia del local. Una foto de perfil ayuda a mostrar la forma que buscas.', 'La barbe fait partie des sujets évoqués ici. Une photo de profil peut illustrer la forme souhaitée.'),
    'shave': ('The shop’s listing mentions the finishing touch of a shave. Ask about pairing it with your cut.', 'La ficha del local menciona el afeitado como toque final. Pregunta si puedes combinarlo con tu corte.', 'La fiche évoque le rasage en finition. Demandez à le combiner avec une coupe.'),
    'pedicure': ('A pedicure is one of the visits mentioned here. Ask about the finish you’d like before choosing a color.', 'La pedicura es una de las visitas que se mencionan aquí. Pregunta por el acabado antes de elegir un color.', 'La pédicure figure parmi les soins évoqués. Parlez de la finition avant de choisir une couleur.'),
    'art': ('Nail art features in the salon’s listing. A close-up of a pattern can say more than the name of a color.', 'La ficha destaca la decoración de uñas. Una foto del diseño puede decir más que el nombre de un color.', 'La fiche met en avant le nail art. Un gros plan du motif peut en dire plus que le nom d’une couleur.'),
    'acrylic': ('Acrylic nails feature in the salon’s listing. A reference photo can help show both the shape and length you want.', 'La ficha menciona las uñas acrílicas. Una foto puede mostrar la forma y el largo que buscas.', 'La fiche mentionne les ongles en acrylique. Une photo peut montrer la forme et la longueur souhaitées.'),
    'polish': ('Gel polish comes up in the salon’s listing. Bring a favorite shade to compare in daylight.', 'La ficha menciona el esmalte en gel. Trae tu tono favorito para compararlo con luz natural.', 'La fiche mentionne le vernis gel. Apportez votre teinte préférée pour la comparer à la lumière du jour.'),
    'highlight': ('Highlights feature in the salon’s story. For a color consultation, show where you want the lightest strands to fall.', 'Las mechas aparecen en la historia del salón. Para una consulta de color, muestra dónde quieres los tonos más claros.', 'Les mèches font partie de l’histoire du salon. Montrez où vous aimeriez placer les reflets les plus clairs.'),
    'braid': ('Braids feature in the salon’s listing. A photo from the back helps show how you want the sections to meet.', 'La ficha del salón menciona las trenzas. Una foto de espalda ayuda a mostrar cómo unir las secciones.', 'La fiche évoque les tresses. Une photo de dos permet de montrer le tracé souhaité.'),
    'curl': ('Curls come up in this salon’s story. Bring a picture of your hair on a day you liked its natural shape.', 'En este salón se habla de rizos. Trae una foto de un día en que te gustó la forma natural de tu cabello.', 'Les boucles reviennent dans les récits de visite. Apportez une photo où vous aimez leur forme naturelle.'),
    'color': ('Color is part of the salon’s story. A photo in daylight helps show the tones you want to keep.', 'El color forma parte de la historia del salón. Una foto con luz natural muestra los tonos que quieres conservar.', 'La couleur fait partie de l’histoire du salon. Une photo en lumière naturelle montre les nuances à conserver.'),
    'family': ('Family visits feature in the local listing. If you’re coming together, mention how many people need a time slot.', 'La ficha destaca las visitas en familia. Si vienen juntos, indica cuántas personas necesitan cita.', 'Les visites en famille sont évoquées. Si vous venez ensemble, précisez le nombre de personnes.'),
    'detail': ('What stands out in the feedback is attention to detail. Bring a picture of the one thing you want to get just right.', 'Las reseñas destacan la atención al detalle. Trae una foto del detalle que más te importa.', 'Les avis soulignent le soin apporté aux détails. Montrez en photo celui qui vous tient à cœur.'),
    'conversation': ('For a local visitor, the conversation was as memorable as the appointment itself.', 'Para un visitante, la conversación fue tan memorable como la cita.', 'Un client se souvient autant de la conversation que du rendez-vous.'),
    'relaxed': ('The atmosphere comes through in the feedback. Visitors describe a quiet moment to slow down during their day.', 'En las reseñas se percibe el ambiente. Los visitantes describen una pausa tranquila en su día.', 'Les avis décrivent l’ambiance des lieux et une pause au calme dans la journée.'),
    'familiar': ('A returning visitor describes coming here for years. That history starts with a single appointment.', 'Un cliente cuenta que lleva años viniendo. Esa historia comenzó con una primera cita.', 'Un client raconte qu’il vient ici depuis des années. Cette histoire a commencé par un premier rendez-vous.'),
    'welcome': ('A friendly welcome is one of the details that visitors remember from their time here.', 'La amabilidad al recibir a los clientes es uno de los detalles que recuerdan de su visita.', 'L’accueil chaleureux fait partie des souvenirs que les visiteurs retiennent.'),
}

PHOTO_ALT = {
    14: 'Pastel French tips outlined in gold',
    28: 'Red and purple nails with tiny ghosts and bare trees',
    31: 'Pointed nails with a mirror silver finish',
    34: 'Elite Barbershop entrance under a red tile awning',
    41: 'Luxx reception area with arched shelves and a teal wall',

    1:'Red stripes, tiny trees and reindeer on almond-shaped nails',
    2:'Red ribbon stripes and snowflakes on pink French tips',
    6:'Rear view of dark curls with a curved line above the fade',
    19:'Long brown waves with fine blonde highlights',
    47:'Soft, pale blonde waves seen from behind',
}


def local_intro(row,t):
    """A first-visit vignette for listings without published customer stories."""
    street = row['address'].split(',')[0]
    city = row['city']
    name = row['name']
    suffix = int(row['slug'].rsplit('-',1)[1])
    themes = {
        'Barber shop': [
            ('The first cut', 'El primer corte', 'La première coupe',
             'A photo from the day you liked your cut best is a good way to start the conversation.',
             'Una foto del día en que más te gustó tu corte es un buen punto de partida.',
             'Pour commencer, apportez une photo du jour où votre coupe vous plaisait le plus.'),
            ('In the chair','En la silla','Au fauteuil',
             'How do you wear your hair between visits? That’s a useful detail to share before the first cut.',
             '¿Cómo llevas el pelo entre visitas? Cuéntaselo al barbero antes del primer corte.',
             'Comment vous coiffez-vous entre deux visites ? Parlez-en avant la première coupe.'),
            ('A fresh start','Un nuevo estilo','Un nouveau départ',
             'Think about the one detail you’d keep from your last haircut, whether it’s the length on top or the shape at the neck.',
             'Piensa qué detalle conservarías de tu último corte, como el largo de arriba o la forma de la nuca.',
             'Quelle partie de votre dernière coupe garderiez-vous ? La longueur sur le dessus ou la forme de la nuque ?')],
        'Nail salon': [
            ('Choosing a shade','Elegir un tono','Choisir une teinte',
             'For a first visit, bring a color you love in daylight and a picture that shows your preferred nail shape.',
             'Para la primera visita, trae un color que te guste con luz natural y una foto de la forma que prefieres.',
             'Pour votre première visite, apportez une couleur vue à la lumière du jour et une photo de la forme souhaitée.'),
            ('A detail to bring along','Un detalle para llevar','Une idée à apporter',
             'A pattern on a favorite dress or a tiny detail from a photograph can be the starting point for a set.',
             'Un estampado de tu vestido favorito o un detalle de una foto puede inspirar tu próxima manicura.',
             'Le motif d’une robe ou le détail d’une photo peut inspirer votre prochaine manucure.')],
        'salon':[
            ('Your first visit','Tu primera visita','Votre première visite',
             'Bring a favorite reference photo and talk through how much time you want to spend on your look each morning.',
             'Trae una foto de referencia y comenta cuánto tiempo quieres dedicar a tu estilo cada mañana.',
             'Apportez une photo et précisez le temps que vous souhaitez consacrer à votre routine du matin.')]
    }
    choices = themes.get(row['category'],themes['salon'])
    item = choices[suffix%len(choices)]
    title = t(*item[:3])
    text = t(f'A visit to {name} in {city} starts at {street}. ',
             f'Una visita a {name} en {city} comienza en {street}. ',
             f'À {city}, votre visite chez {name} commence au {street}. ')
    return title,text+t(*item[3:])


def story(row, t, link):
    slug = row['slug']
    info = FEATURES.get(slug, {})
    number = int(slug.rsplit('-',1)[1])
    key = row['facebook'].split('/')[-1]
    city, name = row['city'], row['name']
    street = row['address'].split(',')[0]
    photo = info.get('photo')
    quote, image, links = '', '', []
    source = info.get('source')
    if number in SPECIAL:
        en, es, body, translated = SPECIAL[number]
        title = t(en,es,en)
        text = t(body,translated,body)
        source = {3:info.get('review'), 4:COMMENTS['236042656483907'][0],
                  5:COMMENTS['355706421933639'][0], 30:info.get('gallery'),
                  41:row['facebook']}.get(number)
    else:
        title = escape(name)
        if info.get('theme'):
            text = t(*TOPIC[info['theme']])
        elif info.get('quote'):
            text = t(f'A visitor to {street} in {city} shared this memory of the shop.',
                     f'Un cliente de {street} en {city} compartió este recuerdo de su visita.',
                     f'Un client de {street} à {city} partage ce souvenir de sa visite.')
        else:
            title, text = local_intro(row,t)
            if not info.get('gallery') and not info.get('reels'):
                source = row['facebook'] if number!=548 else row['maps']
    if photo:
        url = 'https://www.facebook.com/photo.php?fbid='+photo
        caption = t('View original photo','Ver foto original','Voir la photo originale')
        image = f'''<figure><a href="{url}" target="_blank" rel="noopener noreferrer">
        <img src="../assets/work/{number}.jpg" loading="lazy" decoding="async" alt="{escape(PHOTO_ALT[number])}">
        <span>{caption} ↗</span></a></figure>'''
    if info.get('quote'):
        domain = urlsplit(info['review']).hostname
        label = {'www.bestprosintown.com':'BestProsInTown','salondiscover.com':'SalonDiscover',
                 'reviews.birdeye.com':'Google · Birdeye'}[domain]
        cite = link(info['review'],t('Customer review','Reseña de cliente','Avis client')+' · '+label)
        quote = f'<blockquote><q dir="auto">{escape(info["quote"])}</q><cite>{cite}</cite></blockquote>'
    elif key in COMMENTS and number not in (4,5):
        url, feedback = COMMENTS[key]
        _,en,es = feedback[0]
        quote = f'<blockquote>{t(en,es,en)}<cite>{link(url,t("Review summary","Resumen de reseña","Résumé d’avis"))}</cite></blockquote>'
    if source and source not in (info.get('review'), info.get('gallery')):
        links.append(link(source,t('Read reviews','Leer reseñas','Lire les avis') if source!=row['facebook'] else t('Facebook page','El local en Facebook','Sur Facebook'),'star' if source!=row['facebook'] else 'chat'))
    if info.get('gallery'):
        links.append(link(info['gallery'],t('Photos & reviews','Fotos y reseñas','Photos et avis'),'camera'))
    for index, reel in enumerate(info.get('reels',[]),1):
        title_reel=t('Watch reel','Ver video','Voir la vidéo')
        if len(info['reels'])>1:
            title_reel+=f' {index}'
        links.append(link('https://www.facebook.com/reel/'+reel+'/',title_reel,'play'))
    if number == 47:
        links.append(link(row['facebook'],t('Recommendations on Facebook','Opiniones en Facebook','Avis sur Facebook'),'star'))
    actions = f'<div class="channels">{"".join(links)}</div>' if links else ''
    layout = 'feature' if photo else ('voices' if quote else 'brief')
    heading = t('From the studio','En el estudio','Au studio') if photo else t('Local stories','Historias locales','Histoires locales')
    if number not in SPECIAL and not info.get('quote') and not info.get('theme'):
        heading = t('Before you visit','Antes de venir','Avant votre visite')
    return f'''<section class="wrap story {layout}" id="story">
    {image}<div class="copy-area"><div class="eyebrow">{heading} · {escape(city)}</div>
    <h2>{title}</h2><p>{text}</p>{actions}</div>{quote}</section>'''


def validate(rows):
    known = {r['slug'] for r in rows}
    assert FEATURES.keys() <= known
    for slug, record in FEATURES.items():
        for k in ('gallery','review','source'):
            if k in record:
                u=urlsplit(record[k])
                assert u.scheme=='https' and u.hostname in {'www.bestprosintown.com','salondiscover.com','reviews.birdeye.com','booksy.com'}, (slug,u)
        assert ('quote' in record)==('review' in record)
        assert not record.get('quote') or len(record['quote'].split())<=22
        assert record.get('theme') is None or record['theme'] in TOPIC
        for post in record.get('reels',[]) + ([record['photo']] if 'photo' in record else []):
            assert re.fullmatch(r'\d+', post)
    print('Profile content:', {k:sum(k in v for v in FEATURES.values()) for k in ('photo','gallery','quote','reels')})
