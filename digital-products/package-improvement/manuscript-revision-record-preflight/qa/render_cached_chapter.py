from pathlib import Path
import zipfile,re,openpyxl as x
P=Path(__file__).resolve().parents[1];src=P/'buyer/02-worked-examples/manuscript-chapter-revision-word-count-reconcile.xlsx';dest=P/'qa/chapter-cached-display-only.xlsx'
# Render original stored formula results when the local preview renderer cannot evaluate the complete-group formula.
# Never ship or overwrite this display derivative. The original XLSX is untouched.
with zipfile.ZipFile(src) as z,zipfile.ZipFile(dest,'w') as o:
    for info in z.infolist():
        raw=z.read(info.filename)
        if info.filename=='xl/worksheets/sheet2.xml':
            raw,n=re.subn(rb'<f(?:\s[^>]*)?>.*?</f>',b'',raw,flags=re.S)
            assert n==1200,n
        o.writestr(info,raw)
a=x.load_workbook(src,data_only=True)['Tracker'];b=x.load_workbook(dest,data_only=True)['Tracker']
assert [a[c].value for c in ['S6','T6','U6']]==[110,100,10]
assert all(a.cell(r,c).value==b.cell(r,c).value for r in range(6,17) for c in range(1,22))
print('Display-only derivative retains all original row 6–16 stored values.')
