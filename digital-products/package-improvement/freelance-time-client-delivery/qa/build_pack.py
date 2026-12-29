from pathlib import Path
import json,hashlib,shutil,zipfile
import openpyxl as xl
import xlsxwriter
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth
P=Path(__file__).resolve().parents[1]; B=P/'buyer'; Q=P/'qa'; G=B/'03-guide-and-review'
SRC=P.parents[2]/'batch27'/'sheets'
if not SRC.exists():SRC=P.parent.parent/'batch27'/'sheets'
N='#122D3B'; T='#087F78'; A='#F3AC58'; L='#E6F5F2'; IN='#233849'; M='#536E7B'
modules=[
('01','Session boundary & pauses','freelance-session-boundary-pause-net-split','Split a session at an explicit boundary','One session, one interior boundary, at most 2 pause intervals. Minutes on a supplied elapsed-minute axis.',
 'Row 6: 1410 to 1470, boundary 1440. Pause [1430,1450) overlaps both sides. Each 30-minute side loses 10. Net before 20, after 20, total 40; union pause 20.',
 'F6:G6 = 1410,1470; H6 = 1440; J6 = 1; M6:N6 = 1430,1450. Independently observed W6:X6 = 20,20.',
 'Z6 = Split matched; AB6:AE6 = 20,20,40,20. In a copy, N6 1450 to 1440 gives after 30 and total 50; original independent claim remains 20, so hold the mismatch.',
 ['Set one session key and a strictly interior boundary; make the elapsed axis explicit.','Record every pause within the two-slot limit, with unique evidence.','Compare independent before/after values; hold mismatch or missing evidence.']),
('02','Overlap & exclusive allocation','freelance-overlap-exclusive-minute-allocation','Separate exclusive from contested time','Exactly 2 distinct, evidenced project sessions within one declared window; half-open intervals.',
 'Row 6: window [0,120), project A [0,60), B [30,90). A only 30, B only 30, contested 30, union 90. Summed session minutes 120 would double-count 30.',
 'F6:G6 = 0,120; K6:L6 = 0,60; P6:Q6 = 30,90. Distinct project and session aliases.',
 'S6 = Pair arithmetic recorded; U6:Y6 = 30,30,30,90,120. P6 30 to 60 yields 0 contested, 60 A only, 30 B only, 90 union and 90 summed. Do not assign contested time automatically.',
 ['Confirm both sessions and the enclosing interval are complete.','Separate distinct project aliases, record evidence per session.','Review contested intersection and unique union before any external reconciliation.']),
('03','Rounding comparison','freelance-rounding-level-minute-comparison','Compare pooled and per-session rounding','1–3 explicit durations per client/day/policy, increment 1–60 minutes; round upward as a declared arithmetic convention only.',
 'Row 6: 7 + 7 exact minutes = 14. Increment 15. Separate ceilings 15+15=30; pooled ceiling 15; difference 15.',
 'F6 = 15; G6 = 2; J6 = 7; M6 = 7; R6 = Per-session; S6 = 30.',
 'U6 = Rounding matched; W6:Z6 = 14,30,15,15. J6 7 to 0 gives 7,15,15,0; old recorded result stays 30 and mismatch is held.',
 ['Declare grouping and rounding convention; do not infer client policy.','Enter all 1–3 independently evidenced durations, including explicit zero.','Compare exact, separate, pooled totals against independent recorded result.']),
('04','Rate-window split','freelance-rate-version-window-minute-split','Confirm coverage before fictional point totals','Exactly 2 independently evidenced effective windows, integer fictional points/minute. Not currencies or actual billing.',
 'Row 6: session [0,60), V1 [0,30) at 2, V2 [30,60) at 3. 30+30 covered, no gap/overlap, points 60+90=150.',
 'F6:G6 = 0,60; J6:K6 = 0,30; L6 = 2; O6:P6 = 30,60; Q6 = 3; T6:V6 = 30,30,150.',
 'AC6 = Rate split matched; AE6:AL6 = 30,30,60,0,0,60,90,150. Row 7 shows overlap 10; point totals blank. Hold rather than double-count.',
 ['Confirm exact version labels and independently recorded session bounds.','Ensure two effective windows cover each minute once; diagnose overlap/gap.','Compare per-window minutes and synthetic point claim only if coverage is exact.']),
('05','Retainer carry reconciliation','freelance-retainer-carry-cohort-expiry-cap','Audit expiry, priority and capacity','Exactly 2 explicit carry cohorts, cutoff ordinal, priorities, cap, fresh allowance and one usage record; minutes only.',
 'Row 6: cutoff 10, cohort A 40 expires at 10 (excluded), B 40 expires at 20 (eligible). Cap 60, fresh 60, usage 90. Use B 40 + fresh 50; fresh left 10, no overage.',
 'F6:I6 = 10,60,60,90; M6:N6 = 40,10; R6:S6 = 40,20; O6/T6 priorities 1/2.',
 'V6 = Carry arithmetic recorded. X6:AI6 = 0,40,40,0,40,0,0,40,50,0,10,0. In copy N6 10 to 11 makes A eligible; cap excludes 20 and priority changes use.',
 ['Confirm supplied expiry cutoff and explicit policy/usage evidence.','Check both cohort IDs and distinct priorities; expiry at cutoff is excluded.','Review accepted/used/expired/excluded and fresh/overage separately.']),
('06','Time export revision delta','freelance-time-export-revision-delta-reconcile','Reconcile a replacement rather than add it','One prior/current revision pair, 1–2 replacement segments, independently recorded signed adjustment; explicit confirmed void only.',
 'Row 6: prior 60, two replacement segments 20 and 35, current total 55. Signed adjustment must be 55 − 60 = −5. Row 7 claim 55 confuses new total with delta.',
 'G6 = 60; I6 = Replacement; J6 = 2; M6 = 20; P6 = 35; W6 = −5. Distinct prior/current revisions and evidence.',
 'Y6 = Adjustment matched; AA6:AB6 = 55,−5. Row 7 is Held adjustment mismatch; W7 55 to −5 in a disposable example copy resolves the recorded mismatch. Do not change independent evidence just to force a pass.',
 ['Check prior/current revision and stable record key; not a second independent work session.','Reconcile all explicit replacement segments or documented complete void.','Verify signed adjustment, not replacement total; retain mismatch for review.'])
]
# Auxiliary review worksheet. No actual approval state; explicit evidence or N/A reason.
checkfile=G/'Delivery-Preflight-18-checks.xlsx';wb=xlsxwriter.Workbook(checkfile)
wb.set_properties({'title':'Delivery Preflight — 18 Review Checks','author':'Peedeefff','comments':'Original auxiliary workflow checklist; no transactions.'})
ws=wb.add_worksheet('Review'); ds=wb.add_worksheet('Summary'); ws.hide_gridlines(2);ds.hide_gridlines(2)
title=wb.add_format({'bold':True,'font_size':20,'font_color':'white','bg_color':N,'valign':'vcenter'})
head=wb.add_format({'bold':True,'font_color':'white','bg_color':T,'text_wrap':True,'valign':'vcenter'})
inputf=wb.add_format({'font_color':IN,'bg_color':'white','bottom':1,'bottom_color':'#D8E8E6','text_wrap':True,'valign':'vcenter'})
calc=wb.add_format({'bg_color':L,'font_color':T,'bold':True,'text_wrap':True,'valign':'vcenter'})
hint=wb.add_format({'font_color':M,'text_wrap':True,'valign':'vcenter'})
warn=wb.add_format({'bg_color':'#FCE2D8','font_color':'#992C1D'})
ws.merge_range('A1:G1','DELIVERY PRE-FLIGHT   |   18 REVIEW CHECKS',title);ws.set_row(0,40)
ws.merge_range('A3:G3','Work through only applicable modules. Choose Pass, Hold or N/A; Pass needs a reference and N/A needs a reason. Blank is Open, never passed.',hint);ws.set_row(2,36)
ws.write_row('A5',['Check ID','Module','Review question','Disposition','Evidence alias / N/A reason','Reviewer note','Recorded review state'],head);ws.set_row(4,34)
for j,w in enumerate([12,30,73,16,33,35,24]):ws.set_column(j,j,w)
for n,m in enumerate(modules):
  for q,question in enumerate(m[-1]):
    r=6+n*3+q;ws.set_row(r-1,38)
    ws.write_row(r-1,0,[f'{m[0]}-{q+1}',m[1],question],inputf)
    for j in (3,4,5):ws.write_blank(r-1,j,None,inputf)
    f=f'=IF(D{r}="","Open",IF(EXACT(D{r},"Hold"),"Held",IF(EXACT(D{r},"Pass"),IF(LEN(TRIM(E{r}&""))>0,"Pass recorded","Held missing evidence"),IF(EXACT(D{r},"N/A"),IF(LEN(TRIM(E{r}&""))>0,"N/A documented","Held missing reason"),"Held invalid choice"))))'
    ws.write_formula(r-1,6,f,calc,'Open')
ws.data_validation('D6:D23',{'validate':'list','source':['Pass','Hold','N/A'],'error_type':'stop'})
ws.conditional_format('G6:G23',{'type':'text','criteria':'containing','value':'Held','format':warn})
ws.freeze_panes(5,3);ws.autofilter('A5:G23')
ds.set_column('A:A',4);ds.set_column('B:B',37);ds.set_column('C:C',18);ds.set_column('D:D',15)
ds.merge_range('B2:J2','REVIEW SUMMARY   |   documented states only',title);ds.set_row(1,42)
for i,(lab,formula,val) in enumerate([('Total review checks','=COUNTA(Review!A6:A23)',18),('Pass with reference','=COUNTIF(Review!G6:G23,"Pass recorded")',0),('Documented N/A','=COUNTIF(Review!G6:G23,"N/A documented")',0),('Held','=COUNTIF(Review!G6:G23,"Held*")',0),('Open','=COUNTIF(Review!G6:G23,"Open")',18)],5):
    ds.write(i,1,lab,calc);ds.write_formula(i,2,formula,calc,val);ds.set_row(i,25)
ds.merge_range('B23:J24','These are manually recorded review states, not proof of client approval, timesheet correctness, billing eligibility or completion. Read the cited evidence and resolve held rows before external action.',hint)
ch=wb.add_chart({'type':'column'});ch.add_series({'name':'Review states','categories':'=Summary!$B$7:$B$10','values':'=Summary!$C$7:$C$10','values_data':[0,0,0,18],'fill':{'color':T}})
ch.set_title({'name':'Review states'});ch.set_y_axis({'min':0,'max':18,'major_unit':3});ch.set_legend({'none':True});ch.set_size({'width':570,'height':285});ds.insert_chart('E5',ch)
wb.close()

# Guide and cover design, with direct workbook-preview images.
def wrap(c,txt,x,y,width,sz=10.5,lead=15,font='Helvetica',color=IN):
    c.setFont(font,sz);c.setFillColor(HexColor(color))
    for paragraph in txt.split('\n'):
      line=''
      for word in paragraph.split():
        new=(line+' '+word).strip()
        if stringWidth(new,font,sz)>width and line:c.drawString(x,y,line);y-=lead;line=word
        else:line=new
      if line:c.drawString(x,y,line);y-=lead
      y-=3
    return y
W,H=612,792
def header(c,num,kicker,title,sub=None):
    c.setFillColor(HexColor(N));c.rect(0,H-133,W,133,fill=1,stroke=0)
    c.setFillColor(HexColor(A));c.rect(42,H-38,38,6,fill=1,stroke=0);c.setFont('Helvetica-Bold',10);c.setFillColor(HexColor('#FFFFFF'));c.drawString(90,H-37,kicker.upper())
    wrap(c,title,42,H-72,W-84,21,25,'Helvetica-Bold','#FFFFFF')
    if sub:wrap(c,sub,42,H-115,W-84,9.5,12,'Helvetica','#DDEEEA')
    c.setFillColor(HexColor(M));c.setFont('Helvetica',9);c.drawString(42,25,'PEEDEEFF  /  FREELANCE TIME & CLIENT DELIVERY PREFLIGHT');c.drawRightString(W-42,25,f'{num:02d}')
def label(c,txt,y):return wrap(c,txt,42,y,W-84,11,14,'Helvetica-Bold',T)-4
def block(c,txt,y):return wrap(c,txt,42,y,W-84,10.5,14.5)
manual=G/'START-HERE-Guide.pdf';c=canvas.Canvas(str(manual),pagesize=(W,H));c.setTitle('Freelance Time & Client Delivery Preflight | Start Here');c.setAuthor('Peedeefff')
header(c,1,'Quick start','Freelance Time & Client Delivery Preflight','Six independent workbook checks, two editions, one reusable review checklist')
y=H-166
y=label(c,'The one workflow',y);y=block(c,'Collect complete, independently referenced time records → check the relevant module → investigate discrepancies → document the review state. This toolkit does not capture work automatically or make client, payroll, billing, payment or policy decisions.',y)
for i,(a,b) in enumerate([('01–02 / Prepare','Start from blank workbooks or a disposable copy of the worked examples. Open the Start Here tab first.'),('03 / Review','Use only relevant checks. Record each review in Delivery-Preflight-18-checks.xlsx with an alias or N/A reason.'),('04 / Learn','Use the silent tutorial and the six dashboard previews. The 18 checklist items are a repeatable checklist, not a measured time saving.')]):
    c.setFillColor(HexColor(L));c.roundRect(42,y-49,W-84,46,6,fill=1,stroke=0);wrap(c,a,53,y-16,140,10.5,14,'Helvetica-Bold',T);wrap(c,b,192,y-15,W-244,9.8,12);y-=59
y-=5;y=label(c,'Open in your spreadsheet app',y);y=block(c,'Excel: open the XLSX file and enable normal automatic formula calculation. Google Sheets: upload a private copy to Drive, Open with Google Sheets; verify displayed formulas and chart before use. No macro or API key. Native Sheets testing applies to exact example sources only; blank derivatives and new checklist are locally verified, not native tested.',y)
y=label(c,'Your working copy',y);block(c,'Save a separate copy for each review period. Enter only the white inputs in Tracker; teal columns contain formulas. The blank edition has 200 prepared records (rows 6–205). Extra capacity needs formulas, validation, ranges and dashboard updates together; use a new copy if unsure.',y);c.showPage()
for i,m in enumerate(modules,2):
    no,name,slug,goal,scope,example,cells,result,steps=m
    header(c,i,'Module '+no,name,goal);y=H-159
    y=label(c,'Scope and record grain',y);y=block(c,scope,y)
    y=label(c,'Worked example (actual example workbook, row 6)',y);y=block(c,example,y)
    y=label(c,'Open Tracker and locate these cells',y);y=block(c,cells,y)
    y=label(c,'Read the result and test the counterexample',y);y=block(c,result,y)
    y=label(c,'Your three review checks',y)
    for j,step in enumerate(steps,1):y=block(c,f'{j}. {step}',y)
    img=B/'04-preview'/(slug+'.png');im=Image.open(img);maxh=max(65,y-61);iw,ih=im.size;scale=min((W-84)/iw,maxh/ih)
    c.drawImage(ImageReader(im),42,y-ih*scale,width=iw*scale,height=ih*scale,mask='auto')
    c.showPage()
header(c,8,'Run the preflight','From records to a documented review','The checklist has 18 named questions: three per module. Count coverage, not time savings.')
y=H-160
for labeltxt,body in [
('Step 1 | Choose modules','For a typical revision, begin with module 06. If source timing crosses a boundary or overlaps another project, review 01 or 02 first. Use 03, 04 or 05 only when the supplied record and policy scope match. No cross-file links or automated aggregation.'),
('Step 2 | Reconstruct evidence','Use unique fictional-style aliases for source evidence and the associated logical keys. Keep any real private records in your own authorized system; do not place confidential client details in shared workbook copies. Distinct evidence means a reference to an independent source, not an invented approval.'),
('Step 3 | Work in Tracker','Copy the exact labels from Start Here for allowed states. Distinguish explicit zero from missing. Check the Review state and Known required marker. A complete-looking row with held state is not a pass; a known key can remain in denominator even without an administrative ID.'),
('Step 4 | Read Dashboard','The top cards summarize all prepared rows; breakdown/chart counts are limited to the three labels displayed. Change only the group-label cells in column B below BREAKDOWN to match your groups; do not duplicate labels or replace formulas. A zero count is no recorded key in that outcome, not proof nothing is missing.'),
('Step 5 | Document','Use the 18-check checklist. Pass requires a nonblank source reference; N/A requires an explicit reason. Hold remains held. Manually review each reference. Do not send, charge or change any external record based solely on this workbook.')]:
    y=label(c,labeltxt,y);y=block(c,body,y)-4
c.showPage()
header(c,9,'Troubleshooting & proof','Resolve holds without losing evidence','What the workbook can and cannot establish')
y=H-160
for labeltxt,body in [
('Blank output or held missing ID','Fill the actual record ID, logical key and evidence cells. An empty row stays empty; missing or duplicate evidence is not a zero. Do not create fictitious references. Zero is valid only where the workbook explicitly permits it.'),
('Mismatch after an edit','Recheck independent observed facts rather than changing a claim to achieve a match. Use the example copy for test edits, restore original values after practice. Compare half-open intervals, cutoff equality, bounds and version labels.'),
('Chart appears empty or stale','Confirm formulas are intact, automatic calculation is enabled, and that the chart group labels match your Tracker entries. A blank working copy intentionally starts with zero review counts. Native visual appearance varies; no live sync.'),
('Exceeded the bounded layout','Do not omit extra intervals, cohorts or segments to fit. Use another appropriate record workflow. These six modules have strict finite slots and 200 prepared rows each.'),
('Verification evidence','Six original sources privately imported into Google Sheets with 18 isolated mutation/restoration scenarios. The carry workbook had 2,810 formula-value comparisons. Exact example sources, source-proof file and chart previews included. Blank editions preserve formulas and chart structure; checklist and derivatives tested locally only. No guarantee of real data, contract compliance, time savings or money.')]:
    y=label(c,labeltxt,y);y=block(c,body,y)-5
c.showPage();c.save()
# original cover artwork, no stock image
im=Image.new('RGB',(1600,1000),N);d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(n,b=False):return ImageFont.truetype(bold if b else font,n)
d.rounded_rectangle((75,72,275,124),16,fill=A);d.text((94,82),'PEEDEEFF',font=ft(27,True),fill=N)
d.text((74,180),'FREELANCE TIME',font=ft(76,True),fill='white');d.text((75,270),'& CLIENT DELIVERY',font=ft(69,True),fill='white');d.text((75,350),'PREFLIGHT',font=ft(80,True),fill=A)
d.text((80,480),'Six formula checks. Two workbook editions.',font=ft(33),fill='#D5ECE7')
for j,(n,b) in enumerate([('06','Workflows'),('12','XLSX editions'),('18','Review checks')]):
    x=80+j*500;d.rounded_rectangle((x,610,x+440,850),25,fill=L);d.text((x+35,638),n,font=ft(104,True),fill=T);d.text((x+36,773),b,font=ft(31,True),fill=N)
d.text((82,920),'Editable XLSX  •  Worked examples  •  Illustrated guide  •  Silent tutorial',font=ft(28),fill='white')
im.save(B/'COVER.png')
