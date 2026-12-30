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
    c.setFillColor(HexColor(M));c.setFont('Helvetica',9);c.drawString(42,25,'PEEDEEFF  /  KITCHEN BATCH RECORDS');c.drawRightString(W-42,25,f'{n:02d}')
def label(c,txt,y):return wrap(c,txt,42,y,W-84,11,14,'Helvetica-Bold',T)-4
def block(c,txt,y):return wrap(c,txt,42,y,W-84,10.5,14.5)
def page(c,n,kicker,title,sub,sections,img=None):
    header(c,n,kicker,title,sub);y=H-159
    for a,b in sections:y=label(c,a,y);y=block(c,b,y)-3
    if img:
        im=Image.open(img);iw,ih=im.size;fac=min((W-84)/iw,max(48,y-57)/ih)
        c.drawImage(ImageReader(im),42,y-ih*fac,width=iw*fac,height=ih*fac,mask='auto')
    c.showPage()
c=canvas.Canvas(str(G/'START-HERE-Guide.pdf'),pagesize=(W,H));c.setAuthor('Peedeefff');c.setTitle('Kitchen Batch Records — Start Here')
page(c,1,'Quick start','Kitchen Batch Records','Two independent arithmetic record modules; source data and evidence supplied manually',[
('Purpose','Review a declared proportional arithmetic record and independently observed vs planned quantity records. All examples use fictional aliases, not actual recipes, foods, portions, cooking, production or nutrition. No advice on food safety, storage, expiry, ingredients, quantity choices or process.'),
('01 | Learn','Open a disposable worked-example file. Inspect abstract numbers, evidence and deliberate held records. The two modules are independent; they do not sync, produce recipes or predict yield.'),
('02 | Record','Use a blank edition. White Tracker fields are manual input; seafoam cells calculated. Enter only documented values, comparable matching units/basis/revision and evidence references; no actual records needed for this guide.'),
('03 | Review','Read each row status before using a calculated result. Held records have arithmetic blank. Future observations are separate from held and comparable. Explicit known zero differs from missing. Use the twelve review questions.'),
('Compatibility','Open XLSX with automatic calculation in Excel or upload private copy and Open with Google Sheets. Each workbook has 200 prepared rows (6–205); preserve formulas, filters, validation and chart ranges.')])
page(c,2,'Module 01','Declared proportional quantity records','Compare explicitly supplied base/target yields under identical units and documented basis.',[
('Declared inputs','A:M: line ID, fictional recipe alias/revision, positive base and target yield (0.000001–100000), shared yield unit piece/portion/ml/g, exact matching documented portion basis aliases, ingredient line alias, explicit nonnegative recorded quantity ≤100,000,000, recorded ingredient unit and source evidence. No inferred conversion or substitute inputs.'),
('Actual fictional row6','REC-A V1, base4 and target6 with same unit and basis P1, abstract I1 quantity200 g. N6 factor=6÷4=1.5; O6 computed proportional quantity=200×1.5=300 in same recorded unit. P6 Scale recorded. This is a symbolic quantity comparison, not a recommendation about food.'),
('Actual rows7–8','REC-A V1 I2 recorded quantity0 ml → factor1.5, proportional output0. Independent REC-B V2 base10 target5 piece, basis UNIT1, I1 quantity4 piece → factor .5, output2. Keep different units and scopes separate; no actual food quantities suggested.'),
('Dashboard','11 reviewed lines, 3 scaled, 8 held, 1 zero at six-decimal output precision. Chart counts lines by recorded ingredient unit, never adds unlike quantities. Factor unrounded; proportional output rounded six decimals (display two).')],B/'04-preview'/'recipe-yield-proportion-scale.png')
page(c,3,'Module 01 / exceptions','Check the whole declared record scope','Keep comparable arithmetic independent of incomplete, inconsistent or unstated facts.',[
('Rows9–12: invalid/unknown facts','Base yield0, differing base/target yield units, mismatch P1 versus P2 basis, missing ingredient quantity. P Held invalid yield/basis mismatch/invalid ingredient quantity respectively; N:O blank. Do not fill missing with zero or invent basis conversion.'),
('Rows13–16: repeated/conflicting lines','REC-G V1 repeats same ingredient I1 on two rows: both held duplicate ingredient line. REC-H V1 has target6 vs target8 across two distinct ingredient lines: both held conflicting scale facts. Repeat the same declared yield facts for all lines within one revision.'),
('Alias comparisons','Row and recipe/revision/ingredient keys use conservative case-insensitive duplicate/group matching. Base vs target unit and basis must be exact within each row; group facts compare label case-insensitively across lines. Use one consistent literal spelling for the same documented basis; do not assign two meanings to case variants. A distinct basis P2 versus P1 in the same revision is conflict.'),
('Precision and known zeros','C9 counts **rounded scaled output** zero, including tiny nonzero inputs that round to zero at six decimals; not an assertion of raw measured zero. Inspect K recorded quantity independently. Row7 explicitly K=0; if missing P held and N:O blank. Two-decimal display may look zero even when six-decimal result is nonzero.'),
('Evidence limitation','Each line must have source evidence; one document reference may support multiple lines. The workbook does not require unique source evidence across lines or prove measurement, source identity or all expected ingredients included.')])
page(c,4,'Module 02','Observed vs planned quantity records','One independently documented plan and observation per batch; exact revision, unit and UTC cutoff.',[
('Declared inputs','Tracker A:L unique batch alias, fictional recipe alias, planned revision and UTC timestamp, positive planned quantity (0.000001–100,000,000), unit piece/portion/ml/g, plan evidence, observed revision, observed UTC timestamp, nonnegative actual observed quantity ≤100,000,000, actual same unit and observation evidence. No inferred actual input.'),
('Actual fictional row6','B1: plan10 piece Jan10 2027 09:00 UTC, observed12 piece Jan11 09:00 UTC, same revision V1. M6 signed variance=12−10=+2; N6 ratio=12÷10=120%; O6 Yield compared. User-supplied evidence references; no quality or outcome claim.'),
('Actual rows7–8','B2 plan10, explicit actual0 → signed −10, ratio0%, comparable. B3 plan5 portion actual4 same unit → −1, 80%. Same-unit piece ratio is total actual/total planned = (12+0)/(10+10)=60%, not sum of percentages. Portion ratio80%; ml/g no comparable input => blank.'),
('Dashboard cutoff','Editable C3 default fictional 2027-01-15 12:00 UTC; set intended declared cutoff before use. Observation at or after plan and no later than cutoff. Dashboard [11 reviewed,3 compared,7 held,1 future,1 actual zero]. Chart sums only same-unit comparable actual/plan then ratio.')],B/'04-preview'/'kitchen-batch-observed-yield-variance.png')
page(c,5,'Module 02 / exceptions','Missing, invalid and future are different','Review both time scope and same-unit quantity evidence.',[
('Rows9–12: invalid plan or observation','Planned0, missing actual, wrong observed revision V2 vs V1, observed ml vs planned g. Held respective status; M:N blank. Zero actual with valid positive plan is allowed, zero plan invalid.'),
('Rows13–16: future, duplicate or chronology','B8 observation Jan20 later than declared Jan15 cutoff → Future observation (not comparable or held). B9 and b9 case-equivalent batch IDs both held. B11 observed before plan held chronology. Future plan or invalid cutoff is held chronology rather than future observation.'),
('Evidence scope','Observation evidence alias must be present and globally unique across observation rows; case variants duplicate. Plan reference must be present but need not be unique; same document alias may include both distinct plan and observation fields. Workbook does not authenticate documents, require separate documents, prove independent physical measurement or compare plan evidence vs observation evidence globally.'),
('Cutoff practice','Historical native J7 actual0→10 changed M7−10→0, N7 0%→100%, same-unit piece ratio60%→110%, C10 zero rows1→0; restored. C3 earlier cutoff Jan10 12:00 made all four otherwise comparable/future observations future, chart blank; restored.'),
('Do not interpret ratio as quality','Signed variance retains existing unit, rounded six decimals. Ratio uses actual/planned, independent of physical quality, waste, safety, yield expectations or cooking process.')])
header(c,6,'Review record','12 kitchen record arithmetic checks','Printable questions: mark open / held / reviewed / not applicable with a reference or reason.')
y=H-150
for title,steps in [('01 Proportional record',['Confirm current fictional recipe revision, distinct line IDs and source evidence.','Record positive base/target yields using the same declared unit.','Confirm the exact same documented basis; use consistent aliases across lines.','Supply explicit nonnegative recorded quantity and its original unit.','Compare factor target/base and six-decimal rounded proportional output.','Keep duplicate, conflicting, missing or invalid rows held; distinguish input/rounded zero.']),('02 Observed vs planned record',['Confirm unique batch alias, planned revision and both evidence references.','Declare positive planned quantity, explicit nonnegative observation, same unit.','Confirm exact observed/planned revision and UTC chronology.','Set explicit UTC cutoff; observed at/after plan and no later than cutoff.','Compare signed actual−plan and actual/planned; only same-unit sums.','Hold missing/duplicate/invalid records; distinguish future and true zero from blank.'])]:
 y=label(c,title,y)
 for step in steps:
  c.setStrokeColor(HexColor(T));c.rect(43,y-4,9,9,stroke=1,fill=0);y=wrap(c,step,61,y,W-103,9.8,12)-2;c.setStrokeColor(HexColor('#BFD5D1'));c.line(61,y-3,W-42,y-3);y-=11
c.showPage()
page(c,7,'Worked contrast','Known zero is not missing evidence','Four actual source cases with independent abstract quantity checks.',[
('Module 01 | Explicit zero','Row7 recorded quantity0 with comparable positive yields; proportional result0, factor1.5. Missing quantity is held blank. Rounded output0 can also occur with a tiny positive raw input; inspect K.'),
('Module 01 | Conflicting scope','REC-H same revision target6 vs8. Both rows held; no factor or proportional output. Exact basis mismatches held even if numbers look comparable.'),
('Module 02 | Explicit observed zero','B2 planned10, actual0, matching unit/revision and UTC scope: signed−10 and ratio0%. Same-unit piece aggregate is 12/20=60%, a weighted record ratio.'),
('Module 02 | Unknown vs future','Missing actual yields held blank; out-of-window valid observation identified separately as Future observation and excluded from comparable values. If no comparable rows for group, ratio chart blank rather than0%.'),
('Never infer operational reality','The labels and numbers are fictional. Arithmetic match does not prove documentation, ingredients, recipe completeness, food quality, production capacity, safety, nutrition or actual output.')])
page(c,8,'Troubleshooting & proof','Review supplied arithmetic records only','No recipe content, cooking, food advice, real measurement or production guarantee.',[
('Formula and scope issues','Entirely empty Tracker rows stay blank. Root IDs/evidence comparisons conservative case-insensitive where COUNTIF/COUNTIFS used; exact revision, unit and within-row basis gates. Use plain-text aliases consistently; no external lookup. Nonnegative recorded input and positive base/plan required.'),
('Unknown and precision','Do not turn missing into zero. Rounded output six decimals, visible two-decimal display, check source raw quantities. Recipe chart counts status by unit; kitchen chart same-unit ratio total actual/plan. No comparable denominator means blank.'),
('Cutoff/evidence','Set C3 UTC cutoff; same-date observations compared if at/before cutoff and at/after plan. One document alias may provide distinct plan/observed fields, but only observation evidence reuse across observations held. No proof of documentation or source completeness.'),
('Verification','Exact B12 kitchen source two historical restored native scenarios/chart/13 CF; scale historical native import unverified. Blank editions verified 1,221 formula/cache cells, empty inputs, chart source ranges/validation/CF. Fresh native blank QA separately tracked; no native visual/Excel runtime claim.'),
('Independent proof','22 original source rows/99 independent arithmetic, status, KPI/chart comparisons, 12 analytical mutation predictions (not native tests). Twelve review questions are countable, not savings or sales. No actual advice about portions, cooking, safety, expiry or production.')])
c.save()
im=Image.new('RGB',(1600,1000),N);d=ImageDraw.Draw(im);font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(n,b=False):return ImageFont.truetype(bold if b else font,n)
d.rounded_rectangle((75,72,275,124),16,fill=A);d.text((94,82),'PEEDEEFF',font=ft(27,True),fill=N)
d.text((74,195),'KITCHEN BATCH',font=ft(92,True),fill='white');d.text((75,315),'RECORDS',font=ft(105,True),fill=A)
d.text((80,480),'Proportional and observed quantity record checks',font=ft(32),fill='#D5ECE7')
for j,(n,b) in enumerate([('02','Workflows'),('04','XLSX editions'),('12','Review checks')]):
 x=80+j*500;d.rounded_rectangle((x,610,x+440,850),25,fill=L);d.text((x+35,638),n,font=ft(104,True),fill=T);d.text((x+36,773),b,font=ft(31,True),fill=N)
d.text((82,920),'Editable XLSX  •  Worked examples  •  Illustrated guide  •  Silent tutorial',font=ft(28),fill='white');im.save(B/'COVER.png')
