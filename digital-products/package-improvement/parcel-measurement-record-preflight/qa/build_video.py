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
    d.text((315,52),f'PARCEL RECORD PREFLIGHT  /  {i:02d} OF 08',font=ft(30,True),fill=L)
    text(d,title,(75,135),1770,56,WHITE,True);text(d,subtitle,(75,218),1760,31,L)
    d.rounded_rectangle((75,320,1845,733),16,fill=WHITE)
    if len(images)==1:paste(im,images[0],(112,342,1808,711))
    elif len(images)==2 and i==6:
        paste(im,images[0],(130,340,915,710));paste(im,images[1],(1005,340,1790,710))
    elif len(images)==2:
        paste(im,images[0],(110,340,1810,520));paste(im,images[1],(110,540,1810,710))
    d.rounded_rectangle((75,766,1845,1020),20,fill=L);text(d,caption,(110,801),1695,38,N)
    im.save(frames/f'{i:02d}.png')
def q(n):return Q/(n+'.png')
dash=B/'04-preview'/'parcel-outer-axis-grid-volume-claim-audit.png'
# Held screenshot split into status focus and actual blank calculation strip.
im=Image.open(q('grid-held'));w,h=im.size;im.crop((0,0,576,h)).save(q('held-status-focus'));im.crop((576,0,w,h)).save(q('held-blank-focus'))
slide(1,'Review supplied dimension records','Follow along in 02-worked-examples, module 01. Use a disposable copy.',
 'Four independent bounded arithmetic checks. Fictional dimensions and aliases only; no actual carrier, packing, rate, shipment, dispute, customs, personal data or eligibility.',[B/'COVER.png'])
slide(2,'Read the declared integer axes','Actual Tracker G:J, rows 6–8.',
 'Row 6 axes 101, 203, 299 mm; supplied grid 10 mm. Positive whole numbers only; the grid is an abstract input, not a carrier rule.',[q('grid-input')])
slide(3,'Keep the products separate','Actual quantized axes U:W and calculated volumes X:Z.',
 'Raw product = 101×203×299 = 6,130,397 mm³. Quantized axes 110×210×300 give 6,930,000 mm³; difference 799,603. Round each axis, not the volume.',[q('grid-quantized'),q('grid-volumes')])
slide(4,'Compare independent claims','Actual claims K:M and calculated values X:Z, rows 6–8.',
 'Row 7 claims raw product also as grid product, delta 0: held mismatch. Calculated grid/delta stay 6,930,000 / 799,603. Row 8 exact grid axes give true delta 0.',[q('grid-claims'),q('grid-volumes')])
slide(5,'A held blank is not zero','Actual rows 10–12 status and results in the grid workbook.',
 'Missing record ID, invalid grid 0 or observed unit mismatch holds the row and withholds calculations. A numeric zero delta requires complete comparable inputs.',[q('held-status-focus'),q('held-blank-focus')])
slide(6,'Read both snapshot records','Actual snapshot 1 and 2 input triples, rows 6–8 in module 02.',
 'Snapshot A [100,200,300], B [302,199,101]. Sort each independently: B becomes [101,199,302]. Rank alignment is only a numerical comparison, not physical item identity.',[q('snapshot-first'),q('snapshot-second')])
slide(7,'Compare tolerance and claim separately','Actual snapshot tolerance, review states and result flags, rows 6–8.',
 'Sorted absolute deltas 1,1,2, maximum 2. Row 6 tolerance 2 matches. Row 7 tolerance 1 truthfully exceeds, so held. Row 8 unsorted independent claims held mismatch.',[q('snapshot-tol-state-focus'),q('snapshot-delta')])
slide(8,'Document recorded evidence','Actual original example dashboard; see guide for all four bounded checks.',
 'Use 12 review questions and preserve independent facts. Calculated product, girth or threshold class is not a carrier decision, actual measurement proof, or permission to ship.',[dash])
lengths=[7,8,9,9,8,8,9,7]
with (Q/'video-list.txt').open('w') as f:
    for i,n in enumerate(lengths,1):f.write(f"file '{frames/f'{i:02d}.png'}'\nduration {n}\n")
    f.write(f"file '{frames/'08.png'}'\n")
print('slides',len(lengths),'planned seconds',sum(lengths))
