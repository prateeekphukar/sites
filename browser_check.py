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
        pages.setdefault(path.stem+page.split('<body class="')[1].split('"')[0],page)
    with tempfile.TemporaryDirectory() as tmp:
        test=Path(tmp)/'check.html'
        css=(root/'assets/studio.css').read_text()
        import html
        frames=[]
        for theme,page in pages.items():
            page=page.replace('<link rel="stylesheet" href="../assets/studio.css">','<style>'+css+'</style>').replace('<script type="module" src="../assets/polish.js"></script>','').replace('src="https://www.google.com/maps?', 'data-map="https://www.google.com/maps?')
            page=page.replace('src="https://www.facebook.com/plugins/', 'data-video="https://www.facebook.com/plugins/')
            for width in (320,768,1024,1440):
                frames.append(f'<iframe width="{width}" height="960" title="{theme}-{width}" srcdoc="{html.escape(page)}"></iframe>')
        test.write_text(''.join(frames)+'''<script>
        onload=()=>{
          let failures=[];
          for(const frame of document.querySelectorAll('iframe')){
            const doc=frame.contentDocument;
            if(!doc.querySelector('nav [aria-current]') || !doc.querySelector('h1')||doc.documentElement.scrollWidth>doc.documentElement.clientWidth+1) failures.push(frame.title);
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
