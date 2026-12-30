"""Build ZIP only after corrected native QA signoff from release owner."""
from pathlib import Path
import hashlib,zipfile,json
P=Path(__file__).resolve().parents[1];B=P/'buyer';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
paths=sorted(p for p in B.rglob('*') if p.is_file() and p.name!='SHA256SUMS.txt')
(B/'SHA256SUMS.txt').write_text(''.join(f'{sha(p)}  {p.relative_to(B).as_posix()}\n' for p in paths))
paths=sorted(p for p in B.rglob('*') if p.is_file());z=P/'Label-Layout-Record-Preflight-v1.1.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as o:
 for p in paths:o.write(p,p.relative_to(B).as_posix())
with zipfile.ZipFile(z) as o:
 assert o.testzip() is None and o.namelist()==[p.relative_to(B).as_posix() for p in paths]
 for p in paths:assert hashlib.sha256(o.read(p.relative_to(B).as_posix())).hexdigest()==sha(p)
 assert all('..' not in Path(k).parts and not Path(k).is_absolute() for k in o.namelist())
report={'zip':z.name,'sha256':sha(z),'size_bytes':z.stat().st_size,'file_count':len(paths),'verified_crc_and_entry_sha256':True,'files':[{'path':p.relative_to(B).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size} for p in paths]}
(P/'PACKAGE-VERIFICATION.json').write_text(json.dumps(report,indent=2)+'\n');(P/(z.name+'.sha256')).write_text(f'{sha(z)}  {z.name}\n')
print(json.dumps({k:v for k,v in report.items() if k!='files'},indent=2))
