from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth
P=Path(__file__).resolve().parents[1];B=P/'buyer';G=B/'03-guide-and-review'
N='#122D3B';T='#087F78';A='#F3AC58';L='#E6F5F2';IN='#233849';M='#536E7B';W,H=612,792
drop_checks=['Confirm four integer label components and exact declared symbolic label scope/evidence.','Verify fixed nominal 30, exact rational 30000/1001 and DF convention only.','Reject non-tenth-minute boundary labels 00 and 01; distinguish invalid blank from zero.','Recompute nominal label count and skipped label count independently.','Compare zero-based exact label index and all independently supplied claims.','Review literal unique record/evidence IDs and observed scope; hold stale/missing/duplicate.']
segment_checks=['Confirm exact source and target rational rate numerator/denominator and evidence.','Enter exactly three independently evidenced whole nonnegative counts, not actual media.','Use exact quotient and remainder; add one iff 2×remainder ≥ denominator.','Sum the three rounded counts and separately round the aggregate count once.','Compare each converted claim, both totals and signed difference (may be negative).','Hold missing/bad rate, stale/duplicate/wildcard record or claim mismatch; explicit zero valid.']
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
    c.setFillColor(HexColor(M));c.setFont('Helvetica',9);c.drawString(42,25,'PEEDEEFF  /  TIMECODE RECORD PREFLIGHT');c.drawRightString(W-42,25,f'{n:02d}')
def label(c,txt,y):return wrap(c,txt,42,y,W-84,11,14,'Helvetica-Bold',T)-4
def block(c,txt,y):return wrap(c,txt,42,y,W-84,10.5,14.5)
def page(c,n,kicker,title,sub,sections,img=None):
    header(c,n,kicker,title,sub);y=H-159
    for a,b in sections:y=label(c,a,y);y=block(c,b,y)-3
    if img:
        im=Image.open(img);iw,ih=im.size;fac=min((W-84)/iw,max(48,y-57)/ih)
        c.drawImage(ImageReader(im),42,y-ih*fac,width=iw*fac,height=ih*fac,mask='auto')
    c.showPage()
c=canvas.Canvas(str(G/'START-HERE-Guide.pdf'),pagesize=(W,H));c.setAuthor('Peedeefff');c.setTitle('Timecode Record Preflight — Start Here')
header(c,1,'Quick start','Timecode Record Preflight','Two independent bounded symbolic arithmetic workbooks, blank + fictional examples')
y=H-164;y=label(c,'Purpose',y);y=block(c,'Compare supplied numerical label and rational count claims without loading any actual media, audio, music, footage, files, footage timeline, content or editing application. This is an integer-record review, not a media production tool, standard certification, timing guarantee, encoding or synchronization workflow.',y)
for a,b in [('01 | Learn','Open a disposable worked-example file. Inspect the hypothetical label or counts and explicit held cases.'),('02 | Review','Select the relevant module. Enter complete independent inputs, claims and literal evidence aliases, with exact observed scope/revision/unit.'),('03 | Document','Use the 12 printable questions. Keep malformed holds and valid claim mismatches visible; a numeric match is not production or synchronization proof.')]:
    c.setFillColor(HexColor(L));c.roundRect(42,y-49,W-84,46,6,fill=1,stroke=0);wrap(c,a,54,y-16,115,10.5,14,'Helvetica-Bold',T);wrap(c,b,169,y-15,W-221,9.8,12);y-=58
y=label(c,'Open and preserve formulas',y);y=block(c,'Excel: open XLSX with automatic calculation. Google Sheets: upload private copy, Open with Google Sheets, inspect formulas/validation and chart. White Tracker fields are input; seafoam columns are calculated. 200 prepared rows (6–205) per workbook; start from the blank edition.',y)
y=label(c,'Literal record/evidence references',y);block(c,'Each parent/group and each rate/label/segment/claim record has an independent ID and evidence alias, plus observed scope/revision/unit reference. Use symbolic text, not actual media filenames or private data. Missing, nontext, wildcard (* ? ~), repeated identities/evidence or scope mismatch must be reviewed. No external reference is fetched.',y);c.showPage()
page(c,2,'Module 01','Fixed drop-label index audit','Abstract fixed nominal 30, actual rational 30000/1001, DF label convention only',[
('Declared bounded inputs','Four integer components hour0–23, minute/second0–59, frame-label0–29. This source supports only the declared nominal30 and rational30000/1001 DF convention; no other rates, negative labels or rollover. At second0 of a non-tenth minute, frame labels 00 and 01 are invalid. These are skipped label numbers, NOT skipped video frames.'),
('Actual source row 6','I6:L6 = 0,10,0,0 (symbolic 00:10:00;00); O6:R6 = 30,30000,1001,DF. Computation: total minutes T=60h+m=10. Nominal N=(3600h+60m+s)×30+f=18000. Skipped label count = 2×(T−floor(T/10))=18. Zero-based index 18000−18=17982.'),
('Independent claim and evidence fields','U6:W6 independent nominal/skipped/index claims =18000,18,17982. Label ID/evidence G/H; rate ID/evidence M/N; claim ID/evidence S/T. Observed group/version/alias/unit X:AA, observation evidence AB. AC6 Drop label index matched; AD6 marker1; AE6:AG6 calculated 18000,18,17982.'),
('Read dashboard correctly','Eight known required keys, two matches, one valid mismatch, five other held, six held input rows. Quantity chart compares supplied comparable nominal counts vs exact index values by displayed group, not actual elapsed time, media count or timeline.')],B/'04-preview'/'timecode-2997-drop-label-index-audit.png')
header(c,3,'Module 01  /  negative cases','Tenth-minute and skipped-label cases','Compare the symbolic input structure before evaluating its integer claims.')
y=H-159
for a,b in [('Row 7: valid arithmetic mismatch','Same label 00:10:00;00; independent index claim 18000 mistakenly equals nominal count. Actual source calculation remains 17982; Held label index claim mismatch. Preserve separate claims and calculated values.'),('Row 8: invalid skipped label','00:01:00;00 is invalid because seconds0, minute1 not a multiple of ten, frame label0. All calculation outputs blank, not zero index. ;01 would also be invalid (independently checked Python boundary, not a new native test).'),('Row 13: valid first minute label','00:01:00;02 → nominal1802, skipped2, index1800. It is matched; the first allowed label is not evidence of frame dropping. At tenth-minute boundary ;00 and ;01 are valid in this abstract convention.'),('Rows 9–12: hold independent facts','Missing parent record ID, observed stale revision, repeated child record ID or wildcard identifier. The known required marker stays visible where logical key is known; no arithmetic on malformed records. Independent identity and evidence gates shown AH/AI.'),('Practice in a disposable copy','Historical exact native L6 0→1 at minute10 yielded nominal18001/skip18/index17983, held mismatch against original claims; restore. J6 10→1 with frame0 held invalid structure blank; restore. These are symbolic QA cases only, not actual timeline operations.')]:
    y=label(c,a,y);y=block(c,b,y)-4
c.showPage()
page(c,4,'Module 02','Three-segment exact rounding drift','Two exact rational rates and exactly three independently recorded abstract nonnegative counts',[
('Declared inputs','Source rate numerator/denominator and target rate numerator/denominator each positive, numerators ≤60000 and denominators ≤1001. Exactly three source counts 0–1,000,000. Use integer rational arithmetic, not a rounded decimal fps value. Independent IDs/evidence for each source/target rate, segment and claim, plus exact observed scope.'),
('Actual source row 6','I6:J6 source24/1; M6:N6 target30/1; Q6/T6/W6 source counts 2/2/2. D=source numerator×target denominator=24. For each count F, numerator N=F×source denominator×target numerator=60. Quotient2, remainder12; 2×12≥24, so nearest half-up adds one: each rounded count3.'),
('Compare two distinct operations','Per-segment rounded sum=3+3+3=9. Aggregate source total6 ⇒ numerator180, quotient7, remainder12, half-up8. Signed difference individual sum minus rounded aggregate =9−8=+1. Independent claims Z6:AE6=3,3,3,9,8,1. AK6 Rounding drift claim matched; AM6:AR6 calculated same vector.'),
('Dashboard','Eight known required keys, two matches, one valid mismatch, five other held, six held inputs. Quantity chart compares per-segment sum and single aggregate rounded count for comparable supplied groups. It is not elapsed duration, media retiming advice or production output.')],B/'04-preview'/'timecode-three-segment-rational-rounding-drift-audit.png')
header(c,5,'Module 02  /  negative cases','Keep rounding boundary effects explicit','Separate per-segment and aggregate claims, signed difference and malformed holds.')
y=H-159
for a,b in [('Row 7: independent aggregate claim mismatch','Same 24/1→30/1 and 2+2+2 counts; claims aggregate9 instead of8, while claimed sum9 and delta1. Calculated 3,3,3,9,8,+1 stays visible. Held rounding drift mismatch, not a new rounding policy.'),('Row 8: zero rate invalid','Source numerator0 violates positive rational rate. Held invalid typed input; calculated values blank. A required rate or count left missing is not a zero. Row13 explicit three source counts0 with valid rates and claims0 instead gives all calculated zeros, matched.'),('Signed negative drift is possible','Historical native M6 target numerator30→26: each numerator52/24 gives quotient2 remainder4 →2 each, sum6; aggregate156/24 quotient6 remainder12 →7. Signed drift6−7=−1. Original claims now mismatch. Restore the original value after practice.'),('Rows 9–12: metadata gates','Missing parent, stale observation revision, repeated nested identity or wildcard ID hold blank. Source, target, each segment, claim and observation have distinct evidence anchors. Historical native H7 duplicate evidence from row6 held both affected rows, restored. No content inferred.')]:
    y=label(c,a,y);y=block(c,b,y)-4
c.showPage()
header(c,6,'Review record','12 named timecode record checks','Printable review aid: mark open / held / reviewed / not applicable with independent reference or reason.')
y=H-150
for h,steps in [('01 Fixed DF label index',drop_checks),('02 Three-segment rational rounding drift',segment_checks)]:
    y=label(c,h,y)
    for step in steps:
        c.setLineWidth(1);c.setStrokeColor(HexColor(T));c.rect(43,y-4,9,9,stroke=1,fill=0)
        y=wrap(c,step,61,y,W-103,9.8,12)-2;c.setStrokeColor(HexColor('#BFD5D1'));c.line(61,y-3,W-42,y-3);y-=11
c.showPage()
header(c,7,'Worked contrast','Valid zero is not missing evidence','Four exact source cases, plus independently computed boundary predictions.')
y=H-159
states=[('Valid tenth-minute label','DF example row6','00:10:00;00 → nominal18000, skipped18, index17982. Row13 ;02 at minute1 →1800 index.'),('Invalid label has no index','DF example row8','00:01:00;00 invalid, calculated outputs blank. Independent Python also checks ;01 invalid, origin 00:00:00;00 index0.'),('Half-up at an exact tie','Segment row6','Per-count 2.5→3, sum9; aggregate7.5→8; signed difference+1. Row7 claim aggregate9 held.'),('True zero and signed drift','Segment row13 / practice','All three supplied counts0 => matched all zeros. Independent 24→26 rational check gives 6 vs7, delta−1 (also historical native scenario).')]
for a,b,txt in states:
    c.setFillColor(HexColor(L));c.roundRect(42,y-92,W-84,90,7,fill=1,stroke=0)
    wrap(c,a,54,y-17,W-108,13,16,'Helvetica-Bold',T);wrap(c,b+' — '+txt,54,y-40,W-108,10.5,14);y-=101
y=label(c,'One review, no production inference',y);block(c,'Keep declared units, exact rational rates, independent claims and held records separate. This kit records symbolic numerical evidence, not standard compliance, actual media timing, retiming or audio/video sync. Twelve review questions are countable, not measured time savings.',y);c.showPage()
page(c,8,'Troubleshooting & proof','Review recorded facts, not media output','No actual media, music/audio/video, file editing, synchronization, encoding or standard certification.',[
('Blank and literal gates','Completely empty rows stay blank. Malformed record IDs/evidence, stale scope/version/unit, invalid label/rate or missing facts hold calculated outputs blank. Valid claim mismatch retains numerical diagnostics; only explicit valid zero is zero.'),
('Independent IDs/evidence','Distinct parent and nested record IDs, distinct evidence aliases globally within workbook, text only and no * ? ~; duplicate checks conservative case-insensitive. Keep exact observed scope, version and unit. Manual evidence references do not prove source truth.'),
('Dashboard and bounded quantities','Top metrics include known distinct required, comparable matches and held rows. Derived quantity chart uses supplied comparable outputs including valid mismatch, grouped only by displayed labels. Update displayed group names in column B below BREAKDOWN if needed, preserve formulas. Do not infer actual frames or duration.'),
('Verification scope','Two exact original B45 sources had 9 restored native mutations and 3,422 full native formula-value comparisons; segment separately 2,011 Calc comparisons. Original direct dashboard renders examined, native visuals unverified. Blank derivatives locally preserve 3,422 formula texts and blank/zero cache/validation/chart source ranges; native blank runtime not claimed here.'),
('Independent exact-integer proof','16 actual cached example rows and 158 gate/status/marker/formula/KPI/chart comparisons, including held, true zero, exact label and half-up conditions. Seven additional Python boundary predictions (incl last 23:59:59;29) are documented separately, not new runtime tests. No actual media, standard certification or guaranteed outcome.')])
c.save()
im=Image.new('RGB',(1600,1000),N);d=ImageDraw.Draw(im);font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(n,b=False):return ImageFont.truetype(bold if b else font,n)
d.rounded_rectangle((75,72,275,124),16,fill=A);d.text((94,82),'PEEDEEFF',font=ft(27,True),fill=N)
d.text((74,195),'TIMECODE RECORD',font=ft(84,True),fill='white');d.text((75,315),'PREFLIGHT',font=ft(105,True),fill=A)
d.text((80,480),'Exact label and rational count checks, not media editing.',font=ft(32),fill='#D5ECE7')
for j,(n,b) in enumerate([('02','Workflows'),('04','XLSX editions'),('12','Review checks')]):
    x=80+j*500;d.rounded_rectangle((x,610,x+440,850),25,fill=L);d.text((x+35,638),n,font=ft(104,True),fill=T);d.text((x+36,773),b,font=ft(31,True),fill=N)
d.text((82,920),'Editable XLSX  •  Worked examples  •  Illustrated guide  •  Silent tutorial',font=ft(28),fill='white')
im.save(B/'COVER.png')
