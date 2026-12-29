from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth
P=Path(__file__).resolve().parents[1];B=P/'buyer';G=B/'03-guide-and-review'
N='#122D3B';T='#087F78';A='#F3AC58';L='#E6F5F2';IN='#233849';M='#536E7B';W,H=612,792
chapter_checks=['Verify explicit project and draft revision; use one required chapter alias per logical key.','Verify unique positive sequence within project/revision and complete declared required count.','Enter whole nonnegative planned and independently observed actual words; explicit 0 only when observed.','Compare exact observed project/revision/chapter/sequence and separate evidence references.','Review each signed chapter gap, then first required row complete-group totals only if shown.','Exclude optional chapters from required cohort totals; investigate held rows, do not infer completeness from a partial row.']
cross_checks=['Inventory exactly one Target row per project/revision/target ID and type; no occurrence fields in target rows.','Supply distinct occurrence alias and Required/Optional status for each separately recorded occurrence.','Compare independent observed project/revision/occurrence/target ID/type and resolution evidence.','Require one unique valid matching target for each occurrence; multiple occurrences may refer to the same target.','Resolve duplicate target IDs across types, orphan targets, stale or duplicated occurrences and evidence.','Read known required occurrence denominator and held/unclassified counts; optional and target rows excluded.']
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
    c.setFillColor(HexColor(M));c.setFont('Helvetica',9);c.drawString(42,25,'PEEDEEFF  /  MANUSCRIPT REVISION RECORD PREFLIGHT');c.drawRightString(W-42,25,f'{n:02d}')
def label(c,txt,y):return wrap(c,txt,42,y,W-84,11,14,'Helvetica-Bold',T)-4
def block(c,txt,y):return wrap(c,txt,42,y,W-84,10.5,14.5)
def page(c,n,kicker,title,sub,sections,img=None):
    header(c,n,kicker,title,sub);y=H-159
    for a,b in sections:y=label(c,a,y);y=block(c,b,y)-3
    if img:
        im=Image.open(img);iw,ih=im.size;fac=min((W-84)/iw,max(48,y-57)/ih)
        c.drawImage(ImageReader(im),42,y-ih*fac,width=iw*fac,height=ih*fac,mask='auto')
    c.showPage()
c=canvas.Canvas(str(G/'START-HERE-Guide.pdf'),pagesize=(W,H));c.setAuthor('Peedeefff');c.setTitle('Manuscript Revision Record Preflight — Start Here')
header(c,1,'Quick start','Manuscript Revision Record Preflight','Two independent bounded review workbooks, blank + fictional worked examples')
y=H-164;y=label(c,'Purpose',y);y=block(c,'Compare independently supplied revision count records and reference metadata without scanning, opening, editing or publishing a real manuscript. The workbook only checks the recorded facts under the declared scope. No text, document upload, protected passage, editorial recommendation, word-counting engine, field update or publishing action.',y)
for a,b in [('01 | Learn','Open a disposable copy of the example workbook. Read Start Here; inspect the fictional records and held negative cases.'),('02 | Review','Choose chapter count review or reference coverage. Enter complete exact project/revision aliases and independently supplied evidence. Preserve source facts.'),('03 | Document','Use 12 printable review questions. A comparable row is not complete group coverage; a resolved metadata record is not proof of a live hyperlink.')]:
    c.setFillColor(HexColor(L));c.roundRect(42,y-49,W-84,46,6,fill=1,stroke=0);wrap(c,a,54,y-16,115,10.5,14,'Helvetica-Bold',T);wrap(c,b,169,y-15,W-221,9.8,12);y-=58
y=label(c,'Open and preserve formulas',y);y=block(c,'Excel: open XLSX with automatic calculation. Google Sheets: upload a private copy, Open with Google Sheets, inspect formulas/validation/chart. White Tracker cells are inputs; seafoam cells are calculated. 200 prepared rows per workbook. Use a separate blank file for new records.',y)
y=label(c,'Evidence, scope and literal aliases',y);block(c,'Use symbolic project, draft, chapter, target and occurrence aliases rather than actual manuscript content or personal data. Keep the count scope consistent across planned and actual sources, and record independent evidence manually. Avoid * ? ~ as manual literal discipline; formulas use escaped matching criteria, not universal character rejection. No external references are fetched.',y);c.showPage()
page(c,2,'Module 01  /  core','Chapter revision count setup','One required chapter per project/draft revision; positive declared cohort count',[
('Define the recorded scope','The grain is one chapter alias under one project and draft revision. Required chapters declare the full number of required records. Each has a unique positive sequence (1–200), whole planned/actual word counts 0–1e9, independent inventory/observation evidence and exact observed project/revision/chapter/sequence. Optional chapters are recorded separately, not in required totals.'),
('Actual Project A example row 6','B6 Project A, C6 V1, D6 C1, E6 sequence1, F6 Required, G6 declared2, H6 planned100, J6:M6 observed Project A/V1/C1/1, N6 actual110. I6 and O6 are separate inventory and observation references. P6=Comparable words; Q6 marker1; R6 actual minus plan=+10.'),
('Actual row 7: observed zero is evidence','C2 under same group, sequence2, declared2, planned0, actual0. P7 Comparable words; marker1; R7=0. The zero is explicitly supplied, not missing. Complete group totals appear only on first required row (row6): S6 actual110, T6 planned100, U6 gap+10; S7:U7 blank to prevent repeating total.'),
('Read dashboard correctly','Known distinct required keys 9, comparable required 3, other required held 6, held input rows 7. Chart counts keys, not total words. A complete declared group is an arithmetic/evidence statement within the supplied inventory only, not actual manuscript completeness.')],B/'04-preview'/'manuscript-chapter-revision-word-count-reconcile.png')
header(c,3,'Module 01  /  negative cases','Complete group totals are conditional','Compare each signed gap, then inspect whether full required totals are shown.')
y=H-159
for a,b in [('Project A: complete required group','Rows 6 and 7 both comparable, consistent declared count 2 and independent exact scope. Optional C10 row16 planned10/actual10 is comparable but excluded from required group totals. Result remains 110 actual / 100 planned / +10.'),('Project B: one comparable row is not coverage','Row 8 C3 planned100 actual80 => R8 −20, Comparable words. Row9 C4 known required key but missing admin ID; it remains held/known. Because required group incomplete, S8:U8 blank. Do not report Project B total as 80 or zero.'),('Project C: stale / missing records','Row10 C5 observed draft V0 vs declared V1 is Held observed key mismatch. Row11 C6 actual blank is Held missing or invalid actual words; not implied zero. Both have blank arithmetic.'),('Project D: duplicate keys / sequence','Rows12–13 duplicated C7 logical key both held; first marker1, duplicate marker0. Rows14–15 different chapter aliases use same sequence2, both hold duplicate sequence. Held input rows and distinct held required keys are different counts.'),('Practice edits, only in disposable copy','Historical native exact-source N7 zero→blank suppressed Project A totals and restored; change N6 110→80 yields complete 80 actual/100 planned/−20 with row7 true zero, then restore. Preserve independent facts; not a recommendation about target lengths.')]:
    y=label(c,a,y);y=block(c,b,y)-4
c.showPage()
page(c,4,'Module 02','Cross-reference target and occurrence setup','Mixed table with distinct Target inventory and Occurrence rows',[
('First row: inventory a target','A Target row defines project/revision, target ID and type (Figure, Table or Section), and inventory evidence. Example row6 Project A V1, D6 Target, E6 T1, F6 Figure, I6 INVT1. G:H and J:O fields stay blank for Target records. P6 Target valid, Q6 Target inventoried. R6 known occurrence marker blank.'),
('Separate each recorded occurrence','Row7 O1, Project A V1, D7 Occurrence, E7 T1, F7 Figure, G7 O1, H7 Required, I7 IO1. Independent metadata J7:O7 observed Project A, V1, O1, T1, Figure, EVO1. P7 Occurrence valid; Q7 Resolved match; R7=1.'),
('Many occurrences, one target','Row8 O2 references the same unique valid T1 Figure and also resolves. Duplicate target IDs across types in a project/revision are held; repeated target references by distinct occurrences are permitted. A matched record means the supplied metadata resolves to one valid declared target, not that a document field or hyperlink is actually working.'),
('Dashboard counts','Known distinct required occurrences 8, resolved 2, held known required 6, held target inventory rows 2, held input rows 10, unclassified rows 1. Denominator counts distinct required occurrences only; Target and Optional rows excluded. Chart counts known occurrence outcomes, not manuscript content.')],B/'04-preview'/'manuscript-cross-reference-target-coverage-audit.png')
header(c,5,'Module 02  /  negative cases','Resolve target and occurrence evidence','Separate input review P from final outcome Q and required marker R.')
y=H-159
for a,b in [('Missing target — valid input, held final','Row9 O3 expects T2 Table, but no valid matching Target row under Project A/V1. P9 Occurrence valid, Q9 Held target missing or ambiguous, R9=1. Do not treat it as resolved simply because target fields are populated.'),('Stale scope or missing admin','Row11 Project B occurrence O4 observed V0 instead of V1 => Held observed resolution mismatch. Row12 O5 missing admin ID retains known required marker; held. Row13 O6 observed target T4 instead of declared T3 => hold. Actual source content has not been checked.'),('Duplicate target / occurrence cases','Rows14–15 Project C both declare T4 (Figure and Table) in same revision; both Target inventory held. Row16 O7 lacks unique valid target. Rows17–18 repeated occurrence alias O8 both held; marker first1, duplicate0. Row20 Unknown record type held and not denominator. Optional row19 O9 resolves, marker blank.'),('Practice in disposable example copy','Historical native exact-source K11 V0→V1 resolves the stale O4 occurrence, then restore. Changing Target F6 Figure→Table holds all affected T1 Figure occurrences; restore. Do not infer actual link functionality, target numbering, or bibliography correctness.')]:
    y=label(c,a,y);y=block(c,b,y)-4
c.showPage()
header(c,6,'Review record','12 named manuscript record checks','Printable review aid: mark open / held / reviewed / not applicable with source reference or reason.')
y=H-150
for h,steps in [('01 Chapter revision word count',chapter_checks),('02 Cross-reference target coverage',cross_checks)]:
    y=label(c,h,y)
    for step in steps:
        c.setLineWidth(1);c.setStrokeColor(HexColor(T));c.rect(43,y-4,9,9,stroke=1,fill=0)
        y=wrap(c,step,61,y,W-103,9.8,12)-2;c.setStrokeColor(HexColor('#BFD5D1'));c.line(61,y-3,W-42,y-3);y-=11
c.showPage()
header(c,7,'Worked contrast','What to report, what to hold','Four exact source comparisons; no inferred manuscript completeness or measured time savings.')
y=H-159
states=[('Complete count cohort','Project A, V1','Two required comparable chapters, second actual/planned explicit 0. Report supplied complete actual110, planned100, signed +10 only once.'),('Comparable row, group withheld','Project B, V1','C3 has signed −20; C4 missing admin but known required. Group totals blank; not 80 and not zero.'),('Resolved occurrence metadata','Project A, O1/O2','Unique T1 Figure inventory plus exact independent observation. Both distinct required occurrences resolve. No live field status asserted.'),('Input valid, target not found','Project A, O3','Occurrence input facts comparable, T2 Table absent. Final target missing or ambiguous, marker remains 1. Do not delete held key.')]
for a,b,txt in states:
    c.setFillColor(HexColor(L));c.roundRect(42,y-92,W-84,90,7,fill=1,stroke=0)
    wrap(c,a,54,y-17,W-108,13,16,'Helvetica-Bold',T);wrap(c,b+' — '+txt,54,y-40,W-108,10.5,14);y-=101
y=label(c,'Manual sequence of use',y);block(c,'Retain stable fictional scope aliases, compare declared independent evidence, review chapter group totals and target/occurrence states separately, then document any hold. No cross-workbook connection, actual manuscript editing or field repair. Twelve checks are a countable deliverable, not measured time saved.',y);c.showPage()
page(c,8,'Troubleshooting & proof','Read the bounded result, not a promise','No actual manuscripts, word counting, document scanning, editorial or publishing action.',[
('Blank, zero and duplicate','Completely empty rows return blank. Missing/invalid/stale inputs hold. Chapter zero is explicit numeric evidence; blank does not mean zero. Comparable signed gaps can exist with withheld group totals. Marker counts first distinct required key; multiple held inputs may refer to one key.'),
('Literal aliases and evidence','Use exact source scope/version/type and manually reviewed references. Keep unique record IDs, chapter sequences and occurrence aliases where required. Observation/resolution evidence duplicate checks and target/occurrence key checks apply where built; separate inventory evidence still needs human verification. Avoid * ? ~ manually: source matching criteria escape literals but do not reject every wildcard-bearing alias.'),
('Chart and capacity limits','Dashboard counts all prepared inputs/known keys, but breakdown shows only labeled project aliases. Adjust the displayed group labels (column B below BREAKDOWN) if needed. Do not interpret charts as word totals or completeness of an actual text. 200 records each, no dynamic manuscript import.'),
('Verification scope','Two byte-exact B25 selected source examples passed 6 restored native synthetic mutation scenarios and scoped KPI/extra comparisons; original source hashes and local previews provided. Full native cell count for these two not claimed. Blank editions locally preserve 1,824 formula texts, empty inputs, initial zero count caches and chart/validation structure; no native re-import claimed here.'),
('Independent arithmetic / gate check','All 26 original sample rows independently examined with 135 arithmetic/status/marker/dashboard/chart cache comparisons, including complete group suppression and target/occurrence counts. This is independent Python against cached source values, not a new spreadsheet runtime or native visual claim.')])
c.save()
im=Image.new('RGB',(1600,1000),N);d=ImageDraw.Draw(im);font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(n,b=False):return ImageFont.truetype(bold if b else font,n)
d.rounded_rectangle((75,72,275,124),16,fill=A);d.text((94,82),'PEEDEEFF',font=ft(27,True),fill=N)
d.text((74,185),'MANUSCRIPT REVISION',font=ft(73,True),fill='white');d.text((75,285),'RECORD PREFLIGHT',font=ft(80,True),fill=A)
d.text((80,480),'Independent count and reference evidence, not an editor.',font=ft(31),fill='#D5ECE7')
for j,(n,b) in enumerate([('02','Workflows'),('04','XLSX editions'),('12','Review checks')]):
    x=80+j*500;d.rounded_rectangle((x,610,x+440,850),25,fill=L);d.text((x+35,638),n,font=ft(104,True),fill=T);d.text((x+36,773),b,font=ft(31,True),fill=N)
d.text((82,920),'Editable XLSX  •  Worked examples  •  Illustrated guide  •  Silent tutorial',font=ft(28),fill='white')
im.save(B/'COVER.png')
