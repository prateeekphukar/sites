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
    d.text((315,52),f'MANUSCRIPT RECORD PREFLIGHT  /  {i:02d} OF 08',font=ft(30,True),fill=L)
    text(d,title,(75,135),1770,56,WHITE,True);text(d,subtitle,(75,218),1760,31,L)
    d.rounded_rectangle((75,320,1845,733),16,fill=WHITE)
    if len(images)==1:paste(im,images[0],(112,342,1808,711))
    elif len(images)==2:
        paste(im,images[0],(110,340,1810,520));paste(im,images[1],(110,540,1810,710))
    d.rounded_rectangle((75,766,1845,1020),20,fill=L);text(d,caption,(110,801),1695,38,N)
    im.save(frames/f'{i:02d}.png')
def q(n):return Q/(n+'.png')
dash=B/'04-preview'/'manuscript-cross-reference-target-coverage-audit.png'
slide(1,'Review supplied revision evidence','Follow along in 02-worked-examples, module 01. Use a disposable copy.',
 'Two independent bounded checks. Fictional word counts and reference aliases only; no actual manuscript text, scanning, editing, word-count extraction or publishing.',[B/'COVER.png'])
slide(2,'Declare the required chapter group','Actual Tracker project/revision/required-count and observed word-count fields.',
 'Project A/V1 has two required chapters, planned 100 and 0, actual 110 and 0. Both separately observed counts are complete; explicit numeric zero is valid, not missing.',[q('chapter-key'),q('chapter-actual')])
slide(3,'Read the complete group once','Exact original stored result values, static display-only excerpt of Tracker P:U.',
 'Row 6 signed +10; complete actual110, planned100, gap+10. Row 7 signed 0 but repeat group totals blank. Stored-value view uses exact source cache confirmed by native QA, not local recalculation.',[q('chapter-result-cached')])
slide(4,'Do not promote a partial result','Exact source stored values for Project B, rows 8–9, shown in static excerpt.',
 'Project B row8 is comparable with gap −20. Row9 missing record ID remains held and known. Group totals withheld, not zero or 80. Never infer complete manuscript coverage.',[q('chapter-result-cached')])
slide(5,'Inventory targets separately','Actual cross-reference Tracker target and occurrence fields, rows 6–9.',
 'A Target row inventories T1 Figure. Occurrence rows O1 and O2 reference that same unique target, with independent scope/evidence. Target rows are not required occurrence records.',[q('cross-target-occurrence'),q('cross-observed')])
slide(6,'Read input and final review states','Actual source P:R results for target and occurrence records.',
 'O1 and O2 resolve. O3 input valid but expected T2 Table absent, final held target missing or ambiguous, marker1. This is recorded metadata, not a working live hyperlink.',[q('cross-result')])
slide(7,'Keep stale or missing records visible','Actual source P:R results, rows 10–13.',
 'Project B target known; occurrence O4 observed stale revision, O5 missing admin, O6 different observed target. Held required keys remain visible; no implied reference repair.',[q('cross-stale')])
slide(8,'Document independent facts','Actual original cross-reference dashboard. See the 8-page guide and 12 review questions.',
 'Review known required keys, matches and held input rows. Preserve independent records. A matched count or target claim is not proof of completeness, actual field behavior or editorial readiness.',[dash])
lengths=[7,8,9,8,8,8,8,7]
with (Q/'video-list.txt').open('w') as f:
    for i,n in enumerate(lengths,1):f.write(f"file '{frames/f'{i:02d}.png'}'\nduration {n}\n")
    f.write(f"file '{frames/'08.png'}'\n")
print('slides',len(lengths),'planned seconds',sum(lengths))
