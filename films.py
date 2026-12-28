"""Render silent, original location cards. No stock footage or business endorsements."""
from pathlib import Path
import math, re, shutil, subprocess, os, sys
from functools import lru_cache
from concurrent.futures import ThreadPoolExecutor

def setup():
    global Image,ImageDraw,ImageFont,encoder
    if os.getenv('GITHUB_ACTIONS')=='true':
        subprocess.run([sys.executable,'-m','pip','install','--disable-pip-version-check','Pillow==11.3.0','imageio-ffmpeg==0.6.0'],check=True)
        import imageio_ffmpeg
        encoder=imageio_ffmpeg.get_ffmpeg_exe()
    else:
        encoder=shutil.which('ffmpeg')
    from PIL import Image,ImageDraw,ImageFont

@lru_cache(None)
def font(size,serif=False):
    return ImageFont.truetype('DejaVuSerif-Bold.ttf' if serif else 'DejaVuSans-Bold.ttf',size)

def lettering(d,words,x,y,width,size,ink,serif=False):
    for pt in range(size,9,-1):
        f=font(pt,serif)
        lines=['']
        for word in words.split():
            line=(lines[-1]+' '+word).strip()
            if lines[-1] and f.getlength(line)>width:lines.append(word)
            else:lines[-1]=line
        if len(lines)*(pt+6)<=132 and all(f.getlength(l)<=width for l in lines):break
    for i,line in enumerate(lines):
        d.text((x,y+(i-(len(lines)-1)/2)*(pt+6)),line,font=f,anchor='lm',fill=ink)

def render_film(args):
    r,root=args
    out=root/r['slug']
    page=(out/'index.html').read_text()
    bg,ink,accent=re.search(r'--bg:(#\w+);--ink:(#\w+);--accent:(#\w+)',page).groups()
    seed=int(r['slug'].split('-')[-1])
    city=r['city']+' · '+r['state']
    slides=[]
    for i,(title,body) in enumerate([(city,r['name']),(r['name'],r['address']), (city,r['name'])]):
        paper,fg=(ink,bg) if i==1 else (bg,ink)
        im=Image.new('RGB',(576,324),paper)
        d=ImageDraw.Draw(im)
        if i==1:
            d.line((28,48,548,48),fill=fg,width=2)
            d.text((28,22),city.upper(),font=font(15),fill=fg)
            lettering(d,body,28,150,520,32,fg)
            lettering(d,title,28,264,520,16,fg)
        else:
            d.text((28,28),title.upper(),font=font(15),fill=fg)
            lettering(d,body,28,154,328,42,fg,seed%2==0)
            d.line((28,252,340,252),fill=fg,width=2)
            d.text((28,266),'•  '+r['category'].upper(),font=font(15),fill=fg)
            x,y=457,154
            for j in range(12+seed%8):
                theta=math.tau*j/(12+seed%8)
                a,b=x+74*math.cos(theta),y+74*math.sin(theta)
                d.ellipse((a-24,b-24,a+24,b+24),fill=accent)
            d.ellipse((x-72,y-72,x+72,y+72),fill=paper,outline=fg,width=3)
            if i==2:
                d.ellipse((x-32,y-42,x+32,y+22),fill=fg)
                d.polygon([(x-28,y+6),(x+28,y+6),(x,y+51)],fill=fg)
                d.ellipse((x-12,y-22,x+12,y+2),fill=paper)
            elif 'Barber' in r['category'] or 'Hair' in r['category']:
                for sign in (-1,1):
                    a=x+sign*21
                    d.ellipse((a-13,y+17,a+13,y+43),outline=fg,width=5)
                    d.line((a-sign*6,y+20,x-sign*31,y-42),fill=fg,width=6)
            else:
                for n in range(-1,2):
                    a=x+n*29
                    d.rounded_rectangle((a-11,y-40+abs(n)*13,a+11,y+34),11,fill=fg)
                    d.line((a-5,y-18+abs(n)*13,a-5,y-5+abs(n)*13),fill=paper,width=3)
        slides.append(im)
    slides[0].save(out/'cover.jpg',quality=90)
    cmd=[encoder,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','576x324','-r','10','-i','pipe:0','-an','-threads','1','-c:v','libx264','-preset','ultrafast','-crf','21','-pix_fmt','yuv420p','-movflags','+faststart',str(out/'intro.mp4')]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
        for frame in range(90):
            idx,local=divmod(frame,30)
            img=slides[idx].copy()
            if idx and local<7:
                cut=round(576*(1-(1-local/7)**3))
                img.paste(slides[idx-1].crop((cut,0,576,324)),(cut,0))
                ImageDraw.Draw(img).rectangle((cut,0,cut+9,324),fill=accent)
            ImageDraw.Draw(img).rectangle((0,316,round(576*(frame+1)/90),323),fill=ink if idx!=1 else bg)
            p.stdin.write(img.tobytes())
        p.stdin.close()
        assert p.wait()==0
    data=(out/'intro.mp4').read_bytes()
    assert b'ftyp' in data[:24] and b'moov' in data and b'mdat' in data and len(data)>1024
    return len(data)

def generate(rows,root):
    setup()
    with ThreadPoolExecutor(max_workers=2) as pool:
        sizes=list(pool.map(render_film,[(r,root) for r in rows]))
    print('Checked',len(sizes),'MP4 files, bytes:',sum(sizes))
