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
    c.setFillColor(HexColor(M));c.setFont('Helvetica',9);c.drawString(42,25,'PEEDEEFF  /  TRIP SHARE RECORDS');c.drawRightString(W-42,25,f'{n:02d}')
def label(c,txt,y):return wrap(c,txt,42,y,W-84,11,14,'Helvetica-Bold',T)-4
def block(c,txt,y):return wrap(c,txt,42,y,W-84,10.5,14.5)
def page(c,n,kicker,title,sub,sections,img=None):
    header(c,n,kicker,title,sub);y=H-159
    for a,b in sections:y=label(c,a,y);y=block(c,b,y)-3
    if img:
        im=Image.open(img);iw,ih=im.size;fac=min((W-84)/iw,max(48,y-57)/ih)
        c.drawImage(ImageReader(im),42,y-ih*fac,width=iw*fac,height=ih*fac,mask='auto')
    c.showPage()
c=canvas.Canvas(str(G/'START-HERE-Guide.pdf'),pagesize=(W,H));c.setAuthor('Peedeefff');c.setTitle('Trip Share Records — Start Here')
page(c,1,'Quick start','Trip Share Records','Two independent record reconciliation modules, v1.1 corrected blank and worked editions',[
('Purpose','Record and reconcile explicitly supplied expense shares and independently documented transfers or opening net snapshots. The workbook does not calculate a fair split, tell anyone what to pay, suggest payment routing, transfer funds, verify receipts or provide financial/legal advice. No real names, bank information or accounts.'),
('01 | Learn','Open each worked example as a disposable copy. Review numeric match and deliberate hold cases. The two files are independent; no data sync or automatic settlement generation.'),
('02 | Record','Use a blank edition for each compatible record set. White input cells and seafoam calculated fields are distinguished. Supply integer minor-unit amounts and evidence aliases. Keep currencies separate and use consistent plain-text participant aliases; case variants are one identity.'),
('03 | Review','Match is an arithmetic review only; held states preserve missing/duplicate/contradictory evidence. Use the 12 questions to record unresolved facts. Never replace a missing input with zero.'),
('Compatibility','Open XLSX with automatic calculation in Excel or upload a private copy to Google Drive and Open with Google Sheets. 200 prepared rows 6–205. Preserve formulas, filters, validation and dashboard ranges.')])
page(c,2,'Module 01','Explicit expense share reconciliation','One paid expense, one currency, one to three supplied participant shares.',[
('Declared inputs','Tracker A:M row ID, expense ID, authoritative revision, payer alias, currency (USD/EUR/INR), positive paid integer minor units, 1–3 unique participant aliases and their whole nonnegative explicit share amounts, evidence alias. Payer must be a participant. Use distinct expense ID even across different revisions; do not sum incompatible currencies.'),
('Actual row6','USD paid minor units F6=1000; payer D6=P1; G:H P1/400, I:J P2/600, K:L P3/0. Explicit total=400+600+0=1000. Net = amount paid by participant minus own share. O:Q = +600, −600, 0, sum zero. N Shares matched. No implied payment or fair split.'),
('Actual row7','INR 500, payer P2, P1 share200 and P2 share300, no third participant or share. O:Q = −200,+200,blank. Explicit 0 is distinct from the unused blank slot. Different currency stays independent.'),
('Dashboard','11 reviewed expense rows; 2 recorded matches, 9 other review rows. Chart counts matched and held rows by recorded currency, not money or currency-converted totals.')],B/'04-preview'/'trip-expense-explicit-share-reconcile.png')
page(c,3,'Module 01 / exception review','Keep share totals and evidence explicit','Invalid, contradictory or missing facts suppress the whole expense net.',[
('Row8: share total mismatch','Paid1000, shares100+200=300. Whole expense held; O:Q blank. Do not prorate or infer residual payer responsibility.'),
('Rows9–12: duplicate or absent payer','Repeated participant P1 (row9); same expense E5 both rows10–11; payer P2 absent from shares (row12). All held. Keep one unambiguous authoritative current version per expense.'),
('Rows13–16: missing and zero','Row13 missing amount for supplied participant; row14 paid0 invalid (positive paid required); row15 missing administrative ID even though expense facts present; row16 missing evidence. Each held with arithmetic blank. An explicit zero share on row6 is a legitimate known amount. Unused slot must have both alias and amount blank.'),
('Practice with original examples','Historical native H6 400→399 held total mismatch and dashboard [11,1,10]; restore. Clear A6 held record ID; restore. Repeat M7=EV1 duplicates evidence and holds both affected transactions; restored. Manual checking must not be interpreted as actual agreement.'),
('Literal references','V1.1 normalizes participant alias comparisons with UPPER for duplicate detection, payer membership and net arithmetic. P1/p1 is one identity, not two; repeated aliases held. IDs/evidence conservatively case-insensitive. Use consistent plain-text aliases (avoid wildcards/whitespace). More than three participants unsupported; never truncate an expense.')])
page(c,4,'Module 02','Opening roster and recorded transfer balance','One approved opening snapshot, one declared currency, one editable UTC cutoff.',[
('Enter opening rows FIRST','Tracker A:J record ID,type,currency,opening participant,opening signed integer net,transfer payer/payee/amount/time, evidence. A6 starting opening row; C6 currency authority for all rows. One unique opening participant per row; no transfer fields. Approved opening snapshot/version evidence supplied by user, all opening nets sum exactly zero.'),
('Actual source opening','Rows6–8 USD, P1 −600, P2 +400, P3 +200 =0. User-supplied sign convention: negative owes, positive is owed, solely a fictional record representation. K Opening valid, L Opening accepted. This is not an instruction to pay.'),
('Record later documented transfers','Transfer rows leave opening fields empty; distinct payer/payee must be approved roster aliases. Positive whole minor units, evidence and UTC timestamp at/before cutoff. Dashboard C3 fictional default 2027-01-15 12:00 UTC; set desired declared cutoff before use. Enter only later records; no opening date inferred or validated.'),
('Actual rows9–10','T1 P1→P2 200, T2 P1→P3 100; both Jan10 12:00 UTC, distinct evidence. For accepted record add amount to payer and subtract from payee. P1 −600+200+100=−300; P2 400−200=200; P3 200−100=100; total0. No recommended future transfers.')],B/'04-preview'/'trip-settlement-record-balance-reconcile.png')
page(c,5,'Module 02 / exception review','Read two separate review states','A valid transfer input can still fail roster or cutoff conditions.',[
('Actual row11–17 exceptions','Self transfer P1→P1; EUR within USD roster; P4 absent (input Transfer valid, final Held transfer or roster); Jan20 timestamp after Jan15 cutoff; repeated evidence EV7 in rows15–16; missing record ID row17. None contributes to balance.'),
('Input versus final review','K input review evaluates row fields and initial conditions. L final outcome also checks complete zero-sum approved opening roster and known payer/payee. With any invalid opening or nonzero opening sum, all opening rows Held opening roster and transfers held; net total and chart balances blank, not zero.'),
('Actual dashboard','12 reviewed, 3 accepted openings, 2 transfers recorded, 7 held. C10 net0 from valid roster only. Chart P1 −600→−300, P2 +400→+200, P3 +200→+100, P4 blank (not in roster). Four editable display aliases; if roster exceeds four, update displayed labels manually; summary counts include all entered rows.'),
('Practical constraints','All opening rows first, one declared snapshot and currency; no cross-workbook import, FX or automatic reconciliation from shares file. Set cutoff before reviewing. V1.1 self-transfer check compares UPPER aliases, matching roster lookup case-insensitivity: P1 to p1 is held, not an accepted record. Keep consistent spelling and distinct identities. Unknown/held is not confirmed payment.')])
header(c,6,'Review record','12 trip record reconciliation checks','Printable questions: mark open / held / reviewed / not applicable with evidence or reason.')
y=H-150
for title,steps in [('01 Expense record',['Confirm one unique expense ID, current revision and independent evidence.','Declare one currency and positive integer minor-unit paid amount.','Record one to three distinct participants including exact payer alias.','Require nonnegative explicit shares; unused slot has both fields empty.','Recompute share sum exactly equal paid amount; check net sum zero.','Review held mismatch, missing or duplicate facts; no invented split.']),('02 Opening and later transfer records',['Confirm opening rows first and one approved snapshot, currency and evidence.','Check unique roster identities, signed integer opening nets and total zero.','Supply UTC cutoff and only entered later documented transfer records.','Check distinct known payer/payee, positive integer amount and unique evidence.','Apply recorded plus-to-payer/minus-to-payee arithmetic; total stays zero.','Review held final outcomes and unknown chart labels; never route payments.'])]:
 y=label(c,title,y)
 for step in steps:
  c.setStrokeColor(HexColor(T));c.rect(43,y-4,9,9,stroke=1,fill=0);y=wrap(c,step,61,y,W-103,9.8,12)-2;c.setStrokeColor(HexColor('#BFD5D1'));c.line(61,y-3,W-42,y-3);y-=11
c.showPage()
page(c,7,'Worked contrast','Known zero is not missing evidence','Four actual fictional source cases and analytical boundaries.',[
('Share row6 | Explicit zero','P3 entered share0; P3 net0. Payer P1 paid1000 and share400 → +600; P2 share600 → −600. Zero-sum comparison, not a transfer plan.'),
('Share row7 | Unused slot','Third participant and third amount blank; third net blank. Different declared currency INR; keep totals and nets separate from USD. Row13 missing entered participant share amount produces held blank, not zero.'),
('Settlement | Valid zero total','Opening sum −600+400+200=0. Accepted recorded changes sum zero; resulting −300+200+100=0. P4 displayed without roster entry remains blank. Valid zero roster participant possible, unknown alias is not zero.'),
('Settlement | Invalid roster','Independent boundary: opening net +1 with another net0 gives nonzero sum, so opening roster unavailable; no resulting balance values. In the source row13 P4 not an opening participant; transfer input valid, final held.'),
('Never infer a next payment','Reconciliation only compares supplied facts against finite integer arithmetic; the files never communicate, request or execute transfers, choose payment routing or resolve disputes.')])
page(c,8,'Troubleshooting & proof','Review recorded facts only','No real transactions, financial/legal advice or account information.',[
('Minor-unit model','Whole signed opening nets −100,000,000..100,000,000; paid/transfer amounts positive up to100,000,000; explicit shares0..100,000,000. Each currency independently declared. The workbook neither formats or converts currency values nor decides the correct unit scaling.'),
('Missing and duplicated evidence','Whole empty Tracker rows remain blank. Duplicate admin/expense/evidence checks are conservative case-insensitive. V1.1 fixes mixed-case participant pseudo duplicates and self-transfer: exact normalized UPPER comparisons; currency and type remain strict. Keep one literal spelling and distinct aliases. Source receipt references manually recorded, not verified.'),
('Dashboard issues','Shares report counts by currency; counts can genuinely be zero without any rows. Settlement balance chart blank with invalid/missing roster, true zero with known explicit zero. Editable cutoff C3 and four roster display labels; no opening date inference.'),
('Verification scope','Original B14 source shares historical native import tested three restored mutations; settlement original 413 Calc comparisons. Both original case-alias defects reproduced natively before repair. V1.1 corrected derivatives only modify Tracker target comparisons; reverse patch matches original byte-for-byte. Blank/demo structures verified 1,222 formula/cache cells and retained charts/validation. Native v1.1 QA tracked separately.'),
('Independent proof','23 actual example rows and 104 independently evaluated arithmetic, gate, KPI and chart comparisons; eight further analytical boundary cases (four case-normalization) are not fresh runtime tests. Twelve checks are countable, not time or sales guarantees.')])
c.save()
im=Image.new('RGB',(1600,1000),N);d=ImageDraw.Draw(im);font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(n,b=False):return ImageFont.truetype(bold if b else font,n)
d.rounded_rectangle((75,72,275,124),16,fill=A);d.text((94,82),'PEEDEEFF',font=ft(27,True),fill=N)
d.text((74,195),'TRIP SHARE',font=ft(100,True),fill='white');d.text((75,315),'RECORDS',font=ft(105,True),fill=A)
d.text((80,480),'Explicit shares and documented transfer record checks',font=ft(32),fill='#D5ECE7')
for j,(n,b) in enumerate([('02','Workflows'),('04','XLSX editions'),('12','Review checks')]):
 x=80+j*500;d.rounded_rectangle((x,610,x+440,850),25,fill=L);d.text((x+35,638),n,font=ft(104,True),fill=T);d.text((x+36,773),b,font=ft(31,True),fill=N)
d.text((82,920),'Editable XLSX  •  Worked examples  •  Illustrated guide  •  Silent tutorial',font=ft(28),fill='white');im.save(B/'COVER.png')
