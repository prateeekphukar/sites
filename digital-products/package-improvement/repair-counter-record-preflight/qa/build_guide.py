from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth
P=Path(__file__).resolve().parents[1];B=P/'buyer';G=B/'03-guide-and-review'
N='#122D3B';T='#087F78';A='#F3AC58';L='#E6F5F2';IN='#233849';M='#536E7B';W,H=612,792
modules=[
('01','Accessory custody partition','repair-accessory-custody-partition-audit','CORE  /  Check each symbolic accessory rather than netting','Exactly three distinct fictional accessory aliases. Independent intake, return, retention record identities/evidence for each. Whole nonnegative counts; retained positive requires DOCUMENTED, zero requires NONE. Exact observed common scope/revision/unit.',
 'Row 6 items: intake [3,2,4], returned [1,2,1], documented retained [1,0,0]. Outstanding [1,0,3], excess [0,0,0] => total outstanding 4, excess 0. This is a recorded partition, not custody clearance.',
 'I6/L6/P6 = 3/1/1; T6/W6/AA6 = 2/2/0; AE6/AH6/AL6 = 4/1/0. Retention states O6/Z6/AK6 = DOCUMENTED/NONE/NONE. Supply distinct record and evidence aliases.',
 'AS6=Custody partition recorded; AU6:BB6=1,0,3,0,0,0,4,0. Row 7 intake [3,2,4], return [4,0,4], retained zeros: outstanding [0,2,0], excess [1,0,0]. Held per-accessory excess. Pooled net is 1 but outstanding 2 and excess 1 must stay separate. Blank/wildcard IDs held blank.',
 ['Confirm three distinct symbolic accessory aliases and common scope/unit.','Enter distinct intake, return and documented retention evidence for each item.','Inspect each outstanding and excess count; never offset one alias against another.']),
('02','Two receipt hold/release closure','repair-two-receipt-hold-release-closure','Review the hold belonging to its own receipt','One fictional order and cancellation count, exactly two independent receipt records; each gross=accepted+held+rejected. Each separately recorded release ≤ its own held count. No physical receipt or release performed.',
 'Row 6 order 20, cancel 2. Receipt 1 gross 8=4+3+1, release 2. Receipt 2 gross 6=2+3+1, release 1. Gross 14, outstanding 4, accepted+released 9, held remains 3, rejected 2. Per-receipt held remainder 1 and 2.',
 'G6/J6=20/2; N6:Q6=8,4,3,1; T6=2; W6:Z6=6,2,3,1; AC6=1. Distinct receipt, release, order/cancel evidence.',
 'AJ6=Receipt closure recorded; AL6:AR6=14,4,9,3,2,1,2. Row 7 receipt 1 release 4 exceeds own hold 3: all closure outputs blank. Native synthetic T7 4→3 yields [14,4,10,2,2,0,2]; restore original. Row 11 receipt partition mismatch and row 12 over-recorded order are held blank.',
 ['Verify explicit order/cancellation and both gross partitions with evidence.','Check each release against its own held count; do not pool holds.','Review accepted/released, held remaining, rejected and outstanding separately.']),
('03','Two-ticket reservation closure','repair-two-ticket-reservation-release-closure','Keep opening, issue, release and remaining reservation separate','One fictional opening count, exactly two distinct ticket records, their separately evidenced issues and releases. Reserve sum ≤ opening and issue+release ≤ own reserve. Counts are supplied abstract values, not actual stock.',
 'Row 6 opening 20. Ticket 1 reserve 8, issue 3, release 2 -> held 3. Ticket 2 reserve 6, issue 4, release 1 -> held 1. On-hand after issues=20−3−4=13; held 4; unreserved=13−4=9.',
 'G6=20, K6/N6/Q6=8/3/2; S6/V6/Y6=6/4/1. Distinct ticket, reserve, issue and release evidence.',
 'AG6=Reservation closure recorded; AI6:AM6=13,3,1,4,9. Row 7 ticket 1 issue 7+release 2 exceeds reserve 8: all results blank. Native synthetic N7 7→6 yields [14,0,6,6,8] and restores. Row 11 reserves exceed opening; row 12 missing count held. Explicit zero row 9 differs from missing.',
 ['Confirm opening record and two distinct reserves/evidence.','Check combined reserves vs opening and each issue+release vs own reserve.','Separate on-hand, held and unreserved; never infer actual stock availability.']),
('04','Replacement alias lineage audit','repair-replacement-serial-alias-lineage-audit','Review two metadata links and terminal observation','Exactly three distinct fictional aliases (not real serials), independently evidenced two predecessor→successor link records and observed terminal alias; common exact scope/version/unit. Metadata alignment only, not device identity proof.',
 'Row 6 declared L1OLD→L1MID→L1NEW. Link 1 matches original/middle; link 2 matches middle/final; observed terminal L1NEW. Alignment flags 1,1,1 and aligned link count 2. No physical replacement inferred.',
 'G6:I6 declared aliases; K6:L6 link 1, O6:P6 link 2, S6 terminal. Link record IDs J6/N6 and terminal ID R6 plus separate evidence; exact common scope.',
 'Z6=Lineage matched; AB6:AE6=1,1,1,2. Row 7 second link predecessor L2OLD instead of L2MID => [1,0,1,1], Held lineage link mismatch. Row 8 terminal L3MID instead of L3NEW => [1,1,0,2], Held terminal mismatch. Reused declared aliases or stale observed revision withhold diagnostic results.',
 ['Confirm three distinct fictional aliases, not real serial or identifier details.','Compare independent link identities/evidence and declared predecessor/successor sequence.','Check terminal observation against final alias and exact record scope; hold mismatch.'])
]
def wrap(c,txt,x,y,width,sz=10.5,lead=15,font='Helvetica',color=IN):
    c.setFont(font,sz);c.setFillColor(HexColor(color))
    for para in txt.split('\n'):
        line=''
        for word in para.split():
            v=(line+' '+word).strip()
            if stringWidth(v,font,sz)>width and line:c.drawString(x,y,line);y-=lead;line=word
            else:line=v
        if line:c.drawString(x,y,line);y-=lead
        y-=3
    return y
def header(c,n,kicker,title,sub):
    c.setFillColor(HexColor(N));c.rect(0,H-133,W,133,fill=1,stroke=0)
    c.setFillColor(HexColor(A));c.rect(42,H-38,38,6,fill=1,stroke=0)
    c.setFont('Helvetica-Bold',10);c.setFillColor(HexColor('#FFFFFF'));c.drawString(90,H-37,kicker.upper())
    wrap(c,title,42,H-72,W-84,21,25,'Helvetica-Bold','#FFFFFF');wrap(c,sub,42,H-115,W-84,9.5,12,'Helvetica','#DDEEEA')
    c.setFillColor(HexColor(M));c.setFont('Helvetica',9);c.drawString(42,25,'PEEDEEFF  /  REPAIR COUNTER RECORD PREFLIGHT');c.drawRightString(W-42,25,f'{n:02d}')
def label(c,txt,y):return wrap(c,txt,42,y,W-84,11,14,'Helvetica-Bold',T)-4
def block(c,txt,y):return wrap(c,txt,42,y,W-84,10.5,14.5)
c=canvas.Canvas(str(G/'START-HERE-Guide.pdf'),pagesize=(W,H));c.setAuthor('Peedeefff');c.setTitle('Repair Counter Record Preflight — Start Here')
header(c,1,'Quick start','Repair Counter Record Preflight','Four bounded record comparisons, blank and fictional worked-example workbook editions')
y=H-164;y=label(c,'Purpose',y);y=block(c,'Review supplied record arithmetic and symbolic metadata without connecting any customer, device, stock, repair, warranty or payment system. Identify per-item or per-record discrepancies instead of assuming a pooled total is sufficient. A matched review state is not physical proof, approval or authorization.',y)
for a,b in [('01 | Learn','Open one worked-example workbook in a disposable copy. Read Start Here; practice with fictional numbers and aliases.'),('02 | Review','Choose the one applicable module. Enter the complete explicitly supplied facts and separate record/evidence references. No real serials or personal details.'),('03 | Document','Use the 12 printable review questions. Keep held records visible and resolve evidence discrepancies before any separate authorized human process.')]:
    c.setFillColor(HexColor(L));c.roundRect(42,y-49,W-84,46,6,fill=1,stroke=0);wrap(c,a,54,y-16,115,10.5,14,'Helvetica-Bold',T);wrap(c,b,169,y-15,W-221,9.8,12);y-=58
y=label(c,'Open and preserve formulas',y);y=block(c,'Excel: open XLSX with automatic calculation. Google Sheets: upload a private copy and open with Google Sheets; verify the formula and chart display. White Tracker cells are inputs; seafoam formulas are calculated. Each module has 200 prepared rows (6–205). Keep formulas, validation, chart references and range bounds together.',y)
y=label(c,'Literal aliases and independent evidence',y);block(c,'Use exact declared scope/revision/unit and unique literal record IDs and evidence aliases. Do not use * ? ~ in these identifiers. Duplicate record/evidence IDs may hold multiple rows; missing inputs are not zero. Evidence aliases are references, not actual documents or proof. No real serials, customer details, account connections or cross-module synchronization.',y);c.showPage()
for i,m in enumerate(modules,2):
    no,name,slug,goal,scope,example,cells,result,steps=m
    header(c,i,'Module '+no,name,goal);y=H-159
    y=label(c,'Scope and record grain',y);y=block(c,scope,y)
    y=label(c,'Actual example workbook',y);y=block(c,example,y)
    y=label(c,'Find these input cells',y);y=block(c,cells,y)
    y=label(c,'Read the calculation and negative case',y);y=block(c,result,y)
    y=label(c,'Three review checks',y)
    for j,step in enumerate(steps,1):y=block(c,f'{j}. {step}',y)
    im=Image.open(B/'04-preview'/(slug+'.png'));iw,ih=im.size;fac=min((W-84)/iw,max(48,y-57)/ih)
    c.drawImage(ImageReader(im),42,y-ih*fac,width=iw*fac,height=ih*fac,mask='auto');c.showPage()
header(c,6,'Review record','12 named checks for counter records','Printable review aid: mark open / held / reviewed / not applicable with independent reference or reason.')
y=H-150
for m in modules:
    y=label(c,m[0]+'  '+m[1],y)
    for j,step in enumerate(m[-1],1):
        c.setLineWidth(1);c.setStrokeColor(HexColor(T));c.rect(43,y-4,9,9,stroke=1,fill=0)
        y=wrap(c,step,61,y,W-103,10,12)-2;c.setStrokeColor(HexColor('#BFD5D1'));c.line(61,y-3,W-42,y-3);y-=13
c.showPage()
header(c,7,'Core worked comparison','Pooled net is not per-item closure','Distinct symbolic aliases, separate independent records. No physical custody inference.')
y=H-160
states=[('Recorded partition, outstanding 4','Actual row 6','Intake [3,2,4], return [1,2,1], retention [1,0,0]. Outstanding [1,0,3], excess [0,0,0].'),('Held excess, outstanding 2','Actual row 7','Intake [3,2,4], return [4,0,4], all retained 0. Outstanding [0,2,0], excess [1,0,0]. Pooled net 1 masks two separate discrepancy quantities.'),('Pooled net 0 still not closed','Practice prediction only','If fictional row 7 second return W7 0→1, sums intake=9 and returns=9. Independently calculated outstanding [0,1,0], excess [1,0,0]; zero pooled net would not resolve per-item excess. This counterfactual is not a new native test.'),('Held malformed, results blank','Actual rows 9–12','Missing admin ID, contradictory retention state, repeated accessory alias or wildcard identifier. These are not zero outstanding and not clearance.')]
for a,b,d in states:
    c.setFillColor(HexColor(L));c.roundRect(42,y-96,W-84,94,7,fill=1,stroke=0)
    wrap(c,a,54,y-17,W-108,13,16,'Helvetica-Bold',T);wrap(c,b+' — '+d,54,y-40,W-108,10.5,14)
    y-=104
y=label(c,'Compare, never act',y);block(c,'The receipt and reservation examples separately hold over-release or issue/return inconsistencies; lineage examples expose exact link or terminal mismatches. The 12 review questions and concrete synthetic comparisons are repeatable checks, not a measured productivity benefit.',y);c.showPage()
header(c,8,'Troubleshooting & proof','Resolve holds before relying on a record','No real devices, serials, customer records, hardware operations, warranty or payments.')
y=H-160
for a,b in [('Blank or zero','Only completely empty rows are blank. Malformed populated records withhold arithmetic; valid excess or valid link mismatch can retain diagnostics. Explicit zero is not missing and not proof of closure.'),('Duplicate identity or evidence','Use distinct literal record ID/evidence aliases across all prepared records and exact observed scope/revision/unit. No wildcard identifiers. Investigate repeated, stale or missing evidence; do not make up an alias to pass.'),('Dashboard interpretation','Top counts include known required keys and held input; quantities by three displayed group labels include comparable arithmetic even if excess/link mismatch held. Change only group-label cells below BREAKDOWN in Dashboard column B to exact group names; other formulas and charts preserved. No numeric points in empty blank-edition quantity charts.'),('Bounded layout','Three accessory aliases, two receipts, two reservation tickets or two lineage links and terminal observation only. Do not omit other events to fit or use this as operational CRM/stock system. No compatibility, repair, diagnosis, warranty, legal or payment advice.'),('Verification scope','Selected four exact B42 example XLSX passed 15 native Google Sheets edits/restorations; 8,055 full native formula-value comparisons. Separate blank editions preserve 8,055 formula texts and initial blank/zero caches; local structure/validation/chart checks only, no native re-import claim here. Original dashboard previews locally examined; native visual appearance unverified.')]:
    y=label(c,a,y);y=block(c,b,y)-4
c.showPage();c.save()
im=Image.new('RGB',(1600,1000),N);d=ImageDraw.Draw(im);font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(n,b=False):return ImageFont.truetype(bold if b else font,n)
d.rounded_rectangle((75,72,275,124),16,fill=A);d.text((94,82),'PEEDEEFF',font=ft(27,True),fill=N)
d.text((74,185),'REPAIR COUNTER',font=ft(86,True),fill='white');d.text((75,285),'RECORD PREFLIGHT',font=ft(80,True),fill=A)
d.text((80,480),'Independent evidence checks, not an operational CRM.',font=ft(32),fill='#D5ECE7')
for j,(n,b) in enumerate([('04','Workflows'),('08','XLSX editions'),('12','Review checks')]):
    x=80+j*500;d.rounded_rectangle((x,610,x+440,850),25,fill=L);d.text((x+35,638),n,font=ft(104,True),fill=T);d.text((x+36,773),b,font=ft(31,True),fill=N)
d.text((82,920),'Editable XLSX  •  Worked examples  •  Illustrated guide  •  Silent tutorial',font=ft(28),fill='white')
im.save(B/'COVER.png')
