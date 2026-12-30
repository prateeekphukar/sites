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
    d.text((315,52),f'TIMECODE RECORD PREFLIGHT  /  {i:02d} OF 08',font=ft(30,True),fill=L)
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
    x=0
    for z in ims:out.paste(z,(x,0));x+=z.width+18
    out.save(q(name))
concat('segment-rate-pair',['seg-source','seg-target'])
concat('segment-count-triple',['seg-count1','seg-count2','seg-count3'])
# Use actual source pixels, splitting the wide result to focus status versus numeric outputs.
im=Image.open(q('seg-result'));im.crop((0,0,576,im.height)).save(q('segment-state-focus'));im.crop((576,0,im.width,im.height)).save(q('segment-result-focus'))
dash=B/'04-preview'/'timecode-three-segment-rational-rounding-drift-audit.png'
slide(1,'Review symbolic records','Follow along in 02-worked-examples. Use a disposable workbook copy.',
 'Two independent numerical checks. No actual media, audio, music, video, editing software or files. This is a record arithmetic tutorial, not certification or production timing.',[B/'COVER.png'])
slide(2,'Declare the fixed label convention','Actual label and fixed rate record fields, Tracker I:L and O:R.',
 '00:10:00;00 at declared nominal 30, rational 30000/1001 DF. Four integer components and fixed rate only. Skipped label numbers are not dropped video frames.',[q('drop-label'),q('drop-rate')])
slide(3,'Compute the integer label index','Actual independent claims U:W and calculated state/values AC:AG.',
 'Nominal count 18,000; total minutes10; skipped labels2×(10−1)=18. Zero-based index17,982. Row7 claim18,000 held, calculated index remains17,982.',[q('drop-claims'),q('drop-result')])
slide(4,'Do not turn invalid into zero','Actual row 8 held in source; row 13 is valid 00:01:00;02.',
 '00:01:00;00 is invalid and arithmetic blank. At this non-tenth minute ;02 gives nominal1,802, skipped2, index1,800. No actual media is inspected.',[q('drop-result'),q('drop-boundary-result')])
slide(5,'Read exact rates and counts','Actual three-segment input record excerpts, independent fields.',
 'Source24/1 and target30/1; three source counts2,2,2. Use integers, not approximate decimals. Per-count numerator60, denominator24: quotient2, remainder12.',[q('segment-rate-pair'),q('segment-count-triple')])
slide(6,'Round each count and total once','Actual calculated outputs AM:AR and review states.',
 '2×remainder=24, so each 2.5 rounds3; summed9. Source aggregate6 gives180/24=7.5→8. Signed difference9−8=+1. Row7 aggregate claim9 held mismatch.',[q('segment-state-focus'),q('segment-result-focus')])
slide(7,'Keep explicit zeros and holds distinct','Actual malformed-rate and independently supplied all-zero example values.',
 'Row8 invalid zero source rate withholds numeric outputs. Row13 has valid rates and three explicit source counts0, so all computed quantities0. Missing facts are never zero.',[q('segment-result-focus'),q('seg-zero')])
slide(8,'Document independent evidence','Actual original rounding dashboard; review both modules in the illustrated guide.',
 'Use 12 review questions; preserve literal record and evidence aliases. A matched symbolic calculation is not original content, proof of actual timing, production readiness or compliance.',[dash])
lengths=[7,8,9,8,8,9,8,7]
with (Q/'video-list.txt').open('w') as f:
    for i,n in enumerate(lengths,1):f.write(f"file '{frames/f'{i:02d}.png'}'\nduration {n}\n")
    f.write(f"file '{frames/'08.png'}'\n")
print('slides',len(lengths),'planned seconds',sum(lengths))
