"""Generate independent, source-linked salon concept pages (no scraped media)."""
import html, json, pathlib, shutil
from urllib.parse import urlsplit
ROOT=pathlib.Path(__file__).parent
OUT=ROOT/'_site'
def e(x):return html.escape(str(x or ''),quote=True)
def link(url,label,cls='source-link'):
    if not url:return ''
    p=urlsplit(url)
    if p.scheme!='https' or not p.netloc or p.username:return ''
    return f'<a class="{cls}" href="{e(url)}" target="_blank" rel="noopener noreferrer">{e(label)} ↗</a>'
from studio import render
def main():
    rows=[x for f in sorted((ROOT/'data').glob('*.json')) for x in json.loads(f.read_text())]
    assert len(rows)==915 and len({r['slug'] for r in rows})==915
    if OUT.exists():shutil.rmtree(OUT)
    OUT.mkdir();shutil.copytree(ROOT/'assets',OUT/'assets')
    for r in rows:
        d=OUT/r['slug'];d.mkdir()
        (d/'index.html').write_text(render(r,e,link),encoding='utf-8')
    from directory import directory
    home=directory(rows)
    assert home.count('<a href=')==len(rows)
    (OUT/'index.html').write_text(home,encoding='utf-8')
    (OUT/'.nojekyll').touch()
    for r in rows:
        content=(OUT/r['slug']/'index.html').read_text()
        assert 'UNOFFICIAL DESIGN CONCEPT' in content and e(r['name']) in content and e(r['address']) in content
        assert '<meta name="robots" content="noindex,nofollow">' in content
        assert content.count("<iframe ")==1 and "output=embed" in content and 'id="visit"' in content
        assert '@gmail.com' not in content and 'mailto:' not in content
    from browser_check import check
    check(OUT)
    print(f'Generated and checked {len(rows)} individual HTML files.')
if __name__=='__main__':main()
