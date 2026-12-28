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
from engagement import PHONES,REELS,COMMENTS
from languages import languages
from requests_page import filename, form_page, provider
from films import generate
from graphics import decorate, favicons
from three_build import install, test_models
def main():
    rows=[x for f in sorted((ROOT/'data').glob('*.json')) for x in json.loads(f.read_text())]
    assert len(rows)==915 and len({r['slug'] for r in rows})==915
    ids={r['facebook'].split('/')[-1] for r in rows}
    assert set(PHONES)|set(REELS)|set(COMMENTS) <= ids
    if OUT.exists():shutil.rmtree(OUT)
    OUT.mkdir();shutil.copytree(ROOT/'assets',OUT/'assets')
    favicons(OUT)
    install(OUT/'assets')
    for r in rows:
        d=OUT/r['slug'];d.mkdir()
        for lang in languages(r):
            path=d/('index.html' if lang=='en' else lang+'.html')
            page=render(r,e,link,lang)
            assert f'<html lang="{lang}">' in page and page.count('aria-current="page"')==1
            assert e(r['name']) in page and e(r['address']) in page and f'hl={lang}&amp;' in page
            assert page.count('hreflang=')==len(languages(r)) and 'destination=' in page
            assert '@gmail.com' not in page and 'mailto:' not in page
            key=r['facebook'].split('/')[-1]
            assert ('tel:+1' in page)==(key in PHONES)
            assert 'https://m.me/'+key in page and 'id="reviews"' in page and 'id="contact"' in page
            assert ('plugins/video.php' in page)==(key in REELS)
            assert ('class="voices"' in page)==(key in COMMENTS)
            request=form_page(r,lang,page,e,link)
            page=decorate(page,r)
            request=decorate(request,r)
            assert page.count('class="showroom"')==1 and 'href="#model"' in page
            assert page.count('class="glyph"')>=9 and request.count('class="glyph"')>=6
            target=filename(lang)
            assert f'href="{target}"' in page and f'href="{target}#contact"' in page
            assert request.count('<form ')==2 and 'id="book"' in request and 'id="contact"' in request
            assert request.count('aria-current="page"')==1 and 'https://m.me/'+key in request
            assert 'src="intro.mp4"' in page and 'poster="cover.jpg"' in page
            for html_page in [request,page]:
                assert ('https://wa.me/' in html_page)==(key in PHONES)
                if key in PHONES:
                    assert 'https://wa.me/1'+PHONES[key] in html_page and 'tel:+1'+PHONES[key] in html_page
            (d/target).write_text(request,encoding='utf-8')
            path.write_text(page,encoding='utf-8')
    print('Provider links:',sum(provider(r) for r in rows))
    print('Localized pages:',len(list(OUT.glob('*/*.html'))))
    from directory import directory
    home=directory(rows)
    assert home.count('<a href=')==len(rows)
    (OUT/'index.html').write_text(home,encoding='utf-8')
    (OUT/'.nojekyll').touch()
    for r in rows:
        content=(OUT/r['slug']/'index.html').read_text()
        assert 'UNOFFICIAL DESIGN CONCEPT' in content and e(r['name']) in content and e(r['address']) in content
        assert '<meta name="robots" content="noindex,nofollow">' in content
        assert content.count("https://www.google.com/maps?q=")==1 and "output=embed" in content and 'id="visit"' in content
        assert '@gmail.com' not in content and 'mailto:' not in content
    from audit import audit
    audit(OUT)
    from browser_check import check
    check(OUT)
    test_models(OUT)
    generate(rows,OUT)
    print(f'Generated and checked {len(rows)} individual HTML files.')
if __name__=='__main__':main()
