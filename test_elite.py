"""Run after python build.py. Requires Playwright Chromium. No real enquiries."""
import os
from pathlib import Path
from urllib.parse import urlsplit,parse_qs
from playwright.sync_api import sync_playwright

url=next(Path('_site').resolve().glob('elite-barbershop-*-34/index.html')).as_uri()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.getenv('CHROME_PATH'),args=['--allow-file-access-from-files','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=b.new_page(reduced_motion='reduce')
    pg.set_default_timeout(5500)
    errors=[]
    pg.on('pageerror',lambda e:errors.append(str(e)))
    pg.on('console',lambda e:errors.append(e.text) if e.type=='error' else None)
    pg.route('https://**/*',lambda r:r.fulfill(body='<p>Offline map fixture</p>' if 'google.com' in r.request.url else '<p>Facebook player fixture</p>',content_type='text/html'))
    q=pg.locator
    for w in [320,375,390,430,768,1024,1440,1920]:
        pg.set_viewport_size({'width':w,'height':844})
        pg.goto(url)
        assert (Path('_site')/'claim'/'index.html').is_file()
        assert q('a[href^="../claim/?shop="]').count()==1
        pg.evaluate('document.fonts.ready')
        for lang in ['es','en']:
            pg.select_option('#language',lang)
            trial=urlsplit(q('#desk-preview').get_attribute('href'))
            assert trial.scheme=='https' and trial.netloc=='booking-desk-public.pdfulkar.workers.dev'
            assert trial.path=='/book/elite-barbershop-demo'
            assert parse_qs(trial.query)=={
                'location':['b1450ec1-5b4a-4111-9f26-c92ae8977498'],
                'service':['2b72c242-8930-46b4-8a17-c6513d085db5'],
                'language':[lang],
            }
            assert q('#desk-preview').text_content().strip().startswith('Probar' if lang=='es' else 'Try')
            if w<761:
                pg.click('#menu')
                assert q('nav').is_visible()
                pg.keyboard.press('Escape')
                assert not q('nav').is_visible()
                pg.click('#menu')
            pg.click('nav a[href="#services"]')
            assert pg.url.endswith('#services')
            assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),(w,lang,'overflow')
            assert pg.evaluate('Array.from(document.images).every(i=>i.naturalWidth>0)')
            assert pg.evaluate('Array.from(document.links).every(a=>a.getAttribute("href").startsWith("../claim/?shop=") || (a.hash&&!a.host ? !!document.getElementById(a.hash.slice(1)) : /^(https:|tel:)/.test(a.protocol)))')
            assert q('a[href="tel:+19565513826"]').count()>=3
            assert q('a[href*="facebook.com/reel/2227081677882323"]').count()==1
            assert q('a[href*="google.com/maps/dir/"]').count()>=2
            assert not q('canvas').count()
            for i in [0,1,0,2]:q('.pick').nth(i).click()
            pg.click('.next')
            assert q('[name=service]').input_value().count(',')==1
            pg.fill('[name=visitor]','')
            pg.click('[type=submit]')
            assert q('.feedback.invalid').is_visible()
            for k,v in [('visitor','Mock & Test'),('phone','+1 555 010 0100'),('email','qa@example.org'),('date','2099-02-02'),('time','12:45'),('message','Test only')]:
                pg.fill('[name='+k+']',v)
            pg.click('[type=submit]')
            assert q('.draft').is_visible()
            href=urlsplit(q('.whatsapp').get_attribute('href'))
            assert href.netloc=='wa.me' and href.path=='/19565513826'
            draft=parse_qs(href.query)['text'][0]
            assert all(v in draft for v in ['Mock & Test','qa@example.org','12:45',q('[name=service]').input_value()])
            pg.click('.copy')
            assert q('.feedback').inner_text()
            if w<761:pg.click('#menu')
            pg.click('nav a[href="#contact"]')
            assert q('[name=service]').is_disabled()
            pg.fill('textarea','A question')
            pg.click('[type=submit]')
            assert 'A question' in q('pre').inner_text() and '2099' not in q('pre').inner_text()
            assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),(w,lang,'draft')
            pg.click('#zoom')
            assert q('dialog').is_visible()
            if lang=='en':pg.click('#close')
            else:pg.keyboard.press('Escape')
            assert not q('dialog').is_visible()
            pg.click('#save')
            assert q('#saved').inner_text()
            for detail in q('summary').all():detail.click()
            for i in [1,2]:q('.pick').nth(i).click()
        pg.click('#loadmap')
        pg.frame_locator('#map iframe').get_by_text('Offline map fixture').wait_for()
        assert 'output=embed' in q('#map iframe').get_attribute('src')
        q('.strip a[href="#reels"]').scroll_into_view_if_needed()
        pg.wait_for_timeout(250)
        pg.click('.strip a[href="#reels"]')
        assert pg.url.endswith('#reels')
        assert not q('video').count()
        assert q('.voices blockquote').count()==3
        assert q('.gallery iframe').count()==3
        assert q('footer .glyph').count()>=3
        for figure in q('.gallery figure').all():
            frame=figure.locator('iframe')
            frame.scroll_into_view_if_needed()
            parsed=urlsplit(frame.get_attribute('src'))
            args=parse_qs(parsed.query)
            assert parsed.netloc=='www.facebook.com' and parsed.path=='/plugins/video.php'
            assert args['href']==[figure.locator('.reel').get_attribute('href')]
            assert args['autoplay']==['false'] and args['mute']==['true']
            assert frame.bounding_box()['width']<=min(w,341)
        print(w,'passed',flush=True)
    pg.goto(url)
    pg.keyboard.press('Tab')
    assert q('.skip').evaluate('e=>document.activeElement===e')
    pg.keyboard.press('Enter')
    assert pg.url.endswith('#main')
    pg.keyboard.press('Tab')
    pg.keyboard.press('Enter')
    assert pg.url.endswith('#book')
    pg.emulate_media(reduced_motion='no-preference')
    pg.goto(url)
    pg.locator('#model').scroll_into_view_if_needed()
    pg.wait_for_selector('.stage.live canvas')
    pg.click('#motion')
    assert q('#motion').get_attribute('aria-pressed')=='false'
    pg.wait_for_timeout(320)
    before=q('.stage').screenshot()
    assert before==q('.stage').screenshot()
    pg.click('.turn button:first-child')
    pg.wait_for_timeout(550)
    assert before!=q('.stage').screenshot()
    pg.click('#motion')
    spinning=q('.stage').screenshot()
    pg.wait_for_timeout(350)
    assert spinning!=q('.stage').screenshot()
    pg.locator('canvas').evaluate("c=>c.getContext('webgl2').getExtension('WEBGL_lose_context').loseContext()")
    pg.wait_for_selector('.stage img',state='visible')
    assert not errors,errors[:3]
    print('WebGL, rotation, context loss and console passed')
    b.close()
