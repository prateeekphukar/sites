from pathlib import Path
import importlib.util,shutil,hashlib,zipfile,csv,sys
sys.dont_write_bytecode=True
P=Path(__file__).resolve().parents[1];S=P.parent.parent;B=P/'buyer';Q=P/'qa'
archive=S/'ready-to-sell/2027-reset-starter/Peedeefff-2027-Reset-Starter.zip'
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None;names=z.namelist();assert len(names)==17
    template_names=[n for n in names if n.startswith(('sheets/','notion/','obsidian/'))]
    assert len(template_names)==15
    for name in template_names:
        src=S/name;raw=z.read(name);assert raw==src.read_bytes(),name
        target=B/'02-worked-examples'/Path(name).name if name.startswith('sheets/') else B/'03-format-alternatives'/name
        target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(raw)
        if name.endswith('.xlsx'):shutil.copy2(S/'sheets/previews'/(src.stem+'.png'),B/'05-preview'/(src.stem+'.png'))
    print('15 exact source/archive members preserved')
for f in sorted((B/'03-format-alternatives/notion').glob('*/data.csv')):
    with f.open(newline='',encoding='utf-8') as h:row=next(csv.reader(h))
    with (f.parent/'blank-data.csv').open('w',newline='',encoding='utf-8') as h:csv.writer(h,lineterminator='\n').writerow(row)
s=S/'sheets';spec=importlib.util.spec_from_file_location('b01',s/'build_sheets.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
m.OUT=B/'01-blank-workbooks';original=m.make
def blank(*args,**kw):
    a=list(args);a[4]=[];a[8]=[(l,f,'' if k=='p' else 0,k) for l,f,v,k in a[8]]
    a[12]=(lambda g,j:0) if a[1]=='weekly-time-budget-audit' else (lambda g,j:'')
    return original(*a,**kw)
m.make=blank
for fn in ['goals','habits','time_audit']:
    e=getattr(m,fn)();f=m.OUT/e['file'];print(f.name,hashlib.sha256(f.read_bytes()).hexdigest())
shutil.copy2(s/'NATIVE-REPAIR-QA.md',B/'04-guide-and-review/SOURCE-NATIVE-QA.md')
shutil.copy2(s/'native-qa-resolution-habit-subscriptions.json',B/'04-guide-and-review/SOURCE-NATIVE-GOAL-HABIT-QA.json')
