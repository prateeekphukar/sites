from pathlib import Path
import openpyxl as x,hashlib,json,zipfile
from xml.etree import ElementTree as ET
P=Path(__file__).resolve().parents[1];B=P/'buyer';SRC=P.parent.parent/'batch14'/'sheets'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
ns={'c':'http://schemas.openxmlformats.org/drawingml/2006/chart'};summary=[]
for e in sorted((B/'02-worked-examples').glob('*.xlsx')):
    b=B/'01-blank-workbooks'/e.name;origin=SRC/e.name
    corr=json.loads((P/'qa/PARTICIPANT-CASE-CORRECTION.json').read_text());assert any(r['corrected_sha256']==sha(e) and r['original_batch14_sha256']==sha(origin) for r in corr);assert any(r['corrected_sha256']==sha(b) and r['original_batch14_sha256']==sha(origin) for r in corr)
    ef=x.load_workbook(e,data_only=False);bf=x.load_workbook(b,data_only=False);bc=x.load_workbook(b,data_only=True)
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
                    if sheet=="Tracker" or ("settlement" in e.name and (cell.row>=12 or cell.coordinate=="C10")):assert v in (None,''),(e.name,cell.coordinate,v)
                    else:assert v==0,(e.name,cell.coordinate,v)
                    formula_count+=1
                elif sheet=='Tracker' and cell.row>=6:assert other.value is None,(e.name,cell.coordinate)
                else:assert other.value==cell.value,(e.name,sheet,cell.coordinate)
    assert bf['Tracker'].max_row==205
    with zipfile.ZipFile(e) as a,zipfile.ZipFile(b) as z:
        assert a.testzip() is None and z.testzip() is None
        source=ET.fromstring(a.read('xl/charts/chart1.xml'));blank=ET.fromstring(z.read('xl/charts/chart1.xml'))
        refs=lambda chart:[n.text for n in chart.findall('.//c:ser//c:f',ns)]
        assert refs(source)==refs(blank) and refs(blank)
        points=[n.text for n in blank.findall('.//c:val/c:numRef/c:numCache/c:pt/c:v',ns)]
        assert (not points or all(v is None for v in points)) if "settlement" in e.name else (points and all(float(v)==0 for v in points)),(e.name,points)
    summary.append({'name':e.name,'source_batch':'batch14','example_sha256':sha(e),'original_source_sha256':sha(origin),'blank_sha256':sha(b),'identical_formula_cells':formula_count,'blank_cache_cells_checked':formula_count,'chart_numeric_cache_points':len(points),'chart_source_ranges_preserved':refs(blank),'chart_cache':'blank balance quantities' if 'settlement' in e.name else 'zero row counts','prepared_rows':200})
report={'workbook_pairs':summary,'total_formula_comparisons':sum(r['identical_formula_cells'] for r in summary),'blank_edition_native':'not tested; local formula-text, empty input, zero/blank cache, chart source/range/validation and structure checks only','original_example_native':'Exact B14 shares source three restored native scenarios; settlement 413 independent LibreOffice formula comparisons. See historical source proof.'}
(P/'qa/WORKBOOK-VERIFICATION.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
