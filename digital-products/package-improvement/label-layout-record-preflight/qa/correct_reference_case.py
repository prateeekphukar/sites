"""Correct only the duplicate-reference alias comparison; no cache/input or other XML modifications."""
from pathlib import Path
import re,zipfile,hashlib,json,os
P=Path(__file__).resolve().parents[1];B=P/'buyer';SRC=P.parent.parent/'batch40'/'sheets';name='label-two-axis-reference-scale-anisotropy-audit.xlsx'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();report=[]
pat=re.compile(rb'EXACT\(G(\d+),K(\d+)\)')
for folder in ('01-blank-workbooks','02-worked-examples'):
 p=B/folder/name;tmp=p.with_suffix('.tmp');before=sha(p)
 def sub(m):
  assert m.group(1)==m.group(2) and 6<=int(m.group(1))<=205
  r=m.group(1).decode();return f'EXACT(UPPER(G{r}),UPPER(K{r}))'.encode()
 with zipfile.ZipFile(p) as old,zipfile.ZipFile(tmp,'w') as new:
  tracker=old.read('xl/worksheets/sheet2.xml');fixed,n=pat.subn(sub,tracker);assert n==200
  for member in old.infolist():new.writestr(member,fixed if member.filename=='xl/worksheets/sheet2.xml' else old.read(member.filename))
 with zipfile.ZipFile(p) as old,zipfile.ZipFile(tmp) as new:
  assert old.namelist()==new.namelist() and new.testzip() is None
  assert [m for m in old.namelist() if old.read(m)!=new.read(m)]==['xl/worksheets/sheet2.xml']
  reverse=re.sub(rb'EXACT\(UPPER\(G(\d+)\),UPPER\(K(\d+)\)\)',rb'EXACT(G\1,K\2)',fixed);assert reverse==tracker
 os.replace(tmp,p);report.append({'edition':folder,'file':name,'prior_sha256':before,'corrected_sha256':sha(p),'original_batch40_sha256':sha(SRC/name),'normalized_comparisons':n,'only_changed_member':'xl/worksheets/sheet2.xml','reverse_exact_byte_match':True})
(P/'qa/REFERENCE-CASE-CORRECTION.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
