from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import math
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
def paste(im,src,box,crop=None):
    s=Image.open(src).convert('RGB')
    if crop:s=s.crop(crop)
    x,y,x1,y1=box;fac=min((x1-x)/s.width,(y1-y)/s.height)
    s=s.resize((round(s.width*fac),round(s.height*fac)),Image.Resampling.LANCZOS)
    im.paste(s,(x+(x1-x-s.width)//2,y+(y1-y-s.height)//2))
def slide(i,title,subtitle,caption,img=None,crop=None,second=None,secondcrop=None):
    im=Image.new('RGB',(1920,1080),N);d=ImageDraw.Draw(im)
    d.rounded_rectangle((75,42,285,100),14,fill=A);d.text((94,54),'PEEDEEFF',font=ft(29,True),fill=N)
    d.text((315,52),f'PREFLIGHT  /  {i:02d} OF 08',font=ft(30,True),fill=L)
    d.text((75,137),title,font=ft(57,True),fill=WHITE)
    text(d,subtitle,(75,218),1760,31,L)
    if img and second:
      d.rounded_rectangle((75,320,1845,733),16,fill=WHITE)
      paste(im,img,(110,340,1810,520),crop);paste(im,second,(110,540,1810,710),secondcrop)
    elif img:
      d.rounded_rectangle((75,320,1845,733),16,fill=WHITE);paste(im,img,(112,342,1808,711),crop)
    else:
      d.rounded_rectangle((75,320,1845,733),16,fill=T);text(d,'60 prior minutes → 55 replacement minutes → −5 adjustment',(145,425),1620,58,WHITE,True)
    d.rounded_rectangle((75,766,1845,1020),20,fill=L);text(d,caption,(110,801),1695,38,N)
    im.save(frames/f'{i:02d}.png')
# Crop actual worksheet screenshots to focus cell ranges; source is frozen example workbook.
dash=B/'04-preview'/'freelance-time-export-revision-delta-reconcile.png'
prior=Q/'revision-prior.png';claim=Q/'revision-claim.png';seg=Q/'revision-segments.png'
slide(1,'Check a replacement record','Follow along in 02-worked-examples, module 06. Use a disposable copy.',
 'Six independent tools; this tutorial focuses on the time export revision delta. It uses fabricated values, not actual client or time data.',B/'COVER.png')
slide(2,'Find the prior record','Tracker row 6, prior revision V1 to current revision V2. Actual worksheet excerpt.',
 'The prior exported count is 60 minutes (G6). Confirm the prior export reference and current revision first.',prior,(740,0,1965,157))
slide(3,'Record the replacement','Actual Tracker row 6: separate replacement segment records and their evidence.',
 'Enter 20 minutes in M6 and 35 in P6. The replacement totals 55; do not add those minutes to the prior count.',seg)
slide(4,'Compare independently supplied delta','Actual Tracker excerpt W:AB: the recorded claim and calculated result.',
 'The expected signed adjustment is 55 minus 60 = −5. Row 6 records −5 independently and is matched.',claim,(1145,0,1748,157),claim,(1747,0,2890,157))
slide(5,'Recognize a discrepancy','Actual example row 7: the independent claim is 55, while the expected adjustment is −5.',
 'This is a held adjustment mismatch. In a disposable example copy, change W7 from 55 to −5 only as a practice edit; restore it afterward.',claim,(1145,0,1945,157),claim,(2230,0,2890,157))
slide(6,'Know what the result says','The valid calculation, independent claim and review status are different facts.',
 'In a real review, preserve the recorded source claim and investigate the discrepancy. Never change evidence merely to make a row match.')
slide(7,'Read the Dashboard','Actual pre-edit workbook dashboard preview. The original includes intentional held examples.',
 'Review the held input count and known required keys. Chart labels are the displayed group categories, not automatic discovery of all client aliases.',dash)
slide(8,'Document your review','Use the blank edition for your own bounded records and the 18-check checklist.',
 'Confirm the applicable module and document evidence or N/A reason. This is not approval, billing, payroll, payment, or an automated time tracker.',B/'COVER.png')
lengths=[7,7,7,8,9,7,7,8]
with (Q/'video-list.txt').open('w') as f:
    for i,n in enumerate(lengths,1):f.write(f"file '{frames/f'{i:02d}.png'}'\nduration {n}\n")
    f.write(f"file '{frames/'08.png'}'\n")
print('slides',len(lengths),'duration',sum(lengths))
