from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth
P=Path(__file__).resolve().parents[1];B=P/'buyer';G=B/'03-guide-and-review'
N='#122D3B';T='#087F78';A='#F3AC58';L='#E6F5F2';IN='#233849';M='#536E7B';W,H=612,792
modules=[
('01','Order discount remainder audit','return-order-discount-largest-remainder-audit','Compare integer allocations without losing the residual','Exactly three distinct fictional order lines; whole nonnegative gross and discount in a consistent minor unit. Distinct priorities 1–3 break equal-remainder ties; smaller priority first. No actual pricing or discount recommendation.',
 'Row 6: gross 100,100,100; total 300, discount 2. Floors of 2×100/300 all 0; integer remainder numerators 200 each. Two units remain. Priority 1 then 2 means allocations 1,1,0; net 99,99,100. Sum 2 preserved.',
 'F6=2, I6/N6/S6 gross 100, J6/O6/T6 priorities 1/2/3, K6/P6/U6 claims 1/1/0. Explicit line/order evidence required.',
 'W6=Allocation matched; Y6:AL6 gives total 300, floors 0,0,0, remainders 200,200,200, leftover 2, allocation 1,1,0, net 99,99,100. Row 7 claims 0,1,1: same total but wrong priority allocation, held. Row 8 unequal gross 100/200/300, discount 7, computed 1/2/4. Invalid zero gross or discount above gross holds blank.',
 ['Check three distinct lines, complete evidence and positive total gross.','Confirm supplied integer discount and priority permutation; recompute remainder allocation.','Compare each line claim, never just order total.']),
('02','Partial quantity cumulative allocation','return-partial-quantity-cumulative-minor-unit-allocation','CORE  /  Preserve residual across two chronological events','One original net record N and positive original quantity Q, exactly two independently evidenced events with increasing positive sequence and whole nonnegative quantities. Combined quantity cannot exceed original. No actual returns or entitlement.',
 'Row 6: N=100, Q=3, quantities q1=1, q2=2. First floor(100×1/3)=33. Cumulative floor(100×(1+2)/3)=100. Second = 100−33=67. Separate floor(100×2/3)=66 would leave a one-unit discrepancy.',
 'F6=100, G6=3. J6=1, K6=1, L6=33; O6=2, P6=2, Q6=67. Supply independent evidence and stable original/event aliases; no duplicate records.',
 'S6=Allocation matched; U6:Z6=33,100,67,100,0,0. Row 7 claims second 66: held mismatch but actual calculated second 67. Row 8 quantities 1,1: 33,66,33,66,34,1; residual 34 units and 1 quantity. Rows 11/12 invalid combined quantity or non-increasing sequence with blank outputs.',
 ['Check original net and quantity with independent original reference.','Check two event aliases/evidence and increasing chronology, combined quantity ≤ original.','Compare both event claims using cumulative difference; inspect residual units/quantity.']),
('03','Split tender origin cap review','return-split-tender-origin-cap-audit','Separate individual origin constraints from pooled totals','Exactly two distinct fictional origin aliases. Each captured amount, prior settled amount, later recorded amount is nonnegative integer; prior ≤ capture. Pooled comparison is diagnostic only, never reallocation or real tender method advice.',
 'Row 6: A capture 60, prior 50, later 20; remaining 10, excess 10. B capture 40, prior 0, later 10; remaining 40, excess 0. Pooled remaining 50 vs later 30 looks within pooled cap, but A exceeds its individual cap.',
 'G6:H6:I6=60,50,20; L6:M6:N6=40,0,10. Both tender evidence aliases and scope evidence required.',
 'Q6=Held origin cap excess; S6:Z6=10,40,10,0,50,30,1,0. Pooled flag 1 but both-origin flag 0. Row 7 later A10/B20 fits both; S7:Z7=10,40,0,0,50,30,1,1. Row 8 explicit all-zero facts valid. Row 11 prior above capture is held blank.',
 ['Confirm distinct aliases, nonnegative captured/prior/later quantities and source references.','Evaluate each origin remaining and excess independently.','Treat pooled flag as diagnostic only; never transfer capacity or authorize a payment.']),
('04','Cash vs noncash recovery','return-cash-versus-noncash-recovery-reconcile','Keep independently recorded components and signed outputs distinct','One synthetic recovery record in the same supplied unit. Nonnegative recorded refund/freight/processing, received cash fee credit and noncash recovery; compare two independent signed claims. Not a profit, tax or accounting assessment.',
 'Row 6: gross recorded outflow 1000+200+100=1300. Received cash fee credit 50, cash cost 1250. Noncash recovery 400, adjusted impact 850. Noncash 400 is not cash returned.',
 'H6:J6=1000,200,100; K6=50; L6=400; N6/O6 claims 1250/850. F6 and G6 exact fictional unit, recovery and claim evidence.',
 'Q6=Recovery arithmetic matched; S6:W6=1300,50,400,1250,850. Row 7 claims cash cost 850: held because 850 is adjusted impact, not cash cost. Row 8 gross 0, credit 50, recovery 100 gives signed cash −50 and adjusted −150; negative signs are preserved and do not imply profit or authorization. Unit mismatch holds blank.',
 ['Confirm shared explicit unit and independently recorded components.','Keep cash credit and noncash recovery separate.','Compare both signed claims; do not infer value, entitlement, refund or financial result.'])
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
    c.setFillColor(HexColor(M));c.setFont('Helvetica',9);c.drawString(42,25,'PEEDEEFF  /  RETURN LEDGER PREFLIGHT');c.drawRightString(W-42,25,f'{n:02d}')
def label(c,txt,y):return wrap(c,txt,42,y,W-84,11,14,'Helvetica-Bold',T)-4
def block(c,txt,y):return wrap(c,txt,42,y,W-84,10.5,14.5)
c=canvas.Canvas(str(G/'START-HERE-Guide.pdf'),pagesize=(W,H));c.setAuthor('Peedeefff');c.setTitle('Return Ledger Preflight — Start Here')
header(c,1,'Quick start','Return Ledger Preflight','Four bounded integer-record checks, blank and worked-example workbook editions')
y=H-165;y=label(c,'Purpose',y);y=block(c,'Audit supplied arithmetic in a fictional consistent integer minor unit. Four independent mechanisms distinguish a matched claim, a valid mismatch, held malformed data and an explicit zero. No actual money movement, refund approval, accounting/tax treatment or return eligibility decision is provided.',y)
for a,b in [('01 | Learn','Open the example workbook in a disposable copy. Read Start Here, then use Tracker and Dashboard.'),('02 | Review','Pick the relevant bounded module. Enter complete, independent facts and claims (not derived-as-observed). Use unique aliases rather than real account or customer details.'),('03 | Document','Use the 12 review questions in this guide. Investigate holds; keep independent source evidence and do not alter it to make a row pass.')]:
    c.setFillColor(HexColor(L));c.roundRect(42,y-49,W-84,46,6,fill=1,stroke=0);wrap(c,a,54,y-16,115,10.5,14,'Helvetica-Bold',T);wrap(c,b,169,y-15,W-221,9.8,12);y-=58
y=label(c,'Open and preserve formulas',y);y=block(c,'Excel: open XLSX with automatic calculation. Google Sheets: upload a private copy and open with Google Sheets, then verify displayed formulas/validation/charts. White cells are editable inputs, seafoam cells are calculated. 200 prepared rows (6–205) per module. Do not omit inputs or extend only one column; use another appropriate review process for larger layouts.',y)
y=label(c,'Minor unit means a whole abstract integer here',y);block(c,'All amounts are synthetic counts in one consistent unit, not currency amounts, tax rates or accounting entries. Use whole source minor-unit integers for comparisons, never mixed denominations or decimal amounts; the workbook does not perform conversion. Modules are independent, no auto transfer or ledger sync.',y);c.showPage()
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
header(c,6,'Review record','12 named checks for recorded arithmetic','Printable check aid: mark open / held / reviewed / not applicable, with independent reference or reason.')
y=H-150
for m in modules:
    y=label(c,m[0]+'  '+m[1],y)
    for j,step in enumerate(m[-1],1):
        c.setLineWidth(1);c.setStrokeColor(HexColor(T));c.rect(43,y-4,9,9,stroke=1,fill=0)
        y=wrap(c,step,61,y,W-103,10,12)-2;c.setStrokeColor(HexColor('#BFD5D1'));c.line(61,y-3,W-42,y-3);y-=13
c.showPage()
header(c,7,'Core worked comparison','Same integer, different outcome','Four synthetic cases in partial quantity allocation; not a financial or time-savings benchmark.')
y=H-162
states=[('Matched full allocation','Row 6','100 net, quantity 3; first 1 = 33, second 2 = 67, total 100, residual 0.'),('Held mismatch, arithmetic remains','Row 7','Identical supplied quantities, independent second claim 66. Calculation still 67; mismatch held. Do not overwrite source evidence.'),('Matched partial allocation','Row 8','First 1 = 33, second 1 = 33, total 66. Remaining original 34 units and quantity 1.'),('Held malformed / chronology','Rows 11–12','Combined quantity exceeds original or second sequence is not later. Calculated outputs blank, not 0.')]
for a,b,d in states:
    c.setFillColor(HexColor(L));c.roundRect(42,y-89,W-84,87,7,fill=1,stroke=0)
    wrap(c,a,54,y-17,W-108,13,16,'Helvetica-Bold',T);wrap(c,b+' — '+d,54,y-41,W-108,10.5,14);y-=99
y=label(c,'Cross-module contrasts',y);block(c,'Order discount row 7 has matching total but wrong line allocation. Split tender row 6 passes the pooled test but exceeds an individual origin cap. Cash recovery row 7 confuses adjusted impact with cash cost. All three are held. These distinct contrasts are examples of what a record preflight surfaces, not a guarantee of error detection.',y);c.showPage()
header(c,8,'Troubleshooting & proof','Resolve evidence before relying on a match','Do not use these worksheets to send money, book a return, determine eligibility or decide taxes.')
y=H-160
for a,b in [('Blank output versus explicit zero','Completely empty rows return blank. Malformed records withhold results; valid mismatch can retain calculated values. Explicit zero is a supplied integer, not a missing entry.'),('Double-count or residual mismatch','Recheck event sequence, original quantity and cumulative calculation. Compare independent claims, not just totals. Preserve source references. Do not adjust original facts or evidence to force a match.'),('Dashboard labels and data','Top cards count known required keys and held input. Derived quantity charts include comparable calculated rows even when independent claim mismatches; not totals of authorized outcomes. Change only three displayed group label cells in Dashboard B below BREAKDOWN to exact groups. Blank charts intentionally have no comparable quantities. Do not mix units.'),('Finite scope','Each module handles its declared finite records: three lines, two events, two origins, or one recovery record. If additional facts exist, do not omit them; use an appropriate separate review. No actual transaction, ledger posting or payment integration.'),('Verification scope','Four exact B33 example sources passed 13 isolated native Google Sheets edits/restorations and 8,259 full formula-value comparisons. Four blank derivatives preserve 8,259 formula texts, empty inputs and zero/blank caches; native re-import not claimed here. Local preview PNGs examined; native visual appearance unverified. No claim of sales, time savings, actual refunds, financial or accounting compliance.')]:
    y=label(c,a,y);y=block(c,b,y)-4
c.showPage();c.save()
im=Image.new('RGB',(1600,1000),N);d=ImageDraw.Draw(im);font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(n,b=False):return ImageFont.truetype(bold if b else font,n)
d.rounded_rectangle((75,72,275,124),16,fill=A);d.text((94,82),'PEEDEEFF',font=ft(27,True),fill=N)
d.text((74,195),'RETURN LEDGER',font=ft(90,True),fill='white');d.text((75,315),'PREFLIGHT',font=ft(105,True),fill=A)
d.text((80,480),'Integer evidence checks, not refund authorization.',font=ft(33),fill='#D5ECE7')
for j,(n,b) in enumerate([('04','Workflows'),('08','XLSX editions'),('12','Review checks')]):
    x=80+j*500;d.rounded_rectangle((x,610,x+440,850),25,fill=L);d.text((x+35,638),n,font=ft(104,True),fill=T);d.text((x+36,773),b,font=ft(31,True),fill=N)
d.text((82,920),'Editable XLSX  •  Worked examples  •  Illustrated guide  •  Silent tutorial',font=ft(28),fill='white')
im.save(B/'COVER.png')
