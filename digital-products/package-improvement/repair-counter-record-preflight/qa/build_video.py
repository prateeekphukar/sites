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
    d.text((315,52),f'REPAIR COUNTER PREFLIGHT  /  {i:02d} OF 08',font=ft(30,True),fill=L)
    text(d,title,(75,135),1770,56,WHITE,True);text(d,subtitle,(75,218),1760,31,L)
    d.rounded_rectangle((75,320,1845,733),16,fill=WHITE)
    if len(images)==1:paste(im,images[0],(112,342,1808,711))
    elif len(images)==2:
        paste(im,images[0],(110,340,1810,520));paste(im,images[1],(110,540,1810,710))
    else:
        for k,f in enumerate(images):paste(im,f,(110,335+k*130,1810,455+k*130))
    d.rounded_rectangle((75,766,1845,1020),20,fill=L);text(d,caption,(110,801),1695,38,N)
    im.save(frames/f'{i:02d}.png')
def q(n):return Q/(n+'.png')
dash=B/'04-preview'/'repair-accessory-custody-partition-audit.png'
slide(1,'Review distinct accessory records','Follow along in 02-worked-examples, module 01. Open a disposable copy.',
 'Four independent bounded reviews. Fictional symbolic aliases only; no real serial, hardware, repair, stock, warranty, customer data or payment.',[B/'COVER.png'])
slide(2,'Read item 1 independently','Actual Tracker I:L and O:P, rows 6 and 7.',
 'Row 6 intake 3, returned 1, documented retained 1. Outstanding is 1. Row 7 intake 3, returned 4 and zero retained: item 1 has excess 1.',[q('first-intake'),q('first-retained')])
slide(3,'Keep other item records separate','Actual Tracker T:W and AE:AH, rows 6 and 7.',
 'Row 6 item 2 intake 2 and returned 2; item 3 intake 4 and returned 1. Row 7 item 2 returned 0 so outstanding 2, while item 3 returned all 4.',[q('second'),q('third')])
slide(4,'Calculate outstanding and excess','Actual formula outputs AU:AZ, rows 6–8.',
 'For each alias, outstanding = max(0, intake − return − retained); excess = max(0, return + retained − intake). Row 6 total outstanding 4, excess 0.',[q('outstanding'),q('excess')])
slide(5,'Do not net one item against another','Actual review states and separate totals, rows 6–8.',
 'Row 7 outstanding 2 and excess 1 are separate. Pooled net 1 would obscure both. The record is held for per-accessory excess, not a custody clearance. If W7 were 1 instead of 0, predicted pooled net 0 would still hide 1 outstanding and 1 excess.',[q('review-state'),q('totals')])
slide(6,'Recognize malformed input','Actual row 9–12 review states and withheld outputs.',
 'Missing ID, contradictory retention state, repeated alias or wildcard identifier holds the row. Blank calculated outputs are not zero outstanding or zero excess.',[q('held-status-focus'),q('held-results-focus')])
slide(7,'Keep each receipt release bounded','Actual receipt 1 hold/release and review state in module 02.',
 'Row 6 receipt 1 hold 3, release 2. Row 7 hold 3 but release 4: held as release exceeds own hold. Another receipt cannot compensate. No physical release authorized.',[q('receipt-hold'),q('receipt-state')])
slide(8,'Document the supplied evidence','Actual accessory example dashboard. See the illustrated guide for all four review modules.',
 'Use the 12 review questions and preserve independent record references. A recorded partition or matching lineage is a calculation or metadata result, not a real repair, inventory or warranty decision.',[dash])
lengths=[7,8,8,9,9,8,8,7]
with (Q/'video-list.txt').open('w') as f:
    for i,n in enumerate(lengths,1):f.write(f"file '{frames/f'{i:02d}.png'}'\nduration {n}\n")
    f.write(f"file '{frames/'08.png'}'\n")
print('slides',len(lengths),'planned seconds',sum(lengths))
