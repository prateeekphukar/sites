from pathlib import Path
import openpyxl as x,hashlib,json,zipfile,csv,math
from xml.etree import ElementTree as ET
P=Path(__file__).resolve().parents[1];B=P/'buyer';SRC=P.parent.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
ns={'c':'http://schemas.openxmlformats.org/drawingml/2006/chart'};summary=[];records=[];independent_cells=0
archive=SRC/'ready-to-sell/2027-reset-starter/Peedeefff-2027-Reset-Starter.zip'
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    for n in z.namelist():
        if not n.startswith(('sheets/','notion/','obsidian/')):continue
        target=B/'02-worked-examples'/Path(n).name if n.startswith('sheets/') else B/'03-format-alternatives'/n
        assert target.read_bytes()==(SRC/n).read_bytes()==z.read(n)
        records.append({'source':n,'sha256':sha(target)})
    assert len(records)==15
for f in (B/'03-format-alternatives/notion').glob('*/blank-data.csv'):
    with f.open(newline='',encoding='utf-8') as h:blank=list(csv.reader(h))
    with (f.parent/'data.csv').open(newline='',encoding='utf-8') as h:sample=list(csv.reader(h))
    assert blank==sample[:1]
for e in sorted((B/'02-worked-examples').glob('*.xlsx')):
    b=B/'01-blank-workbooks'/e.name;assert sha(e)==sha(SRC/'sheets'/e.name)
    time=e.name.startswith('weekly-time');ef=x.load_workbook(e,data_only=False);ex=x.load_workbook(e,data_only=True);bf=x.load_workbook(b,data_only=False);bc=x.load_workbook(b,data_only=True)
    assert ef.sheetnames==bf.sheetnames==['Start Here','Tracker','Dashboard']
    formula_count=0
    for sheet in ('Start Here','Tracker','Dashboard'):
        es=ef[sheet];bs=bf[sheet];cs=bc[sheet]
        assert es.max_row==bs.max_row and es.max_column==bs.max_column,(e.name,sheet)
        assert es.freeze_panes==bs.freeze_panes and len(es.data_validations.dataValidation)==len(bs.data_validations.dataValidation) and len(es.conditional_formatting)==len(bs.conditional_formatting) and len(es._charts)==len(bs._charts)
        for row in es:
            for cell in row:
                other=bs[cell.coordinate];v=cs[cell.coordinate].value
                if cell.data_type=='f':
                    assert other.value==cell.value,(e.name,sheet,cell.coordinate)
                    if sheet=='Tracker' or not time and (cell.row>=12 or cell.coordinate=='C8'):assert v in (None,''),(e.name,cell.coordinate,v)
                    else:assert v==0,(e.name,cell.coordinate,v)
                    formula_count+=1
                elif sheet=='Tracker' and cell.row>=6:assert other.value is None,(e.name,cell.coordinate,other.value)
                else:assert other.value==cell.value,(e.name,sheet,cell.coordinate)
    assert bf['Tracker'].max_row==205
    with zipfile.ZipFile(b) as z:
        assert z.testzip() is None
        chart=ET.fromstring(z.read('xl/charts/chart1.xml'));points=[n.text for n in chart.findall('.//c:val/c:numRef/c:numCache/c:pt/c:v',ns)]
        if time:assert len(points)==10 and all(float(p)==0 for p in points)
        else:assert not points or all(v is None for v in points)
    tr=ex['Tracker'];dr=ex['Dashboard'];rows=[r for r in range(6,206) if tr[f'A{r}'].value is not None]
    rates=[];plans=[];actual=[];values={}
    for r in rows:
        cat=tr[f'B{r}'].value;c=tr[f'C{r}'].value;d=tr[f'D{r}'].value
        if time:
            y=d-c;calc='E';status='F';plans.append(c);actual.append(d);values.setdefault(cat,[]).append([c,d])
        else:
            y=min(1,d/c);calc='F' if e.name.startswith('2027-') else 'E';status='G' if calc=='F' else 'F';rates.append(y);values.setdefault(cat,[]).append(y)
        assert math.isclose(tr[f'{calc}{r}'].value,y,abs_tol=1e-10);assert tr[f'{status}{r}'].value=='Valid';independent_cells+=2
    expect=[sum(plans),sum(actual),sum(actual)-sum(plans),0,len(rows)] if time else [len(rows),sum(v>=1 for v in rates),sum(rates)/len(rates),0,len(rows)]
    assert all(math.isclose(dr[f'C{r}'].value,y,abs_tol=1e-10) for r,y in zip(range(6,11),expect));independent_cells+=5
    for r in range(12,17):
        cat=dr[f'B{r}'].value;vs=values.get(cat,[])
        if time:
            p=sum(t[0] for t in vs);a=sum(t[1] for t in vs)
            assert [dr[f'C{r}'].value,dr[f'D{r}'].value]==[p,a];independent_cells+=2
        else:
            value=dr[f'C{r}'].value
            assert (math.isclose(value,sum(vs)/len(vs),abs_tol=1e-10) if vs else value is None);independent_cells+=1
    summary.append({'name':e.name,'example_sha256':sha(e),'blank_sha256':sha(b),'identical_formula_cells':formula_count,'blank_cache_cells_checked':formula_count,'chart_numeric_cache_points':len(points),'chart_cache':'zero sums' if time else 'blank rates','prepared_rows':200,'independent_actual_example_rows':len(rows),'independent_expected_kpis':expect})
report={'archive_source_bytes_preserved':records,'header_only_csvs_verified':3,'workbook_pairs':summary,'total_formula_comparisons':sum(r['identical_formula_cells'] for r in summary),'independent_example_row_count':sum(r['independent_actual_example_rows'] for r in summary),'independent_example_formula_status_KPI_chart_cells':independent_cells,'blank_edition_native':'not tested; local formula-text, empty input, zero/blank cache, chart, validation and structure checks only','format_alternatives':'Three original Notion CSV/Markdown/SVG imports and three original Obsidian Markdown notes. No native import or sync claimed.'}
(P/'qa/WORKBOOK-VERIFICATION.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='archive_source_bytes_preserved'},indent=2))
import datetime
s=x.load_workbook(B/'02-worked-examples/weekly-time-budget-audit.xlsx',data_only=True)['Tracker']
rows=[r for r in range(6,11) if s[f'A{r}'].value==datetime.datetime(2027,1,4)]
plan=sum(s[f'C{r}'].value for r in rows);actual=sum(s[f'D{r}'].value for r in rows)
assert rows==[6,7,8,9] and [plan,actual,actual-plan]==[28,27,-1] and s['E8'].value==-2
report['core_week_manual_check']={'source_week':'2027-01-04','source_rows':rows,'planned':28,'actual':27,'actual_minus_plan':-1,'learning_variance':-2,'illustrative_manual_capacity':30,'planned_buffer':2,'manual_capacity_not_source_formula':True,'fictional_habit_day_pattern':'4 done, 1 missed, 2 exempt, 80% of 5 planned; day pattern illustrative, weekly record has 4/5 only'}
(P/'qa/WORKBOOK-VERIFICATION.json').write_text(json.dumps(report,indent=2)+'\n')
