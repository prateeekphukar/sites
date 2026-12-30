from pathlib import Path
import importlib.util,shutil,hashlib,sys
sys.dont_write_bytecode=True
P=Path(__file__).resolve().parents[1];S=P.parent.parent/'batch14'/'sheets'
spec=importlib.util.spec_from_file_location('b14',S/'build_sheets.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
m.OUT=P/'buyer/01-blank-workbooks';original=m.make
def blank(*args,**kw):
 a=list(args);a[4]=[];settle=a[1].startswith('trip-settlement');a[8]=[(l,f,'' if settle and i==4 else 0,k) for i,(l,f,v,k) in enumerate(a[8])];a[12]=lambda g,j:'' if settle else 0
 return original(*a,**kw)
m.make=blank
for slug,fn in [('trip-expense-explicit-share-reconcile','shares'),('trip-settlement-record-balance-reconcile','settlement')]:
 shutil.copy2(S/(slug+'.xlsx'),P/'buyer/02-worked-examples'/(slug+'.xlsx'));shutil.copy2(S/'previews'/(slug+'.png'),P/'buyer/04-preview'/(slug+'.png'));getattr(m,fn)();f=m.OUT/(slug+'.xlsx');print(f.name,hashlib.sha256(f.read_bytes()).hexdigest())
shutil.copy2(S/'NATIVE-QA.md',P/'buyer/03-guide-and-review/SOURCE-batch14-NATIVE-QA.md')
