"""Generate independent, source-linked salon concept pages (no scraped media)."""
import html, json, hashlib, pathlib, shutil, sys, re
from urllib.parse import urlsplit
ROOT=pathlib.Path(__file__).parent
OUT=ROOT/'_site'
def e(x):return html.escape(str(x or ''),quote=True)
def link(url,label,cls='source-link'):
    if not url:return ''
    p=urlsplit(url)
    if p.scheme!='https' or not p.netloc or p.username:return ''
    return f'<a class="{cls}" href="{e(url)}" target="_blank" rel="noopener noreferrer">{e(label)} ↗</a>'
def page(r,i):
    name=e(r['name']);cat=e(r['category']);city=e(r['city']);state=e(r['state'])
    h=int(hashlib.sha256(r['slug'].encode()).hexdigest()[:12],16); hue=h%360
    family=i%12;dark=(i%5==3 or i%7==2)
    paper=f'hsl({hue} 24% {12 if dark else 96}%)'
    ink=f'hsl({hue} 24% {94 if dark else 15}%)'
    panel=f'hsl({(hue+35)%360} {28+h%30}% {32 if dark else 82}%)'
    surface=f'hsl({hue} 23% {17 if dark else 99}%)'
    artink=f'hsl({hue} 20% {97 if dark else 18}%)'
    accent=f'hsl({(hue+45)%360} 48% {77 if dark else 32}%)'
    line=f'hsl({hue} 13% {32 if dark else 80}%)'
    font=['Georgia,serif','system-ui,sans-serif','"Times New Roman",serif','Arial,sans-serif'][h%4]
    weight=[400,600,700,800][(h//4)%4]
    initials=''.join(word[0] for word in re.findall(r'\w+',r['name'])[:2]).upper()
    rating=r.get('rating');reviews=r.get('reviews')
    review_html=(f'<div class="rating">{rating:g}<small> / 5</small></div><p>{int(reviews):,} Google reviews</p>'
                 if isinstance(rating,(int,float)) and isinstance(reviews,(int,float)) else '<p>Rating not available in the source record.</p>')
    media=link(r.get('facebook'),'Open Facebook posts & videos','button')
    social=r.get('social')
    extra=link(social,'Open listed social or booking profile','button alt') if social and social!=r.get('facebook') else ''
    maps=link(r.get('maps'),'View location on Google Maps','button')
    css=f'--paper:{paper};--ink:{ink};--panel:{panel};--surface:{surface};--artink:{artink};--accent:{accent};--line:{line};--display:{font};--weight:{weight};--radius:{[0,8,18,32,56][h%5]}px;--angle:{(h%41)-20}deg;--shape:{["0","18%","50%","48% 52% 24% 76%"][h%4]}'
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><meta name="description" content="Unofficial design concept for {name} in {city}, {state}."><title>{name} — design concept</title><link rel="stylesheet" href="../assets/style.css"></head>
<body class="layout-{family}" style="{e(css)}"><div class="disclaimer"><b>UNOFFICIAL DESIGN CONCEPT</b> · By Peedeefff · Not affiliated with or approved by {name}. No bookings or payments here.</div>
<header class="top"><div class="brand">{name}</div><a href="#visit">Location &amp; reviews</a></header><main>
<section class="hero"><div class="intro"><p class="eyebrow">{cat} · {city}, {state}</p><h1>{name}</h1><p class="sub">{cat} in {city}, {state}. Explore the business's original public profiles for current availability and examples of its work.</p><div class="actions">{maps}{link(r.get('facebook'),'Business Facebook','button alt')}</div></div><div class="art" aria-hidden="true"><div class="art-inner"><div class="monogram">{e(initials)}</div><div class="art-label">{city} · {state}</div></div></div></section>
<section class="section" id="work"><div><p class="eyebrow">Original sources</p><h2>Explore the work</h2></div><div class="details"><article class="card wide video-card"><div class="play" aria-hidden="true">▶</div><div><h3>Photos, posts and videos</h3><p class="muted">See the business's original Facebook profile. Individual videos have not been verified or copied.</p>{media}{extra}</div></article></div></section>
<section class="section" id="visit"><div><p class="eyebrow">Business information</p><h2>Find the salon</h2></div><div class="details"><article class="card"><h3>Location</h3><p>{e(r['address'])}</p>{maps}</article><article class="card"><h3>Customer rating</h3>{review_html}<p class="muted">Google Maps snapshot from supplied lead sheet, checked {e(r.get('checked') or 'date unavailable')}. Ratings can change.</p>{link(r.get('maps'),'Read original customer reviews')}</article></div></section>
</main><footer class="foot"><span>Design concept by Peedeefff · not the official business website.</span><span>Source: supplied public listing data · {link(r.get('facebook'),'Facebook')} · {link(r.get('maps'),'Google Maps')}</span></footer></body></html>'''
def main():
    rows=[x for f in sorted((ROOT/'data').glob('*.json')) for x in json.loads(f.read_text())]
    assert len(rows)==915 and len({r['slug'] for r in rows})==915
    if OUT.exists():shutil.rmtree(OUT)
    OUT.mkdir();shutil.copytree(ROOT/'assets',OUT/'assets')
    for i,r in enumerate(rows):
        d=OUT/r['slug'];d.mkdir()
        (d/'index.html').write_text(page(r,i),encoding='utf-8')
    (OUT/'index.html').write_text("""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Peedeefff salon concepts</title><style>body{max-width:620px;margin:15vh auto;padding:24px;font:18px/1.6 system-ui;background:#f4f0e8;color:#232323}h1{font:4rem/1 Georgia,serif}</style><h1>Peedeefff salon concepts</h1><p>Independent portfolio concepts for individual businesses. These previews are not official business websites and do not accept bookings, payments or customer data. Open the individual URL provided by Peedeefff.</p></html>""",encoding='utf-8')
    (OUT/'.nojekyll').touch()
    for r in rows:
        content=(OUT/r['slug']/'index.html').read_text()
        assert 'UNOFFICIAL DESIGN CONCEPT' in content and e(r['name']) in content and e(r['address']) in content
        assert '<meta name="robots" content="noindex,nofollow">' in content
        assert '@gmail.com' not in content and 'mailto:' not in content
    print(f'Generated and checked {len(rows)} individual HTML files.')
if __name__=='__main__':main()
