from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth
P=Path(__file__).resolve().parents[1];B=P/'buyer';G=B/'04-guide-and-review'
N='#122D3B';T='#087F78';A='#F3AC58';L='#E6F5F2';IN='#233849';M='#536E7B';W,H=612,792
def wrap(c,txt,x,y,width,sz=10.7,lead=15,font='Helvetica',color=IN):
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
    wrap(c,title,42,H-72,W-84,23,26,'Helvetica-Bold','#FFFFFF');wrap(c,sub,42,H-115,W-84,9.7,12,'Helvetica','#DDEEEA')
    c.setFillColor(HexColor(M));c.setFont('Helvetica',9);c.drawString(42,25,'PEEDEEFF  /  2027 RESET STARTER  /  CHOOSE YOUR FORMAT');c.drawRightString(W-42,25,f'{n:02d}')
def label(c,txt,y):return wrap(c,txt,42,y,W-84,11,14,'Helvetica-Bold',T)-4
def block(c,txt,y):return wrap(c,txt,42,y,W-84,10.6,14.5)
def image(c,path,y):
    im=Image.open(path);iw,ih=im.size;fac=min((W-84)/iw,max(48,y-55)/ih);c.drawImage(ImageReader(im),42,y-ih*fac,width=iw*fac,height=ih*fac,mask='auto');return y-ih*fac
def guide_page(c,n,kicker,title,sub,sections,img=None):
    header(c,n,kicker,title,sub);y=H-159
    for a,b in sections:y=label(c,a,y);y=block(c,b,y)-3
    if img:image(c,img,y)
    c.showPage()
c=canvas.Canvas(str(G/'START-HERE-Guide.pdf'),pagesize=(W,H));c.setAuthor('Peedeefff');c.setTitle('2027 Reset Starter — Start Here')
header(c,1,'First-week reset','One goal, one experiment, one review','Three original spreadsheet tools + three Notion kits + three Obsidian note alternatives')
y=H-160;y=label(c,'Start small',y);y=block(c,'A useful first-week plan is one measurable learning or work goal, one repeatable action, and a capacity check against the time you actually have. This starter is manual planning and review, not a daily prescription, health/finance advice or productivity guarantee.',y)
for a,b in [('01 | Pick a milestone','Choose an observable measure. Example: Read 12 books over the year. Use a fictional snapshot of 3 recorded books; not a claim about your first week.'),('02 | Test one behavior','Choose a small reading action on five planned days. Record four completed and one missed, with two planned rest/exempt days.'),('03 | Check time and reset','Use only the first-week category rows. Compare plan/actual and available discretionary hours; write one next action, not a huge list.')]:
    c.setFillColor(HexColor(L));c.roundRect(42,y-51,W-84,48,6,fill=1,stroke=0);wrap(c,a,54,y-15,132,10.7,14,'Helvetica-Bold',T);wrap(c,b,189,y-15,W-241,9.8,12);y-=61
y=label(c,'Choose one format for the workflow',y);y=block(c,'XLSX is the formula-backed review option. Notion CSV+Markdown kits are manual imports (not connected databases). Obsidian notes are plain Markdown alternatives. Do not maintain all formats unless helpful; no automatic sync, links, reminders or automations are installed.',y)
y=label(c,'First-use setup',y);block(c,'Excel or private Google Sheets import: read Start Here tab, use white input cells in Tracker, preserve seafoam formulas and listed categories. Blank and example editions are separate. 200 prepared rows per workbook. PDF guide and standalone 7-day print sheet work without an app.',y);c.showPage()
guide_page(c,2,'Step 1','Turn an intention into a milestone','2027 Resolution Milestones • example row 6 uses the Learning category',[
('Actual sample inputs','Tracker A6 “Read 12 books”, B6 Learning, C6 target 12, D6 completed 3, E6 target date 2027-12-31. F6=25%, G6=Valid. This is a fictional snapshot; it does not say when the three books were completed.'),
('Calculation and boundaries','Progress=min(1, completed/target). Use a positive measurable target; a missing or nonpositive target is held, not zero progress. Explicit completed 0 is valid 0% when other inputs are valid; beyond-target values cap at 100%. Average across valid resolution rows, not pooled target units.'),
('Your first action','For a reading goal, pick one book and write a tiny action you can repeat. Record units completed only when the evidence matches your chosen unit, e.g. a finished book. Do not count daily reading sessions as finished books.'),
('Read the Dashboard','Original example has 5 valid resolutions, 1 reached target, mean progress 44.67%, no held rows. The displayed rate for Learning reflects the supplied records. Do not treat other sample categories as recommendations.')],B/'05-preview'/'2027-resolution-milestones.png')
guide_page(c,3,'Step 2','Run one tiny habit experiment','Weekly Habit Scorecard • actual example row 6, week starting 2027-01-04',[
('Actual sample inputs','A6 week 2027-01-04, B6 Reading, C6 target days 5, D6 completed 4, E6=80%, F6=Valid. Give one row per listed habit and week; duplicate habit-week rows are held.'),
('Example action and cue','A fictional cue: after opening the reading notebook, read for ten minutes. Choose five planned days; two days deliberately not planned. Example record: four done, one missed, two exempt. The spreadsheet counts completed days / target days, capped at 100%; target 1–7, completed 0–7. Record final actual completed days, not a numeric zero for unrecorded work.'),
('Manual notes use a related but distinct denominator','The Obsidian habit note uses completed/(completed+missed) with planned rest/exempt excluded. Notion CSV README suggests completed/recorded days; keep only the relevant planned records when measuring this experiment. These coincide as 4/5=80% only with complete evidence of 5 planned days. No native imports or automated formula linkage.'),
('Read and decide','A missed day is information. Keep, shrink or revise one cue. Next week use a new row rather than rewriting prior evidence. Original dashboard includes two weeks and multiple habits: 6 valid records, 3 targets met, mean 80.79%, zero held.')],B/'05-preview'/'weekly-habit-scorecard.png')
guide_page(c,4,'Step 3  /  core','Time budget reality check','Weekly Time Budget & Audit • review the intended week, not all dashboard weeks',[
('Actual first-week rows','Tracker rows 6–9, week 2027-01-04: Deep work planned 12/actual 10; Admin 4/6; Learning 5/3; Rest 7/8. Totals planned 28, actual 27, signed actual minus plan=−1 hour. Learning variance 3−5=−2 hours. These are supplied tracked categories, not all calendar time.'),
('Declare available time separately','Example assumption for practice only: 30 available tracked hours after fixed commitments. Compare 28 planned to 30 available → 2-hour planned buffer. This capacity input is MANUAL in the printable sheet or note, not a formula field in the original workbook. Actual 27 leaves 3 against that assumption. The workbook does not enforce a complete 168-hour week, prevent overlap, or infer available hours.'),
('Actual workbook controls','A8 week date, B8 Learning, C8 planned 5, D8 actual 3, E8 variance −2, F8 Valid. Inputs must be 0–168; one category-week key. Explicit actual 0 is valid; missing actual held. Use separate manual sums for the relevant week.'),
('Dashboard aggregates all prepared weeks','Row 10 is 2027-01-11, Deep work 10/12. Original all-week dashboard totals 38 planned/39 actual/variance +1, 5 valid, 0 held. Filtering Tracker lets you see one week; it does NOT change Dashboard sums. Do not compare 39 hours to a single-week capacity.')],B/'05-preview'/'weekly-time-budget-audit.png')
guide_page(c,5,'First weekly reset','Bring the three checks together','One fictional reading goal, no automated transfer between files',[
('Milestone: unit of progress','Record finished books in the milestone workbook. Use 3/12=25% as the example snapshot. Reading sessions belong in the behavior log, not target completed books. Choose the first action independently; the workbooks are conceptual steps, not a connected ledger.'),
('Experiment: planned days','For the Jan 4 week, plan five ten-minute reading sessions: Mon/Tue/Thu/Fri/Sat. Example fictional outcomes: done Mon/Tue/Thu/Sat, missed Fri; Wed/Sun exempt. Completed four of five =80%. This daily pattern is illustrative, not derived from the weekly sample.'),
('Reality check: hours','Use the original category totals 28 planned/27 actual for that first week. The 5h learning bucket can contain other learning tasks; do not assume all those hours equal reading. Ten minutes per planned reading day is 50 minutes total and fits within the hypothetical 5h bucket, not a real commitment.'),
('Print and close','On the standalone first-week print sheet, enter available tracked hours manually, record target and done days, actual minutes and evidence/obstacle. For this example choose one next action: keep the cue and protect one small learning block next week. If planned hours exceed available, revisit the plan rather than claiming capacity exists.'),
('One decision, one next review','Write a date and small next action. Keep, shrink, change the cue or pause the experiment. A plan is not a promise; choose your own goal and pace.')])
guide_page(c,6,'Choose your format','Notion or Obsidian alternatives','Original CSV / Markdown / SVG kit contents preserved byte-for-byte',[
('Notion: import separately','Choose one folder: resolution-compass-2027, habit-experiment-lab, or weekly-reset-dashboard. Import README.md as a page and data.csv separately as CSV database; link manually if desired. Set first column as title, date fields as Date, number fields as Number, Status/Priority as Select; inspect imported fields. Original cover.svg is a separate original image; upload or convert as needed.'),
('Start empty without losing headers','blank-data.csv in each folder preserves the original column header only. If the app does not accept a header-only file, import data.csv then delete every fictional sample row in your own copy, or create a blank database with those fields. No native Notion formula, relation, rollup, automation or sync is installed/verified.'),
('Map a fictional reading goal','Resolution fields Goal, Area, Why, Measure, Target, Next action, Review date, Status. Habit fields Entry, Date, Habit, Cue, Minimum version, Done, Minutes, Obstacle, Adjustment. Weekly fields Work item, Project, Priority, Time estimate minutes, Actual minutes, Due date, Schedule date, Status, Next action. Route your one goal manually to action/day and review notes.'),
('Obsidian: plain Markdown','Copy 2027-yearly-compass.md, habit-experiment.md and weekly-reset.md into your chosen local vault or open in a Markdown editor; duplicate for each new use. Preserve frontmatter delimiters if using properties. The notes have blank sections and original illustrative examples. The Yearly Compass self-link uses a spaced title; rename the copied file to 2027 Yearly Compass.md or retarget that link to your actual next review note. No plugin, native import or sync configured.'),
('Mobile / browser compatibility','XLSX works best in desktop spreadsheet layout; wide Tracker and charts may require horizontal scrolling on mobile. Native Sheets formula tests apply to originals; app visual layout varies. Plain Markdown and the PDF can be viewed without importing a database.')])
header(c,7,'Seven days','Print, mark, review','Standalone blank 7-day worksheet included; manual fields and explicit missing states.')
y=H-160
steps=[('1. Plan one action','Write the milestone and action/cue. Choose planned days rather than a daily streak.'),('2. Record the seven days','Mark Done, Missed, Rest/Exempt or leave blank for not yet recorded. Do not mark a blank as a missed day. Use actual minutes only when observed.'),('3. Check the denominator','At close, verify planned days, done, missed and rest. For weekly scorecard use done/target, with explicit target 1–7; for planned-record review use done/(done+missed) only when all planned outcomes recorded. If no planned days, leave ratio blank.'),('4. Review time','Available tracked hours and planned category total are manual inputs; buffer=available−planned. Actual minus plan may be positive or negative. These are observations not instructions.'),('5. Decide one change','Write next action and review date; avoid changing every variable at once. No productivity guarantee.')]
for a,b in steps:y=label(c,a,y);y=block(c,b,y)-3
c.setFillColor(HexColor(L));c.roundRect(42,y-83,W-84,78,7,fill=1,stroke=0);wrap(c,'Try the separate 7-DAY-REVIEW-WORKSHEET.pdf',54,y-22,W-108,13,15,'Helvetica-Bold',T);wrap(c,'Print the single-page worksheet at fit-to-page, or annotate a PDF copy. The guide does not require printing or a paid app.',54,y-48,W-108,10.5,14);c.showPage()
guide_page(c,8,'Troubleshooting & proof','Keep blank, zero and held distinct','Three spreadsheet alternatives are bounded manual reviews, not a year-long system',[
('Blank / held values','A wholly empty Tracker row stays blank. Missing required name, category, date or numeric input becomes held. If target zero, goal/habit holds; completed 0 is valid only with other required fields. Duplicate habit-week or category-week keys hold. A held row does not contribute verified metrics.'),
('Dashboard and chart','Choose the provided category labels. Changing a category requires changing validation, review formulas and chart labels together; do not just rename the breakdown. Empty goal/habit averages and category rates are blank; time sums show zero until records are added. Dashboard aggregates all weeks.'),
('Proof for original examples','All 15 retained template files matched old ZIP and current individual sources byte-for-byte. Exact three spreadsheet sources have historical native Google Sheets missing-input/zero/restoration checks, with chart metadata; native visual rendering unverified. New blank derivatives preserve formulas, initial blank/zero caches and chart/validation. No native re-import claimed here.'),
('Independent local checks','All 16 source example rows recomputed independently; 67 numeric/status/dashboard/chart cells compared. 1,235 blank formula text and cache comparisons passed, 3 header-only CSVs matched original headers. No native Notion/Obsidian import, integration or sync claim.'),
('Boundaries','No real user habits, health, investment, financial or productivity guarantees. Use fictional examples as arithmetic practice and choose an appropriate personal or work goal independently. No promise of time saved, sales, or outcomes.')])
c.save()
# 7-day standalone original print worksheet
w=canvas.Canvas(str(G/'7-DAY-REVIEW-WORKSHEET.pdf'),pagesize=(W,H));w.setAuthor('Peedeefff');w.setTitle('Seven-Day Reset — Printable Worksheet')
header(w,1,'Printable worksheet','Seven-day reset','One action, one capacity check, one next decision. Write in your own copy.')
y=H-153
def ln(labeltxt,y):
    w.setFont('Helvetica-Bold',10);w.setFillColor(HexColor(T));w.drawString(42,y,labeltxt);w.setStrokeColor(HexColor('#AEC8C7'));w.line(215,y-2,570,y-2);return y-24
for f in ['Week starting / review date','Goal and measure','Baseline / target','One action and cue','Available tracked hours','Planned hours / buffer']:y=ln(f,y)
# Table, 7 rows
columns=[('Day',45),('Planned?',70),('Result',103),('Plan min',63),('Actual min',68),('Evidence / note',179)]
x0=42;x=x0;h=26
w.setFillColor(HexColor(T));w.rect(x0,y-24,528,24,fill=1,stroke=0)
for title,width in columns:w.setFont('Helvetica-Bold',9);w.setFillColor(HexColor('#FFFFFF'));w.drawString(x+5,y-16,title);x+=width
y-=24
for j,d in enumerate(['Mon','Tue','Wed','Thu','Fri','Sat','Sun']):
    x=x0;w.setFillColor(HexColor(L if j%2==0 else '#FFFFFF'));w.rect(x0,y-h,528,h,fill=1,stroke=0)
    for k,(title,width) in enumerate(columns):
        w.setStrokeColor(HexColor('#BDD5D1'));w.rect(x,y-h,width,h,stroke=1,fill=0)
        if k==0:w.setFont('Helvetica-Bold',10);w.setFillColor(HexColor(IN));w.drawString(x+5,y-17,d)
        x+=width
    y-=h
y-=17;y=wrap(w,'Result: D done / M missed / R rest or exempt / blank = not recorded. Do not treat unfinished records as zero.',42,y,528,9.4,12)-5
for f in ['Target / done / missed / exempt','Done / target (if complete)','Planned / actual hours','Actual minus planned hours','One change / next review']:y=ln(f,y)
wrap(w,'Manual planning and review only. Use one consistent time unit; convert minutes to hours separately. If missing required observations, leave rate blank and review. No promised outcome.',42,70,528,8.7,10);w.showPage();w.save()
# original cover art
im=Image.new('RGB',(1600,1000),N);d=ImageDraw.Draw(im);font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(n,b=False):return ImageFont.truetype(bold if b else font,n)
d.rounded_rectangle((75,72,275,124),16,fill=A);d.text((94,82),'PEEDEEFF',font=ft(27,True),fill=N)
d.text((75,165),'2027',font=ft(160,True),fill=A);d.text((75,340),'RESET STARTER',font=ft(94,True),fill='white')
d.text((80,480),'One goal. One experiment. One first-week review.',font=ft(34),fill='#D5ECE7')
for j,(n,b) in enumerate([('03','XLSX workflows'),('06','Note / CSV kits'),('07','Day worksheet')]):
    x=80+j*500;d.rounded_rectangle((x,610,x+440,850),25,fill=L);d.text((x+35,638),n,font=ft(104,True),fill=T);d.text((x+36,773),b,font=ft(29,True),fill=N)
d.text((82,920),'Blank + examples  •  Notion / Obsidian alternatives  •  Illustrated guide  •  Silent tutorial',font=ft(25),fill='white')
im.save(B/'COVER.png')
