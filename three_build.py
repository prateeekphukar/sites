"""Bundle only the ES modules used on the site, including the Three.js license."""
from pathlib import Path
import subprocess,tempfile,shutil
def install(out):
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(['npm','install','--prefix',tmp,'--ignore-scripts','--no-audit','--no-fund','--no-save','three@0.188.0',
                        '@fontsource-variable/dm-sans@6.0.1', '@fontsource-variable/oswald@6.0.1',
                        '@fontsource-variable/fraunces@6.0.2','@fontsource-variable/cormorant-garamond@6.0.1',
                        '@fontsource-variable/space-grotesk@6.0.1','@fontsource-variable/manrope@6.0.0','@fontsource/poppins@6.0.0'],check=True)
        source=Path(tmp)/'node_modules'/'three'
        for family in ('dm-sans','oswald','fraunces','cormorant-garamond','space-grotesk','manrope'):
            package=source.parent/'@fontsource-variable'/family
            shutil.copyfile(package/'files'/f'{family}-latin-wght-normal.woff2', out/f'{family}.woff2')
            shutil.copyfile(package/'LICENSE', out/f'{family}-LICENSE.txt')
        pop=source.parent/'@fontsource'/'poppins'
        for weight in [400,600]:
            shutil.copyfile(pop/'files'/f'poppins-latin-{weight}-normal.woff2',out/f'poppins-{weight}.woff2')
        shutil.copyfile(pop/'LICENSE',out/'poppins-LICENSE.txt')
        for name in ['three.module.js','three.core.js']:
            shutil.copyfile(source/'build'/name,out/name)
        shutil.copyfile(source/'LICENSE',out/'THREE-LICENSE.txt')
        room=(source/'examples/jsm/environments/RoomEnvironment.js').read_text()
        assert "from 'three'" in room
        (out/'RoomEnvironment.js').write_text(room.replace("from 'three'", "from './three.module.js'"))

def test_models(root):
    """Run the real module on four isolated fixtures. Verify pixels and keyboard action."""
    chrome=shutil.which('google-chrome') or shutil.which('chromium')
    if not chrome:return
    with tempfile.TemporaryDirectory() as tmp:
        folder=Path(tmp)
        for name in ('three.module.js','three.core.js','RoomEnvironment.js'):
            shutil.copy(root/'assets'/name,folder/name)
        js=(root/'assets/objects.js').read_text()
        js=js[:js.index('if(!navigator.connection')]+"""
await mount();
const canvas=target.querySelector('canvas');
function snapshot(){
  const copy=document.createElement('canvas');
  copy.width=copy.height=160;
  const c=copy.getContext('2d');
  c.drawImage(canvas,0,0,160,160);
  const data=c.getImageData(0,0,160,160).data;
  let pixels=0;
  for(let i=3;i<data.length;i+=4)if(data[i]>100)pixels++;
  if(pixels<400)throw Error('Empty canvas');
  return copy.toDataURL();
}
const before=snapshot();
turn.querySelector('button').click();
const after=snapshot();
if(before===after)throw Error('No rotation');
teardown();
if(target.querySelector('canvas') || !turn.hidden)throw Error('Cleanup failed');
document.body.textContent='MODEL_OK';
"""
        # Dump-dom can return before dynamic imports resolve. Make fixture dependencies
        # static and explicitly allow time for SwiftShader initialization.
        js=js.replace("const T=await import('./three.module.js');","").replace("const {RoomEnvironment}=await import('./RoomEnvironment.js');","")
        js="import * as T from './three.module.js'; import {RoomEnvironment} from './RoomEnvironment.js';\n"+js
        (folder/'test.js').write_text(js)
        for kind in ('pole','shears','perfume','polish'):
            fixture=folder/'index.html'
            fixture.write_text(f"""<!doctype html><body><div class="showroom" data-model="{kind}" data-mark="AB" data-seed="7">
            <div class="stage" style="width:320px"></div><div class="turn" hidden><button>Rotate</button></div>
            </div><script type="module" src="./test.js"></script></body>""")
            result=subprocess.run([chrome,'--headless','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files','--disable-background-networking','--enable-logging=stderr','--user-data-dir='+tmp+'/profile','--virtual-time-budget=8000','--dump-dom',fixture.as_uri()],capture_output=True,text=True,timeout=80)
            assert 'MODEL_OK' in result.stdout,(kind,result.stdout[-500:],[line for line in result.stderr.splitlines() if 'CONSOLE' in line][-8:])
            print('Rendered and rotated',kind)

