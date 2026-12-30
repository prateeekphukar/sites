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
    c.setFillColor(HexColor(M));c.setFont('Helvetica',9);c.drawString(42,25,'PEEDEEFF  /  BOOKLET RECORD PREFLIGHT');c.drawRightString(W-42,25,f'{n:02d}')
def label(c,txt,y):return wrap(c,txt,42,y,W-84,11,14,'Helvetica-Bold',T)-4
def block(c,txt,y):return wrap(c,txt,42,y,W-84,10.5,14.5)
def page(c,n,kicker,title,sub,sections,img=None):
    header(c,n,kicker,title,sub);y=H-159
    for a,b in sections:y=label(c,a,y);y=block(c,b,y)-3
    if img:
        im=Image.open(img);iw,ih=im.size;fac=min((W-84)/iw,max(48,y-57)/ih)
        c.drawImage(ImageReader(im),42,y-ih*fac,width=iw*fac,height=ih*fac,mask='auto')
    c.showPage()
c=canvas.Canvas(str(G/'START-HERE-Guide.pdf'),pagesize=(W,H));c.setAuthor('Peedeefff');c.setTitle('Booklet Record Preflight — Start Here')
page(c,1,'Quick start','Booklet Record Preflight','Two bounded arithmetic modules from fictional logical page and ordinal records',[
('Purpose','Compare independently supplied counts and four named ordinal claims in a declared hypothetical convention. No actual document, PDF, content, artwork, print production, file rearrangement, page imposition, folding, binding, printer or machinery instructions. A matched calculation is not print readiness or certification.'),
('01 | Learn','Open the worked example file in a disposable copy. Read the hypothetical record scope, typed values, claims and status. Both modules are independent.'),
('02 | Record','Use a clean blank workbook. White input cells, seafoam calculated cells. Each logical input/claim group has an independent ID and evidence alias plus exact observed group, version, booklet alias and unit.'),
('03 | Review','Compare each supplied claim to the computed diagnostic. A valid mismatch is held but retains calculations; invalid/missing facts are held with numerical results blank. Use twelve review questions to document unresolved facts.'),
('Compatibility','Open XLSX with automatic calculation in Excel or private Google Sheets upload/import. 200 prepared rows (6–205). Preserve formulas, filters, validation and dashboard range; no cross-workbook sync.')])
page(c,2,'Module 01','Fixed versus minimal padding claims','Compare abstract page-count conventions, not actual print or signature settings.',[
('Declared bounded inputs','Tracker I pages P positive whole ≤1,000,000; L signature size S 4–64 whole multiple of four. Claim fields O:W independent whole values 0–1,000,000. Use only scenarios where all computed claim values fit that bound. Separate page-extent, signature-basis and independent claim IDs/evidence; exact observed scope.'),
('Actual source row6','P=37, S=16. Full q=37 div16=2, remainder r=5, signature count=3. Minimal hypothetical tail count is next multiple of four above remainder: 8. Minimal padded pages=32+8=40; blanks3; four-page group count10.'),
('Compare fixed declared convention','Fixed padded pages=3×16=48; blanks11; four-page group count12. Independent O6:W6 claims 2,5,3,40,3,10,48,11,12. Calculated AE6:AM6 matches; AC6 Padding claim matched, AD6 known required marker1. These counts compare supplied logical conventions only.'),
('Dashboard','Seven known distinct required keys, one matched, one valid mismatch, five other held keys, six held input rows. Chart sums comparable minimal/fixed blank page counts by displayed group, including valid mismatch; no physical materials, output or production inference.')],B/'04-preview'/'booklet-fixed-vs-minimal-signature-padding-audit.png')
page(c,3,'Module 01 / exception review','Same input, different claim','Keep the independent record separate from calculated counts.',[
('Row7: valid numerical mismatch','Same P37/S16: claimed fixed blanks3 in V7 instead of computed11. Actual AE:AM retains 2,5,3,40,3,10,48,11,12. Held padding claim mismatch, not an invalid or vanished record. Do not replace a supplied claim.'),
('Row8: invalid structure','Declared S10 lies within the integer range but is not a multiple of four. AC Held invalid structure; computed fields blank. A zero or missing base count is also not a valid input.'),
('Rows9–12: evidence hold','Missing administrative ID with logical key still known; stale observed revision; repeated independent record ID; wildcard identifier. Each held, numeric outputs blank. Identity and evidence gates AN/AO are separate; no external record fetched.'),
('True zero versus unknown','At declared P32,S16 the independently computed vector is 2,0,2,32,0,8,32,0,8. Remainder and both padding counts genuinely zero. Historical native I6 37→32 with original claims gives valid mismatch (not invalid); restore. Exact calculated quantities must remain comparable only if gated facts are valid.'),
('Practice','Historical native V7 3→11 matched that row and changed dashboard [7,2,0,5,5]; restored. L6 16→10 gave invalid structure blank; restored. G6 wildcard hold, restored.')])
page(c,4,'Module 02','Four labeled ordinal claims','Strictly fictional LTR four-position numerical convention; no actual arranging of pages.',[
('Declared inputs','I first ordinal L positive whole ≤1,000,000; J extent N whole 4–64 and multiple of four; M sheet index k 1–16 and k ≤ N/4; N declared literal LTR. Independent observed ordinal claims Q/T/W/Z each positive whole ≤1,000,000, all distinct. All computed ordinal values must remain within the claim bound. No other convention inferred.'),
('Actual source row6','L=17, N=12, k=2. The declared numerical pattern gives first named front-left 26, front-right 19, back-left 20, back-right 25. These four labels are synthetic record keys, not physical positions or production instructions. Q/T/W/Z independently supplied 26,19,20,25.'),
('Compare named positions, not set membership','AJ:AM computed vector 26,19,20,25. AN mismatch count0; AO matching positions4. AH Four-position claim matched; AI known required marker1. The four values are compared to their named slot, one-by-one.'),
('Dashboard','Seven known distinct required keys; one matched, one valid mismatch, five other held, six held input rows. Chart sums matching and mismatched positions of comparable rows by displayed group. Blank means no comparable data; zero is a valid count.')],B/'04-preview'/'booklet-saddle-sheet-four-position-claim-audit.png')
page(c,5,'Module 02 / exception review','Identical set, different position','The record compares independently named ordinal claims only.',[
('Row7: positional mismatch','Observed 19,26,20,25 has exactly the same four distinct ordinal values as the expected record, but the first two names disagree. AJ:AM still 26,19,20,25; AN mismatch count2, AO matching count2. AH Held position mismatch. Set coverage alone is insufficient.'),
('Row8: out-of-range index','k=4 for N=12 exceeds N/4=3. AH Held invalid structure and AJ:AO blank. Claim duplicates are likewise malformed: two identical observed positive ordinals are not four independent distinct claims.'),
('Rows9–12: independent evidence gates','Missing admin ID, stale revision, repeated record identity and wildcard literal. Known logical key remains counted if known and required; derived values blank when malformed. AP/AQ identity/evidence gates separate from the typed arithmetic outcomes.'),
('Practice with historical test','Q7/T7 swapped back to 26/19, dashboard [7,2,0,5,5], row mismatch0/match4; restored. Q6 changed to19 causing duplicate ordinal held blank; restored. No actual page content or physical positions altered.'),
('Boundary records','Under the same declared synthetic convention, k=1 or k=N/4 is valid; larger k held. Do not use to rearrange, generate or validate real documents or production instructions.')])
header(c,6,'Review record','12 booklet record checks','Printable review questions: mark open / held / reviewed / not applicable with a reference or reason.')
y=H-150
for title,steps in [('01 Abstract signature-padding count',['Confirm distinct page extent, signature basis and independent claim IDs/evidence.','Confirm exact scenario group, revision, booklet alias and unit page.','Verify positive whole page count and declared size multiple of four (4–64).','Compare full quotient, remainder and hypothetical signature count.','Compare both padded-count conventions, blanks and four-page group counts.','Keep invalid structure blank, valid mismatch diagnostic and zero remainder distinct.']),('02 Four labeled ordinal claims',['Confirm exact declared LTR synthetic convention and scope; distinct evidence.','Validate positive first ordinal, extent multiple of four and in-bounds index.','Each of four separately evidenced ordinal claims must be positive and distinct.','Compare each named claim against corresponding computed ordinal field.','Verify matching and mismatch counts sum exactly four for comparable rows.','Hold wrong-order, duplicate, missing, stale or invalid facts; no production claim.'])]:
 y=label(c,title,y)
 for step in steps:
  c.setStrokeColor(HexColor(T));c.rect(43,y-4,9,9,stroke=1,fill=0);y=wrap(c,step,61,y,W-103,9.8,12)-2;c.setStrokeColor(HexColor('#BFD5D1'));c.line(61,y-3,W-42,y-3);y-=11
c.showPage()
page(c,7,'Worked contrast','Known zero is not missing evidence','Four actual source cases plus bounded analytical predictions.',[
('Padding | Valid mismatch','37 / 16, minimal40 blanks3, fixed48 blanks11. Row7 fixed blank claim3 is numerical mismatch, outputs remain. Row8 size10 is invalid so numeric outputs blank.'),
('Padding | True zero','32 / 16: quotient2, remainder0, padded counts32 and32, blanks0/0; four-page group counts8/8. All are meaningful known zeros or counts, not missing.'),
('Positions | True zero discrepancy','Actual row6 expected and supplied claims 26,19,20,25; mismatch0, matching4. Row7 observed 19,26,20,25 has same membership but two positional mismatches.'),
('Positions | Malformed facts','Row8 index4 beyond declared extent/4, arithmetic blank. Duplicate ordinal claims or missing evidence cannot be converted to zero mismatches. The workbook does not determine physical arrangement or print readiness.'),
('Scope boundary','Typed fields are bounded. If a very large extent or starting ordinal would yield a computed claim beyond 1,000,000, this record is outside comparable entry scope. Do not truncate or force a match.')])
page(c,8,'Troubleshooting & proof','Review declared symbolic records only','No actual PDF/content, imposition, printing, equipment settings or production certification.',[
('Blank versus valid mismatch','Wholly empty rows stay blank. Invalid structure, stale scope, unknown or duplicate independent evidence hold numeric diagnostics blank. Valid arithmetic mismatch retains numeric outputs; matched counts mean supplied claims match the declared abstract model only.'),
('Literal identity and scope','Distinct text record IDs, independent evidence aliases, no * ? ~. Case variants of record/evidence aliases counted conservatively as duplicates globally within their respective sets; observed group/revision/booklet/unit exact. Known required key = group/revision/booklet tuple; optional not required denominator. Use only uniquely defined authoritative scope.'),
('Dashboard','Known distinct required keys, matched/mismatched/other held keys, and held input rows. Comparable quantity chart includes valid numerical mismatch and optional comparable rows, grouped only by displayed labels. Blank quantity chart has no comparable observations. No measurement of actual content or pages.'),
('Verification','Exact B43 source examples historically native-tested 9 restored mutations and 4,622 full formula comparisons; native visual appearance unverified. Blank editions locally verified 4,622 identical formula texts, empty input/zero or blank caches, retained chart ranges and validation/CF. Fresh native blank QA separately tracked.'),
('Independent proof','14 source rows, 195 independent arithmetic/status/identity/evidence/marker/KPI/chart checks, ten distinct analytical boundary predictions not fresh engine tests. Twelve checks are counts, not time savings. No actual operational or printing advice.')])
c.save()
im=Image.new('RGB',(1600,1000),N);d=ImageDraw.Draw(im);font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(n,b=False):return ImageFont.truetype(bold if b else font,n)
d.rounded_rectangle((75,72,275,124),16,fill=A);d.text((94,82),'PEEDEEFF',font=ft(27,True),fill=N)
d.text((74,195),'BOOKLET RECORD',font=ft(87,True),fill='white');d.text((75,315),'PREFLIGHT',font=ft(105,True),fill=A)
d.text((80,480),'Logical padding and four named ordinal claim checks',font=ft(32),fill='#D5ECE7')
for j,(n,b) in enumerate([('02','Workflows'),('04','XLSX editions'),('12','Review checks')]):
 x=80+j*500;d.rounded_rectangle((x,610,x+440,850),25,fill=L);d.text((x+35,638),n,font=ft(104,True),fill=T);d.text((x+36,773),b,font=ft(31,True),fill=N)
d.text((82,920),'Editable XLSX  •  Worked examples  •  Illustrated guide  •  Silent tutorial',font=ft(28),fill='white');im.save(B/'COVER.png')
