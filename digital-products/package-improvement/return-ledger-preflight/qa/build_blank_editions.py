from pathlib import Path
import importlib.util,shutil,hashlib
P=Path(__file__).resolve().parents[1];S=P.parent.parent/'batch33'/'sheets'
spec=importlib.util.spec_from_file_location('b33',S/'build_sheets.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
m.OUT=P/'buyer/01-blank-workbooks'
original=m._original_make
def blank(*args,**kw):
    a=list(args);a[4]=[];a[8]=[(l,f,0,k) for l,f,v,k in a[8]];a[12]=lambda g,j:''
    return original(*a,**kw)
m.make=blank
for slug,fn in [
 ('return-order-discount-largest-remainder-audit','discount'),
 ('return-partial-quantity-cumulative-minor-unit-allocation','cumulative'),
 ('return-split-tender-origin-cap-audit','tender'),
 ('return-cash-versus-noncash-recovery-reconcile','cash')]:
    shutil.copy2(S/(slug+'.xlsx'),P/'buyer/02-worked-examples'/(slug+'.xlsx'))
    shutil.copy2(S/'previews'/(slug+'.png'),P/'buyer/04-preview'/(slug+'.png'))
    getattr(m,fn)()
    f=m.OUT/(slug+'.xlsx');print(f.name,hashlib.sha256(f.read_bytes()).hexdigest())
shutil.copy2(S/'NATIVE-QA.md',P/'buyer/03-guide-and-review/SOURCE-batch33-NATIVE-QA.md')
