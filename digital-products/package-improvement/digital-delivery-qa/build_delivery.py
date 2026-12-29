"""Build a reproducible convenience pack from original Batch28 sources; offline only."""
from pathlib import Path
import csv,json,hashlib,zipfile,shutil,subprocess,tempfile,re,textwrap,time,statistics
from PIL import Image,ImageDraw,ImageFont,ImageChops,ImageStat
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from openpyxl import load_workbook
OUT=Path(__file__).resolve().parent; ROOT=OUT.parent.parent; SRC=ROOT/'batch28'
P='digital-package-portable-path-collision-audit'; B='digital-package-measured-attachment-byte-budget'
H={P:'e3df747aedff3b83022b9f3594a980bec56a9611d67a8d6caabc8f2b911119a2',B:'c481c9591380fc57c8b7c7361aea3c1da6b67b416cf1bbd2436236a89d5b0ccc'}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def wr(p,s):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8')
def js(p,x):wr(p,json.dumps(x,indent=2,ensure_ascii=False)+'\n')
def cmd(a,**kw):return subprocess.run([str(x) for x in a],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,**kw)
def cz(p,items):
 with zipfile.ZipFile(p,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
  for n,b in sorted(items):
   assert not n.startswith('/') and '..' not in n.split('/')
   i=zipfile.ZipInfo(n,(2026,1,1,0,0,0));i.compress_type=zipfile.ZIP_DEFLATED;i.external_attr=0o644<<16;z.writestr(i,b,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
 with zipfile.ZipFile(p) as z:
  assert z.testzip() is None and z.namelist()==sorted(n for n,b in items)
  for n,b in items:assert z.read(n)==b
 return p.stat().st_size
def cwrite(p,h,r):
 with p.open('w',newline='',encoding='utf-8') as f:w=csv.writer(f);w.writerow(h);w.writerows(r)
tmp=tempfile.TemporaryDirectory(prefix='delivery-qa-',dir=OUT)
ST=Path(tmp.name);K=ST/'buyer';K.mkdir()
W=K/'workbooks';W.mkdir();V=K/'previews';V.mkdir();E=K/'practice';E.mkdir()
for k,n in [(P,'01-Path-collision-audit'),(B,'02-Measured-byte-budget')]:
 p=SRC/'sheets'/(k+'.xlsx');assert sha(p)==H[k];shutil.copy2(p,W/(n+'-worked-example.xlsx'))
 # Generate fresh blank copies from exact original generator; dashboard caches zero.
 import importlib.util
 spec=importlib.util.spec_from_file_location('b28',SRC/'sheets'/'build_sheets.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 m.OUT=W
 def blank(*args,**kwargs):
  a=list(args);a[4]=[];a[8]=[(label,formula,0,kind) for label,formula,value,kind in a[8]];a[12]=lambda group,j:0
  return m._original_make(*a,**kwargs)
 m.make=blank
 (m.paths if k==P else m.bytes_budget)()
 bp=W/(n+'-blank.xlsx');(W/(k+'.xlsx')).rename(bp)
 a=load_workbook(p);b=load_workbook(bp);f1={(s.title,c.coordinate):c.value for s in a for row in s.iter_rows() for c in row if c.data_type=='f'};f2={(s.title,c.coordinate):c.value for s in b for row in s.iter_rows() for c in row if c.data_type=='f'}
 assert f1==f2
 inp=[c for row in b['Tracker'].iter_rows(min_row=6,max_row=205,max_col=9 if k==P else 16) for c in row if c.data_type!='f']
 assert all(c.value is None for c in inp)
 cache=load_workbook(bp,data_only=True);assert all(cache[s][c].value in (None,'',0) for (s,c) in f2)
 print('Blank derivative',n,len(f1))
 js(W/(n+'-blank-proof.json'),{'source_sha256':H[k],'blank_sha256':sha(bp),'exact_formula_texts':len(f1),'empty_input_cells_verified':len(inp),'blank_cache_values_verified':len(f2),'blank_recalc_required':True,'native_blank_tested':False})
for k,n in [(P,P+'.png'),(B,B+'-verified-static.png')]:shutil.copy2(SRC/'sheets'/'previews'/n,V/(('01-Path-dashboard' if k==P else '02-Budget-stored-values')+'.png'))
shutil.copytree(SRC/'code',K/'code',ignore=shutil.ignore_patterns('__pycache__'))
log=cmd(['node','--test','test.mjs'],cwd=K/'code').stdout;assert re.search(r'pass\s+100\b',log) and re.search(r'fail\s+0\b',log);wr(K/'QA-CLI-TESTS.txt',log)
A=[('Guide/Start.txt',b'Fictional practice file. Read Index.csv.\n'),('Guide/Index.csv',b'item,role\nA,guide\nB,worksheet\n'),('Files/Notes.txt',b'Original fictional delivery inventory record.\n'*40)];D=[('Template/Log.csv',b'date,task,status\n2030-01-01,fictional,open\n'),('Template/Readme.txt',b'Practice only. No customer or platform details.\n')]
M=[];L=[]
for slot,name,items in [('S1','Practice-A.zip',A),('S2','Practice-B.zip',D)]:
 p=E/name;packed=cz(p,items);raw=sum(len(v) for _,v in items);M.append((slot,name,raw,packed,sha(p)))
 for rel,val in items:L.append((slot,rel,len(val),hashlib.sha256(val).hexdigest()))
cwrite(E/'Practice-inventory.csv',['slot','relative_name','uncompressed_bytes','sha256'],L);cwrite(E/'Measured-archives.csv',['slot','filename','uncompressed_total_bytes','actual_archive_bytes','sha256'],M)
def pathPayload(names):return {'release':'PRACTICE','version':'V1','completeInventory':True,'files':[{'type':'file','id':f'F{i}','evidence':f'EV{i}','release':'PRACTICE','version':'V1','file':f'FILE-{i}','path':n} for i,n in enumerate(names,1)]}
mx=max(r[3] for r in M);total=sum(r[3] for r in M);rawtotal=sum(r[2] for r in M)
budget={'release':'PRACTICE','edition':'V1','maxCount':2,'perLimit':mx-1,'totalLimit':total+64,'expected':[],'measured':[]}
for i,(slot,name,raw,packed,h) in enumerate(M,1):
 budget['expected'].append({'type':'expected','id':f'I{i}','evidence':f'INV{i}','release':'PRACTICE','edition':'V1','slot':slot,'rawBytes':raw});budget['measured'].append({'type':'measured','id':f'M{i}','evidence':f'MEAS{i}','release':'PRACTICE','edition':'V1','slot':slot,'packedBytes':packed})
def cli(name,slug,data):
 ip=E/(name+'-input.json');js(ip,data);out=json.loads(cmd(['node','run.mjs',slug,ip],cwd=K/'code').stdout);js(E/(name+'-result.json'),out);return out
ph=cli('01-path-hold',P,pathPayload(['Docs/Guide.pdf','docs/guide.pdf','README','README/Guide','Notes.txt']));pc=cli('02-path-clear',P,pathPayload([r[1] for r in L]));bh=cli('03-byte-hold',B,budget);bc=cli('04-byte-alternative-ceiling',B,dict(budget,perLimit=mx))
assert ph['status']=='held' and ph['collisionRecords']==4 and pc['status']=='complete' and pc['clear']==5
assert bh['status']=='held' and bh['countGate'] and not bh['slotGate'] and bh['totalGate'] and bc['status']=='complete' and bc['packedTotal']==total and bc['rawTotal']==rawtotal
checks=['Portable path metadata','Measured attachment count','Measured per-slot ceiling','Measured total ceiling','Compare actual archive vs intended contents','Open each delivered format in intended software','Verify buyer journey in authorized private test','Review listing claim against delivered version']
cwrite(K/'Release-review-template.csv',['review_id','release_alias','revision','check','required','status','evidence_alias','next_action'],[(f'R{i}','','',c,'YES','NOT_TESTED','','') for i,c in enumerate(checks,1)])
cwrite(E/'Worked-review.csv',['check','status','evidence','explanation'],[('Path conflicts','HELD','PATH-01','4 collision records in metadata only'),('Practice paths','PASS','PATH-02','5 clear file records'),('Count','PASS','BYTE-03','2 of cap 2'),('Per-slot','HELD','BYTE-03',f'max {mx}, fictional cap {mx-1}'),('Total','PASS','BYTE-03',f'{total} of fictional cap {total+64}'),('Alternative fictional cap','PASS','BYTE-04','separate illustrative constraint'),('Real buyer journey','NOT_TESTED','NONE','No real account/device/purchase test')])
wr(K/'START-HERE.md', '''# START HERE | Digital Download Delivery QA
1. Read GUIDE.pdf and work on private copies of the two worked examples. White input cells; retain teal formulas. Blank derivatives have identical formula text but must recalculate in your editor; native blank runtime is not tested.
2. Extract supplied harmless practice ZIPs separately into empty folders using your trusted ZIP utility. Compare Practice-inventory.csv and open the text/CSV files.
3. Optional Node 18+ CLI, from code/: node run.mjs digital-package-portable-path-collision-audit ../practice/01-path-hold-input.json ; node run.mjs digital-package-measured-attachment-byte-budget ../practice/03-byte-hold-input.json ; node --test test.mjs
4. Record observations in Release-review-template.csv; HOLD unresolved records and retest corrected revision. No scanner, real-account/device/access or marketplace policy/compliance claim. WALKTHROUGH.mp4 is silent.
''')
wr(K/'LIMITS-AND-SUPPORT.md','Record-based tools only; no scans, automatic extraction, URLs, security, compliance, actual buyer access or sales guarantee. Spreadsheet path model 1–2 components each 1–12 ASCII chars; CLI 1–4 components. Worksheet 200 rows, do not omit evidence to fit. Use authorized non-sensitive metadata and private copies. Prior exact original native arithmetic QA only, no native visuals or Excel claim. Blank derivative formulas must recalculate. Support via verified seller purchase route if published, no consulting or policy promise.\n')
wr(K/'SOURCE-QA.md',(SRC/'sheets'/'NATIVE-QA.md').read_text().split('## digital-edition-logical-item-format-count-reconcile')[0])
# Evidence for actual operation count (not a human elapsed-time estimate).
times=[]
for _ in range(10):
 t=time.perf_counter();res=json.loads(cmd(['node','run.mjs',P,E/'01-path-hold-input.json'],cwd=K/'code').stdout);assert res==ph;times.append(time.perf_counter()-t)
bench={'sample_path_records':5,'unordered_pair_comparisons_naive_manual':10,'cli_invocations_per_run':1,'local_process_startup_included_median_s':round(statistics.median(times),4),'runs':10,'human_manual_baseline_measured':False,'not_time_saved_claim':True}
js(K/'BENCHMARK.json',bench)
# Original graphic design - no external art or audio.
navy='#14283A';cyan='#18C7BE';cream='#F4F7F9';amber='#E3A747';muted='#A8BFCE';ink='#243A4A';reg='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def font(n,b=False):return ImageFont.truetype(bold if b else reg,n)
im=Image.new('RGB',(1600,1200),navy);d=ImageDraw.Draw(im);d.rectangle((0,0,1600,18),fill=cyan);d.text((80,80),'PEEDEEFFF  /  WORKFLOW KIT',font=font(34,True),fill=cyan);d.text((80,190),'DIGITAL DOWNLOAD',font=font(80,True),fill='white');d.text((80,290),'DELIVERY QA',font=font(100,True),fill='white');d.text((80,435),'Two audited workbooks + six offline CLI checks',font=font(35),fill=muted);d.text((80,490),'Practice ZIPs • PDF guide • silent walkthrough',font=font(34),fill=muted)
for i,(num,t) in enumerate([('01','PATH COLLISION'),('02','BYTE BUDGET'),('03','RELEASE REVIEW')]):
 x=80+i*496;d.rounded_rectangle((x,620,x+450,920),radius=30,fill='#203E52',outline=cyan,width=3);d.text((x+28,650),num,font=font(56,True),fill=cyan);d.text((x+28,755),t,font=font(29,True),fill='white')
d.text((80,1020),'Evidence first. Hold unresolved records.',font=font(40,True),fill=amber);d.text((80,1085),'Offline records • no platform approval or sales guarantee',font=font(28),fill=muted);im.save(K/'COVER.png')
pw,phh=A4;pdf=canvas.Canvas(str(K/'GUIDE.pdf'),pagesize=A4,pageCompression=1,invariant=1);pdf.setTitle('Digital Download Delivery QA - Practical Guide');pn=0
def page(title,blocks,table=None):
 global pn
 pn+=1;pdf.setFillColor(HexColor(cream));pdf.rect(0,0,pw,phh,fill=1,stroke=0);pdf.setFillColor(HexColor(navy));pdf.rect(0,phh-112,pw,112,fill=1,stroke=0);pdf.setFillColor(HexColor(cyan));pdf.rect(0,phh-112,8,112,fill=1,stroke=0);pdf.setFont('Helvetica-Bold',11);pdf.drawString(36,phh-30,f'PEEDEEFFF / DELIVERY QA / {pn:02d}');pdf.setFillColor(HexColor('#FFFFFF'));pdf.setFont('Helvetica-Bold',20);pdf.drawString(36,phh-66,title);y=phh-142
 for heading,body in blocks:
  pdf.setFillColor(HexColor(ink));pdf.setFont('Helvetica-Bold',13);pdf.drawString(36,y,heading);y-=20;pdf.setFont('Helvetica',11)
  for line in textwrap.wrap(body,82):pdf.drawString(36,y,line);y-=15
  y-=16
 if table:
  for i,row in enumerate(table):
   pdf.setFillColor(HexColor(navy if i==0 else '#DFECEE'));pdf.rect(36,y-19,pw-72,24,fill=1,stroke=0);pdf.setFillColor(HexColor('#FFFFFF' if i==0 else ink));pdf.setFont('Helvetica-Bold' if i==0 else 'Helvetica',10);pdf.drawString(45,y-10,row);y-=27
 assert y>40,(title,y);pdf.setFillColor(HexColor(navy));pdf.setFont('Helvetica',9);pdf.drawString(36,22,'Original synthetic examples | no actual platform or sales claims');pdf.drawRightString(pw-36,22,str(pn));pdf.showPage()
page('Evidence before release',[('What it does','Two record-based worksheets and six optional Node tools. Detect conservative path metadata collisions, compare measured attachment bytes against separately declared constraints and keep unresolved evidence visible.'),('What you receive','Exact sample-filled XLSX copies and separate static-verified blank derivatives, previews, six CLI modules and fixtures/tests, practice ZIPs, actual measured CSV, four worked CLI results, review CSV, guide, silent video and original cover.'),('Software','Compatible XLSX editor with recalculation, PDF reader and trusted ZIP utility. Optional Node.js 18+; no packages or account required.'),('Limits','No folder scanning, automatic extraction, URL access, security or compatibility certification, actual buyer access or publication.')])
page('A repeatable preflight',[('1. Freeze release','Choose a private release alias and revision. List intended files with independent evidence; use only authorized non-sensitive metadata.'),('2. Path check','Record intended path metadata. Resolve missing identity, unsupported profile, same canonical destination or whole-component prefix collision.'),('3. Actual byte measurements','Measure final saved archive size in integer bytes, not compression estimates. Set count, slot and total constraints from verified applicable requirements.'),('4. Human review','Compare extracted contents, open each delivered format in intended software and verify authorized buyer journey. Record evidence in Release-review-template.csv.'),('5. Hold or repeat','Hold unresolved or untested required checks. Preserve failed evidence, correct source copy, rebuild, remeasure, and repeat. Metadata pass alone is not release readiness.')])
page('Workbook 1: path metadata',[('Tracker input A:I','Record ID, release, revision, file key, requirement, manifest count, complete affirmation, relative path text and evidence. Use white input cells; retain teal formulas.'),('Complete records','Repeat exact declared required count and complete affirmation for each release. Unique record/file aliases. Missing identity or evidence holds.'),('Canonical result','ASCII case-folding and complete component prefixes: Docs/Guide.pdf and docs/guide.pdf collide; README and README/Guide.pdf conflict.'),('Bounds','Worksheet 1-2 components, each 1-12 characters. CLI 1-4 components. Conservative profile does not validate every OS or actual file. Recalculate dashboard in the editor.')])
page('Path worked example',[('Held synthetic metadata','practice/01-path-hold-input.json and result reproduce two different collision mechanisms: 4 collision records, 1 clear. Conflicting names are NOT present in actual archives.'),('Clear practice names','Two actual supplied practice ZIPs contain five original harmless text/CSV files. Input 02-path-clear produces five clear records.'),('Manual practice','Extract the supplied ZIPs separately into empty folders with a trusted utility. Compare Practice-inventory.csv entry names, byte sizes and SHA256. Open all files. Record actual test results.')])
page('Workbook 2: measured bytes',[('Tracker inputs A:P','Record ID, release/edition, slot, requirement, required count, max slot count, per-slot and total ceilings, raw bytes, inventory evidence, observed release/revision/slot, measured packed bytes and measurement evidence. Preserve Q:X formulas.'),('Three independent gates','Count, each slot and total. Overall total below ceiling does not cancel oversized slot. Missing or stale observation holds; measured zero is explicit.'),('Dashboard','Budget preview is a labeled native-confirmed stored-value snapshot. Prior exact source formula arithmetic tested natively; no native visual or cross-device guarantee. Blank derivative requires recalculation.')])
page('Measured practice: two archives',[('Actual measurements','Build generated and CRC/content-checked two synthetic ZIPs. Raw totals are uncompressed byte sums, packed totals are actual saved file size. See Measured-archives.csv.'),('Held fictional limits',f'Count cap 2, per-slot cap {mx-1} bytes, total cap {total+64}. Count and total pass; a slot exceeds deliberate fictional threshold. NOT marketplace limits.'),('Separate illustrative scenario',f'A different fictional per-slot limit {mx} bytes gives a complete mathematical result. Do not change real rules to match this sample.')],['Slot       Uncompressed bytes       Actual ZIP bytes']+[f'{r[0]}           {r[2]}                              {r[3]}' for r in M]+[f'Total       {rawtotal}                              {total}'])
page('Optional CLI and worked results',[('Terminal in code/','Node 18+; no packages or secrets. node --test test.mjs runs all six existing local tools.'),('Path CLI','node run.mjs digital-package-portable-path-collision-audit ../practice/01-path-hold-input.json'),('Budget CLI','node run.mjs digital-package-measured-attachment-byte-budget ../practice/03-byte-hold-input.json'),('Read JSON','Held result can exit normally; inspect status, rows, reason and gates. Invalid input exits nonzero. Four result JSON files are actual executions.'),('Four additional checks','Logical-item/format count, blank/demo roles, mandatory guide reachability and same-route capability conjunction. See per-kit guides. No actual scans or URL checks.')])
page('Release review and troubleshooting',[('Template','Release-review-template.csv has eight required human checks, initially NOT_TESTED. Use independent references only for performed checks; preserve missing/duplicate/stale evidence.'),('Worked review','The synthetic path and slot cases remain held. Real buyer journey remains NOT_TESTED. Alternate fictional limit is separate. No real release claim.'),('Recheck','Freeze corrected version, remeasure actual attachments, rerun path/byte records and verify authorized buyer access and formats.'),('Time reduction','Five names have ten unordered pairs to compare manually. One CLI invocation reports metadata conflicts. See BENCHMARK.json for measured process timing; no manual elapsed baseline or savings claim.')])
page('Exact source and build evidence',[('Workbook provenance','Exact two Batch28 source SHA256 values asserted. Prior native six isolated mutations/restorations, 1,615 byte-budget full baseline values. No native visual/Excel guarantee.'),('Blank examples','Input values cleared only; formula texts compared exactly. Cached formulas must recalculate in editor. Blank variants native not tested.'),('Actual checks','100 Node tests, four worked CLI calls, CRC, file lengths and SHA256, PDF and original captioned video. No audio stream.'),('Before release','Check your actual archive contents, intended software/device targets and authorized buyer journey. Use verified platform requirements, not sample thresholds.')]);pdf.save();assert pn==9
def scene(title,sub,big,details,foot,img=None):
 im=Image.new('RGB',(1280,720),navy);d=ImageDraw.Draw(im);d.rectangle((0,0,1280,9),fill=cyan);d.text((48,32),title,font=font(40,True),fill='white');d.text((48,91),sub,font=font(24),fill=muted)
 if img:
  pic=Image.open(img).convert('RGB');pic.thumbnail((670,350));im.paste(pic,(48,178));d.text((48,144),'WORKBOOK PREVIEW (different sample)',font=font(18,True),fill=muted);xx=760
 else:xx=48
 d.text((xx,165),big,font=font(33,True),fill=cyan);y=220
 for q in details:
  for line in textwrap.wrap(q,25 if img else 68):d.text((xx,y),line,font=font(24),fill='white');y+=34
  y+=13
 assert y<605,(title,y);d.rectangle((0,605,1280,720),fill='#203E52')
 for i,line in enumerate(textwrap.wrap(foot,86)):d.text((48,625+i*30),line,font=font(23,True),fill=amber)
 return im
frames=[scene('01  OPEN THE KIT','Start with the exact source workbook copies','Evidence before release',['Read START-HERE and GUIDE.pdf.','Practice files are fictional; use private copies.'],'Recorded walkthrough, not marketplace integration.'),scene('02  PATH COLLISIONS','Actual 01-path-hold CLI result','HELD: 4 records',['Docs/Guide.pdf vs docs/guide.pdf','README vs README/Guide','Review entered records.'],'Two collision types. No conflicting files are physically archived.',V/'01-Path-dashboard.png'),scene('03  PRACTICE ZIPs','Actual verified inventory and byte sizes','5 clear path records',[f'{r[1]}: {r[3]} packed bytes' for r in M]+['Archive contents and entry hashes checked.'],'Use a trusted ZIP utility. CLI accepts metadata only.'),scene('04  MEASURED BYTE BUDGET','Actual 03-byte-hold CLI result',f'HELD: {total} bytes',['Count cap 2: PASS',f'Per slot {mx-1}: HOLD',f'Total cap {total+64}: PASS'],'A total pass does not override a held slot. Fictional thresholds only.',V/'02-Budget-stored-values.png'),scene('05  RELEASE REVIEW','Alternative synthetic limit and human review','Evidence remains open',[f'Alternative fictional cap {mx}: PASS','Real buyer access: NOT TESTED','Keep held checks visible.'],'No actual buyer account, device, purchase or release was tested.'),scene('06  REPEAT CHECKS','Reuse on an authorized private copy','100 Node tests passed',['Exact XLSX source hashes matched.','Four worked CLI calls ran.','No real folders scanned.'],'Complete the evidence before deciding to release.')]
fd=ST/'frames';fd.mkdir()
for i,im in enumerate(frames):im.save(fd/f'frame-{i:02d}.png')
listing=fd/'concat.txt';wr(listing,''.join(f"file 'frame-{i:02d}.png'\nduration 6\n" for i in range(len(frames)))+f"file 'frame-{len(frames)-1:02d}.png'\n")
video=K/'WALKTHROUGH.mp4';cmd(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',listing,'-vf','fps=24,format=yuv420p','-t','36','-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart','-an',video]);probe=json.loads(cmd(['ffprobe','-v','error','-show_streams','-show_format','-of','json',video]).stdout);streams=probe['streams'];assert len(streams)==1 and streams[0]['codec_type']=='video' and streams[0]['width']==1280 and streams[0]['height']==720 and abs(float(probe['format']['duration'])-36)<.2
ma=[]
for i,s in enumerate(frames):
 p=ST/f'decoded-{i}.png';cmd(['ffmpeg','-hide_banner','-loglevel','error','-y','-ss',str(i*6+2),'-i',video,'-frames:v','1',p]);im=Image.open(p).convert('RGB');assert im.size==s.size;err=sum(ImageStat.Stat(ImageChops.difference(im,s)).mean)/3;assert err<5,(i,err);ma.append(round(err,3))
assert re.search(r'Pages:\s+9\b',cmd(['pdfinfo',K/'GUIDE.pdf']).stdout);tx=cmd(['pdftotext',K/'GUIDE.pdf','-']).stdout;assert 'Evidence before release' in tx and 'Exact source and build evidence' in tx
cmd(['pdftoppm','-f','1','-l','1','-r','96','-png',K/'GUIDE.pdf',ST/'guide-preview']);preview=next(ST.glob('guide-preview-*.png'))
qa={'existing_source_sha256':H,'node_suite':{'passed':100,'failed':0},'worked_cli_calls':4,'practice_zip_entries':len(L),'practice_zip_crc_passed':2,'practice_measurements':M,'video':{'duration_s':float(probe['format']['duration']),'width':1280,'height':720,'audio_streams':0,'decoded_scene_mean_abs_pixel_differences':ma},'pdf_pages':9,'pdf_text_check':'passed','native_previous_qa':'exact source hash; prior native arithmetic only; no fresh native/device claim','benchmark':bench};js(K/'BUILD-QA.json',qa)
files=[p for p in sorted(K.rglob('*')) if p.is_file()];cwrite(K/'PACKAGE-MANIFEST.csv',['path','bytes','sha256'],[(p.relative_to(K).as_posix(),p.stat().st_size,sha(p)) for p in files]);files=[p for p in sorted(K.rglob('*')) if p.is_file()];archive=ST/'Digital-Download-Delivery-QA-v1.zip';cz(archive,[(p.relative_to(K).as_posix(),p.read_bytes()) for p in files])
wr(ST/'LISTING-DRAFT.md','''# Draft listing — Digital Download Delivery QA Kit
**Proposed starting price $2.49** (unchanged Batch28). Hypothesis for a narrower self-serve kit, not a market minimum or conversion forecast. Etsy audit kit $9.99 and 2 displayed ratings: https://www.etsy.com/listing/4518847751/etsy-listing-audit-kit-digital-product . WAOHHARTZ offers six-tab workbook/16-page guide/practice ZIP: https://waohhartz.com/products/digital-product-zip-packaging-and-delivery-qa-kit?variant=50673067098368 . Veydo broader launch preflight workbook/CSV/PDF listed $19: https://veydotech.gumroad.com/l/digital-product-launch-preflight-checklist-qa-dashboard . Scope differs, free options may exist, no sales verified.
Review your digital download with two evidence workbooks in worked-example and blank editions and six optional offline Node tools. Catch conservative path metadata collisions, compare measured attachment bytes against separate count/slot/total limits, record unresolved delivery evidence. Includes two practice ZIPs, measured inventory, worked HOLD examples, nine-page guide, silent 36-second walkthrough and manual review CSV. Compatible XLSX editor with recalculation, PDF reader and trusted ZIP utility required; Node 18+ optional. Blank editions static formula text matched; native blank runtime not tested. Not a scanner or hosted app, no account integration, marketplace compliance, security, OS compatibility, approval, refund, sales or buyer-access guarantee. Synthetic examples. Listing draft only, not published.
''')
for p,n in [(archive,archive.name),(K/'GUIDE.pdf','GUIDE.pdf'),(K/'COVER.png','COVER.png'),(video,'WALKTHROUGH.mp4'),(K/'BUILD-QA.json','BUILD-QA.json'),(ST/'LISTING-DRAFT.md','LISTING-DRAFT.md'),(preview,'Guide-preview.png'),(K/'START-HERE.md','START-HERE.md'),(K/'PACKAGE-MANIFEST.csv','PACKAGE-MANIFEST.csv'),(K/'BENCHMARK.json','BENCHMARK.json')]:shutil.copy2(p,OUT/n)
for i in (1,3,5):shutil.copy2(ST/f'decoded-{i}.png',OUT/f'Playback-{i}.png')
js(OUT/'RELEASE-FILES.json',{'archive_entries':len(files),'archive_bytes':archive.stat().st_size,'archive_sha256':sha(archive),'files':{p.name:{'bytes':p.stat().st_size,'sha256':sha(p)} for p in OUT.iterdir() if p.is_file() and p.name!='RELEASE-FILES.json'},'qa':qa});print(json.dumps({'output':str(OUT),'archive_entries':len(files),'archive_sha256':sha(archive),'qa':qa},indent=2));tmp.cleanup()
