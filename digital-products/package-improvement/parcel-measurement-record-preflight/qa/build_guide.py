from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth
P=Path(__file__).resolve().parents[1];B=P/'buyer';G=B/'03-guide-and-review'
N='#122D3B';T='#087F78';A='#F3AC58';L='#E6F5F2';IN='#233849';M='#536E7B';W,H=612,792
modules=[
('01','Outer-axis grid volume audit','parcel-outer-axis-grid-volume-claim-audit','CORE  /  Keep raw and supplied-grid product claims separate','Three fictional positive whole outer axes in mm, each ≤10,000; supplied positive integer grid ≤1,000. Quantize each axis upward independently, then multiply. Not a carrier convention, packing recommendation or physical measurement method.',
 'Row 6 axes 101,203,299: raw product 101×203×299=6,130,397 mm³. Supplied grid 10 gives axes 110,210,300, product 6,930,000 mm³. Difference=799,603 mm³. Use integer ceil(axis/grid)×grid, not rounding the volume itself.',
 'G6:I6=101,203,299; J6=10; independent K6:M6=6130397,6930000,799603. Explicit observed group/revision/alias/mm and observation evidence required.',
 'S6=Volume claims matched; U6:Z6=110,210,300,6130397,6930000,799603. Row 7 claims raw product also as grid product, delta 0: held mismatch, computed values remain. Row 8 exact grid axes 100/200/300 => delta 0 legitimately. Row 11 grid 0 or row 12 unit mismatch holds blank.',
 ['Verify three supplied positive integer axes, stated mm and exact observed scope.','Check independently supplied grid and compute each axis quantization before product.','Compare raw, grid and delta claims; distinguish a true zero delta from held blank.']),
('02','Sorted snapshot axis delta audit','parcel-sorted-snapshot-axis-delta-audit','Compare rank-aligned triples and inclusive tolerance','Exactly two distinct fictional snapshot aliases and evidence, three positive integer axes ≤10,000 each, common explicit mm and scope/revision. Sort independently; pair equal ranks, absolute differences. Tolerance supplied explicitly, 0–10,000.',
 'Row 6 snapshot A [100,200,300], B [302,199,101]. Sorted A [100,200,300], B [101,199,302]. Differences [1,1,2], max 2. At tolerance 2, within-tolerance flag 1 (YES) by inclusive comparison.',
 'H6:J6=100,200,300; M6:O6=302,199,101; Q6=2. Claims R6:V6=1,1,2,2,YES. Distinct snapshot aliases G/L and evidence K/P; independent observation scope.',
 'AB6=Snapshot claims matched; AD6:AN6=100,200,300,101,199,302,1,1,2,2,1. Row 7 tolerance 1 with truthful NO is Held tolerance exceedance, flag 0. Row 8 uses unsorted comparison claims [202,1,199,202,NO]: held claim mismatch. Sorting diagnoses ranks only, not physical orientation or same-item proof.',
 ['Verify both distinct snapshot aliases/evidence and exact scope/unit.','Sort each triple independently; compare rank deltas and maximum.','Check inclusive tolerance and all independent claims; truthful exceedance remains held.']),
('03','Sorted-axis length and girth','parcel-sorted-axis-length-girth-audit','Compare a declared geometric definition, not a size limit','Three fictional positive integer axes in mm. Longest=max of three; girth defined here as 2×(sum−longest); combined=longest+girth. Tied longest values are arithmetically unambiguous. No carrier rule or eligibility decision.',
 'Row 6 axes 210,100,300. Longest 300, girth 2×(210+100)=620, combined 920. Row 8 [300,300,100] has tied longest 300 and girth 800, combined 1100.',
 'G6:I6=210,100,300; independent J6:L6=300,620,920. Supply matching observed scope/revision/alias/mm and evidence.',
 'R6=Axis claims matched; T6:V6=300,620,920. Row 7 claims 210,800,1010 using first axis as longest: held mismatch, computed values unchanged. Row 11 axis 0 or row 12 stale observed revision yields blank diagnostics. No actual carrier dimension limit inferred.',
 ['Check all three positive integer axes and exact scope/unit.','Use max axis and the declared girth definition; ties allowed.','Compare longest, girth and combined claims independently.']),
('04','Volume interval threshold review','parcel-volume-interval-threshold-audit','Classify inclusive volume bounds against a supplied threshold','Three inclusive positive integer axis intervals, lower≤upper, each ≤10,000 mm. Compute endpoint products and compare to an explicit positive abstract threshold in mm³. No actual price, carrier limit or eligibility conclusion.',
 'Row 6 intervals [10,12],[20,22],[30,32]. Minimum 10×20×30=6000, maximum 12×22×32=8448. Threshold 7000 => STRADDLES. BELOW only if max < threshold; AT_OR_ABOVE if min ≥ threshold; otherwise STRADDLES.',
 'G6:L6=10,12,20,22,30,32; M6=7000; claims N6:P6=6000,8448,STRADDLES. Independent observed scope/version/mm and evidence.',
 'V6=Interval claims matched; X6:AA6=6000,8448,7000,STRADDLES. Row 7 claims BELOW incorrectly; held mismatch. Row 8 threshold 8449 => BELOW. Row 9 threshold 6000 equals min => AT_OR_ABOVE. Row 10 threshold 8448 equals max with min lower => STRADDLES. Reversed bounds hold blank.',
 ['Confirm positive lower and upper bounds, lower≤upper, and explicit threshold.','Multiply lower and upper endpoint triples independently.','Verify class including equality boundaries and all recorded claims.'])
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
    c.setFillColor(HexColor(M));c.setFont('Helvetica',9);c.drawString(42,25,'PEEDEEFF  /  PARCEL MEASUREMENT RECORD PREFLIGHT');c.drawRightString(W-42,25,f'{n:02d}')
def label(c,txt,y):return wrap(c,txt,42,y,W-84,11,14,'Helvetica-Bold',T)-4
def block(c,txt,y):return wrap(c,txt,42,y,W-84,10.5,14.5)
c=canvas.Canvas(str(G/'START-HERE-Guide.pdf'),pagesize=(W,H));c.setAuthor('Peedeefff');c.setTitle('Parcel Measurement Record Preflight — Start Here')
header(c,1,'Quick start','Parcel Measurement Record Preflight','Four bounded numerical record checks, blank + fictional worked-example editions')
y=H-164;y=label(c,'Purpose',y);y=block(c,'Compare independently supplied symbolic dimension records without accessing any actual parcel, carrier, label, packing, rate, customs, fee, shipment, dispute or personal data. These are integer arithmetic and metadata review checks. A matching claim is not physical measurement accuracy, size eligibility, cost or operational authority.',y)
for a,b in [('01 | Learn','Open one fictional worked-example workbook in a disposable copy. Read Start Here; use the marked positive and held counterexamples.'),('02 | Review','Select the appropriate module. Enter explicit supplied integer axes, separate independent claims, exact scope/version/unit and source evidence aliases.'),('03 | Document','Use the 12 printable questions in the guide. Investigate valid mismatches and malformed held rows; preserve independent source evidence.')]:
    c.setFillColor(HexColor(L));c.roundRect(42,y-49,W-84,46,6,fill=1,stroke=0);wrap(c,a,54,y-16,115,10.5,14,'Helvetica-Bold',T);wrap(c,b,169,y-15,W-221,9.8,12);y-=58
y=label(c,'Open and preserve formulas',y);y=block(c,'Excel: open XLSX with automatic calculation. Google Sheets: upload a private copy and Open with Google Sheets; verify formulas, validation and charts. White Tracker cells manual input, seafoam calculated. 200 prepared rows (6–205) per module. Preserve formula and dashboard bounds.',y)
y=label(c,'Units and aliases',y);block(c,'Supply mm for axes and mm³ for volume claims. No cm/m conversion or weight/rate factor. Use literal symbolic aliases, exact observed scope/version and independent evidence. Avoid wildcard characters * ? ~ as a manual input discipline; the selected sources escape matching criteria but do not universally reject all such aliases. Duplicate evidence/keys are held where checked. No actual document proof.',y);c.showPage()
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
header(c,6,'Review record','12 named checks for recorded dimensions','Printable review aid: mark open / held / reviewed / not applicable with independent reference or reason.')
y=H-150
for m in modules:
    y=label(c,m[0]+'  '+m[1],y)
    for j,step in enumerate(m[-1],1):
        c.setLineWidth(1);c.setStrokeColor(HexColor(T));c.rect(43,y-4,9,9,stroke=1,fill=0)
        y=wrap(c,step,61,y,W-103,10,12)-2;c.setStrokeColor(HexColor('#BFD5D1'));c.line(61,y-3,W-42,y-3);y-=13
c.showPage()
header(c,7,'Core worked comparison','The same record can produce two products','Four distinct synthetic grid outcomes; no recommended grid or carrier rule.')
y=H-160
states=[('Matched raw and grid claims','Actual row 6','101/203/299 with grid10: raw 6,130,397; axes 110/210/300; grid 6,930,000; delta 799,603.'),('Held mismatch, arithmetic remains','Actual row 7','Raw claim is correct but grid claim equals raw and delta claim 0. Calculated grid and delta remain 6,930,000 / 799,603.'),('Matched explicit zero difference','Actual row 8','Axes 100/200/300, grid10 already exact. Raw and grid products both 6,000,000, delta 0. This is a real numeric equality in the fictional record.'),('Held malformed, outputs blank','Actual rows 10–12','Missing record ID, grid0 or observed unit mismatch. Results withheld, not zero. No measurement or operational clearance.')]
for a,b,d in states:
    c.setFillColor(HexColor(L));c.roundRect(42,y-94,W-84,92,7,fill=1,stroke=0)
    wrap(c,a,54,y-17,W-108,13,16,'Helvetica-Bold',T);wrap(c,b+' — '+d,54,y-40,W-108,10.5,14);y-=102
y=label(c,'Second contrast: inclusive tolerance',y);block(c,'Snapshot maximum sorted delta 2 matches tolerance 2 but truthfully exceeds tolerance 1. Compare all claims and hold mismatch. These exact examples and 12 review questions are reproducible checks, not demonstrated time or cost savings.',y);c.showPage()
header(c,8,'Troubleshooting & proof','Keep record arithmetic separate from decisions','No actual parcel, carrier, rates, eligibility, packing, customs, labels, dispute or payment.')
y=H-160
for a,b in [('Blank or zero','Completely empty rows return blank. Missing/malformed facts withhold outputs. Valid mismatch can retain diagnostic arithmetic. Explicit zero delta or exact equality is different from an unknown input.'),('Literal and scope checks','Use complete literal symbolic scope/version/unit and manually reviewed evidence aliases, with distinct snapshot IDs/evidence. Avoid wildcard characters; selected formulas escape matching criteria but do not universally reject wildcard-bearing identifiers. Do not change independent evidence to force a match.'),('Dashboard charts','Top counts summarize known required and held rows. Quantity charts contain comparable diagnostic outputs even for valid mismatch; they are not carrier measurements or eligibility totals. Only three displayed group labels are charted; update those labels in Dashboard column B below BREAKDOWN. Do not mix units.'),('Bounded scope','Three positive integer axes, two snapshots, one explicit grid or threshold per record. No actual carrier-specific rounding, dimensional weight, postage, packing or physical measurement rule inferred. Do not omit additional source facts to fit a bounded row.'),('Verification scope','Four exact B38 example sources passed 15 native Google Sheets edits/restores and 6,457 full formula comparisons; girth source separately 1,014 LibreOffice recalculations. Blank derivatives preserve 6,457 formula texts and blank/zero caches; native re-import not claimed here. Original local preview images examined; native visuals unverified. Independent sample result/status checks included.')]:
    y=label(c,a,y);y=block(c,b,y)-4
c.showPage();c.save()
im=Image.new('RGB',(1600,1000),N);d=ImageDraw.Draw(im);font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(n,b=False):return ImageFont.truetype(bold if b else font,n)
d.rounded_rectangle((75,72,275,124),16,fill=A);d.text((94,82),'PEEDEEFF',font=ft(27,True),fill=N)
d.text((74,185),'PARCEL MEASUREMENT',font=ft(75,True),fill='white');d.text((75,285),'RECORD PREFLIGHT',font=ft(80,True),fill=A)
d.text((80,480),'Integer record checks, not carrier rules.',font=ft(33),fill='#D5ECE7')
for j,(n,b) in enumerate([('04','Workflows'),('08','XLSX editions'),('12','Review checks')]):
    x=80+j*500;d.rounded_rectangle((x,610,x+440,850),25,fill=L);d.text((x+35,638),n,font=ft(104,True),fill=T);d.text((x+36,773),b,font=ft(31,True),fill=N)
d.text((82,920),'Editable XLSX  •  Worked examples  •  Illustrated guide  •  Silent tutorial',font=ft(28),fill='white')
im.save(B/'COVER.png')
