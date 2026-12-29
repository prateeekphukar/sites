"""Exercise the real page and a delivery fixture offline in Chrome."""
from html import escape
from pathlib import Path
import json
import shutil
import subprocess
import tempfile

from studio import render


def check(root):
    chrome = shutil.which('google-chrome') or shutil.which('chromium')
    if not chrome:
        print('No Chrome available for browser tests')
        return
    data = Path(__file__).parent/'data'
    rows = [r for f in sorted(data.glob('salons-*.json')) for r in json.loads(f.read_text())]
    samples = [rows[i-1] for i in (1, 2, 6, 8, 14, 19, 28, 30, 31, 34, 41, 47, 143, 172)]
    frames = []
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        shutil.copytree(root/'assets/work', folder/'work')
        for pattern in ('*.woff2','*.css','request.js','editions.js','elite.js','*.webp','*.svg'):
            for path in (root/'assets').glob(pattern):
                shutil.copy(path, folder/path.name)

        def frame(page, name, width):
            page = page.replace('../assets/', './').replace(
                '<script type="module" src="./objects.js?v=2"></script>', '')
            page=page.replace('<script type="module" src="./objects.js?v=3"></script>', '')
            # All endpoints here are synthetic. Prevent any network use even on regressions.
            page = page.replace('<head>', """<head><meta http-equiv="Content-Security-Policy" content="frame-src 'none'; connect-src 'none'; form-action 'none'">""")
            frames.append(f'<iframe title="{name}" width="{width}" height="960" srcdoc="{escape(page)}"></iframe>')

        for row in samples:
            for width in (320,390,768,1024,1440):
                frame(render(row), row['slug']+'-'+str(width), width)
        frame(render(rows[0], {'form_id':'testonly','privacy_url':'https://example.org'}), 'delivery', 390)
        test = folder/'test.html'
        test.write_text('<!doctype html><body>'+''.join(frames)+"""<script>
        window.onload=async()=>{
          let checks=0;
          try {
            for (const iframe of document.querySelectorAll('iframe')) {
              const win=iframe.contentWindow, doc=iframe.contentDocument;
              const form=doc.forms[0], f=form.elements, lang=doc.querySelector('select');
              const status=form.querySelector('.feedback');
              function expect(value, reason) {
                if (!value) throw Error(iframe.title+' '+reason);
              }
              expect(doc.querySelectorAll('#story').length===1,'single story');
              for(const image of doc.querySelectorAll('a.portrait img')){
                expect(image.alt && image.closest('a').href.includes('facebook.com/photo'),'photo attribution');
              }
              if(doc.body.classList.contains('edition')){
                expect(doc.querySelector('#film video[controls]') && doc.querySelector('.portrait img'),'work film');
                expect(doc.defaultView.getComputedStyle(doc.querySelector('#film figcaption span')).position==='static','film caption in flow');
                if(doc.body.classList.contains('polish')){
                  const sw=doc.querySelectorAll('[data-tint]');
                  expect(sw.length===6,'six shades');
                  sw[2].click();
                  expect(doc.querySelector('.stage').style.getPropertyValue('--shade')===sw[2].dataset.tint,'polish selection');
                }
              }
              function fits(){
                expect(doc.documentElement.scrollWidth<=doc.documentElement.clientWidth+1,'overflow '+lang.value);
              }
              function input(field, value){
                field.value=value;
                field.dispatchEvent(new win.Event('input',{bubbles:true}));
              }
              const send=()=>form.requestSubmit();
              expect(!form.hidden && !lang.hidden && !form.checkValidity(),'initial state');
              send();
              expect(status.classList.contains('invalid'),'validation');
              input(f.visitor,'First & last');
              input(f.service,'A < B');
              input(f.date,'2099-02-02');
              input(f.time,'12:30');
              if(iframe.title!=='delivery'){
                for(const option of lang.options){
                  lang.value=option.value;
                  lang.dispatchEvent(new win.Event('change'));
                  expect(doc.documentElement.lang===option.value,'locale');
                  fits();
                  send();
                  const draft=form.querySelector('.draft');
                  expect(status.classList.contains('ready') && !draft.hidden,'draft');
                  expect(draft.querySelector('pre').textContent.includes('A < B'),'service');
                  const wa=draft.querySelector('.whatsapp');
                  if(wa) expect(new URL(wa.href).searchParams.get('text').includes('First & last'),'encoding');
                  fits();
                  input(f.visitor,'First & last');
                  expect(draft.hidden,'stale draft');
                  checks++;
                }
                form.querySelector('[value=question]').click();
                expect(f.service.disabled && f.message.required,'question mode');
                input(f.message,'   ');
                send();
                expect(status.classList.contains('invalid'),'whitespace');
                input(f.message,'A question');
                send();
                expect(!form.querySelector('pre').textContent.includes('A < B'),'irrelevant fields');
                continue;
              }
              input(f.email,'visitor@example.org');
              const tick=async()=>{for(let n=0;n<8;n++)await Promise.resolve()};
              let calls=0, finish;
              win.fetch=(url,options)=>{
                calls++;
                expect(options.method==='POST' && options.body.get('email')==='visitor@example.org','payload');
                return new Promise(resolve=>{finish=resolve});
              };
              send();
              send();
              expect(calls===1 && status.classList.contains('sending'),'duplicate or no loading state');
              finish({ok:false,status:422});
              await tick();
              expect(status.classList.contains('failed') && f.visitor.value && !f.visitor.disabled,'rejection');
              for (const fake of [
                async()=>{throw Error('offline')},
                async()=>({ok:true,json:async()=>({ok:false})}),
                async()=>({ok:true,json:async()=>({})}),
                async()=>({ok:false,status:503}),
              ]) {
                win.fetch=fake;
                send();
                await tick();
                expect(status.classList.contains('failed') && f.visitor.value,'unexpected success');
              }
              win.fetch=async()=>({ok:true,json:async()=>({ok:true})});
              send();
              await tick();
              expect(status.classList.contains('sent') && !f.visitor.value,'acceptance');
              fits();
            }
            document.body.textContent='PASS '+checks;
          } catch(error) {document.body.textContent=String(error)}
        };
        </script>""")
        result=subprocess.run([chrome,'--headless','--disable-gpu','--disable-background-networking',
            '--allow-file-access-from-files','--user-data-dir='+tmp+'/profile','--virtual-time-budget=8000',
            '--dump-dom',test.as_uri()],capture_output=True,text=True,timeout=90)
        assert '<body>PASS 145</body>' in result.stdout,(result.stdout[-450:],result.stderr[-400:])
        print('Passed 145 layout/language checks and simulated submission tests.')

