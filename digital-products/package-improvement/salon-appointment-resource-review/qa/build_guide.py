from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth
P=Path(__file__).resolve().parents[1];B=P/'buyer';G=B/'03-guide-and-review'
N='#122D3B';T='#087F78';A='#F3AC58';L='#E6F5F2';IN='#233849';M='#536E7B'
W,H=612,792
modules=[
('01','Two-resource grid slot intersection','salon-two-resource-grid-slot-intersection-audit','Compare recorded staff and station windows','One pair of independently referenced half-open intervals on a single supplied elapsed-minute axis. Positive duration and grid pitch; nonnegative origin/index. This is arithmetic, not real availability.',
 'Row 6: staff [10,90), station [25,100), duration 30, pitch 15, origin 0. Shared window [25,90). Exactly three complete abstract starts: 30, 45, 60. The last interval ends at 90, inclusive end of fit, exclusive interval endpoint.',
 'I6:J6=10,90; M6:N6=25,100; Q6:S6=30,15,0. Independent claim V6:Z6=25,90,3,30,60. Input IDs, evidence, revision and observed scope must also match.',
 'AF6=Grid claim matched; AH6:AL6=25,90,3,30,60. Row 7 duration 70 has count 0, blank ends but old claim 3: Held grid claim mismatch. Row 13 has the same arithmetic, independent claim 0/NONE/NONE and matched. Row 8 pitch 0 is held with blank calculated values, not zero. No slot is distinct from malformed input.',
 ['Check both independent intervals and their exact scope/unit.', 'Require positive duration/pitch and nonnegative origin; compare independently recorded claims.', 'Distinguish matching zero from mismatching zero and invalid blank.']),
('02','Staff vs station occupancy','salon-three-phase-staff-vs-station-occupancy-audit','Separate occupied and explicitly released minutes','One supplied start, two positive active phases, nonnegative gap and closure; staff released during gap only when explicitly recorded and evidenced. An abstract model, not a treatment duration recommendation.',
 'Row 6: start 10, active 15, released gap 30, finishing 10, closure 5. Gap [25,55), end 70. Station continuously occupies 60 minutes; staff 30 minutes; released 30 minutes.',
 'I6=10; L6=15; O6=30; P6=RELEASED; S6=10; V6=5. Independent claims Y6:AD6=25,55,70,60,30,30.',
 'AJ6=Occupancy claim matched; AL6:AQ6=25,55,70,60,30,30. Row 7 staff claim 60 is held mismatch although station 60 is valid. Row 8 negative gap is invalid and calculated outputs blank. Native example test O6 30→0 returned [25,25,40,30,30,0], mismatching original claim.',
 ['Use explicit elapsed-minute axis and each phase reference.', 'Record the release state/evidence separately; do not infer that staff is free.', 'Verify station, staff and release counts against independent record.']),
('03','Appointment attendance outcome','appointment-attendance-outcome-audit','Review recorded past outcomes, not revenue','One row per unique booking alias, UTC booked date, allowed service and outcome, positive booked minutes, human-reviewed evidence. Inclusive period, strictly prior to UTC as-of date.',
 'Example report uses as-of 2027-01-31 and inclusive period 2027-01-01 to 2027-01-30. Across all supplied services: denominator 3 = two completed + one no-show, no-show 1/3 (33.3%), cancelled 1, completed booked minutes 150, held 5. Out-of-period excluded.',
 'Row 6 alias APT-DEMO-01, Salon, 2027-01-10, D6=60, E6=Completed, F6=EVT-1. Row 7 has No-show; row 8 Cancelled. In blank edition first set Dashboard C3, F3, H3 to your explicit UTC date scope.',
 'G6=Completed recorded, H6=60. Native exact-source clear A6 only (rest input stays): Held missing booking ID, H6=0; dashboard [2,50%,1,90,6]. Restoring A6 restores original. If denominator is 0 the rate is blank, not 0%. Completed booked minutes are not actual staff time.',
 ['Set and verify UTC as-of and inclusive report dates.', 'Use unique booked aliases, explicit outcomes and evidence; resolve unknown/duplicate.', 'Review denominator and held counts before interpreting rate; cancelled excluded.']),
('04','Cancelled-slot waitlist match','cancelled-slot-waitlist-match','Compare one recorded candidate/slot pair','One explicit cancelled slot plus one opted-in candidate comparison. UTC date/minutes since midnight; positive duration, exact service and provider aliases; evidence independently referenced.',
 'Row 6: slot SL-1, 2027-02-05, start 600=10:00 UTC, length 60. Candidate WAIT-1 available [570,660), requires 45. 600+45=645 is within candidate availability and slot length; service/provider/date match; opt-in Yes plus references.',
 'Dashboard C3 as-of=2027-01-31 for example. Row 6 G6/H6/I6 date/600/60, M6/N6/O6 date/570/660, P6=45; Q6=Yes and R6/S6 evidence. Row 7 is otherwise similar with Q7=No.',
 'T6=Matched for human review; T7=Held opt-in evidence. 11 pairs reviewed, 1 match, 10 held. Matched facts are not verified current permission, priority, real availability, an offer or a booking. Same-as-of-day slots are held. Multiple candidate matches do not reserve a slot.',
 ['Check cancelled status, slot facts and references; resolve conflicting reuse.', 'Compare service/provider/date and complete duration at slot start, no cross-midnight.', 'Require explicit opt-in and candidate requirement references; hold missing/No.'])
]
def wrap(c,txt,x,y,width,sz=10.5,lead=15,font='Helvetica',color=IN):
    c.setFont(font,sz);c.setFillColor(HexColor(color))
    for para in txt.split('\n'):
        line=''
        for word in para.split():
            new=(line+' '+word).strip()
            if stringWidth(new,font,sz)>width and line:c.drawString(x,y,line);y-=lead;line=word
            else:line=new
        if line:c.drawString(x,y,line);y-=lead
        y-=3
    return y
def header(c,num,kicker,title,sub):
    c.setFillColor(HexColor(N));c.rect(0,H-133,W,133,fill=1,stroke=0)
    c.setFillColor(HexColor(A));c.rect(42,H-38,38,6,fill=1,stroke=0)
    c.setFont('Helvetica-Bold',10);c.setFillColor(HexColor('#FFFFFF'));c.drawString(90,H-37,kicker.upper())
    wrap(c,title,42,H-72,W-84,21,25,'Helvetica-Bold','#FFFFFF')
    wrap(c,sub,42,H-115,W-84,9.5,12,'Helvetica','#DDEEEA')
    c.setFillColor(HexColor(M));c.setFont('Helvetica',9);c.drawString(42,25,'PEEDEEFF  /  SALON APPOINTMENT & RESOURCE REVIEW');c.drawRightString(W-42,25,f'{num:02d}')
def label(c,txt,y):return wrap(c,txt,42,y,W-84,11,14,'Helvetica-Bold',T)-4
def block(c,txt,y):return wrap(c,txt,42,y,W-84,10.5,14.5)
c=canvas.Canvas(str(G/'START-HERE-Guide.pdf'),pagesize=(W,H));c.setAuthor('Peedeefff');c.setTitle('Salon Appointment & Resource Review — Start Here')
header(c,1,'Quick start','Salon Appointment & Resource Review','Four bounded review workbooks, blank + fictional example editions, silent tutorial')
y=H-165;y=label(c,'Purpose',y);y=block(c,'Inspect supplied resource windows and recorded outcomes without connecting any calendar, client account or messaging. Distinguish arithmetic match, held input and zero results. Nothing here is a booking, promise of availability, staffing plan or treatment guidance.',y)
for a,b in [('01 | Learn','Open the worked-example edition, Start Here tab, then Tracker. Practice only in a disposable copy.'),('02 | Review','Choose the one relevant module. Enter complete, independently referenced synthetic-style aliases rather than sensitive names or contacts.'),('03 | Record','Use the 12 review questions in this guide. Read held/unknown cases rather than interpreting every blank as zero.')]:
    c.setFillColor(HexColor(L));c.roundRect(42,y-48,W-84,45,6,fill=1,stroke=0);wrap(c,a,53,y-16,120,10.5,14,'Helvetica-Bold',T);wrap(c,b,172,y-15,W-224,9.8,12);y-=56
y=label(c,'Open and preserve formulas',y);y=block(c,'Excel: open XLSX with automatic calculation. Google Sheets: upload a private copy and Open with Google Sheets, then check formulas, validation and charts. White cells are inputs; seafoam cells are calculated. All four workflows prepare rows 6–205. Do not extend without updating formulas/validation/dashboard references.',y)
y=label(c,'Important: dates and units are not interchangeable',y);block(c,'Modules 01–02 use a declared elapsed-minute axis, not calendar time. Modules 03–04 require UTC dates and integer minutes since midnight (600=10:00 UTC). Blank date-based editions intentionally have empty as-of/period fields on Dashboard. Set them before entering or reviewing data. The example dates are fictional. No cross-workbook synchronization.',y)
c.showPage()
for i,m in enumerate(modules,2):
    no,name,slug,goal,scope,example,cells,result,steps=m
    header(c,i,'Module '+no,name,goal);y=H-159
    y=label(c,'Scope and record grain',y);y=block(c,scope,y)
    y=label(c,'Actual example workbook',y);y=block(c,example,y)
    y=label(c,'Find these inputs in Tracker / Dashboard',y);y=block(c,cells,y)
    y=label(c,'Read the result and negative case',y);y=block(c,result,y)
    y=label(c,'Three review checks',y)
    for n,step in enumerate(steps,1):y=block(c,f'{n}. {step}',y)
    im=Image.open(B/'04-preview'/(slug+'.png'));iw,ih=im.size;fac=min((W-84)/iw,max(48,y-57)/ih)
    c.drawImage(ImageReader(im),42,y-ih*fac,width=iw*fac,height=ih*fac,mask='auto')
    c.showPage()
header(c,6,'Review record','12 named checks before relying on supplied records','Printable review aid: mark open / held / reviewed / not applicable, with reference or reason.')
y=H-150
for m in modules:
    y=label(c,m[0]+'  '+m[1],y)
    for j,step in enumerate(m[-1],1):
        c.setLineWidth(1);c.setStrokeColor(HexColor(T));c.rect(43,y-4,9,9,stroke=1,fill=0)
        y=wrap(c,step,61,y,W-103,10,12)-2
        c.setStrokeColor(HexColor('#BFD5D1'));c.line(61,y-3,W-42,y-3);y-=13
c.showPage()
header(c,7,'Worked comparison','Four states worth keeping separate','Synthetic count checks: not a time-saving, capacity or conversion-rate benchmark.')
y=H-162
states=[('Matched count = 3','Grid row 6','[25,90), duration 30, pitch 15: starts 30/45/60. Count and independent claim agree.'),('Held mismatch, count = 0','Grid row 7','Duration 70 does not fit; old claim says 3. Arithmetic valid, ends blank, mismatch held.'),('Matched count = 0','Grid row 13','Same duration 70, count 0 independently recorded, endpoints literal NONE in claim. This is truthful no-fit, not missing.'),('Held malformed, count blank','Grid row 8','Pitch 0 invalid. No computed count, no earliest/latest. Not equivalent to a true zero.') ]
for a,b,d in states:
    c.setFillColor(HexColor(L));c.roundRect(42,y-89,W-84,87,7,fill=1,stroke=0)
    wrap(c,a,54,y-17,W-108,13,16,'Helvetica-Bold',T);wrap(c,b+' — '+d,54,y-41,W-108,10.5,14)
    y-=99
y=label(c,'Waitlist contrast',y);y=block(c,'Two recorded comparisons share equivalent slot facts in rows 6 and 7. Only explicit opt-in Yes plus supplied evidence makes row 6 a match for review. Row 7 is held for opt-in. No priority or action is inferred. The four-workflow bundle has 12 explicit review questions; the demo above has four synthetic grid state comparisons and two waitlist comparisons.',y)
c.showPage()
header(c,8,'Troubleshooting & proof','Resolve uncertainty rather than force a pass','No actual calendar, client data, messages, appointments or treatment advice.')
y=H-160
for a,b in [('Blank formulas','Only completely empty input rows are blank. Held malformed records withhold output; valid no-slot can display 0 plus blank endpoints; no eligible attendance denominator has blank rate. Read status to distinguish them.'),('Held record / evidence mismatch','Preserve recorded source facts. Review exact group, revision, alias, scope and unit, independent evidence and dates. Distinct literal IDs in 01–02 must not contain * ? ~; duplicates are held. Do not invent or edit evidence to force a match.'),('Chart differences','Modules 01–02 show quantities by three displayed group labels; update only those labels in Dashboard column B below BREAKDOWN if using new groups. Counts include all prepared rows. Modules 03–04 use fixed service categories. Empty quantity charts in blank resource sheets are intentional.'),('Date mismatch and finite limits','For 03–04, set Dashboard as-of and (attendance only) period start/end before input. UTC minutes are integers, never Excel fractional time or local device time. Cross-midnight or extra resource windows require separate review; do not omit facts to fit.'),('Verification scope','The two resource source workbooks passed 9 isolated native mutations/restorations, 3,822 formula-value comparisons. The exact repaired attendance and waitlist examples each passed a native missing-ID/restoration check. Four original dashboard previews are local renders. Blank editions are formula/cache/structure checked locally, not native re-imported. No certification of real records or time savings.')]:
    y=label(c,a,y);y=block(c,b,y)-4
c.showPage();c.save()
# Original cover
im=Image.new('RGB',(1600,1000),N);d=ImageDraw.Draw(im);font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(n,b=False):return ImageFont.truetype(bold if b else font,n)
d.rounded_rectangle((75,72,275,124),16,fill=A);d.text((94,82),'PEEDEEFF',font=ft(27,True),fill=N)
d.text((74,185),'SALON APPOINTMENT',font=ft(65,True),fill='white');d.text((75,265),'& RESOURCE',font=ft(79,True),fill='white');d.text((75,350),'REVIEW',font=ft(88,True),fill=A)
d.text((80,480),'Manual evidence checks, not a booking system.',font=ft(33),fill='#D5ECE7')
for j,(n,b) in enumerate([('04','Workflows'),('08','XLSX editions'),('12','Review checks')]):
    x=80+j*500;d.rounded_rectangle((x,610,x+440,850),25,fill=L);d.text((x+35,638),n,font=ft(104,True),fill=T);d.text((x+36,773),b,font=ft(31,True),fill=N)
d.text((82,920),'Editable XLSX  •  Worked examples  •  Illustrated guide  •  Silent tutorial',font=ft(28),fill='white')
im.save(B/'COVER.png')
