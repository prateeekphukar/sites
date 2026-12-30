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
    d.text((315,52),f'BOOKLET RECORD PREFLIGHT  /  {i:02d} OF 08',font=ft(30,True),fill=L)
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
# Use actual source pixels, splitting the wide result to focus status versus numeric outputs.
concat('pad-basis',['pad-p','pad-s'])
concat('pos-declared',['pos-extent','pos-k'])
concat('pos-claims',['pos-a','pos-b','pos-c','pos-d'])
im=Image.open(q('pos-result'));im.crop((0,0,576,im.height)).save(q('pos-state'));im.crop((576,0,im.width,im.height)).save(q('pos-values'))
slide(1,'Review independent logical counts','Follow a disposable worked-example workbook copy.',
 'Two independent numerical checks on hypothetical records only. No actual PDF, content, print, imposition, rearrangement, printer configuration, production or certification.',[B/'COVER.png'])
slide(2,'Read declared page-count facts','Actual source I and L; independent claim cells O:W.',
 'Row6 declared P37, signature-size16, full quotient2, remainder5, signature count3. The supplied claim is independent of the formula outputs.',[q('pad-basis'),q('pad-claims')])
slide(3,'Compare minimal and fixed counts','Actual calculated intermediate and final values.',
 'Minimal logical padded count40, blanks3, four-page groups10. Fixed count48, blanks11, groups12. Both declared conventions compared; not actual production instructions.',[q('pad-output1'),q('pad-output2')])
slide(4,'Keep invalid and mismatched distinct','Actual states and calculated outputs in rows6–12.',
 'Row7 claimed fixed blanks3 instead of11; mismatch retains diagnostics. Row8 size10 invalid (not a multiple of four) and outputs blank. Missing ID, stale revision, duplicate and wildcard hold.',[q('pad-status'),q('pad-output2')])
slide(5,'Read four named ordinal claims','Actual source declared extent, index and independent claims.',
 'Row6 first ordinal17, extent12, index2, declared fictional LTR convention. Four independently supplied named claims 26,19,20,25. These are symbolic labels only, not actual placement instructions.',[q('pos-declared'),q('pos-claims')])
slide(6,'Compare named claims, not membership','Actual computed ordinal vector and comparison counts.',
 'Row6 computed 26,19,20,25; mismatch0, matching4. Row7 swapped first two: same four values but two positional mismatches; valid mismatch retains numeric diagnostics.',[q('pos-claims'),q('pos-values')])
slide(7,'Withhold arithmetic on malformed facts','Actual source review states and held rows.',
 'Row8 index4 exceeds extent12/4=3, held blank; duplicate ordinal or invalid evidence also holds. Known required logical key can remain counted even if administrative ID missing.',[q('pos-state'),q('pos-holds')])
slide(8,'Record the comparison and evidence','Actual original diagnostic chart and twelve guide checks.',
 'Comparable counts include valid mismatch; blank chart means no comparable record. Keep every computed claim within the declared 1,000,000 bound. No actual document or production claim.',[B/'04-preview'/'booklet-saddle-sheet-four-position-claim-audit.png'])
lengths=[7,8,8,8,8,9,9,7]
with (Q/'video-list.txt').open('w') as f:
 for i,n in enumerate(lengths,1):f.write(f"file '{frames/f'{i:02d}.png'}'\nduration {n}\n")
 f.write(f"file '{frames/'08.png'}'\n")
print('slides',len(lengths),'seconds',sum(lengths))
