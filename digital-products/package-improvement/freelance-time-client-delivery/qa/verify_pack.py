from pathlib import Path
import openpyxl as x,hashlib,json,zipfile
from xml.etree import ElementTree as ET
P=Path(__file__).resolve().parents[1]; B=P/'buyer'; SRC=P.parent.parent/'batch27'/'sheets'
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
ns={'c':'http://schemas.openxmlformats.org/drawingml/2006/chart'}
checks=[]
for original in sorted(SRC.glob('*.xlsx')):
    e=B/'02-worked-examples'/original.name;b=B/'01-blank-workbooks'/original.name
    assert sha(e)==sha(original)
    ef=x.load_workbook(e,data_only=False);bf=x.load_workbook(b,data_only=False);bc=x.load_workbook(b,data_only=True)
    assert ef.sheetnames==bf.sheetnames==['Start Here','Tracker','Dashboard']
    formula_count=0;cache_count=0
    for sheet in ('Tracker','Dashboard'):
        es=ef[sheet];bs=bf[sheet];cs=bc[sheet]
        assert es.max_row==bs.max_row and es.max_column==bs.max_column
        assert es.freeze_panes==bs.freeze_panes
        assert len(es.data_validations.dataValidation)==len(bs.data_validations.dataValidation)
        assert len(es.conditional_formatting)==len(bs.conditional_formatting)
        assert len(es._charts)==len(bs._charts)
        for row in es:
            for cell in row:
                other=bs[cell.coordinate];v=cs[cell.coordinate].value
                if cell.data_type=='f':
                    assert other.value==cell.value,(original.name,sheet,cell.coordinate)
                    assert v in (None,'') if sheet=='Tracker' else v==0,(original.name,sheet,cell.coordinate,v)
                    formula_count+=1;cache_count+=1
                elif sheet=='Tracker' and cell.row>=6:
                    assert other.value is None,(original.name,cell.coordinate)
                else:assert other.value==cell.value,(original.name,sheet,cell.coordinate)
    assert bf['Tracker'].max_row==205
    with zipfile.ZipFile(b) as z:
        assert z.testzip() is None
        chart=ET.fromstring(z.read('xl/charts/chart1.xml'))
        points=[n.text for n in chart.findall('.//c:val/c:numRef/c:numCache/c:pt/c:v',ns)]
        assert points and all(float(p)==0 for p in points),(b.name,points)
    checks.append({'name':original.name,'example_sha256':sha(e),'blank_sha256':sha(b),'identical_formulas':formula_count,'blank_formula_caches_checked':cache_count,'blank_chart_zero_points':len(points),'ready_rows':200})
p=B/'03-guide-and-review/Delivery-Preflight-18-checks.xlsx'
f=x.load_workbook(p,data_only=False);d=x.load_workbook(p,data_only=True)
assert [d['Review'][f'G{r}'].value for r in range(6,24)]==['Open']*18
assert [d['Summary'][f'C{r}'].value for r in range(6,11)]==[18,0,0,0,18]
assert all(f['Review'][f'G{r}'].data_type=='f' for r in range(6,24))
assert len(f['Review'].data_validations.dataValidation)==1 and len(f['Review'].conditional_formatting)==1 and len(f['Summary']._charts)==1
with zipfile.ZipFile(p) as z:assert z.testzip() is None
report={'workbook_pairs':checks,'formula_comparisons_total':sum(c['identical_formulas'] for c in checks),'review_checklist':{'rows':18,'open_cached':18,'formulas':23,'tested':'local formulas and caches only; no native or engine claim'},'source_original_native':'18 scenarios, all six; 2810 carry comparisons (historical exact source proof)','blank_scope':'Preserved source formula text; cache checks only. Native runtime not re-tested.'}
(Q:=P/'qa'/'WORKBOOK-VERIFICATION.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
