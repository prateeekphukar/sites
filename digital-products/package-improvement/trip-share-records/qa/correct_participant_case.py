"""Repair literal case-equivalent aliases only; preserve all non-Tracker ZIP entries and Tracker caches."""
from pathlib import Path
import re,zipfile,hashlib,json,os
P=Path(__file__).resolve().parents[1];B=P/'buyer';SRC=P.parent.parent/'batch14'/'sheets'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
report=[]
for folder in ('01-blank-workbooks','02-worked-examples'):
 for p in sorted((B/folder).glob('*.xlsx')):
  share='expense' in p.name
  # exact same row participant combinations only, never currency, type or version
  pairs='DG|DI|DK|GI|GK|IK' if share else 'FG'
  allowed=set(pairs.split('|'))
  pat=re.compile(rb'EXACT\(([DFGIK])(\d+),([GIK])(\d+)\)')
  def sub(m):
   a,r,b,s=(x.decode() for x in m.groups())
   if a+b not in allowed or r!=s or int(r)<6 or int(r)>205:return m.group(0)
   return f'EXACT(UPPER({a}{r}),UPPER({b}{s}))'.encode()
  tmp=p.with_suffix('.tmp');before=sha(p)
  with zipfile.ZipFile(p) as old,zipfile.ZipFile(tmp,'w') as new:
   tracker=old.read('xl/worksheets/sheet2.xml');fixed,n=pat.subn(sub,tracker)
   actual=len(re.findall(rb'EXACT\(UPPER\(',fixed))
   assert actual==(1800 if share else 200),(p,actual)
   for member in old.infolist():new.writestr(member,fixed if member.filename=='xl/worksheets/sheet2.xml' else old.read(member.filename))
  with zipfile.ZipFile(p) as old,zipfile.ZipFile(tmp) as new:
   assert old.namelist()==new.namelist() and new.testzip() is None
   assert [name for name in old.namelist() if old.read(name)!=new.read(name)]==['xl/worksheets/sheet2.xml']
   reverse=re.sub(rb'EXACT\(UPPER\(([A-Z]+\d+)\),UPPER\(([A-Z]+\d+)\)\)',rb'EXACT(\1,\2)',fixed)
   assert reverse==tracker
  os.replace(tmp,p)
  report.append({'edition':folder,'file':p.name,'prior_sha256':before,'corrected_sha256':sha(p),'original_batch14_sha256':sha(SRC/p.name),'normalized_comparisons':actual,'only_changed_member':'xl/worksheets/sheet2.xml','reverse_exact_byte_match':True})
(P/'qa/PARTICIPANT-CASE-CORRECTION.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
