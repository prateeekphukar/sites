"""Searchable directory. No additional listing pages or client-side data fetches."""
from html import escape
from graphics import icon, model

GROUPS = {'pole': 'Barbershops', 'polish': 'Nail salons', 'shears': 'Hair salons', 'perfume': 'Beauty salons'}


def directory(rows):
    entries = []
    for row in sorted(rows, key=lambda r: r['name'].casefold()):
        name, city, state, cat, slug = (escape(row[k]) for k in ('name','city','state','category','slug'))
        kind = model(row)
        entries.append(f'<a href="./{slug}/" data-kind="{kind}"><span><b>{name}</b> '
                       f'<small>{cat} · {city}, {state}</small></span><i aria-hidden="true">↗</i></a>')
    filters = ''.join(f'<button data-kind="{k}" aria-pressed="false">{icon(k)}{v}</button>'
                      for k,v in GROUPS.items())
    return '''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Salon previews · Peedeefff</title>
<link rel="stylesheet" href="./assets/style.css?v=3">
<style>
header{padding:24px 0 48px}
.brand{border-bottom:1px solid #fff4;padding:0 0 22px;color:var(--accent)}
h1{font-size:clamp(45px,7vw,92px);margin:36px 0 16px}
p{max-width:540px}
label{margin:30px 0 8px}
input{width:100%;max-width:700px;padding:15px 18px;border:0;border-radius:7px;color:#132f2b;background:var(--paper);font:inherit}
input:focus-visible{outline:3px solid var(--accent);outline-offset:4px}
.filters{display:flex;flex-wrap:wrap;gap:10px;margin-top:20px}
.filters button{padding:10px 14px;border:1px solid #fff6;border-radius:30px;font-weight:600;font-size:.91rem}
.filters svg{margin-right:8px}
button[aria-pressed=true]{background:var(--accent);border-color:var(--accent);color:var(--bg)}
main{padding:30px 0 60px;min-height:50vh}
#count{margin:0 0 20px}
.list{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:0 24px}
.list a{display:flex;justify-content:space-between;align-items:center;gap:14px;color:inherit;text-decoration:none;padding:18px 4px;border-top:1px solid var(--line)}
.list a:hover,.list a:focus-visible{background:#ededdd}
small{margin-top:4px}
i{font:24px Georgia}
</style></head>
<body><header class="wrap"><div class="brand">Peedeefff · Portfolio</div>
<h1>Salon previews</h1><p>Explore independent designs for salons and barbershops. These previews do not confirm appointments or take payments.</p>
<p><a href="./claim/" style="color:var(--accent);font-weight:700">Own one of these shops? Claim your website →</a></p>
<div id="tools" hidden>
<label for="query">Find a preview</label><input type="search" id="query" placeholder="Name, city, state or category">
<div class="filters" role="group" aria-label="Business type">
<button data-kind="" aria-pressed="true">All</button>'''+filters+'''</div></div></header>
<main class="paper"><div class="wrap"><p role="status" id="count">915 previews</p>
<div class="list">'''+''.join(entries)+'''</div></div></main>
<script>
const search=document.querySelector('#query');
const buttons=[...document.querySelectorAll('button')];
const normalize=s=>s.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'');
const items=[...document.querySelectorAll('main a')].map(el=>({el,text:normalize(el.textContent)}));
let kind='';
function filter(){
  const words=normalize(search.value.trim()).split(/\\s+/);
  let total=0;
  for(const {el,text} of items){
    el.hidden=Boolean(kind && el.dataset.kind!==kind) || !words.every(w=>text.includes(w));
    if(!el.hidden) total++;
  }
  document.querySelector('#count').textContent=total?total+(total===1?' preview':' previews'):'No matches. Try another name, city or category.';
}
for(const btn of buttons) btn.addEventListener('click',()=>{
  kind=btn.dataset.kind;
  for(const other of buttons)other.setAttribute('aria-pressed',other===btn);
  filter();
});
search.addEventListener('input',filter);
document.querySelector('#tools').hidden=false;
window.addEventListener('pageshow',filter);
</script></body></html>'''
