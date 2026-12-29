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
    d.text((315,52),f'2027 RESET STARTER  /  {i:02d} OF 08',font=ft(30,True),fill=L)
    text(d,title,(75,135),1770,56,WHITE,True);text(d,subtitle,(75,218),1760,31,L)
    d.rounded_rectangle((75,320,1845,733),16,fill=WHITE)
    if len(images)==1:paste(im,images[0],(112,342,1808,711))
    elif len(images)==2:
        paste(im,images[0],(110,340,1810,520));paste(im,images[1],(110,540,1810,710))
    d.rounded_rectangle((75,766,1845,1020),20,fill=L);text(d,caption,(110,801),1695,38,N)
    im.save(frames/f'{i:02d}.png')
def q(n):return Q/(n+'.png')
dash=B/'05-preview'/'weekly-time-budget-audit.png'
slide(1,'Start with one modest goal','Follow the three fictional XLSX examples in 02-worked-examples. Use disposable copies.',
 'One goal, one experiment, one first-week reality check. The three Notion kits and three Obsidian notes are manual alternatives, not connected databases.',[B/'COVER.png'])
slide(2,'Choose an observable milestone','Actual original milestone Tracker row 6.',
 'Read 12 books, 3 recorded complete in the fictional snapshot. Progress is 3/12=25%. Count completed books, not reading sessions; it does not date those three completions.',[q('goal')])
slide(3,'Make one action repeatable','Actual weekly habit Tracker row 6: week starting 2027-01-04, Reading.',
 'Choose five planned reading days, e.g. ten minutes after opening a notebook. Example completed days 4, target 5, completion 80%. Two exempt days are a separate illustrative plan, not observed daily data.',[q('habit')])
slide(4,'Read only the selected week','Actual time-budget Tracker rows 6–9, beginning 4 January.',
 'Plan 12+4+5+7=28 hours, actual 10+6+3+8=27 hours, variance −1. Learning alone: planned 5, actual 3, variance −2. These are tracked categories, not the full week.',[q('time-first-week')])
slide(5,'Set available hours manually','Actual blank printable field: available tracked hours, planned hours / buffer.',
 'Hypothetical available tracked hours 30, planned 28 → manual buffer 2. Actual 27 leaves 3 against that assumption. The XLSX does not infer capacity, enforce complete weeks or prevent overlap.',[q('worksheet-top')])
slide(6,'Avoid the all-week dashboard trap','Actual example adds 11 January Deep work 10 planned / 12 actual.',
 'The dashboard aggregates every prepared week: total 38 planned, 39 actual, variance +1. Filter Tracker for first-week records; Dashboard remains all weeks. Do not compare 39 to a single-week capacity.',[q('time-all'),q('time-dashboard-kpis')])
slide(7,'Close your seven-day review','Actual included printable worksheet: blank seven-day table and next-review fields.',
 'Example daily pattern: four done, one missed, two explicitly exempt. Leave unrecorded blank. Keep the cue, shrink or revise one action and write a next review date. No result is promised.',[q('worksheet-table-focus')])
slide(8,'Choose the format you will use','Use one workflow, not three duplicate systems.',
 'Start from blank XLSX, or manually use the Notion CSV/Markdown kits or Obsidian notes. Follow the guide for import fields and local links. No automation, app sync, health or finance advice.',[B/'COVER.png'])
lengths=[8,8,9,10,9,10,9,8]
with (Q/'video-list.txt').open('w') as f:
    for i,n in enumerate(lengths,1):f.write(f"file '{frames/f'{i:02d}.png'}'\nduration {n}\n")
    f.write(f"file '{frames/'08.png'}'\n")
print('slides',len(lengths),'planned seconds',sum(lengths))
