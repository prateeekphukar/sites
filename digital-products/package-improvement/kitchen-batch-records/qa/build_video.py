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
    d.text((315,52),f'KITCHEN BATCH RECORDS  /  {i:02d} OF 08',font=ft(30,True),fill=L)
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
slide(1,'Review supplied quantity records','Follow along in disposable fictional workbook examples.',
 'Two independent arithmetic modules. No actual food, ingredient formulation, recipe, cooking, nutrition, safety, production, storage or expiry advice.',[B/'COVER.png'])
slide(2,'Check declared proportional facts','Actual example yield and line records D:M.',
 'Row6 base4, target6, exact same declared unit and basis. Abstract I1 quantity200 in recorded unit g. The independent facts and evidence are manually supplied.',[q('scale-yield'),q('scale-qty')])
slide(3,'Compute the record proportion','Actual source N:P outcomes.',
 'Factor 6÷4=1.5; fictional row6 quantity200 ×1.5=300. Row7 explicit recorded0 gives output0. Scaled result rounded six decimals and displayed two; output zero is not always input zero.',[q('scale-output')])
slide(4,'Hold missing or incompatible facts','Actual review states and blank numeric outcomes.',
 'Zero base yield, mismatched units or basis, missing recorded quantity, duplicate line and inconsistent declared facts are held. Do not guess data or infer a conversion.',[q('scale-output'),q('scale-held')])
slide(5,'Compare independent planned and observed facts','Actual plan and observation fields, rows6–8.',
 'Same declared revision and unit; positive plan, explicit nonnegative observation and UTC evidence. Observation must be at or after plan and at or before the chosen cutoff.',[q('yield-plan'),q('yield-obs')])
slide(6,'Use signed difference and same-unit ratio','Actual source M:O numeric review outputs.',
 'Row6 plan10 actual12: +2, 120%. Row7 actual0 vs plan10: −10, 0%. Row8 plan5 actual4: −1, 80%. These are fictitious recorded quantities, not actual quality or yield advice.',[q('yield-output')])
slide(7,'Unknown and future stay separate','Actual source held/future states and blank numeric values.',
 'Missing observations, invalid plan, mismatched units or revisions, duplicate batch/evidence or invalid chronology are held; after cutoff is separately Future observation. Do not treat a blank number or local rendering bar as zero.',[q('yield-held')])
slide(8,'Review compatible records only','Actual original ratio dashboard and twelve review questions in guide.',
 'Piece ratio uses (12+0)/(10+10)=60%, portion80%; unavailable comparable group blank. Do not combine unlike units or infer food, safety, production, actual output or quality.',[B/'04-preview'/'kitchen-batch-observed-yield-variance.png'])
lengths=[7,8,8,8,8,9,9,7]
with (Q/'video-list.txt').open('w') as f:
 for i,n in enumerate(lengths,1):f.write(f"file '{frames/f'{i:02d}.png'}'\nduration {n}\n")
 f.write(f"file '{frames/'08.png'}'\n")
print('slides',len(lengths),'seconds',sum(lengths))
