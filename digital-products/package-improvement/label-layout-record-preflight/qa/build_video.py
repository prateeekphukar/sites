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
    d.text((315,52),f'LABEL LAYOUT RECORD PREFLIGHT  /  {i:02d} OF 08',font=ft(30,True),fill=L)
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
slide(1,'Review declared geometry records','Use the original abstract guide and disposable example files.',
 'Two independent metadata arithmetic checks. No physical layout, artwork, measurements, print/cut, export, equipment settings, calibration or production advice.',[B/'COVER.png',q('abstract-review-diagram')])
slide(2,'Review the bounded count record','Actual Tracker G:P fields with the declared integer inputs and separate claims.',
 'Row6 symbolic axes 100,100,60,35 and gap0. Pure model counts2 and2; input claims separate from calculated outputs. Maximum six rows per each orientation under the declared finite model.',[q('strip-input'),q('strip-claims')])
slide(3,'Compare the finite candidate table','Actual model column counts, pure counts, candidate scores.',
 'Row6 finite candidates i0/i1/i2 yield totals2/3/2; score encodes maximum total then lowest i. Selected i1,j1,total3. This is not a real packing optimum or placement instruction.',[q('strip-pure'),q('strip-candidates')])
slide(4,'Read ties, meaningful zero and holds','Actual outcomes AP:AS.',
 'Row7 total claim2 vs computed3, valid mismatch. Row8 candidates tie at4: lowest i0/j2; row9 valid zero columns and count0. Missing root ID or invalid facts produce blank calculations.',[q('strip-best')])
slide(5,'Enter two distinct reference records','Actual horizontal and vertical fields in corrected v1.1 example.',
 'Row6 X target100 observed99; Y target100 observed101; distinct aliases and evidence. Case-equivalent reference aliases are one identity and held; not physical scale measurement or calibration.',[q('scale-x'),q('scale-y')])
slide(6,'Compare the exact fraction inequality','Actual calculated AB:AF and independent O:T claims.',
 'Floor factors9900 and10100. Exact cross200, denominator10000. Tolerance200: 200×10000≤200×10000, flag1. Tolerance199 truthful NO held, wrong independent claim separately mismatched.',[q('scale-claims'),q('scale-calc')])
slide(7,'Do not compare only floored displays','Actual source row states; additional synthetic fractional boundary example.',
 'For X1/3 and Y2/7 floor factors3333 and2857 differ476, but exact cross1/21 gives 10000>476×21=9996; flag0 at476. At477 meets exact bound. No real calibration implication.',[q('scale-state')])
slide(8,'Document claims and unresolved facts','Actual original chart values unchanged by the v1.1 correction.',
 'Comparable chart sums supplied lengths, not bps; blank if no comparable group. Twelve check questions, distinct aliases and evidence, exact scope/version. No actual printing or production guarantee.',[B/'04-preview'/'label-two-axis-reference-scale-anisotropy-audit.png'])
lengths=[7,8,8,8,8,9,9,7]
with (Q/'video-list.txt').open('w') as f:
 for i,n in enumerate(lengths,1):f.write(f"file '{frames/f'{i:02d}.png'}'\nduration {n}\n")
 f.write(f"file '{frames/'08.png'}'\n")
print('slides',len(lengths),'seconds',sum(lengths))
