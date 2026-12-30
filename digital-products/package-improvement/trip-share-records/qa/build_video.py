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
    d.text((315,52),f'TRIP SHARE RECORDS  /  {i:02d} OF 08',font=ft(30,True),fill=L)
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
slide(1,'Review supplied records','Follow the worked examples in disposable workbook copies.',
 'Two independent record arithmetic modules. No actual money movement, fair split, payment routing, collection, financial advice, receipts or personal records.',[B/'COVER.png'])
slide(2,'Enter explicit shares','Actual example fields D:F and G:L.',
 'Row6 USD paid1000 minor units, payer P1, P1 share400, P2 share600, P3 share0. Explicit sum equals paid exactly. Currency is independent per expense.',[q('shares-amount'),q('shares-input')])
slide(3,'Net equals paid minus share','Actual calculated N:Q outcome and net columns.',
 'Row6 +600, −600, 0; sum0. Row7 INR −200, +200, blank unused third participant. Keep currencies separate; a known explicit zero differs from an unused blank slot.',[q('shares-result')])
slide(4,'Hold invalid expense facts','Actual source row review states.',
 'Row8 paid1000, supplied shares100+200=300: mismatch holds all nets blank. Repeated expense, participant, missing payer, zero paid amount or missing ID/evidence also hold.',[q('shares-result'),q('shares-held')])
slide(5,'Initialize one opening snapshot','Actual opening rows6–8, USD and signed minor units.',
 'P1 −600, P2 +400, P3 +200, total0. C6 declares currency. Enter all approved roster rows first. Negative/positive signs reflect the supplied record; this is not a payment instruction.',[q('settle-opening')])
slide(6,'Include only accepted documented records','Actual transfer fields and two review states.',
 'Rows9–10 record P1→P2 200 and P1→P3 100. At the declared cutoff both accepted, add to payer and subtract from payee. P1 −300, P2 +200, P3 +100, total0.',[q('settle-transfer'),q('settle-status')])
slide(7,'A valid input can remain held','Actual review states K:L: self, currency, roster, cutoff and duplicate evidence exceptions.',
 'P4 not on opening roster: input Transfer valid, final Held transfer or roster. Only accepted records affect balances. Missing or nonzero opening roster total suppresses chart/net; never infer missing zero.',[q('settle-status')])
slide(8,'Check the displayed balances','Actual settlement dashboard and twelve review questions in the guide.',
 'P4 chart blank because not in roster. One currency and approved opening snapshot; set the editable UTC cutoff, use consistent exact aliases. This records facts and does not suggest a payment.',[B/'04-preview'/'trip-settlement-record-balance-reconcile.png'])
lengths=[7,8,8,8,8,9,9,7]
with (Q/'video-list.txt').open('w') as f:
 for i,n in enumerate(lengths,1):f.write(f"file '{frames/f'{i:02d}.png'}'\nduration {n}\n")
 f.write(f"file '{frames/'08.png'}'\n")
print('slides',len(lengths),'seconds',sum(lengths))
