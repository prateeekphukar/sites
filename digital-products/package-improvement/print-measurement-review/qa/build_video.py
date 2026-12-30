from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
P=Path(__file__).resolve().parents[1];Q=P/'qa';B=P/'buyer';frames=Q/'video-frames';frames.mkdir(exist_ok=True)
N='#122D3B';T='#087F78';L='#E6F5F2';A='#F3AC58';WHITE='white'
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(n,b=False):return ImageFont.truetype(FB if b else F,n)
def text(d,txt,xy,width,size=38,color=WHITE,b=False):
    x,y=xy;fon=ft(size,b);line=''
    for word in txt.split():
        v=(line+' '+word).strip()
        if d.textlength(v,font=fon)>width and line:d.text((x,y),line,font=fon,fill=color);y+=size+14;line=word
        else:line=v
    if line:d.text((x,y),line,font=fon,fill=color);y+=size+14
    return y
def paste(im,src,box):
    s=Image.open(src).convert('RGB');x,y,x1,y1=box;fac=min((x1-x)/s.width,(y1-y)/s.height)
    s=s.resize((round(s.width*fac),round(s.height*fac)),Image.Resampling.LANCZOS);im.paste(s,(x+(x1-x-s.width)//2,y+(y1-y-s.height)//2))
def slide(i,title,subtitle,caption,images):
    im=Image.new('RGB',(1920,1080),N);d=ImageDraw.Draw(im)
    d.rounded_rectangle((75,42,285,100),14,fill=A);d.text((94,54),'PEEDEEFF',font=ft(29,True),fill=N)
    d.text((315,52),f'PRINT MEASUREMENT REVIEW  /  {i:02d} OF 08',font=ft(30,True),fill=L)
    text(d,title,(75,135),1770,56,WHITE,True);text(d,subtitle,(75,218),1760,31,L)
    d.rounded_rectangle((75,320,1845,733),16,fill=WHITE)
    if len(images)==1:paste(im,images[0],(112,342,1808,711))
    elif len(images)==2:
        paste(im,images[0],(110,340,1810,520));paste(im,images[1],(110,540,1810,710))
    d.rounded_rectangle((75,766,1845,1020),20,fill=L);text(d,caption,(110,801),1695,38,N)
    im.save(frames/f'{i:02d}.png')
def q(n):return Q/(n+'.png')
def concat(name,parts):
    ims=[Image.open(q(n)).convert('RGB') for n in parts]
    out=Image.new('RGB',(sum(z.width for z in ims)+18*(len(ims)-1),max(z.height for z in ims)),'white')
slide(1,'Review supplied measurements','Use either module in a disposable worked-example file.',
 'Two independent symbolic checks, no actual image or PDF inspection, printing, resizing, artwork editing, printer settings or production certification.',[B/'COVER.png'])
slide(2,'Match each effective axis','Actual example input values E:K and results M:P.',
 'Row6: 1200×600 effective pixels / 4×2 in = 300/300 PPI. Compare horizontal and vertical separately against the supplied minimums; the lower PPI is descriptive.',[q('density-input'),q('density-result')])
slide(3,'Check units and directional exceptions','Actual source rows 7–9 show comparable numeric outcomes.',
 'Row8 uses mm: 1200×25.4÷101.6=300; 600×25.4÷50.8=300. Row9 300/150 versus minima250/200 means the vertical axis is below its supplied minimum.',[q('density-input'),q('density-result')])
slide(4,'Unknown measurements are not zero','Actual rows 10–16 have malformed/stale/duplicate inputs.',
 'Zero width, stale revision, missing pixels, unsupported unit, zero minimum or duplicate placement ID holds numeric fields blank. Do not use a guessed value or a common threshold.',[q('density-holds')])
slide(5,'Compare declared box boundaries','Actual minimums G:M and signed coordinate observations N:U.',
 'Row6 trim (0,0,100,200), bleed (−3,−3,103,203). Both boxes ordered and outer contains trim. Shared coordinates x right / y down, same declared mm unit.',[q('bleed-req'),q('bleed-coord')])
slide(6,'Review each margin independently','Actual calculated dimensions, margins and deficits.',
 'Row7 actual margins 2/3/3/4; minimums 3/4/2/5. Deficits max(0, required−actual) produce 1/1/0/1. A zero top deficit is valid; other sides have deficits.',[q('bleed-measured'),q('bleed-deficit')])
slide(7,'Dimensions and bleed are separate','Actual rows 8–10 and malformed record outcomes.',
 'Row8 4.005 vs 4 inch required width within .01 tolerance; row9 99 vs 100 mm with 0 tolerance, all bleed deficits zero, still Trim mismatch. Row10 failed containment, blank numeric fields.',[q('bleed-deficit'),q('bleed-holds')])
slide(8,'Document evidence, not production','Actual original dashboard and 12 review questions in the guide.',
 'The bleed chart counts comparable pages with deficits per side; never sums inches and millimetres. Review held evidence and independent requirements. No actual print-readiness conclusion.',[B/'04-preview'/'print-page-trim-bleed-margin-reconcile.png'])
lengths=[7,8,8,8,8,9,9,7]
with (Q/'video-list.txt').open('w') as f:
 for i,n in enumerate(lengths,1):f.write(f"file '{frames/f'{i:02d}.png'}'\nduration {n}\n")
 f.write(f"file '{frames/'08.png'}'\n")
print('slides',len(lengths),'seconds',sum(lengths))
