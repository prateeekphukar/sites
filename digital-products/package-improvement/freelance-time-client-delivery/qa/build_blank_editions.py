"""Recreate blank editions from the original Batch27 generator without modifying original source.
Usage: python qa/build_blank_editions.py; overwrites local blank derivatives only."""
from pathlib import Path
import importlib.util
P=Path(__file__).resolve().parents[1]
S=P.parent.parent/'batch27'/'sheets'
spec=importlib.util.spec_from_file_location('b27',S/'build_sheets.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
m.OUT=P/'buyer/01-blank-workbooks'
orig=m._original_make
def blank(*args,**kwargs):
    a=list(args);a[4]=[]
    a[8]=[(label,formula,0,kind) for label,formula,value,kind in a[8]]
    a[12]=lambda group,j:0
    return orig(*a,**kwargs)
m.make=blank
for fn in m.FUNCS:print(fn()['slug'])
