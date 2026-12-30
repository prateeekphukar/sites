from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth
P=Path(__file__).resolve().parents[1];B=P/'buyer';G=B/'03-guide-and-review'
N='#122D3B';T='#087F78';A='#F3AC58';L='#E6F5F2';IN='#233849';M='#536E7B';W,H=612,792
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
    c.setFillColor(HexColor(M));c.setFont('Helvetica',9);c.drawString(42,25,'PEEDEEFF  /  LABEL LAYOUT RECORD PREFLIGHT');c.drawRightString(W-42,25,f'{n:02d}')
def label(c,txt,y):return wrap(c,txt,42,y,W-84,11,14,'Helvetica-Bold',T)-4
def block(c,txt,y):return wrap(c,txt,42,y,W-84,10.5,14.5)
def page(c,n,kicker,title,sub,sections,img=None):
    header(c,n,kicker,title,sub);y=H-159
    for a,b in sections:y=label(c,a,y);y=block(c,b,y)-3
    if img:
        im=Image.open(img);iw,ih=im.size;fac=min((W-84)/iw,max(48,y-57)/ih)
        c.drawImage(ImageReader(im),42,y-ih*fac,width=iw*fac,height=ih*fac,mask='auto')
    c.showPage()
# Original abstract information flow diagram, not physical layout or equipment guidance.
D=Image.new('RGB',(1200,380),'white');d=ImageDraw.Draw(D)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(n,b=False):return ImageFont.truetype(bold if b else font,n)
d.text((36,24),'TWO INDEPENDENT NUMERICAL RECORD CHECKS',font=ft(30,True),fill=N)
for x,t,sub in [(40,'Finite candidate table','Declared counts and claims'),(435,'Exact fraction test','Supplied two-axis numbers'),(830,'Review state','Match / mismatch / held')]:
 d.rounded_rectangle((x,104,x+330,315),18,fill=L,outline=T,width=3)
 d.text((x+18,126),t,font=ft(22,True),fill=T);d.text((x+15,185),sub,font=ft(19),fill=N)
 if x==40:d.text((x+18,240),'Compare only 0..6 per type',font=ft(19),fill=N)
 if x==435:d.text((x+18,240),'Compare exact cross-products',font=ft(19),fill=N)
 if x==830:d.text((x+18,240),'Unknown is not zero',font=ft(19),fill=N)
for x in (380,775):
 d.line((x,210,x+45,210),fill=A,width=6);d.polygon([(x+45,210),(x+31,198),(x+31,222)],fill=A)
D.save(P/'qa/abstract-review-diagram.png')
c=canvas.Canvas(str(G/'START-HERE-Guide.pdf'),pagesize=(W,H));c.setAuthor('Peedeefff');c.setTitle('Label Layout Record Preflight — Start Here')
page(c,1,'Quick start','Label Layout Record Preflight','Two independent abstract geometry-record checks, v1.1',[
('Purpose','Review independently supplied counts under a finite row-strip policy and paired reference-axis numeric claims. Fictional geometry only. No artwork, actual layout, physical measurement, print/cut, export, equipment or calibration/settings instructions, general packing optimum, production advice or certification.'),
('01 | Learn','Open a disposable worked-example file. Read the input scope and independent claim values. Both modules are separate.'),
('02 | Record','Use a blank workbook. White Tracker cells input; seafoam calculated. Supply documented scope/version and evidence values, exact unit, integer bounds and distinct reference aliases.'),
('03 | Review','Match, comparable mismatch, truthful exceedance and malformed holds are explicitly separate. Use twelve questions; unknown numeric outputs blank, true zero valid when facts support it.'),
('Compatibility','Open XLSX with automatic calculation in Excel or upload private copy and Open with Google Sheets. Each workbook 200 prepared rows (6–205), preserve formulas/filters/validation and charts.')],P/'qa/abstract-review-diagram.png')
page(c,2,'Module 01','Finite mixed-strip count claim','A bounded abstract integer enumeration, not physical layout or general packing.',[
('Declared facts','Tracker G:J positive whole fictional frame width/height and two item axes 1–10000 abstract mm; K gap0–1000. Claims L:P normal-only/rotated-only counts 0..60000, mixed i/j each0..6, total0..120000. Exact scope and evidence. Fixed finite model considers at most six strips of each type; no other packing pattern.'),
('Actual row6','W=100,H=100,a=60,b=35,g=0. Declared pure-count model normal columns1, rotated columns2, normal-only count2, rotated-only count2 (X:AA). The candidate set is i=0..6 with j bounded by remaining model span and cap6; exclude infeasible candidates, or nonzero i if normal columns zero.'),
('Compare independent claims','Numeric candidates i0→total2, i1→total3, i2→total2, other i infeasible (scores26,35,24,blank...). Select maximum total, lowest i on equal total. AP:AR=1,1,3, independent L:P claim 2,2,1,1,3; AS Strip claims matched. This is declared finite arithmetic, not placement or production instruction.'),
('Dashboard','Seven known distinct required layout keys, three matched rows, four held rows. Match/hold counts separate from required key metric (optional comparable rows may contribute). Quantity chart compares comparable count sums by displayed groups, including valid mismatch; blank when no comparable row.')],B/'04-preview'/'label-mixed-orientation-row-strip-bound-audit.png')
page(c,3,'Module 01 / exceptions','Tie rule, zero and held facts','The finite candidate convention defines a record result, not an actual arrangement.',[
('Row7: valid claim mismatch','Same source rows as row6 but claims mixed i0,j1,total2; computed best1,1,3 remains. AS Held strip claim mismatch, gate V Input valid; do not discard comparable diagnostic quantity.'),
('Row8: tie','W=H100,a=b50,g0. Pure counts each4; candidates i0,j2 and i1,j1 and i2,j0 all total4. Lowest i tie rule chooses i0,j2, total4. Encoded scores46,45,44; claim with different decomposition still mismatches even with equal total.'),
('Row9: true zero','Fictional W=H10,a20,b30 no columns fit. V Input valid; pure counts0, best i0,j0,total0. Zero observable computation differs from malformed row10 missing admin ID and rows11–12 invalid axis or stale revision, where numeric diagnostics blank. Known required key marker retained for row10.'),
('Helper table semantics','AB:AH candidate j quantities for each i (including infeasible candidates), AI:AO validation score; infeasible score blank, not zero. Use best derived AP:AR only if V Input valid. Do not combine helpers to infer a real design, placement or printing plan.'),
('Evidence scope','Unique layout record and logical group/revision/layout key checked conservatively case-insensitive; exact observed scope/revision/unit. Manual observation evidence alias required and globally deduplicated case-insensitively; evidence is not externally verified.')])
page(c,4,'Module 02','Two-axis reference scale claim','Exact rational anisotropy comparison vs separately floored factor display.',[
('Declared facts','H/I horizontal target/observed, L/M vertical target/observed positive whole0 excluded, max10000 (abstract mm). G/K distinct reference aliases and J/N distinct evidence; O tolerance integer basis points 0..10000, independent P:S whole claims up to100,000,000, T literal YES/NO. Corrected v1.1 treats case variants of axis alias as the same identity.'),
('Actual row6','Horizontal target100 observed99; vertical target100 observed101; declared tolerance200 bps. AB:AC floor factors =9900,10100 bps. Exact AD cross = abs(99×100 − 101×100)=200, AE denominator100×100=10000. Exact 200×10000≤200×10000, AF flag1. Independent claims match, Z Scale claims matched.'),
('Compare attained flag and independent values','Exact fraction difference = cross/denominator. A truthful NO at below required tolerance still Held tolerance exceedance; wrong independently entered number or YES/NO yields Held scale claim mismatch. Values remain diagnostic only when inputs comparable. No actual calibration or equipment guidance.'),
('Dashboard','Eight required keys; two matched, one claim mismatch, one tolerance exceedance, four other held; six held input rows. Chart sums comparable recorded target/observed lengths per displayed group, not averages of bps, not equipment or production outcomes.')],B/'04-preview'/'label-two-axis-reference-scale-anisotropy-audit.png')
page(c,5,'Module 02 / exceptions','Exact inequality, not floored factors','Do not subtract floored displays to infer exact tolerance.',[
('Row7: truthful exceedance','Same axis values as row6, declared tolerance199 bps and supplied NO. Computed exact cross200, denominator10000, within flag0. Held tolerance exceedance, not matched regardless of truthful claim.'),
('Row8: wrong independent claim','Cross claimed199 instead of computed200, tolerance200, within flag1. Held scale claim mismatch; all diagnostic values retained.'),
('Row9: true zero exact difference','Target/observed X3/1 and Y6/2, tolerance0. Both floor factors3333, exact cross0, denominator18, flag1. True zero cross indicates equal supplied fractions only; not equipment accuracy.'),
('Fractional counterexample','Historical native synthetic target/observed X3/1 and Y7/2 with tolerance476: floored factors3333 and2857 differ476; exact cross1 denominator21 ⇒ 10000>476×21=9996, flag0. At477 true (analytical bound). Compare exact products rather than floor difference.'),
('v1.1 case-alias correction','Original case-sensitive axis alias gate accepted S1X and s1x as two, reproduced native. Corrected Z6:Z205 normalizes both with UPPER; case-equivalent alias pair held duplicate, AB:AF blank. Original source preserved; all non-Tracker XML and cache values unchanged. Axis evidence references checked case-insensitively across axis and observation evidence sets; observation-to-observation reuse is also globally held separately. No external lookup.')])
header(c,6,'Review record','12 label layout record checks','Printable questions: mark open / held / reviewed / not applicable with separate reference or reason.')
y=H-150
for title,steps in [('01 Finite strip count',['Confirm logical layout identity, exact observed scope/revision/unit and evidence.','Supply positive whole frame/item axes and bounded nonnegative gap.','Confirm declared model cap of six rows per strip type; not general packing.','Check pure counts and candidate eligibility separately, infeasible score blank.','Compare chosen max count and lowest i tie decomposition to independent claims.','Keep valid mismatches diagnostic, malformed held blank and true zero distinct.']),('02 Exact two-axis comparison',['Confirm distinct reference aliases including case-equivalent rejection, independent evidence.','Record positive whole target and observed values per axis, same declared unit.','Supply integer tolerance bps and independent five claims.','Compute floor display factors separately; compare exact cross-product inequality.','Check truthful exceedance held, independent claim mismatch diagnostic.','Hold missing/duplicate/stale or invalid facts; no equipment/calibration or production claim.'])]:
 y=label(c,title,y)
 for step in steps:
  c.setStrokeColor(HexColor(T));c.rect(43,y-4,9,9,stroke=1,fill=0);y=wrap(c,step,61,y,W-103,9.8,12)-2;c.setStrokeColor(HexColor('#BFD5D1'));c.line(61,y-3,W-42,y-3);y-=11
c.showPage()
page(c,7,'Worked contrast','Comparable zero versus unknown','Read the actual fictional state before interpreting numerical results.',[
('Bound count tie','Row8 pure counts and best mixed total all4, several candidates tie; declared lowest i yields i0,j2. Alternative decomposition is a claim mismatch despite count agreement.'),
('Bound count zero','Row9 valid small abstract frame and larger item axes, both column counts0 and best total0. Row10 missing admin ID, count outputs blank despite known required key.'),
('Exact cross difference zero','Scale row9 factors each floor3333 with equal actual fractions1/3, cross0, denominator18, tolerance0, true flag1. Source row7 tolerance199 is truthful exceedance flag0, still held.'),
('Floor counterexample','X1/3 and Y2/7 difference exactly1/21 ≈476.190 bps, display differences476. At tolerance476 cross test fails; at477 passes. No real calibration model.'),
('Case-equivalent alias hold','Scale v1.1 S1X/s1x held duplicate reference alias. A distinct S1X/S1Y pair remains comparable with all other facts valid. Keep consistent plain-text aliases and review separate evidence references.')])
page(c,8,'Troubleshooting & proof','Review declared metadata, not designs','No real file/layout/artwork, printing/cutting, settings, physical measurement, calibration or production advice.',[
('Blank output','Completely empty Tracker rows blank. Malformed IDs, duplicate key/reference, missing evidence, invalid geometry/claims or stale scope hold numeric diagnostics blank. Valid discrepancy and tolerance exceedance retain computed values, never infer physical outcome.'),
('Identity and scope','Use distinctive literal text aliases, conservative case-insensitive duplicate logical key and record/evidence matching; scale v1.1 within-row distinct-reference gate normalized case. Exact observed group/revision/layout/unit. Only required known keys count required metrics; comparable chart quantities include optional comparable rows.'),
('Chart scope','Strip counts sum comparable declared model output within group. Scale chart sums comparable supplied mm lengths, no bps sums; four series in source preview. Blank if no comparable group. Group labels editable, not a general geometry/production analysis.'),
('Verification','Historical originals 9 restored native scenarios and 6,230 full value comparisons; strip original 4,812 Calc values. Scale original mixed-case defect reproduced and corrected formula-only 200 row comparisons per edition. Reverse XML byte proof and preserved caches; blank/demo structure 6,230 matching formulas. Fresh native QA separate, no native visual/Excel runtime claim.'),
('Independent proof','15 source rows, 275 independent comparisons (including finite 49 candidate enumeration and exact fractions), 14 analytical boundary predictions not fresh engine tests. Twelve checks count review questions, not time savings or sales.')])
c.save()
im=Image.new('RGB',(1600,1000),N);d=ImageDraw.Draw(im)
d.rounded_rectangle((75,72,275,124),16,fill=A);d.text((94,82),'PEEDEEFF',font=ft(27,True),fill=N)
d.text((74,195),'LABEL LAYOUT RECORD',font=ft(77,True),fill='white');d.text((75,315),'PREFLIGHT',font=ft(105,True),fill=A)
d.text((80,480),'Bounded count and exact two-axis record checks',font=ft(32),fill='#D5ECE7')
for j,(n,b) in enumerate([('02','Workflows'),('04','XLSX editions'),('12','Review checks')]):
 x=80+j*500;d.rounded_rectangle((x,610,x+440,850),25,fill=L);d.text((x+35,638),n,font=ft(104,True),fill=T);d.text((x+36,773),b,font=ft(31,True),fill=N)
d.text((82,920),'Editable XLSX  •  Worked examples  •  Illustrated guide  •  Silent tutorial',font=ft(28),fill='white');im.save(B/'COVER.png')
