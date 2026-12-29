from pathlib import Path
import openpyxl as x,hashlib,json,zipfile
from xml.etree import ElementTree as ET
P=Path(__file__).resolve().parents[1];B=P/'buyer';SRC=P.parent.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
ns={'c':'http://schemas.openxmlformats.org/drawingml/2006/chart'}
summary=[]
for e in sorted((B/'02-worked-examples').glob('*.xlsx')):
    b=B/'01-blank-workbooks'/e.name
    old=e.name.startswith(('appointment','cancelled'));batch='batch08' if old else 'batch44';original=SRC/batch/'sheets'/e.name
    assert sha(e)==sha(original)
    ef=x.load_workbook(e,data_only=False);bf=x.load_workbook(b,data_only=False);bc=x.load_workbook(b,data_only=True)
    assert ef.sheetnames==bf.sheetnames==['Start Here','Tracker','Dashboard']
    formula_count=cache_count=0;date_cells=['C3','F3','H3'] if e.name.startswith('appointment') else (['C3'] if old else [])
    for sheet in ('Start Here','Tracker','Dashboard'):
        es=ef[sheet];bs=bf[sheet];cs=bc[sheet]
        assert es.max_row==bs.max_row and es.max_column==bs.max_column,(e.name,sheet)
        assert es.freeze_panes==bs.freeze_panes
        assert len(es.data_validations.dataValidation)==len(bs.data_validations.dataValidation)
        assert len(es.conditional_formatting)==len(bs.conditional_formatting)
        assert len(es._charts)==len(bs._charts)
        for row in es:
            for cell in row:
                other=bs[cell.coordinate];v=cs[cell.coordinate].value
                if cell.data_type=='f':
                    assert other.value==cell.value,(e.name,sheet,cell.coordinate)
                    if sheet=='Tracker' or (not old and cell.row>=12) or (e.name.startswith('appointment') and cell.coordinate=='C7'):
                        assert v in (None,''),(e.name,cell.coordinate,v)
                    else:assert v==0,(e.name,cell.coordinate,v)
                    formula_count+=1;cache_count+=1
                elif sheet=='Tracker' and cell.row>=6 or sheet=='Dashboard' and cell.coordinate in date_cells:
                    assert other.value is None,(e.name,cell.coordinate,other.value)
                else:assert other.value==cell.value,(e.name,sheet,cell.coordinate)
    assert bf['Tracker'].max_row==205
    with zipfile.ZipFile(b) as z:
        assert z.testzip() is None
        c=ET.fromstring(z.read('xl/charts/chart1.xml'))
        points=[n.text for n in c.findall('.//c:val/c:numRef/c:numCache/c:pt/c:v',ns)]
        if old:assert points and all(float(v)==0 for v in points),(e.name,points)
        else:assert not points or all(v is None for v in points),(e.name,points)
    summary.append({'name':e.name,'source_batch':batch,'example_sha256':sha(e),'blank_sha256':sha(b),'identical_formula_cells':formula_count,'blank_cache_cells_checked':cache_count,'chart_numeric_cache_points':len(points),'chart_cache':'zero counts' if old else 'blank quantities','cleared_date_inputs':date_cells,'prepared_rows':200})
report={'workbook_pairs':summary,'total_formula_comparisons':sum(r['identical_formula_cells'] for r in summary),'blank_edition_native':'not tested; local formula-text, empty input, zero/blank cache, chart, validation and structure checks only','original_example_native':'B44 selected 9 restored scenarios and 3822 full comparisons; B08 exact corrected two sources each missing-ID and restoration. See original evidence.'}
(P/'qa/WORKBOOK-VERIFICATION.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
