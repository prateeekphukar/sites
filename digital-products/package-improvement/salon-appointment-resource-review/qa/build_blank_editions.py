from pathlib import Path
import importlib.util,shutil,re,zipfile
P=Path(__file__).resolve().parents[1];S=P.parent.parent
specs=[('batch44',['salon-two-resource-grid-slot-intersection-audit','salon-three-phase-staff-vs-station-occupancy-audit'],['slots','occupancy']),('batch08',['appointment-attendance-outcome-audit','cancelled-slot-waitlist-match'],['attendance','waitlist'])]
for batch,slugs,funcs in specs:
    src=S/batch/'sheets';spec=importlib.util.spec_from_file_location(batch,src/'build_sheets.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    m.OUT=P/'buyer/01-blank-workbooks'
    original=getattr(m,'_original_make',m.make)
    def blank(*args,**kw):
        a=list(args);a[4]=[]
        a[8]=[(label,formula,'' if kind=='p' else 0,kind) for label,formula,value,kind in a[8]]
        a[12]=(lambda group,j:'') if batch=='batch44' else (lambda group,j:0)
        return original(*a,**kw)
    m.make=blank
    for slug,fn in zip(slugs,funcs):
        shutil.copy2(src/(slug+'.xlsx'),P/'buyer/02-worked-examples'/(slug+'.xlsx'))
        shutil.copy2(src/'previews'/(slug+'.png'),P/'buyer/04-preview'/(slug+'.png'))
        getattr(m,fn)()
        # Older date-based modules require explicit date setup; clear only Dashboard date inputs from derived blank edition.
        # Preserve all original formula text, date cell style and validation.
        if batch=='batch08':
            file=m.OUT/(slug+'.xlsx');tmp=file.with_suffix('.tmp')
            with zipfile.ZipFile(file) as z,zipfile.ZipFile(tmp,'w') as out:
                for info in z.infolist():
                    data=z.read(info.filename)
                    if info.filename=='xl/worksheets/sheet3.xml':
                        for cell in ('C3','F3','H3') if slug.startswith('appointment-attendance') else ('C3',):
                            patt=rb'(<c r="'+cell.encode()+rb'"[^>]*>)<v>[^<]*</v>(</c>)'
                            data,n=re.subn(patt,rb'\1\2',data)
                            assert n==1,(slug,cell)
                    out.writestr(info,data)
            tmp.replace(file)
        print(slug)
    proof='NATIVE-QA.md' if batch=='batch44' else 'NATIVE-REPAIR-QA.md'
    shutil.copy2(src/proof,P/'buyer/03-guide-and-review'/('SOURCE-'+batch+'-NATIVE-QA.md'))
