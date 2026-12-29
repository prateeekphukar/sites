from pathlib import Path
import csv, hashlib, json, re, zipfile, datetime, sys
from collections import Counter
ROOT=Path(__file__).resolve().parents[2]; OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from catalog_store import load_catalog
def hash_bytes(b):return hashlib.sha256(b).hexdigest()
def digest(p):return hash_bytes(p.read_bytes())
def write_csv(path, rows):
    with path.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
case={}
for line in (OUT/'use-cases.tsv').read_text().splitlines():
    name,customer,pain,workflow,descriptor,action,breadth,pain_score,evidence=line.split('\t')
    case[name]=(customer,pain,workflow,descriptor,action,int(breadth),int(pain_score),int(evidence))
try:
    c=load_catalog(ROOT)
except ValueError:
    raise RuntimeError("Catalog integrity check did not pass; rerun once stable.")
cat={next(x['path'] for x in p['files'] if x['path'].endswith('.zip')):p for p in c['sales_packages']}
allz=sorted([*ROOT.glob('ready-to-sell/*/*.zip'),*ROOT.glob('batch*/ready-to-sell/*/*.zip')],key=lambda p:(0 if p.relative_to(ROOT).parts[0]=='ready-to-sell' else int(p.relative_to(ROOT).parts[0][5:]),p.name))
rows=[];members=[];assets=[]
def ismanual(n):return bool(re.search(r'(^|/)(readme|quick[-_ ]?start|start[-_ ]?here|manual|guide)(\.[^.]+)?$',n.lower()))
def vis(n):return Path(n).suffix.lower() in {'.png','.svg','.jpg','.jpeg','.webp','.gif'}
def vid(n):return Path(n).suffix.lower() in {'.mp4','.mov','.webm','.mkv','.avi'}
for p in allz:
    rel=p.relative_to(ROOT).as_posix();folder=p.parent.name; batch=p.relative_to(ROOT).parts[0];batch='03' if batch=='ready-to-sell' else batch[5:]
    cp=cat.get(rel);listing=p.parent/'Listing-draft.md';lt=listing.read_text();name=cp['name'] if cp else lt.splitlines()[0].lstrip('# ').split(' — ')[0].split(' | ')[0]
    price=cp['indicative_price_usd'] if cp else float(re.search(r'\$\s*(\d+\.\d+)',lt).group(1))
    cfiles={v['path']:v['sha256'] for v in cp['files']} if cp else {}
    customer,pain,workflow,descriptor,action,breadth,pain_score,evidence=case[folder]
    # Listing price excerpts are already established observations; no live market check in this audit.
    paras=[x.strip().replace('\n',' ') for x in lt.split('\n\n') if x.strip()]
    evidence_paras=[x for x in paras if re.search(r'(?i)(market snapshot|market reference|listing validation|adjacent paid|paid adjacent|public paid|public comparable|broader paid|advertised tracker|paid tournament|paid planner|paid puzzle|paid print|published signage software|public seed germination|paid recipe scaler|suggested price reflects)',x)]
    dpath=ROOT/f'batch{batch}'/'DEMAND-AND-QUALITY.md'
    # Context from dated batch research notes where later listing doesn't reproduce asking price.
    notes=dpath.read_text() if dpath.exists() else ''
    note_paras=[x.strip().replace('\n',' ') for x in notes.split('\n\n')[:7] if x.strip() and re.search(r'(?i)(\$\d|₹\d|£\d|\bfree\b)',x) and ('http' in x or '$' in x)]
    if evidence>0 and note_paras and (folder in {'booklet-record-preflight','digital-delivery-preflight','timecode-record-preflight','parcel-measurement-record-preflight'}):
        evtext=note_paras[0];evsource=str(dpath.relative_to(ROOT))
    elif evidence>0 and evidence_paras:
        evtext=' '.join(evidence_paras)
        evsource=str(listing.relative_to(ROOT))
        if note_paras and dpath.exists():evsource+='; '+str(dpath.relative_to(ROOT))
    elif evidence>0 and note_paras:
        evtext=note_paras[0];evsource=str(dpath.relative_to(ROOT))
    else:
        evtext='Not separately reviewed for this package in this audit; no competitor score awarded.'
        evsource='Unresearched';evidence=0
    evtext=evtext[:1600]
    # Presence of guide and cover in ZIP versus beside ZIP is crucial.
    with zipfile.ZipFile(p) as z:
        bad=z.testzip(); infos=[a for a in z.infolist() if not a.is_dir()]; names=[a.filename for a in infos]
        if len(names)!=len(set(names)): raise RuntimeError('Duplicate members '+rel)
        for a in infos:
            raw=z.read(a.filename); members.append(dict(package=name,package_path=rel,member=a.filename,bytes=a.file_size,packed_bytes=a.compress_size,crc32=f'{a.CRC:08x}',sha256=hash_bytes(raw),kind=Path(a.filename).suffix or 'none'))
        z_manual=[n for n in names if ismanual(n)];z_vis=[n for n in names if vis(n)];z_vid=[n for n in names if vid(n)]
        xlsx=[n for n in names if n.endswith('.xlsx')]
        # Inspect nested workbook ZIP structure for chart metadata and CRC without modifying.
        import io
        charted=0; workbook_errors=[]
        for n in xlsx:
            try:
                with zipfile.ZipFile(io.BytesIO(z.read(n))) as x:
                    if x.testzip():workbook_errors.append(n)
                    charted+=any(t.startswith('xl/charts/chart') and t.endswith('.xml') for t in x.namelist())
            except zipfile.BadZipFile:workbook_errors.append(n)
    siblings=[a for a in p.parent.iterdir() if a.is_file() and a!=p]
    extmanual=[a.name for a in siblings if ismanual(a.name)];extvisual=[a.name for a in siblings if vis(a.name)];extvideo=[a.name for a in siblings if vid(a.name)]
    for a in sorted([p,*siblings]):
        r=a.relative_to(ROOT).as_posix();h=digest(a)
        assets.append(dict(package=name,path=r,bytes=a.stat().st_size,sha256=h,catalog_hash=cfiles.get(r,''),catalog_match=('yes' if cfiles.get(r)==h else 'NO' if r in cfiles else 'not cataloged'),kind=a.suffix))
    mismatch=[r for r,h in cfiles.items() if not (ROOT/r).is_file() or digest(ROOT/r)!=h]
    integrity=2 if not bad and not workbook_errors and not mismatch else 0
    guide=1 if z_manual else 0
    # priority = utility/urgency, market signal, package integrity, guide; guide absence flagged separately.
    score=breadth+pain_score+evidence+integrity+guide
    tier='P1 prepare proof+pilot' if score>=11 else 'P2 targeted improvement' if score>=8 else 'P3 validate niche first'
    base_action=action + '; add short original screen walkthrough (silent or captions; no actual data) and license/usage statement only after rights verified.'
    if not z_vis:base_action+=' Include original cover and actual product screenshots INSIDE buyer download if appropriate, rather than beside ZIP only.'
    if bad or workbook_errors or mismatch:base_action='BLOCK: repair archive/hash discrepancy and rerun audit before listing. '+base_action
    if folder=='freelance-time-records':base_action+=' Compare against local package-improvement/freelance-time-client-delivery variant separately; do not silently swap the listed artifact.'
    rows.append(dict(product=name,group='Factory convenience draft',batch=batch,status=cp['status'] if cp else 'Local staged ZIP; not in catalog snapshot; not marketplace-published',url_or_path=rel,price_usd=f'{price:.2f}',price_basis='Indicative draft, unvalidated',customer=customer,pain=pain,core_tool='; '.join(xlsx) if xlsx else descriptor,workflow=workflow,honest_descriptor=descriptor,time_reduction_hypothesis=f'Unmeasured hypothesis: for {customer.lower()}, reusable record checks may reduce repeat comparison and correction of {pain[0].lower()+pain[1:]}. Benchmark the workflow ({workflow.lower()}) against manual equivalent on 10 matched fictional cases including setup; compare median repeat time and errors; no savings claim.',competitor_context=evtext,competitor_source=evsource,competitor_status='Historical batch/local listing evidence; not live rechecked; adjacent scopes/free alternatives; not sales' if evidence else 'Unresearched by this audit',breadth_score=breadth,pain_score=pain_score,market_evidence_score=evidence,integrity_score=integrity,guide_score=guide,priority_score=score,priority=tier,improvement=base_action,zip_bytes=p.stat().st_size,sha256=digest(p),catalog_hash_match=('YES all listed files' if cp and not mismatch else 'NO '+ ';'.join(mismatch) if cp else 'Not in snapshot'),zip_crc='PASS' if bad is None else 'FAIL '+bad,zip_members=len(names),zip_members_exact=' | '.join(names),workbooks=len(xlsx),workbooks_charted=charted,nested_workbook_crc='PASS' if not workbook_errors else 'FAIL '+ ';'.join(workbook_errors),guide_in_zip=' | '.join(z_manual) or 'None',guide_beside_zip=' | '.join(extmanual) or 'None',visual_in_zip=' | '.join(z_vis) or 'None (workbook chart XML counted separately)',visual_beside_zip=' | '.join(extvisual) or 'None',video_in_zip=' | '.join(z_vid) or 'None',video_beside_zip=' | '.join(extvideo) or 'None',fileset_count=cp['filesets'] if cp else 2))
# Historical marketplace records are not local ZIP inspection or current listing verification.
live=[
('QuoteDesk','quotedesk',9,'Independent freelancer','Preparing itemized estimates is repetitive','Offline estimate builder with quantity/rates, discount/tax/deposit, PDF/CSV export; browser-session storage only','Enter estimate, check totals, export PDF/CSV before closing','Session-only estimate builder, no saved-entry persistence','Retest export and mobile layout; explicit prominent session warning, sample PDF/CSV, short original walkthrough',3,3),
('HabitPulse','habitpulse',3,'Individual habit tracker','Tracking progress across rest days is tedious','Offline 30-day habit tracker, rest-aware streaks, heatmap, strongest day','Enter habits/rest days, review chart','Offline habit experiment tracker, no health outcome claims','Add reset/export instructions and screen walkthrough; distinguish rest days explicitly',3,2),
('FocusWeek','focusweek',4,'Independent worker or learner','Planned and actual time are hard to compare','Offline weekly time-block planner, planned/actual, notes, CSV/JSON backup','Enter week plan and actual, compare and export backup','Manual offline weekly planning, no productivity guarantee','Verify backup restore with synthetic week and accessible keyboard flow, demo and blank',3,2),
('PocketPlan','pocketplan',3.99,'Household budget record keeper','Monthly spending records are scattered','Offline monthly spending planner','Enter recorded amounts and review monthly categories','Manual spending planner, no financial advice','Review fictional expense categories and export/backup limitations before marketing',3,3),
('SubWatch','subwatch',2.49,'Subscription organizer','Renewals and recurring charges are easy to overlook','Offline subscription tracker, missing attachment repaired previously','Enter subscription dates and amounts, review renewals manually','Subscription organizer, no account cancellation or guaranteed reminders','Verify actual current attachment and walkthrough; disclose manual entry/no integration',3,3),
('ContentSprint','contentsprint',4,'Solo creator','Content calendar priorities and order get lost','Offline 30-day content calendar, v1.1 post priorities/filter/order','Draft schedule, filter priorities and review next post','Manual calendar organizer, not automatic publishing','Retest filters and priority ordering, sample calendar, clear no account action',3,2),
('CampaignLink Kit','campaignlink-kit',3,'Small marketing team','Manual UTM links inconsistent across campaigns','Offline UTM builder, v1.1 named reusable presets and backups','Enter campaign parameters, generate URL, optionally backup named presets','Offline URL builder, not campaign activation or analytics','Validate encoding and duplicate parameter handling, preset backup/restore demo',3,3),
('ClientFlow','clientflow',5,'Freelancer or small service agency','Potential clients and next follow-ups scattered','Offline pipeline/follow-up manager: six stages, queue, multi-currency estimates, CSV, JSON backup/restore','Enter fictional prospect alias, stage, next action and export backup','Manual client pipeline, no automated outreach or financial advice','Verify synthetic stage transitions and backup/restore, CSV portability, consent-safe alias example',3,3),
('ScopeGuard','scopeguard',6,'Independent agency project lead','Scope changes lack evidence and milestone tracking','Offline scope-change/revision/milestone tracker; rejects Approved without evidence','Enter revision and evidence alias, review exceptions','Manual scope evidence tracker, not legal approval mechanism','Retest missing evidence and export checks, add fictional handoff report and walkthrough',3,3),
('ApplyBoard','applyboard',2.99,'Job seeker','Applications and interview follow-ups scattered','Offline job application/interview tracker','Record application stage and interview details manually','Manual application tracker, no applications sent','Verify actual attachment and privacy-safe sample; demo search/filter if present, no invented feature',3,2)
]
for name,slug,price,customer,pain,tool,workflow,descriptor,action,breadth,pain_score in live:
    row={k:'' for k in rows[0]}
    row.update(product=name,group='Original Gumroad product — historical',batch='Original sprint',status='Historically published; current listing/download/sales not rechecked',url_or_path='https://fulkar.gumroad.com/l/'+slug,price_usd=f'{price:.2f}',price_basis='Historical price, not current verified',customer=customer,pain=pain,core_tool=tool,workflow=workflow,honest_descriptor=descriptor,time_reduction_hypothesis=f'Unmeasured hypothesis: reusable local entry and review may reduce manual handling of {pain[0].lower()+pain[1:]}. Compare {workflow.lower()} against manual equivalent on 10 matched synthetic records including setup, median time and errors before marketing.',competitor_context='Unresearched in this audit; historical product claims only.',competitor_source='Prior sprint memory; current listing not inspected',competitor_status='Unresearched',breadth_score=breadth,pain_score=pain_score,market_evidence_score=0,integrity_score=0,guide_score=0,priority_score=breadth+pain_score,priority='P0 verify historical listing/download',improvement=action+'; verify actual live listing and buyer download before new claims.',zip_crc='Not inspected',catalog_hash_match='N/A historical listing',nested_workbook_crc='Not inspected',guide_in_zip='Unknown',guide_beside_zip='Unknown',visual_in_zip='Unknown',visual_beside_zip='Unknown',video_in_zip='Unknown',video_beside_zip='Unknown')
    rows.append(row)
write_csv(OUT/'package-inventory.csv',rows);write_csv(OUT/'zip-member-inventory.csv',members);write_csv(OUT/'package-file-inventory.csv',assets)
draft=[r for r in rows if r['group']=='Factory convenience draft']
live_rows=[r for r in rows if r not in draft]
meta=dict(catalog_batch=c['batch'],catalog_sales_packages=len(cat),actual_zip_packages=len(draft),historical_gumroad=len(live_rows),members=len(members),package_files=len(assets),zip_crc_pass=sum(r['zip_crc']=='PASS' for r in draft),nested_workbooks=sum(r['workbooks'] for r in draft),charted_workbooks=sum(r['workbooks_charted'] for r in draft),guide_inside=sum(r['guide_in_zip']!='None' for r in draft),visual_inside=sum(not r['visual_in_zip'].startswith('None') for r in draft),video_inside=sum(r['video_in_zip']!='None' for r in draft),video_beside=sum(r['video_beside_zip']!='None' for r in draft),catalog_match=sum(r['catalog_hash_match']=='YES all listed files' for r in draft),timestamp_ist=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5,minutes=30))).isoformat(timespec='seconds'))
(OUT/'audit-summary.json').write_text(json.dumps(meta,indent=2)+'\n')
md=['# Package improvement audit — convenience drafts and historical listings','',f"Observed {meta['timestamp_ist']} IST. Catalog snapshot verified via catalog_store.load_catalog: batch {c['batch']}, {len(cat)} listed packs. Actual local ZIPs: {len(draft)}. Historical original Gumroad entries: {len(live_rows)} (not current listing/sales verification).",'','## Findings',f"- ZIP CRC: {meta['zip_crc_pass']}/{len(draft)} passing. Nested workbooks inspected: {meta['nested_workbooks']}, chart XML present in {meta['charted_workbooks']}. This is archive structure, not native display or formula testing.",f"- Guides inside: {meta['guide_inside']}; standalone visual assets inside: {meta['visual_inside']}; videos inside/beside: {meta['video_inside']}/{meta['video_beside']}. Cover files and charts are not instructional walkthroughs.",f"- All declared catalog hashes match for {meta['catalog_match']} packs. See CSV for staged/uncataloged or mismatches. ZIP-member SHA-256 and CRC values are separate evidence.",'- Source and original convenience ZIP are already publicly available in many cases. Pricing is a draft hypothesis; genuine incremental buyer value is needed beyond repackaging. No sale, demand or savings established.','- No package modified, uploaded, published or purchased. Historical prices/claims need reverification before marketing. No fresh browsing: competitor evidence is quoted/paraphrased from previously saved listing/demand notes, not current verified pricing; unresearched rows score 0 for market evidence.','', '## Priority scoring (not a conversion forecast)','Breadth 1–3 (niche vs repeated broadly useful workflow); pain severity 1–3 (occasional organization vs recurring error/reconciliation); market context 0–3 (unresearched / weak adjacent / historical adjacent asking-price / anchored recurring pain or adjacent review evidence); integrity 0 or 2 (CRC+nested archive+catalog file matches where available); guide 0 or 1. Sum 0–12. P1 >=11, P2 8–10, P3 <=7. Integrity blocker overrides score. Historical listings P0: verify live download/price/account status, no integrity/guide score until inspected. No current sales evidence is scored.','', 'Time reduction hypothesis **unmeasured** for every item: a retained record, validation or repeatable workflow may reduce repeat comparison steps. Before claiming savings, run matched synthetic baseline vs tool on 10 cases, include first-use setup, task completion/errors and median repeat time; record limitations.','', '## First priorities (drafts)', '']
for r in sorted(draft,key=lambda x:(-x['priority_score'],x['product']))[:12]:md.append(f"- **{r['product']} ({r['priority_score']}/12):** {r['customer']}; {r['pain']}. {r['improvement']}")
md+=['','## Detailed factory convenience package inventory','']
for r in draft:
    md += [f"### {r['product']} — ${r['price_usd']} indicative ({r['priority_score']}/12)",f"- Status/path: {r['status']}; `{r['url_or_path']}`.",f"- Buyer/pain: {r['customer']}; {r['pain']}.",f"- Core tool/workflow: {r['core_tool']}. {r['workflow']}.",f"- Honest descriptor: {r['honest_descriptor']}.",f"- Archive: {r['zip_bytes']:,} bytes; SHA-256 `{r['sha256']}`; CRC {r['zip_crc']}; catalog {r['catalog_hash_match']}; nested workbook CRC {r['nested_workbook_crc']}; {r['workbooks_charted']}/{r['workbooks']} chart XML.",f"- Members ({r['zip_members']}): {r['zip_members_exact']}.",f"- Guide inside/beside: {r['guide_in_zip']} / {r['guide_beside_zip']}; visual inside/beside: {r['visual_in_zip']} / {r['visual_beside_zip']}; video inside/beside: {r['video_in_zip']} / {r['video_beside_zip']}.",f"- Competitor context ({r['competitor_status']}): {r['competitor_context']} Source: `{r['competitor_source']}`.",f"- Action: {r['improvement']}",f"- Time hypothesis (unmeasured): {r['time_reduction_hypothesis']}",'']
md+=['## Historical original Gumroad products (not current verified)','']
for r in live_rows:md += [f"### {r['product']} — ${r['price_usd']} historical",f"- {r['url_or_path']} — {r['status']}.",f"- Buyer/pain: {r['customer']}; {r['pain']}.",f"- Historical functionality: {r['core_tool']}. Workflow: {r['workflow']}.",f"- Honest descriptor: {r['honest_descriptor']}.",f"- Action P0: {r['improvement']}. No archive bytes/hash/manual/visual/video verified in this audit.",f"- Time hypothesis: {r['time_reduction_hypothesis']}",'']
md+=['## Audit files','- package-inventory.csv: all 47 package/product rows for Sheets.','- zip-member-inventory.csv: each actual member, uncompressed/compressed byte size, CRC and SHA-256.','- package-file-inventory.csv: each ZIP and neighboring asset with catalog hash check.','- audit-summary.json: counts and timestamp; use-cases.tsv and build_audit.py: auditable scoring inputs and reproducible extraction.','']
(OUT/'PACKAGE-AUDIT.md').write_text('\n'.join(md))
assert len(draft)==len(case), (len(draft),len(case))
assert len(rows)==len(draft)+10
assert len({x['product'] for x in rows})==len(rows)
assert all(r['zip_members']>0 and r['zip_crc']=='PASS' for r in draft)
print(json.dumps(meta,indent=2))
