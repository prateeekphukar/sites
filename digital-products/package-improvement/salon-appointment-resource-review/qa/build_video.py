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
    d.text((315,52),f'RESOURCE REVIEW  /  {i:02d} OF 08',font=ft(30,True),fill=L)
    text(d,title,(75,135),1770,56,WHITE,True);text(d,subtitle,(75,218),1760,31,L)
    d.rounded_rectangle((75,320,1845,733),16,fill=WHITE)
    if len(images)==1:paste(im,images[0],(112,342,1808,711))
    elif len(images)==2 and i==2:
        paste(im,images[0],(130,340,915,710));paste(im,images[1],(1005,340,1790,710))
    elif len(images)==2:
        paste(im,images[0],(110,340,1810,520));paste(im,images[1],(110,540,1810,710))
    else:
        h=120
        for k,f in enumerate(images):paste(im,f,(110,335+k*130,1810,335+k*130+h))
    d.rounded_rectangle((75,766,1845,1020),20,fill=L);text(d,caption,(110,801),1695,38,N)
    im.save(frames/f'{i:02d}.png')
def q(n):return Q/(n+'.png')
grid=B/'04-preview'/'salon-two-resource-grid-slot-intersection-audit.png'
slide(1,'Review supplied resource windows','Follow along in 02-worked-examples, module 01. Open a disposable copy.',
 'Four independent XLSX checks. This walkthrough uses fabricated resource and waitlist aliases, not real customers, availability, or bookings.',[B/'COVER.png'])
slide(2,'Read two independent windows','Actual Tracker columns I:J and M:N, rows 6–8.',
 'Row 6 staff [10,90), station [25,100). Their intersection is [25,90). These are elapsed-minute numbers, not live calendar times.',[q('grid-staff'),q('grid-station')])
slide(3,'Check the declared grid','Actual duration, pitch and origin inputs, rows 6–8.',
 'Row 6: duration 30, pitch 15, origin 0. The complete abstract starts are 30, 45 and 60. Row 7 has duration 70, row 8 invalid pitch 0.',[q('grid-def')])
slide(4,'Distinguish count, mismatch and blank','Actual formula output, Tracker AF:AL, rows 6–8.',
 'Row 6 matched count 3. Row 7 count 0 with held claim mismatch; ends blank. Row 8 malformed pitch, count and ends blank. Zero is not missing.',[q('grid-state')])
slide(5,'Confirm truthful no-fit','Actual row 13 independent claim X:Z and result AH:AL.',
 'Row 13 has a 70-minute duration with an independently recorded zero and literal NONE endpoints. The claim matches; calculated count 0, endpoints blank. Not a booking.',[q('grid-zero-claim'),q('grid-zero')])
slide(6,'Compare one waitlist candidate','Actual example module 04, same recorded slot context for rows 6 and 7.',
 'Slot start 600, duration 60. Candidate available from 570 to 660, requires 45. Date/service/provider and evidence must agree. Time arithmetic alone is insufficient.',[q('waitlist-slot')])
slide(7,'Recognize opt-in evidence hold','Actual candidate inputs and match gate, Tracker N:T.',
 'Row 6 opt-in Yes plus references is matched for human review. Row 7 opt-in No is held. Neither result permits contacting anyone, offering a slot or making a booking.',[q('waitlist-availability-focus'),q('waitlist-optin-focus')])
slide(8,'Document review states','Actual resource dashboard preview. See the eight-page guide for all four modules.',
 'Use the 12 review questions; check declared scope, source evidence, date fields and held records. Do not rely on this snapshot as proof of actual availability.',[grid])
lengths=[7,8,8,9,8,8,9,7]
with (Q/'video-list.txt').open('w') as f:
    for i,n in enumerate(lengths,1):f.write(f"file '{frames/f'{i:02d}.png'}'\nduration {n}\n")
    f.write(f"file '{frames/'08.png'}'\n")
print('slides',len(lengths),'planned seconds',sum(lengths))
