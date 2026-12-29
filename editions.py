"""Ten studio editions. Keep the existing slug, profile sources and inquiry flow."""
from html import escape
from graphics import icon,showroom,monogram
from profiles import PHOTO_ALT, FEATURES, SPECIAL

# Layout, editorial line, second language, film background and ink.
ED={
1:('rose','Winter in bloom','Invierno en flor','#F8E8E8','#652437'),
2:('garden','French tips with a twist','Puntas francesas con un giro','#F2E7F5','#42402E'),
14:('prism','Six shades. One fine line.','Seis tonos. Una línea fina.','#E9D5FF','#382053'),
28:('dusk','A little after dark','Al caer la noche','#381331','#FBCFE8'),
31:('chrome','The silver edit','Edición plateada','#F1EBF6','#24213B'),
6:('yard','Curl, line, fade','Rizo, línea, degradado','#151919','#DBFF57'),
34:('club','On Central Boulevard','En Central Boulevard','#13273C','#EDD4A0'),
19:('linen','A study in light','Un estudio de luz','#F4E7D8','#5E372A'),
41:('velvet','Color on Walden Road','Color en Walden Road','#062F32','#F6D896'),
47:('blonde','The blonde journal','Diario de rubios','#F9F3E6','#383724')}
NAILS={1,2,14,28,31}
SHADES=[
('#B92643','Cherry','Cereza'),('#E39BA7','Rose','Rosa'),('#B88B72','Champagne','Champán'),
('#AF88E2','Lilac','Lila'),('#792757','Plum','Ciruela'),('#ACB3C4','Silver','Plata')]
FIRST={1:0,2:1,14:3,28:4,31:5}

def arrange(row,t,base,intro,story,model):
    n=int(row['slug'].split('-')[-1])
    layout,line,es,_,_=ED[n]
    name=escape(row['name'])
    info=FEATURES[row['slug']]
    def tx(a,b):return t(a,b,a)
    photo=f"""<a class="portrait" target="_blank" rel="noopener noreferrer" href="https://www.facebook.com/photo.php?fbid={info['photo']}">
    <img alt="{escape(PHOTO_ALT[n])}" src="../assets/work/{n}.jpg" fetchpriority="high">
    <span class="photo-credit">Facebook ↗</span></a>"""
    caption=tx(line,es)
    petals='<div aria-hidden="true" class="petals">'+''.join(f'<i style="--i:{i}"></i>' for i in range(8))+'</div>' if n in NAILS else ''
    film_link=f'<a class="screening" href="#film">{icon("play")}{tx("Play film","Ver video")} <span>00:09</span></a>'
    wordmark=f'<div class="signature">{caption}</div>'
    actions=intro[intro.index('<div class="actions">'):].rstrip()
    actions=actions[:actions.rfind('</div>')]
    title=intro[intro.index('<div class="eyebrow">'):intro.index('<div class="actions">')]
    title=f'<div class="headline">{title}</div>'
    intro=f'<div class="intro">{title}{wordmark}{actions}{film_link}</div>'
    if n in NAILS:
        palette=[]
        for j,(hexcode,en,sp) in enumerate(SHADES):
            palette.append(f'<button type="button" style="--tint:{hexcode}" data-tint="{hexcode}" aria-pressed="{str(j==FIRST[n]).lower()}"><i></i>{tx(en,sp)}</button>')
        model=model.replace('<div class="stage"',f'<div class="stage" style="--shade:{SHADES[FIRST[n]][0]}"')
        palette=f"""<div class="mixer"><div class="eyebrow">{tx('Interactive polish','Esmalte interactivo')}</div>
        <h2>{tx('Find your shade','Elige tu tono')}</h2>
        <div class="swatches">{''.join(palette)}</div>
        <p>{tx('Try a color on the bottle. Ask the salon about matching shades.','Prueba un color en el frasco. Pregunta por tonos similares en el salón.')}</p></div>"""
        liquid='<svg class="liquid" viewBox="0 0 400 260" aria-hidden="true"><path d="M43 89C85 61 98 13 151 44S256 58 323 28 378 108 350 140 387 210 315 210 218 279 152 223 50 238 27 185 1 117 43 89Z"/><circle cx="367" cy="47" r="10"/><circle cx="40" cy="220" r="14"/></svg>'
        model=model.replace('<div class="stage"',liquid+'<div class="stage"')
        lab=f'<section id="shades" class="lab" style="--shade:{SHADES[FIRST[n]][0]}"><div class="wrap">{model}{palette}</div></section>'
    else:lab=''
    stamp=f'<div class="stamp" aria-hidden="true">{monogram(row)}</div>'
    hero={
      1:f'{intro}<div class="arch">{photo}{stamp}</div>',
      2:f'<div class="garden-window">{photo}</div>{intro}',
      14:f'<div class="prism-title">{title}{wordmark}{actions}{film_link}</div>{model}',
      28:f'{title}<div class="moon">{photo}{wordmark}</div><div class="late">{actions}{film_link}</div>',
      31:f'<div class="catalog">{wordmark}{photo}</div><div class="folio">{title}{actions}{film_link}</div>',
      6:f'<div class="typewall">{title}{actions}</div>{photo}<div class="band">{wordmark}{film_link}</div>',
      34:f'{wordmark}{title}<div class="shopfront">{photo}{stamp}</div><div class="club-actions">{actions}{film_link}</div>',
      19:f'<div class="salon-name">{title}</div>{photo}<div class="linen-notes">{wordmark}{actions}{film_link}</div>',
      41:f'{photo}<div class="velvet-copy">{intro}</div>',
      47:f'{title}<div class="journal">{photo}<div>{wordmark}{actions}{film_link}</div></div>'
    }[n]
    if n==14:
        lab=lab.replace(model,photo)
    if n not in NAILS:
        # Preserve the existing interactive object as an illustrated location mark.
        base=base.replace('<section id="visit">','<section id="visit">'+model)
    film=f"""<figure id="film"><video preload="none" controls playsinline poster="../assets/work/{n}.jpg" aria-label="{name} · {escape(line)}" src="../assets/films/{n}.mp4"></video>
    <figcaption>{tx('Studio photo film','Video de la foto del estudio')} · 0:09 · {tx('Silent','Sin sonido')}</figcaption></figure>"""
    start=story.index('<figure>');end=story.index('</figure>')+len('</figure>')
    story=story[:start]+film+story[end:]
    lead=f'<div class="hero-shell">{petals}<div class="wrap hero">{hero}</div></div>'
    if n in (2,28):
        content=story+lab
    else:content=lab+story
    new=base[:base.index('  <div class="wrap hero">')]+lead+'<div class="paper">'+content+base[base.index('    <div id="book"'):]
    new=new.replace('<body class="',f'<body class="edition {layout} ').replace('</head>', '<link rel="stylesheet" href="../assets/editions.css"><script defer src="../assets/editions.js"></script></head>')
    new=new.replace('objects.js?v=2','objects.js?v=3')
    new=new.replace('<nav>', '<nav>'+('<a class="mix-link" href="#shades">'+tx('Shades','Tonos')+'</a>' if n in NAILS else ''))
    return new
