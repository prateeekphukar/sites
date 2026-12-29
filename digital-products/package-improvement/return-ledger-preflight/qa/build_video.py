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
    d.text((315,52),f'RETURN LEDGER PREFLIGHT  /  {i:02d} OF 08',font=ft(30,True),fill=L)
    text(d,title,(75,135),1770,56,WHITE,True);text(d,subtitle,(75,218),1760,31,L)
    d.rounded_rectangle((75,320,1845,733),16,fill=WHITE)
    if len(images)==1:paste(im,images[0],(112,342,1808,711))
    elif len(images)==2 and i==2:
        paste(im,images[0],(130,340,915,710));paste(im,images[1],(1005,340,1790,710))
    elif len(images)==2:
        paste(im,images[0],(110,340,1810,520));paste(im,images[1],(110,540,1810,710))
    else:
        for k,f in enumerate(images):paste(im,f,(110,335+k*130,1810,455+k*130))
    d.rounded_rectangle((75,766,1845,1020),20,fill=L);text(d,caption,(110,801),1695,38,N)
    im.save(frames/f'{i:02d}.png')
def q(n):return Q/(n+'.png')
dash=B/'04-preview'/'return-partial-quantity-cumulative-minor-unit-allocation.png'
slide(1,'Reconcile two event allocations','Follow along in 02-worked-examples, module 02. Open a disposable copy.',
 'Four independent formula checks. This walkthrough uses fictional integer minor units and aliases only. No actual refunds, accounting, authorization or payment.',[B/'COVER.png'])
slide(2,'Start with the original record','Actual Tracker F:H, rows 6–8.',
 'Original net N=100 abstract minor units, original quantity Q=3. Record independent original evidence. The integers are not currency or actual return eligibility.',[q('original')])
slide(3,'Capture both chronological events','Actual first and second input records, Tracker J:M and O:R.',
 'Row 6 sequence 1 then 2, quantities 1 and 2. Independently recorded claims 33 and 67. The two event identities and evidence must stay distinct.',[q('first'),q('second')])
slide(4,'Calculate cumulative difference','Actual calculation columns U:Z, rows 6–8.',
 'First floor(100×1/3)=33. Cumulative floor(100×3/3)=100. Second is 100−33=67, not 66. Row 6 total 100 and residual 0.',[q('calculated')])
slide(5,'Keep a valid mismatch visible','Actual review states and calculated values, rows 6–8.',
 'Row 7 independent claim 66 is held, while calculated second remains 67. Row 8 partial quantities 1+1 produce 33+33=66, residual 34 and quantity 1.',[q('status'),q('calculated')])
slide(6,'Distinguish malformed from zero','Actual Tracker S:Z rows 10–12: missing ID and invalid chronology/quantity.',
 'Rows 11–12 exceed quantity or repeat sequence; computed amounts blank. This is not zero, and the known required record can remain visible for review.',[q('held')])
slide(7,'Do not confuse pooled and origin caps','Actual split tender example Tracker S:Z, rows 6–7.',
 'Row 6 pooled remaining 50 vs later 30 passes the pooled check; individual A exceeds remaining by 10, so origin cap is held. No reallocation or payment is inferred.',[q('tender-origin-focus'),q('tender-pool-focus')])
slide(8,'Document independent claims','Actual original example dashboard. See guide for all four workflow checks.',
 'Use the 12 review questions and preserve independent source evidence. A matched arithmetic record is not proof of return eligibility, authorization or a real financial result.',[dash])
lengths=[7,8,8,9,9,8,8,7]
with (Q/'video-list.txt').open('w') as f:
    for i,n in enumerate(lengths,1):f.write(f"file '{frames/f'{i:02d}.png'}'\nduration {n}\n")
    f.write(f"file '{frames/'08.png'}'\n")
print('slides',len(lengths),'planned seconds',sum(lengths))
