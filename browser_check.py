"""Run the runner's stock Chrome offline against generated documents."""
import subprocess,shutil,tempfile
from pathlib import Path

def check(root):
    chrome=shutil.which('google-chrome')
    if not chrome:
        print('Chrome unavailable, skipped browser checks')
        return
    pages={}
    for path in sorted(root.glob('*/*.html')):
        page=path.read_text()
        key=path.stem+('wa' if 'wa.me/' in page else 'copy') if 'booking' in path.stem else path.stem
        pages.setdefault(key+page.split('<body class="')[1].split('"')[0],page)
    with tempfile.TemporaryDirectory() as tmp:
        test=Path(tmp)/'check.html'
        css=(root/'assets/studio.css').read_text()
        import html
        frames=[]
        for theme,page in pages.items():
            page=page.replace('<link rel="stylesheet" href="../assets/studio.css">','<style>'+css+'</style>').replace('<script type="module" src="../assets/polish.js"></script>','').replace('src="https://www.google.com/maps?', 'data-map="https://www.google.com/maps?')
            page=page.replace('<script type="module" src="../assets/objects.js?v=2"></script>', '')
            page=page.replace('src="https://www.facebook.com/plugins/', 'data-video="https://www.facebook.com/plugins/')
            page=page.replace('<script src="../assets/request.js"></script>', '<script>'+(root/'assets/request.js').read_text()+'</script>').replace('poster="cover.jpg"', '').replace('src="intro.mp4"', '')
            for width in (320,768,1024,1440):
                frames.append(f'<iframe width="{width}" height="960" title="{theme}-{width}" srcdoc="{html.escape(page)}"></iframe>')
        test.write_text(''.join(frames)+'''<script>
        onload=()=>{
          let failures=[];
          for(const frame of document.querySelectorAll('iframe')){
            const doc=frame.contentDocument;
            if(!doc.querySelector('nav [aria-current]') || !doc.querySelector('h1')||doc.documentElement.scrollWidth>doc.documentElement.clientWidth+1) failures.push(frame.title);
            for (const form of doc.forms){
              if(form.checkValidity())failures.push(frame.title+' blank');
              for (const field of form.querySelectorAll('input,textarea')){
                field.value=field.type==='date'?'2099-10-22':field.type==='time'?'12:30':'Example & sample';
              }
              form.querySelector('[type=submit]').click();
              const link=form.querySelector('.wa');
              if(form.querySelector('.draft').hidden || !form.querySelector('pre').textContent.includes('Example & sample')) failures.push(frame.title+' draft');
              if(link && !new URL(link.href).searchParams.get('text')?.includes('Example & sample')) failures.push(frame.title+' encoding');
              if(doc.documentElement.scrollWidth>doc.documentElement.clientWidth+1)failures.push(frame.title+' overflow');
              form.querySelector('textarea').dispatchEvent(new Event('input',{bubbles:true}));
              if(!form.querySelector('.draft').hidden)failures.push(frame.title+' stale');
            }
            if(doc.querySelector('#berry')){
              doc.querySelector('#berry').click();
              if(!doc.querySelector('#berry:checked')) failures.push('polish');
            }
          }
          document.body.textContent=failures.join(',')||'PASS';
        }
        </script>''')
        result=subprocess.run([chrome,'--headless','--disable-gpu','--disable-background-networking','--user-data-dir='+tmp+'/chrome','--dump-dom',test.as_uri()],capture_output=True,text=True,timeout=90)
        assert '<body>PASS</body>' in result.stdout,(result.stdout[-250:],result.stderr[-300:])
        print('Chrome checked',len(frames),'layout and viewport combinations')
