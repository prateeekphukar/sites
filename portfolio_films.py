"""Create original, silent portfolio shorts from the nine existing attributed photos."""
from pathlib import Path
import math,subprocess,sys,shutil,os
from editions import ED,SHADES,NAILS
from profiles import SPECIAL
from concurrent.futures import ThreadPoolExecutor

def films(root,rows):
    if os.getenv('GITHUB_ACTIONS')=='true':
        subprocess.run([sys.executable,'-m','pip','install','--disable-pip-version-check','Pillow==11.3.0','imageio-ffmpeg==0.6.0'],check=True)
        import imageio_ffmpeg
        ff=imageio_ffmpeg.get_ffmpeg_exe()
    else:
        ff=shutil.which('ffmpeg')
    from PIL import Image,ImageFont,ImageDraw,ImageOps
    out=root/'films'
    out.mkdir(exist_ok=True)
    (out/'34.mp4').unlink(missing_ok=True)
    def make(row):
        n=int(row['slug'].split('-')[-1])
        if n not in ED or n==34:return
        layout,headline,_,paper,ink=ED[n]
        thumb=ImageOps.exif_transpose(Image.open(root/'work'/f'{n}.jpg')).convert('RGB')
        W,H=896,640
        right=n in (1,6,19,31,47)
        px=0 if right else 448
        bg=Image.new('RGB',(W,H),paper)
        bg.paste(ImageOps.fit(thumb,(448,H)),(448 if right else 0,0))
        small=ImageFont.truetype('DejaVuSans-Bold.ttf',18)
        def typeblock(canvas,words,y,sz,serif=False):
            for size in range(sz,14,-2):
                font=ImageFont.truetype('DejaVuSerif.ttf' if serif else 'DejaVuSans-Bold.ttf',size)
                lines=['']
                for word in words.split():
                    line=(lines[-1]+' '+word).strip()
                    if lines[-1] and font.getlength(line)>380:lines.append(word)
                    else:lines[-1]=line
                if len(lines)*(size+7)<165 and max(font.getlength(l) for l in lines)<386:break
            for i,l in enumerate(lines):
                canvas.text((px+224,y+(i-(len(lines)-1)/2)*(size+7)),l,font=font,fill=ink,anchor='mm')
        d=ImageDraw.Draw(bg)
        d.text((px+224,54),row['city'].upper()+'   /   TX',font=small,fill=ink,anchor='mm')
        d.line((px+40,88,px+408,88),fill=ink,width=2)
        d.text((px+224,559),row['category'].upper(),font=small,fill=ink,anchor='mm')
        slides=[]
        for j,line in enumerate([row['name'],SPECIAL[n][0],row['address'].split(',')[0]]):
            im=bg.copy()
            typeblock(ImageDraw.Draw(im),line,192,50 if j!=2 else 38,n not in (6,14,34))
            slides.append(im)
        file=out/f'{n}.mp4'
        cmd=[ff,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','896x640','-r','24','-i','pipe:0','-an','-threads','1','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(file)]
        with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
            for frame in range(216):
                t=frame/24
                j,q=divmod(frame,72)
                im=slides[j].copy()
                if j and q<12:
                    im=Image.blend(slides[j-1],im,(1-math.cos(math.pi*q/12))/2)
                draw=ImageDraw.Draw(im)
                for i in range(5):
                    x=px+76+74*i
                    y=405+int(17*math.sin(t*2+i*.93+n))
                    if n in NAILS:
                        tones={1:['#ad112f','#fffafa','#cb4953','#f7cdc6','#9c1230'],2:['#f1aeae','#fffefd','#e4b9c7','#cd243d','#f4d0c7'],14:['#f8bbdf','#aed4ed','#e5ccff','#ffd9ab','#ffe989'],28:['#4a1e42','#971e40','#cd4754','#b36692','#6a2943'],31:['#6b6974','#b1aabd','#dedee2','#8b8b9b','#555666']}[n]
                        color=tones[i]
                        draw.rounded_rectangle((x-28,y-68,x+28,y+58),27,fill=color,outline=ink,width=2)
                        draw.arc((x-24,y-72,x+24,y+5),15,160,fill='#f6cf86' if n==14 else '#fffafa',width=4)
                        draw.line((x-17,y-34,x-17,y+9),fill='#ffffff',width=3)
                    elif n in (6,34):
                        for k in range(6):
                            dx=x-24+k*10
                            draw.line((dx,470,dx,y-35+int(40*math.cos((dx-px)/70+t))),fill=ink,width=6)
                    else:
                        for k in range(5):
                            draw.line([(px+48+l,354+i*27+k*4+int(22*math.sin(l/55+t+i/3))) for l in range(352)],fill=ink,width=2)
                draw.line((px+40,594,px+40+368*(frame+1)/216,594),fill=ink,width=4)
                proc.stdin.write(im.tobytes())
            proc.stdin.close()
            assert proc.wait()==0
        assert file.stat().st_size>15000
    with ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(make,rows))
    assert len(list(out.glob('*.mp4')))==9
    print('Created 9 silent studio films')
