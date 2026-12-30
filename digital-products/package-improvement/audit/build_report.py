"""Create styled bundle report from checked CSVs, without private account data."""
import csv, json, pathlib, xlsxwriter
from collections import Counter
from xlsxwriter.utility import xl_col_to_name
p=pathlib.Path(__file__).resolve().parent
data=list(csv.DictReader((p/'package-inventory.csv').open(encoding='utf-8-sig')))
market=list(csv.reader((p/'market-research.csv').open()))
upgraded=list(csv.reader((p/'upgraded-listings.csv').open()))
historical_upgrades=list(csv.reader((p/'historical-upgrades.csv').open()))
coverage={r['Original package']:r for r in csv.DictReader((p/'package-upgrade-coverage.csv').open())}
storefront={r['Product']:r for r in csv.DictReader((p/'storefront-recheck.csv').open())}
assert len(data)==47 and len(market)>=11
w=xlsxwriter.Workbook(str(p/'bundle-report.xlsx'),{'strings_to_urls':False,'strings_to_formulas':False})
w.set_properties({'title':'Peedeefff Bundle Product & Market QA','comments':'Maintained by Shantaram; original sources; draft pricing only.'})
head=w.add_format({'bold':True,'bg_color':'#E8EEF0','font_color':'#172934','text_wrap':True,'valign':'vcenter','bottom':2,'bottom_color':'#007C83'})
txt=w.add_format({'text_wrap':True,'valign':'top','font_color':'#172934','bottom':1,'bottom_color':'#E8EEF0'})
num=w.add_format({'num_format':'0.00','valign':'top','bottom':1,'bottom_color':'#E8EEF0'})
integer=w.add_format({'num_format':'0','valign':'top','bottom':1,'bottom_color':'#E8EEF0'})
title=w.add_format({'bold':True,'font_size':23,'font_color':'#12383D','text_wrap':True,'valign':'vcenter'})
label=w.add_format({'bold':True,'font_color':'#12383D','text_wrap':True,'valign':'vcenter','bg_color':'#E8EEF0'})
metric=w.add_format({'bold':True,'font_size':19,'font_color':'#007C83','valign':'vcenter','num_format':'0'})
note=w.add_format({'text_wrap':True,'valign':'top','font_color':'#172934'})
def table(name,headers,rows,widths,numeric=(),rowheight=82):
 s=w.add_worksheet(name);s.hide_gridlines(2);s.set_tab_color('#007C83');s.freeze_panes(1,1);s.autofilter(0,0,len(rows),len(headers)-1);s.set_row(0,34);s.write_row(0,0,headers,head)
 for j,wide in enumerate(widths):s.set_column(j,j,wide)
 for i,row in enumerate(rows,1):
  s.set_row(i,rowheight)
  for j,v in enumerate(row):
   if j in numeric and v not in ('',None):
    try:s.write_number(i,j,float(v),num if '.' in str(v) else integer);continue
    except (ValueError,TypeError):pass
   s.write_string(i,j,str(v or ''),txt)
 return s
s=w.add_worksheet('Overview');s.hide_gridlines(2);s.set_tab_color('#007C83');s.set_column('A:A',31);s.set_column('B:B',19);s.set_column('C:F',19)
s.merge_range('A1:F2','PEEDEEFF / Bundle upgrade report',title)
s.merge_range('A3:F3','30 Dec 2026 IST • Maintained by Shantaram • Quality-first, not volume-first',note)
s.set_row(2,29)
items=[('Existing verified product types',1870,'Factory baseline — no sales attribution'),('Factory convenience ZIPs',37,'All CRC and catalog hashes passed'),('Original Gumroad listings visible',10,'All ten individual public descriptions/INR prices verified; sales/downloads unverified'),('Nested charted workbook entries',74,'Chart metadata, not native visual test'),('ZIPs with guides',37,'Guide content needs first-use review'),('ZIPs with standalone visuals',6,'Original visuals; other packs have charted workbooks'),('Tutorial videos in existing ZIPs',0,'Actual tutorial creation is the top quality gap'),('Comparable listing/service observations',len(market)-1,'Asking prices and review signals only; no unit sales'),('QA-ready upgraded bundles',len(upgraded)-1,'Draft listing; no sales or marketplace publication')]
for i,(k,v,n) in enumerate(items,4):
 s.set_row(i,30);s.write(i,0,k,label);s.write_number(i,1,v,metric);s.merge_range(i,2,i,5,n,note)
s.merge_range('A14:F14','Priority: useful, competitive workflow bundles',label)
s.merge_range('A15:F16','Freelancer delivery/time, digital delivery QA, salon resource + attendance, then return/repair counter. Use a tested most-valuable tool and manual, real worked example, original visual and actual tutorial. Time saved: unmeasured until benchmarked.',note)
s.set_row(14,30);s.set_row(15,30)
s.merge_range('A18:F18','Workflow and status',label)
s.merge_range('A19:F20','Read Upgraded Listings → Bundle Plan → Market Research → Historical Upgrades → Upgrade Queue. The 37 original source ZIPs remain intact. Draft price is not a guarantee that anyone will buy; competitor ratings are not unit sales.',note)
s.merge_range('A22:F22','Measured proof required',label);s.merge_range('A23:F24','Compare manual and tool on matched synthetic tasks; record setup, median repeat timing and errors. Report check count separately, not as minutes saved. Native editor/runtime compatibility must be explicit.',note)
drafts=[d for d in data if d['group']=='Factory convenience draft'];live=[d for d in data if d['group']!='Factory convenience draft']
drafts=sorted(drafts,key=lambda d:(-int(d['priority_score']),d['product']))
keys=['product','batch','priority','priority_score','price_usd','customer','pain','core_tool','honest_descriptor','workflow','time_reduction_hypothesis','improvement','status','url_or_path']
h=['Package','Batch','Priority','Score /12','Draft USD','Target buyer','Recurring business problem','Most valuable tool / files','Buyer-facing description','How to use','Time-reduction hypothesis / benchmark','Required upgrade','Marketplace state','Source ZIP path']
table('Bundle Plan',h+['Enhanced coverage state','Enhanced bundle link'],[[d[k] for k in keys]+[coverage[d['product']][k] for k in ('Enhanced coverage state','Enhanced bundle link')] for d in drafts],[33,9,28,11,13,31,48,56,60,58,76,72,33,62,48,66],(3,4),114)
keys2=['product','zip_crc','catalog_hash_match','zip_bytes','zip_members','workbooks','workbooks_charted','nested_workbook_crc','guide_in_zip','guide_beside_zip','visual_in_zip','visual_beside_zip','video_in_zip','video_beside_zip','sha256','zip_members_exact']
table('Delivery Evidence',['Package','ZIP CRC','Catalog hashes','ZIP bytes','Members','Workbook count','Charted','Nested CRC','Guide inside','Guide beside','Visual inside','Visual beside','Tutorial inside','Tutorial beside','SHA256','Exact members'],[[d[k] for k in keys2] for d in drafts],[35,12,23,15,12,13,13,15,48,36,39,36,16,16,42,76],(3,4,5,6),95)
table('Market Research',market[0],market[1:],[30,43,18,26,47,66,44,34,68,60],(),100)
keys3=['product','competitor_context','competitor_source','competitor_status','breadth_score','pain_score','market_evidence_score','integrity_score','guide_score','priority_score','improvement']
table('Upgrade Backlog',['Package','Historical comparable context','Evidence file/link','Evidence status','Breadth','Pain','Market','Integrity','Guide','Total /12','Recommended improvement'],[[d[k] for k in keys3] for d in drafts],[33,76,60,47,12,12,12,12,12,12,75],tuple(range(4,10)),115)
kl=['product','status','url_or_path','price_usd','customer','core_tool','honest_descriptor','workflow','time_reduction_hypothesis','improvement']
table('Historical Gumroad',['Product','Historical status','Listing URL','Historical USD','Customer','Core tool','Description','How to use','Benchmark hypothesis','Next action','Current public status','Observed INR','Observed IST date','Observed detail','Download and sales proof'],[[d[k] for k in kl]+[storefront[d['product']][k] for k in ('Public storefront status','Displayed INR price','Observed IST date','Observed detail','Download or sales proof')] for d in live],[31,44,46,14,30,45,60,56,75,70,42,16,18,75,48],(3,11),108)
table('Upgrade Queue',['Bundle','Owner-value focus','Status','Next proof','Proposed price','Evidence'],[
 ['Freelance Time & Client Delivery Preflight','Check time records and handoff evidence before billing','QA READY — listing draft','6 exact examples + 6 blank editions; 18-check sheet native tested 2 restored edits; 9-page PDF; 59s silent tutorial; verified 27-member ZIP','$3.99 proposed','SHA-256 131e0db1de121bd8dd1f401ec59904862ec681483dfd26b7cc18757fa354ddae; 9,484 blank formula/cache checks; time savings unmeasured; native blank runtime unverified'],
 ['Digital Download Delivery QA','Catch invalid paths and delivery size issues before listing','QA READY — listing draft','2 exact examples + 2 blank editions (native populated/restored); 6 CLI tools; 2 practice ZIPs; 9-page PDF; 36s tutorial; verified 67-member ZIP','$2.49 proposed','100 Node tests + 4 worked calls; 3,430 identical blank formulas/caches; 5,000 empty input cells; 10 repeated local CLI runs median 0.2252s; no human time baseline; 2 native blank population/restoration tests pass; native visual unverified'],
 ['Salon Appointment & Resource Review','Identify attendance and staff/station exceptions','QA READY — listing draft','4 exact examples + 4 blank editions (4 native populated/restored); 8-page PDF with 12 review checks; 64s original tutorial; 21-member ZIP','$1.99 proposed','4,450 blank formula/cache checks; 54 native KPI values; 6 synthetic state comparisons; 10 salon sources reviewed; no human time savings or real booking'],
 ['Return Ledger Preflight', 'Find incorrect return allocation or contradictory integer records', 'QA READY — listing draft', '4 exact examples + 4 blank editions (native populated/restored); 12 review questions; 8-page PDF; 64s original silent tutorial; verified 21-member ZIP', '$2.49 proposed', '8,259 blank formula/cache checks; 323 native comparisons; 245 independent arithmetic/cache checks; 29 row states; no real refunds or measured human time savings'],
 ['Repair Counter Record Preflight', 'Detect a missing accessory alias, excessive release or contradictory receipt/reservation record before human review', 'QA READY — listing draft', '4 exact example + 4 blank XLSX; 12 review questions; 8-page manual; 64s original tutorial; verified 21-member ZIP', '$1.99 proposed', '8,055 blank formula/cache checks; 299 native comparisons; 28 independent row states and 168 numeric/blank output comparisons; no actual repair or measured human time savings'],
 ['2027 Reset Starter Pack — First-Week Edition', 'Time-sensitive first-week planning, goal/experiment/capacity check', 'QA READY — listing draft', '6 XLSX, 3 Notion CSV/MD/SVG kits with blank CSVs, 3 Obsidian note alternatives, 8-page PDF, 1-page worksheet, 71s demo; 35 members', '$1.49 proposed', '15 original source bytes verified; 1,235 blank formula/cache, 67 independent sample comparisons; 47 native formula/KPIs, 6 explicit zero/missing tests, all restored. No automatic sync/time savings claim'],
 ['Parcel Measurement Record Preflight', 'Check conflicting supplied geometry and evidence without shipping actions', 'QA READY — listing draft', '4 exact example + 4 blank XLSX; guide with 12 review questions, 65s original tutorial; verified 21-member ZIP', '$1.99 proposed', '6,457 blank formula/cache checks; 264 native formula/KPI comparisons; independent 30 row statuses/183 values. No human time or shipping cost claims'],
 ['Manuscript Revision Record Preflight', 'Reconcile supplied chapter counts and exact cross-reference target/occurrence evidence before editorial handoff', 'QA READY — listing draft', '2 exact examples + 2 native-tested blanks; 8-page illustrated guide / 12 review questions; 63s original tutorial; 15-member ZIP', '$1.49 proposed', '1,824 static blank formula/cache checks, 26 independent rows/135 checks and 121 native formula/KPI comparisons. No actual manuscript or human time savings.'],
 ['Timecode Record Preflight', 'Review supplied symbolic drop-label index and exact rational rounding drift before handoff', 'QA READY — listing draft', '2 exact B45 examples + 2 native-tested blanks, 8-page guide /12 review checks, 64s original silent tutorial, 15-member ZIP', '$1.99 proposed', '3,422 static blank formula/cache; 16 source rows/158 independent outputs; 197 native comparisons and eight restored populations. No actual media or timing assurance.'],
 ['Print Measurement Review', 'Check supplied directional pixel density and trim/bleed record discrepancies before handoff', 'QA READY — listing draft', '2 exact B13 examples + 2 native-tested blanks, 8-page guide/12 review checks, 64s silent tutorial, 15-member ZIP', '$1.99 proposed', '3,018 static formula/cache checks, 22 source rows/191 comparisons, 228 native formula/KPI/chart/edge comparisons and eight populations restored. No file inspection/print certification.'],
 ['Trip Share Records v1.1', 'Reconcile supplied expense shares and documented settlement balances; mixed-case identity defect fixed', 'QA READY — listing draft', '2 corrected B14 examples + 2 native-tested corrected blanks,8-page guide/12 review checks,64s tutorial,16-member ZIP', '$0.99 proposed', '1,222 static formula/cache; 23 source rows/104 independent values; original case bugs reproduced, corrected 222 native comparisons and 8 population/mutation restores. No payment routing.'],
 ['Booklet Record Preflight', 'Compare supplied logical counts and individually named ordinal claims', 'QA READY — listing draft', '2 exact B43 examples + 2 native-tested blanks, 8-page guide/12 review checks, 64s silent tutorial, 15-member ZIP', '$1.29 proposed', '4,622 static comparisons; 14 rows/195 independent values; 375 native checks; 6 mutations and 2 populations restored. No PDF or print production.'],
 ['Kitchen Batch Records', 'Review supplied proportional quantities and separately recorded observed yield', 'QA READY — listing draft', '2 exact B12 examples + 2 native-tested blanks, 8-page guide/12 review checks, 64s silent tutorial, 15-member ZIP', '$0.99 proposed', '1,221 static formula/cache checks; 22 rows/99 independent values; 957 native comparisons, ten mutations and two populations restored. No food safety, cooking or production advice.'],
 ['Label Layout Record Preflight v1.1', 'Compare declared bounded strip counts and two-axis reference claims; case alias gate corrected', 'QA READY — listing draft', '1 exact strip example + 1 corrected scale example, 2 native-tested blank editions, 8-page guide/12 checks, 64s silent tutorial, 16-member ZIP', '$1.49 proposed', '6,230 blank formula/cache; 15 source rows/275 independent; original case bug reproduced, corrected 2,434 native comparisons, nine mutations and two populations restored. No actual layout/print/cut/calibration.'],
 ['Historical Gumroad originals (10)', 'Upgrade individual original HTML products privately; preserve live listings', '10 PRIVATE FUNCTIONAL DRAFTS — ALL BROWSER QA PENDING', 'All ten upgraded privately; ApplyBoard last: 68 full script, 81 mock UI, 2,235 independent comparisons; guide/video. Actual intended browser validation required on all ten. Continue factory pack backlog separately.', 'QuoteDesk $2.99 / ClientFlow $1.49 / ScopeGuard $1.99 / HabitPulse $1.49 / FocusWeek $1.49 / SubWatch $1.49 / PocketPlan $1.49 / ContentSprint $1.49 / CampaignLink $0.99 / ApplyBoard $1.49 proposed; live prices unchanged', '144 distinct historical market observations across ten reviews; free alternatives; no item unit sales, marketplace edit, spend or public paid-source payload.'],
 ['Remaining factory packs', 'Research, improve and verify each', 'QUEUED', '15 of 37 source areas enhanced; 22 remain. Next Sprite Metadata Record B36; numeric metadata/evidence only, no actual media editing.', 'Unvalidated', 'Inventory is not marketplace confirmation']
 ],[42,64,22,70,24,58],(),80)
table('Upgraded Listings',upgraded[0],upgraded[1:],[36,38,35,60,54,88,86,85,70,44,88,18,65,38,60,55],(11,),160)
table('Historical Upgrades',historical_upgrades[0],historical_upgrades[1:],[30,14,14,35,54,52,82,78,84,81,60,86,67,70,65,65],(1,2),160)
# Simple metric graphic (not an implied revenue/demand forecast).
chart=w.add_chart({'type':'column'})
chart.add_series({'name':'Existing ZIP assets','categories':"=Overview!$A$9:$A$11",'values':"=Overview!$B$9:$B$11",'fill':{'color':'#007C83'},'border':{'none':True},'data_labels':{'value':True}})
chart.set_title({'name':'Delivery asset coverage'});chart.set_legend({'none':True});chart.set_y_axis({'min':0,'major_unit':10});chart.set_size({'width':600,'height':300});s.insert_chart('A26',chart)
# Original repo-inspired release dashboard; formulas retain canonical source tabs.
ds=w.add_worksheet('Release Dashboard')
ds.hide_gridlines(2);ds.freeze_panes(3,0);ds.set_tab_color('#006B66');ds.set_column('A:H',17);ds.set_row(2,36);ds.set_row(4,34)
ink='#163447';teal='#006B66';paper='#E8F4F1';white='#FFFFFF'
dt=w.add_format({'bold':True,'font_size':22,'bg_color':ink,'font_color':white,'valign':'vcenter','text_wrap':True})
db=w.add_format({'bg_color':paper,'font_color':'#4D636B','text_wrap':True,'valign':'vcenter'})
dl=w.add_format({'bold':True,'bg_color':paper,'font_color':ink,'align':'center','valign':'vcenter','text_wrap':True})
dv=w.add_format({'bold':True,'font_size':23,'bg_color':paper,'font_color':teal,'align':'center','valign':'vcenter','num_format':'#,##0'})
dh=w.add_format({'bold':True,'font_size':13,'bg_color':ink,'font_color':white,'valign':'vcenter'})
nfmt=w.add_format({'bold':True,'num_format':'0','bg_color':paper,'font_color':teal,'align':'center'})
holdfmt=w.add_format({'bold':True,'num_format':'0','bg_color':'#FFeed2','font_color':ink,'align':'center'})
ds.merge_range('A1:H2','PEEDEEFF  |  Release readiness',dt)
ds.merge_range('A3:H3','Live view of canonical report • QA-ready drafts are not listings, sales or release approval',db)
covered=sum(x['Enhanced coverage state'].startswith('ENHANCED COVERAGE') for x in coverage.values())
pending=sum('browser qa pending' in str(x[13]).lower() for x in historical_upgrades[1:])
cleared=sum('browser qa complete' in str(x[13]).lower() for x in historical_upgrades[1:])
cards=[('VERIFIED PRODUCT TYPES',"='Overview'!B5",1870),('MARKET OBSERVATIONS',"='Overview'!B12",len(market)-1),('FACTORY QA-READY BUNDLES',"='Overview'!B13",len(upgraded)-1),('HISTORICAL PRIVATE DRAFTS',"=COUNTA('Historical Upgrades'!A2:A11)",len(historical_upgrades)-1)]
for j,(name,f,v) in enumerate(cards):
 c=j*2;ds.merge_range(4,c,4,c+1,name,dl);ds.merge_range(5,c,6,c+1,'',dv);ds.write_formula(5,c,f,dv,v)
ds.merge_range('A9:D9','01  Factory source areas',dh);ds.merge_range('E9:H9','02  Historical release gate',dh)
for c,h in [(0,'Coverage'),(1,'Areas'),(4,'Browser QA status'),(5,'Drafts')]:ds.write(9,c,h,head)
for r,l,f,v,fr in [(10,'Enhanced',"=COUNTIF('Bundle Plan'!O2:O38,\"ENHANCED COVERAGE*\")",covered,nfmt),(11,'Remaining',"='Overview'!B6-B11",len(drafts)-covered,nfmt),(12,'Original areas',"='Overview'!B6",len(drafts),nfmt)]:
 ds.write(r,0,l,txt);ds.write_formula(r,1,f,fr,v)
for r,l,f,v in [(10,'Pending',"=COUNTIF('Historical Upgrades'!N2:N11,\"*browser QA pending*\")",pending),(11,'Cleared (explicit status)',"=COUNTIF('Historical Upgrades'!N2:N11,\"*browser QA complete*\")",cleared),(12,'Original products',"='Overview'!B7",len(live))]:
 ds.write(r,4,l,txt);ds.write_formula(r,5,f,holdfmt,v)
ds.merge_range('A14:H14','Coverage tracks original source areas; one bundle may cover two. Browser gate is explicit completion only. Pending is not sale-ready.',db);ds.set_row(13,36)
for label,domain,values,anchor in [('Factory source-area coverage',"'Release Dashboard'!$A$11:$A$12","'Release Dashboard'!$B$11:$B$12",'A15'),('Historical real-browser release gate',"'Release Dashboard'!$E$11:$E$12","'Release Dashboard'!$F$11:$F$12",'E15')]:
 c=w.add_chart({'type':'column'});c.add_series({'categories':'='+domain,'values':'='+values,'fill':{'color':teal},'data_labels':{'value':True}});c.set_title({'name':label});c.set_legend({'none':True});c.set_y_axis({'name':'Count','min':0});c.set_size({'width':445,'height':280});ds.insert_chart(anchor,c)
ds.merge_range('A32:H33','Review canonical source records and QA evidence. No confirmed sales are inferred from product types, competitor asking prices or checks.',db)
w.close()
print(p/'bundle-report.xlsx')
