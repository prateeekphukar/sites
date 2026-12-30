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
    c.setFillColor(HexColor(M));c.setFont('Helvetica',9);c.drawString(42,25,'PEEDEEFF  /  PRINT MEASUREMENT REVIEW');c.drawRightString(W-42,25,f'{n:02d}')
def label(c,txt,y):return wrap(c,txt,42,y,W-84,11,14,'Helvetica-Bold',T)-4
def block(c,txt,y):return wrap(c,txt,42,y,W-84,10.5,14.5)
def page(c,n,kicker,title,sub,sections,img=None):
    header(c,n,kicker,title,sub);y=H-159
    for a,b in sections:y=label(c,a,y);y=block(c,b,y)-3
    if img:
        im=Image.open(img);iw,ih=im.size;fac=min((W-84)/iw,max(48,y-57)/ih)
        c.drawImage(ImageReader(im),42,y-ih*fac,width=iw*fac,height=ih*fac,mask='auto')
    c.showPage()
c=canvas.Canvas(str(G/'START-HERE-Guide.pdf'),pagesize=(W,H));c.setAuthor('Peedeefff');c.setTitle('Print Measurement Review — Start Here')
page(c,1,'Quick start','Print Measurement Review','Two independent bounded record checks, blank and fictional worked-example editions',[
('Purpose','Review supplied placed-size and box measurements without opening any image, PDF, artwork, printer or production application. This is arithmetic on manually entered evidence, not print preparation, standards compliance, file diagnosis, quality or production certification.'),
('01 | Learn','Open a disposable example file. Inspect the values and deliberate held cases. Read the two sheets as independent modules, not one combined approval workflow.'),
('02 | Record','In a blank workbook, enter distinct record and evidence aliases, revision and the supplied units. Enter requirements independently of observed data. White Tracker cells are input; seafoam cells are calculated. Preserve formula cells.'),
('03 | Review','Read each row outcome before relying on calculated quantities. Distinguish comparable exceptions from malformed rows. Use the 12 review questions to document what is still open.'),
('Compatibility','Open XLSX with automatic calculation in Excel or upload a private copy and use Open with Google Sheets. 200 prepared rows (6–205). If extending, adapt formulas, validation, filters and dashboard ranges together.')])
page(c,2,'Module 01','Directional effective pixel density','Effective pixel bounds and corresponding placed width and height are supplied, not inferred.',[
('Enter the declared measurements','A:L = placement ID, asset, required/observed revisions, effective pixel dimensions, placed width/height, same unit (in or mm), separately supplied horizontal/vertical minimum PPI, measurement evidence alias. Pixels are positive whole values ≤1,000,000; placed size and minima are positive ≤100,000. No crop, rotation, resizing or metadata detection is performed.'),
('Actual source row 6','E6:F6 = 1200×600 pixels; G6:H6 = 4×2 in; I6=in; J6:K6=300,300, user-supplied minimums. Horizontal 1200÷4=300; vertical 600÷2=300; lower PPI=min(300,300)=300. Compare each direction separately. M6:O6=300,300,300; P6 Density threshold met.'),
('Unit conversion and rounding','For mm, multiply effective pixels by 25.4 before dividing by matching placed size in mm. Row8: 1200×25.4÷101.6=300 and 600×25.4÷50.8=300. Directional values and thresholds compared at six decimals; the lower PPI is descriptive, not a separate common threshold.'),
('Dashboard','11 reviewed; 4 comparable; 2 both directions meet supplied minima, 2 below, 7 held. Means by submitted unit represent comparable normalized PPI only (not recommendations). Blank chart means no comparable evidence.')],B/'04-preview'/'print-raster-effective-density-check.png')
page(c,3,'Module 01 / exception review','Do not infer a common threshold','Keep independent axis minima, exact version and evidence separate.',[
('Row7: genuine directional shortfall','1000×500 effective pixels placed at 4×2 in. Both axes are 250, below supplied 300/300. P7 Below threshold; M:O remain 250/250/250. Do not discard meaningful diagnostics.'),
('Row9: compare each axis to its own minimum','1200×300 pixels placed at 4×2 in → 300/150, lower=150. Supplied minimums horizontal250, vertical200. Horizontal meets, vertical below; P9 Below threshold. No inference about image quality.'),
('Rows10–16: malformed or stale','Zero placed width; mismatched revision; missing pixel width; unsupported cm; zero required minimum; duplicate placement IDs R10 and r10. Each held row has blank numeric outputs. ID matching is conservative case-insensitive. Missing evidence must not be converted to zero.'),
('Practice in disposable example','Historical native E6 1200→1000 gave horizontal250, vertical300, lower250, Below threshold, KPI [11,4,1,3,7]; restore. Four comparable revisions stale → all 11 held and chart numeric cells blank; restored original. Do not use any concrete default threshold absent a separately supplied requirement.')])
page(c,4,'Module 02','Trim and directional bleed boxes','Signed coordinates, same unit and origin, y increases down.',[
('Enter requirements and observations','A:V includes row/page/revisions, requirement and observed unit (mm or in must match), positive trim width/height, nonnegative dimension tolerance, four nonnegative minimum bleed values, eight signed box bounds, evidence alias. All coordinates share one declared origin, x increases right and y down. No implicit translation, rotation or unit conversion.'),
('Actual row6','G:H=100×200 mm, I=0 tolerance, J:M=3,3,3,3. Trim N:Q=(0,0,100,200), bleed R:U=(-3,-3,103,203). W:X width100 and height200. Y:AB margins: 0−(-3)=3, 103−100=3, 0−(-3)=3, 203−200=3. AC:AF deficits=max(0,minimum−actual)=0 each. AG Trim and bleed matched.'),
('Geometry validity first','Both boxes strictly ordered left<right and top<bottom; outer bleed must contain trim. Nonnegative trim tolerance applies to dimension comparisons only; bleed minima are independent and compare to six decimals. A matched entry is not proof of actual file measurements or production readiness.'),
('Dashboard','11 reviewed, 4 comparable, 2 matched both, 2 trim/bleed exceptions, 7 held. Chart counts comparable pages with positive deficit by side, never adds in and mm.')],B/'04-preview'/'print-page-trim-bleed-margin-reconcile.png')
page(c,5,'Module 02 / exception review','Separate trim from bleed','A trim dimension match does not guarantee minimum bleed.',[
('Row7: directional deficit','Trim 100×200 mm, minima 3/4/2/5 (left/right/top/bottom); actual margins 2/3/3/4 from bounds (-2,-3,103,204). Deficits 1/1/0/1, AG Bleed deficit. Top zero deficit is legitimate, while three other sides fail.'),
('Row8: same-unit tolerance','Actual width4.005 in vs required4 in, height6 in; dimension tolerance .01 in. Both actual margins .125 in each; deficit0 each. This is matched within supplied tolerance; it is not a general tolerance recommendation.'),
('Row9: trim mismatch, no bleed deficit','Actual trim99×200 mm vs required100×200, tolerance0. Margins3/3/3/3 are adequate under supplied minima; deficits all0. AG Trim mismatch, not a matched page.'),
('Rows10–16: reject geometry/evidence problems','Bleed left inside trim, reversed trim bounds, stale version, differing units, duplicate page/revision P9, missing bleed left coordinate. Held rows blank for W:AF. Preserve signed inputs and do not silently normalize reversed coordinates.'),
('Explicit zero boundary','Zero tolerance or minimum bleed can be a legitimate user-supplied requirement. Equal trim and bleed boxes meet zero minimums. Missing values differ from zero; deficit statistics are blank when no comparable row exists.')])
header(c,6,'Review record','12 print measurement record checks','Print this guide page to record open / held / reviewed / not applicable with independent reference.')
y=H-150
for title,steps in [('01 Directional effective density',['Confirm effective width and height pixel counts correspond to placed axes.','Record positive physical dimensions and exactly one shared unit (in/mm).','Confirm required and observed revisions and distinct placement/evidence aliases.','Supply independently documented horizontal and vertical minimums.','Check each PPI with the correct conversion and six-decimal comparison.','Distinguish below threshold diagnostic from invalid held blank.']),('02 Trim and bleed',['Confirm the exact page/revision and independently provided requirements.','Match requirement and observed units; shared origin and y-down coordinates.','Check strictly ordered boxes and full containment before arithmetic.','Check width/height against separate supplied dimension tolerance.','Compare four observed margins against their own minima; record deficits.','Keep mismatched, stale, duplicate or missing evidence visible in review.'])]:
 y=label(c,title,y)
 for step in steps:
  c.setStrokeColor(HexColor(T));c.rect(43,y-4,9,9,stroke=1,fill=0);y=wrap(c,step,61,y,W-103,9.8,12)-2;c.setStrokeColor(HexColor('#BFD5D1'));c.line(61,y-3,W-42,y-3);y-=11
c.showPage()
page(c,7,'Worked contrast','Valid zero is not missing evidence','Use source examples to understand both review states.',[
('Density row6 | Comparable threshold met','1200×600 pixels at 4×2 in → 300/300, supplied minima300/300, matched. Density row9 → 300/150 vs250/200, comparable below threshold.'),
('Density row10 | Invalid denominator','Width0 gives no valid directional PPI. Held invalid placed size; numeric outputs empty. Explicit zero density is not valid under positive pixel/size contract.'),
('Bleed row7 | Known deficits','Required 3/4/2/5, observed2/3/3/4 → 1/1/0/1. Top deficit0 is genuine. Directional count chart left1, right1, top0, bottom1 in the original source examples.'),
('Bleed row9 | Independent trim mismatch','99×200 observed vs100×200 supplied with tolerance0, margin deficits all0. Held rows are blank for calculated quantities, not equivalent to true zero.'),
('Evidence review','The exact source references are entered by the user; this workbook checks values, duplicate aliases and revision, not authenticating files or providers. No compliance or production claim.')])
page(c,8,'Troubleshooting & proof','Review supplied records only','No actual images, PDF inspection, design changes, production workflow or provider recommendations.',[
('Blank dashboard','Use complete comparable records. Empty required fields, unknown unit, duplicate identifiers/measurement evidence, stale versions, missing bounds, reversed boxes and noncontainment can hold a row. If no comparable rows, chart values blank. All wholly empty Tracker rows stay blank.'),
('Aliases and units','Use distinct plain-text aliases; avoid wildcard punctuation and leading/trailing whitespace for interoperable duplicate checking. Page + required revision is a distinct key; evidence aliases manually supplied. Never infer dimensions, thresholds or provider-specific requirements.'),
('Verification scope','Exact historical native density source tested two restored changes; chart/validation/14 CF verified, native appearance unverified. Bleed source independently recalculated in LibreOffice (2,209 formula cells). Blank derivatives verified 3,018 matching formulas, empty inputs, zero/blank cached KPIs, chart ranges, validation and conditional formatting.'),
('Independent proof','22 original example rows with 191 arithmetic/status/KPI/chart value comparisons and three separate analytical boundary checks. Eight comparable rows and fourteen held blank-output records total. Review quantities count checks, not measured savings. See supplied QA docs.'),
('Use carefully','No source inspection, resize/upscale, compliance, print-ready assessment, export, font/color, printing, provider or equipment advice.')])
c.save()
im=Image.new('RGB',(1600,1000),N);d=ImageDraw.Draw(im);font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(n,b=False):return ImageFont.truetype(bold if b else font,n)
d.rounded_rectangle((75,72,275,124),16,fill=A);d.text((94,82),'PEEDEEFF',font=ft(27,True),fill=N)
d.text((74,195),'PRINT MEASUREMENT',font=ft(82,True),fill='white');d.text((75,315),'REVIEW',font=ft(105,True),fill=A)
d.text((80,480),'Directional density and trim / bleed evidence checks',font=ft(32),fill='#D5ECE7')
for j,(n,b) in enumerate([('02','Workflows'),('04','XLSX editions'),('12','Review checks')]):
 x=80+j*500;d.rounded_rectangle((x,610,x+440,850),25,fill=L);d.text((x+35,638),n,font=ft(104,True),fill=T);d.text((x+36,773),b,font=ft(31,True),fill=N)
d.text((82,920),'Editable XLSX  •  Worked examples  •  Illustrated guide  •  Silent tutorial',font=ft(28),fill='white');im.save(B/'COVER.png')
