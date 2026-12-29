#!/usr/bin/env python3
"""Six original fictional archive and genealogy records evidence records spreadsheet templates by Peedeefff; requires XlsxWriter."""
from pathlib import Path
from datetime import date, datetime, timedelta
import json
import xlsxwriter
OUT=Path(__file__).resolve().parent
START, END=6,205
def rng(c):return "Tracker!$"+c+"$6:$"+c+"$205"
D=date
def safe(a,b):return a/b if b else 0
def dateval():return {"validate":"date","criteria":"between","minimum":datetime(2000,1,1),"maximum":datetime(2100,12,31)}
def positive(n=1e12):return {"validate":"decimal","criteria":"between","minimum":0,"maximum":n}
def integer(n):return {"validate":"integer","criteria":"between","minimum":0,"maximum":n}
def options(values):return {"validate":"list","source":list(values)}
def guard(expr):
    return lambda r:f'=IF(A{r}="","",{expr(r)})'
def total(rows,c):return sum(x[c] for x in rows)
def cnt():return f'=COUNTA({rng("A")})'
def metric(label,formula,value,kind="n"):return label,formula,value,kind

def make(title,slug,description,headers,rows,formulas,validation,types,metrics,groups,series,gs,gv,instructions,asof=None,chart_title="At a glance",chart_pct=False,period=None,chart_only=None,ratio_cols=None,chart_max=None):
    wb=xlsxwriter.Workbook(OUT/(slug+'.xlsx'))
    wb.set_properties({'title':title,'author':'Peedeefff','comments':'Original template with fictional example data. No macros.'})
    wb.set_calc_mode('auto')
    navy,teal,ink,light='#122D3B','#087F78','#233849','#E6F5F2'
    title_style=wb.add_format({'font_name':'Aptos Display','font_size':22,'bold':True,'font_color':'#FFFFFF','bg_color':navy,'valign':'vcenter'})
    hint=wb.add_format({'font_size':11,'font_color':'#536E7B','text_wrap':True,'valign':'vcenter'})
    heading=wb.add_format({'font_color':'#FFFFFF','bg_color':teal,'bold':True,'text_wrap':True,'valign':'vcenter'})
    card=wb.add_format({'font_color':navy,'bg_color':light,'bold':True,'valign':'vcenter','text_wrap':True,'font_size':12})
    good=wb.add_format({'bg_color':'#D6F1E4','font_color':'#175E43','bold':True})
    attention=wb.add_format({'bg_color':'#FFE1D7','font_color':'#932D20','bold':True})
    kpi_fmt={k:wb.add_format({'font_name':'Aptos','font_size':16,'bold':True,'font_color':teal,'bg_color':'#E6F5F2','num_format':n,'valign':'vcenter','bottom':1,'bottom_color':'#D0E6E2'}) for k,n in {'t':'@','n':'0.00','i':'0','a':'#,##0.00;[Red]-#,##0.00','p':'0.0%','d':'yyyy-mm-dd','ts':'yyyy-mm-dd hh:mm'}.items()}
    text_style=wb.add_format({'font_size':12,'font_color':ink,'text_wrap':True,'valign':'vcenter'})
    styles={}
    for k,numfmt in {'t':'@','n':'0.00','i':'0','a':'#,##0.00;[Red]-#,##0.00','p':'0%','d':'yyyy-mm-dd','ts':'yyyy-mm-dd hh:mm'}.items():
        for mode,bg in (('input','#FFFFFF'),('calc',light)):
            styles[k,mode]=wb.add_format({'font_name':'Aptos','font_size':11,'font_color':ink,'num_format':numfmt,'bg_color':bg,'bottom':1,'bottom_color':'#E0EBED','valign':'vcenter'})
    intro=wb.add_worksheet('Start Here');intro.hide_gridlines(2);intro.set_tab_color(navy)
    intro.set_column('A:A',4);intro.set_column('B:G',18);intro.set_row(1,45)
    intro.merge_range('B2:G2',title,title_style);intro.merge_range('B4:G5',description,hint)
    intro.merge_range('B7:G7','QUICK START',heading)
    generic=['Open in Excel or upload the XLSX to Google Drive and use Open with Google Sheets.',
        'Replace or delete fictional sample input cells in Tracker (white). Keep the teal calculated cells, including formulas in preallocated blank rows.',
        'The Dashboard summarizes all records through row 205. Extend formulas, filters, validation and totals together if adding more rows.']
    for i,inst in enumerate(generic+instructions,7):
        intro.merge_range(i,1,i,6,f'{i-6}. {inst}',text_style);intro.set_row(i,40)
    intro.merge_range(i+2,1,i+3,6,'General-purpose review organizer only. Fictional examples. Evidence aliases are manually supplied, never verified by this workbook. No transactions or external actions.',hint)
    tracker=wb.add_worksheet('Tracker');tracker.hide_gridlines(2);tracker.set_tab_color(teal)
    n=len(headers);tracker.set_row(0,44);tracker.merge_range(0,0,0,n-1,title,title_style)
    tracker.merge_range(2,0,2,n-1,'WHITE: input   |   SEAFOAM: calculated   |   Sample records are fictional',hint)
    tracker.set_row(START-2,32);tracker.write_row(START-2,0,headers,heading)
    for j,h in enumerate(headers):tracker.set_column(j,j,max(17,min(len(h)+6,31),24 if j==0 else 0))
    for r in range(START,END+1):
        row=rows[r-START] if r-START<len(rows) else None
        tracker.set_row(r-1,22)
        for j in range(n):
            typ=types.get(j,'t')
            if j in formulas:
                fn,v=formulas[j]
                tracker.write_formula(r-1,j,fn(r),styles[typ,'calc'],v(row) if row else '')
            elif row is None:
                tracker.write_blank(r-1,j,None,styles[typ,'input'])
            elif isinstance(row[j],datetime):
                tracker.write_datetime(r-1,j,row[j],styles[typ,'input'])
            elif isinstance(row[j],date):
                tracker.write_datetime(r-1,j,datetime.combine(row[j],datetime.min.time()),styles[typ,'input'])
            else:tracker.write(r-1,j,row[j],styles[typ,'input'])
    tracker.autofilter(START-2,0,END-1,n-1);tracker.freeze_panes(START-1,1)
    for j,rule in validation.items():
        tracker.data_validation(START-1,j,END-1,j,{'error_type':'stop','error_title':'Check input','error_message':'Choose an allowed value.',**rule})
    for j in formulas:
        if headers[j].startswith(('Ordinal offset ','Parent ordinal ')):continue
        if types.get(j)=='p':
            tracker.conditional_format(START-1,j,END-1,j,{'type':'data_bar','bar_color':'#29B5AA'})
        elif types.get(j,'t')=='t':
            for word in (('Graph complete','Guide reachable','Edge valid') if slug=='digital-package-start-node-reachability-audit' else ('Comparable words','Resolved match','Accepted recorded','Assignment matched','Reveal matched','Score recorded')):
                tracker.conditional_format(START-1,j,END-1,j,{'type':'text','criteria':'containing','value':word,'format':good,'stop_if_true':True})
            for word in ('Held','Missing','Mismatch','Overlap','Orphan','Below threshold','Deficit','Unexpected'):
                tracker.conditional_format(START-1,j,END-1,j,{'type':'text','criteria':'containing','value':word,'format':attention})
    dash=wb.add_worksheet('Dashboard');dash.hide_gridlines(2);dash.set_tab_color('#F3AC58')
    dash.set_column('A:A',4);dash.set_column('B:B',42);dash.set_column('C:E',19);dash.set_column('F:L',13);dash.set_row(1,44)
    dash.merge_range('B2:L2',title+'  |  Dashboard',title_style)
    if asof:
        dash.write('B3','Cutoff local date' if slug=='library-physical-copy-loan-interval-audit' else 'Cutoff (UTC)',hint);dash.write_datetime('C3',asof if isinstance(asof,datetime) else datetime.combine(asof,datetime.min.time()),styles['ts' if isinstance(asof,datetime) else 'd','input']);dash.set_column('C:C',23)
    else:dash.merge_range('B3:L3','Live snapshot based on all rows in Tracker',hint)
    if period:
        dash.set_row(2,32);dash.write('E3','Period start (UTC)',hint);dash.write_datetime('F3',datetime.combine(period[0],datetime.min.time()),styles['d','input']);dash.data_validation('F3',dateval());dash.write('G3','Period end (UTC)',hint);dash.write_datetime('H3',datetime.combine(period[1],datetime.min.time()),styles['d','input']);dash.data_validation('H3',dateval())
    dash.write_row('B5',['KEY METRIC','VALUE'],heading)
    for i,(label,formula,value,kind) in enumerate(metrics,5):
        dash.write(i,1,label,card);dash.write_formula(i,2,formula,kpi_fmt[kind],value);dash.set_row(i,36)
    gr=max(11,6+len(metrics));dash.write_row(gr-1,1,['BREAKDOWN',*series],heading)
    for i,g in enumerate(groups,gr):
        dash.write(i,1,g,styles['t','input'])
        for c in range(len(series)):
            dash.write_formula(i,c+2,gs(i+1,c),styles['p' if (c in ratio_cols if ratio_cols is not None else chart_pct) else 'n','calc'],gv(g,c))
    chart=wb.add_chart({'type':'column'})
    for j in (chart_only if chart_only is not None else range(len(series))):
        opts={'name':['Dashboard',gr-1,j+2],'categories':['Dashboard',gr,1,gr+len(groups)-1,1],
            'values':['Dashboard',gr,j+2,gr+len(groups)-1,j+2],'fill':{'color':[teal,'#F3AC58','#617E93','#A078AC'][j]},'border':{'none':True}}
        opts['values_data']=[None if gv(g,j)=='' else gv(g,j) for g in groups]
        chart.show_blanks_as('gap')
        chart.add_series(opts)
    chart.set_title({'name':chart_title,'name_font':{'color':navy,'size':13}});
    chart.set_x_axis({'label_position':'low','num_font':{'color':ink}});chart.set_y_axis({'num_format':'0%' if chart_pct else '0.##','major_gridlines':{'visible':True,'line':{'color':'#D6E9E5'}},'num_font':{'color':ink},'min':0,**({'max':chart_max} if chart_max is not None else {})});chart.set_legend({'position':'bottom'} if (len(chart_only) if chart_only is not None else len(series))>1 else {'none':True})
    chart.set_chartarea({'border':{'none':True},'fill':{'color':'#FFFFFF'}})
    chart.set_plotarea({'border':{'none':True},'fill':{'color':'#F3FAF8'}})
    chart.set_size({'width':565 if len(series)>3 else 600,'height':340});dash.insert_chart('G5' if len(series)>3 else 'F5',chart)
    dash.freeze_panes(4,2);wb.close()
    return {'slug':slug,'title':title,'file':slug+'.xlsx','sample_rows':len(rows),'ready_rows':200,'formula_columns':len(formulas),'has_chart':True,'native_google_sheets':False,'metrics':{x[0]:x[2] for x in metrics}}
def breakdown(rows, groupcol, valuecol, group, j=0):
    return sum(x[valuecol+j] for x in rows if x[groupcol]==group)
def avg_rate(rows,groupcol,group,fn):
    match=[fn(x) for x in rows if x[groupcol]==group]
    return safe(sum(match),len(match))
# Formula-building helpers: nested IFs avoid mismatched parentheses and ensure
# Excel type tests precede arithmetic on optional/potentially invalid inputs.
def q(s):return '"'+s.replace('"','""')+'"'
def call(fn,*args):return fn+'('+','.join(args)+')'
def xif(test,yes,no):return call('IF',test,yes,no)
def blank(c):return 'LEN(TRIM('+c+'&""))=0'
def missing(*cs):return call('OR',*(blank(c) for c in cs))
def neg(expr):return call('NOT',expr)
def exact(a,b):return call('EXACT',a,b)
def anyx(*xs):return call('OR',*xs)
def allx(*xs):return call('AND',*xs)
def valid_num(c,lo='0',hi='100000000',whole=False):
    tests=[c+'>='+lo,c+'<='+hi]
    if whole:tests.append(c+'=INT('+c+')')
    return xif('ISNUMBER('+c+')',allx(*tests),'FALSE')
def valid_date(c):return valid_num(c,'DATE(2000,1,1)','DATE(2100,12,31)',True)
def valid_choice(c,choices):return anyx(*(exact(c,q(v)) for v in choices))
def ladder(pairs,default):
    result=q(default)
    for test,outcome in reversed(pairs):result=xif(test,q(outcome),result)
    return result
def review_chart(groupcol, statuscol, success):
    def g(r,j):
        achieved=f'COUNTIFS({rng(groupcol)},B{r},{rng(statuscol)},"{success}")'
        return '='+achieved if j==0 else f'=COUNTIFS({rng(groupcol)},B{r},{rng(statuscol)},"?*")-'+achieved
    return g
def review_metrics(statuscol,rows,state,success,names=('Records assessed','Evidence ready (recorded)','Held for review')):
    n=sum(state(x)==success for x in rows)
    return [metric(names[0],f'=COUNTIF({rng(statuscol)},"?*")',len(rows),'i'),metric(names[1],f'=COUNTIF({rng(statuscol)},"{success}")',n,'i'),metric(names[2],f'=COUNTIF({rng(statuscol)},"?*")-COUNTIF({rng(statuscol)},"{success}")',len(rows)-n,'i')]
def crit(c):
    # COUNTIF criteria use literal escaped identifiers (not wildcard patterns).
    return '"="&SUBSTITUTE(SUBSTITUTE(SUBSTITUTE('+c+',"~","~~"),"*","~*"),"?","~?")'
def countid(column,c):return 'COUNTIF('+rng(column)+','+crit(c)+')'
def asof_ok():return valid_date('Dashboard!$C$3')
def valid_minutes(c,lo='0',hi='1440'):return valid_num(c,lo,hi,True)
# Each row includes independent expected sample outputs at its calculated positions.
# This also makes cached values explicit, deterministic and reviewable.
def refs_unique(c,columns):
    return '+'.join(countid(col,c) for col in columns)
def exact_id_match(col,c):
    return f'COUNTIF({rng(col)},{crit(c)})'
def cached(j):return lambda row:row[j]
def review_guard(expr,lastcol):
    # A missing identifier does not hide other entered inputs.
    return lambda r:f'=IF(COUNTA(A{r}:{lastcol}{r})=0,"",IF(LEN(TRIM(A{r}&""))=0,"Held missing record ID",{expr(r)}))'
def checked_guard(expr,col):
    return lambda r:f'=IF({col}{r}="","",{expr(r)})'

def ops_count(col, success):
    return f'COUNTIF({rng(col)},{q(success)})'
def all_assessed(col):return f'COUNTIF({rng(col)},"?*")'
def standard_metrics(col,rows,j,success):
    n=sum(x[j]==success for x in rows)
    return [metric('Rows assessed','='+all_assessed(col),len(rows),'i'),metric(success,'='+ops_count(col,success),n,'i'),metric('Not matched / held','='+all_assessed(col)+'-'+ops_count(col,success),len(rows)-n,'i')]
def status_chart(groupcol,statuscol,success):
    return review_chart(groupcol,statuscol,success)
def status_cache(rows,groupidx,stateidx,success):
    return lambda g,j:sum(x[groupidx]==g and (x[stateidx]==success)==(j==0) for x in rows)
T=datetime
CUT=T(2027,1,15,12)
def tsvalid(c):return valid_num(c,'DATE(2000,1,1)','DATE(2101,1,1)-1/86400')
def tsopt():return {'validate':'decimal','criteria':'between','minimum':36526,'maximum':73415}
def group_count(fields):return 'COUNTIFS('+','.join(rng(col)+','+expr for col,expr in fields)+')'
def row_count(col,status):return f'COUNTIF({rng(col)},{q(status)})'
def kpis(col,rows,idx,good):
    n=sum(x[idx]==good for x in rows)
    return [metric('Rows reviewed','='+all_assessed(col),len(rows),'i'),metric('Recorded match','='+row_count(col,good),n,'i'),metric('Other review rows','='+all_assessed(col)+'-'+row_count(col,good),len(rows)-n,'i')]
def grouped(rows,gidx,sidx,groups,states,groupcol,statuscol):
    return (lambda r,j:f'=COUNTIFS({rng(groupcol)},B{r},{rng(statuscol)},{q(states[j])})',
            lambda g,j:sum(x[gidx]==g and (x[sidx].startswith(states[j][:-1]) if states[j].endswith('*') else x[sidx]==states[j]) for x in rows))
def positiveint(c,hi='100000000'):return valid_num(c,'1',str(hi),True)
def nonnegative(c,hi='100000000'):return valid_num(c,'0',str(hi),True)
def dec(c,maxval='100000000'):return f'IF(ISNUMBER({c}),AND({c}>=0,{c}<={maxval},ROUND({c},3)={c}),FALSE)'
def held_count(c):return row_count(c,'Held*')

from xlsxwriter.utility import xl_col_to_name as col
def keys(r,seq):return [(c,crit(f'{c}{r}')) for c in seq]
def marker(r,seq,role):
    d=chr(36);z=','.join(f'{d}{c}{d}6:{c}{r},{crit(f"{c}{r}")}' for c in seq)
    return f'IF(OR({role}{r}<>"Required",{missing(*(f"{c}{r}" for c in seq))}),"",IF(COUNTIFS({z},{d}{role}{d}6:{role}{r},"Required")=1,1,0))'
def simple(slug,title,fields,rows,seq,role,check,states,groups,valid,types,instructions,extra=None):
    i=len(fields);st=col(i);mk=col(i+1);last=col(i-1);success=states[0]
    def expr(r):return ladder([(countid('A',f'A{r}')+'>1','Held duplicate record ID'),(missing(*(f'{c}{r}' for c in seq)),'Held missing key'),(neg(valid_choice(f'{role}{r}',['Required','Optional'])),'Held unclassified role'),(group_count(keys(r,seq))+'>1','Held duplicate logical key')]+check(r),success)
    n=f'SUM({rng(mk)})';cs=[f'COUNTIFS({rng(mk)},1,{rng(st)},{q(x)})' for x in states]
    k=[metric('Known distinct required keys','='+n,sum(row[i+1] or 0 for row in rows),'i')]+[metric(x+' required keys','='+c,sum(row[i+1]==1 and row[i]==x for row in rows),'i') for x,c in zip(states,cs)]
    k += [metric('Other required held keys','='+n+'-'+'-'.join(cs),sum(row[i+1]==1 and row[i] not in states for row in rows),'i'),metric('Held input rows','='+held_count(st),sum(row[i].startswith('Held') for row in rows),'i')]
    def gs(r,j):
        vals=[f'COUNTIFS({rng("B")},B{r},{rng(mk)},1,{rng(st)},{q(x)})' for x in states]
        return '='+ (vals[j] if j<len(vals) else f'COUNTIFS({rng("B")},B{r},{rng(mk)},1)-'+'-'.join(vals))
    def gv(g,j):return sum(row[1]==g and row[i+1]==1 and (row[i]==states[j] if j<len(states) else row[i] not in states) for row in rows)
    fs={i:(review_guard(expr,last),cached(i)),i+1:(checked_guard(lambda r:marker(r,seq,role),st),cached(i+1))}
    headers=fields+['Review state','Known required marker'];ty={**types,i+1:'i'}
    if extra:
        for name,fn,kind in extra:
            j=len(headers);headers.append(name);fs[j]=(checked_guard(fn,st),cached(j));ty[j]=kind
    return make(title,slug,title+' — fictional evidence records only.',headers,rows,fs,valid,ty,k,groups,states+['Other held keys'],gs,gv,instructions,chart_title='Known required keys by recorded outcome')





def derived(fn,labels,columns):
    old=globals()['make']
    def wrap(*args,**kwargs):
        a=list(args);rows=a[4];groups=a[9];indices=[int(x) for x in columns]
        def gs(r,j):
            c=col(indices[j]);n=f'COUNTIFS({rng("B")},B{r},{rng(c)},">=0")'
            return f'=IF({n}=0,"",SUMIFS({rng(c)},{rng("B")},B{r}))'
        def gv(g,j):
            vals=[x[indices[j]] for x in rows if x[1]==g and isinstance(x[indices[j]],(int,float))]
            return sum(vals) if vals else ''
        a[10]=labels;a[11]=gs;a[12]=gv;kwargs['chart_title']='Derived review quantities by group'
        return old(*a,**kwargs)
    globals()['make']=wrap
    try:return fn()
    finally:globals()['make']=old
def paths():
    f='Record ID|Release alias|Revision|File record key|Requirement|Manifest count|Complete affirmation|Relative path text|Path evidence|Component 1|Component 2|Lexical review|Canonical destination|Input review|Final review|Known required marker|Distinct canonical marker|Collision marker'.split('|')
    def row(i,g,p,path,lex,final,m=1,can='',c1='',c2='',n=2,role='Required',dest='',collision='',gate='Input valid'):
        return(i,g,'V1',p,role,n,'Complete',path,'E'+p,c1,c2,lex,can,gate,final,m,dest,collision)
    rows=[row('R1','Release A','F1','Docs/Guide.pdf','Lexical valid','Held canonical duplicate',can='docs/guide.pdf',c1='Docs',c2='Guide.pdf',dest=1,collision=1),row('R2','Release A','F2','docs/guide.pdf','Lexical valid','Held canonical duplicate',can='docs/guide.pdf',c1='docs',c2='guide.pdf',dest=0,collision=1),row('R3','Release B','F3','README','Lexical valid','Held file/folder prefix',can='readme',c1='README',dest=1,collision=1),row('R4','Release B','F4','README/Guide.pdf','Lexical valid','Held file/folder prefix',can='readme/guide.pdf',c1='README',c2='Guide.pdf',dest=1,collision=1),row('R5','Release C','F5','AUX.txt','Held invalid path','Held invalid path',c1='AUX.txt'),row('R6','Release C','F6','Docs/','Held invalid path','Held invalid path',c1='Docs'),row('R7','Release D','F7','Guide.pdf','Lexical valid','Path clear',can='guide.pdf',c1='Guide.pdf',dest=1,collision=0),row('','Release D','F8','Readme.txt','Lexical valid','Held missing record ID',can='readme.txt',c1='Readme.txt',dest=1,gate='Held missing record ID'),row('R9','Release E','F9','A1.pdf','Lexical valid','Path clear',can='a1.pdf',c1='A1.pdf',dest=1,collision=0,n=1)]
    def component(r,k):
        H=f'H{r}';return f'IFERROR(LEFT({H},FIND("/",{H})-1),{H})' if k==1 else f'IFERROR(MID({H},FIND("/",{H})+1,LEN({H})),"")'
    allowed='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_.-'
    reserved=['CON','PRN','AUX','NUL']+['COM'+str(i) for i in range(1,10)]+['LPT'+str(i) for i in range(1,10)]
    def validcomp(c):
        # Per-character checks without regex; fixed 12 ASCII characters per component.
        chars=[f'OR(LEN({c})<{j},ISNUMBER(FIND(MID({c},{j},1),"{allowed}")))' for j in range(1,13)]
        base=f'UPPER(IFERROR(LEFT({c},FIND(".",{c})-1),{c}))'
        return allx(f'LEN({c})>=1',f'LEN({c})<=12',f'LEFT({c},1)<>"."',f'RIGHT({c},1)<>"."',neg(valid_choice(base,reserved)),*chars)
    def lex(r):
        slash=f'LEN(H{r})-LEN(SUBSTITUTE(H{r},"/",""))'
        return f'IF(AND(ISTEXT(H{r}),{slash}<=1,{validcomp(f"J{r}")},IF({slash}=1,{validcomp(f"K{r}")},K{r}="")),"Lexical valid","Held invalid path")'
    def gate(r):
        A,B,C,D,E,F,G,H,I=[f'{x}{r}' for x in 'ABCDEFGHI']
        return ladder([(countid('A',A)+'>1','Held duplicate record ID'),(missing(B,C,D,I),'Held missing manifest key/evidence'),(neg(valid_choice(E,['Required','Optional'])),'Held unclassified role'),(group_count(keys(r,'BCD'))+'>1','Held duplicate file key'),(anyx(neg(positiveint(F,'200')),neg(exact(G,q('Complete'))),group_count(keys(r,'BC')+[('E',q('Required'))])+'<>'+F,group_count(keys(r,'BC')+[('E',q('Required')),('F',crit(F)),('G',q('Complete'))])+'<>'+F),'Held incomplete declared manifest'),(countid('I',I)+'>1','Held repeated path evidence')],'Input valid')
    def final(r):
        key=keys(r,'BC')
        duplicate=group_count(key+[('M',crit(f'M{r}'))])
        prefix=group_count(key+[('M',f'"="&M{r}&"/*"')])
        parent=group_count(key+[('M',crit(f'LOWER(J{r})'))])
        return ladder([(f'N{r}<>"Input valid"','Held invalid input')],'Path clear') if False else f'IF(N{r}<>"Input valid",N{r},IF(L{r}<>"Lexical valid",L{r},IF({duplicate}>1,"Held canonical duplicate",IF(OR({prefix}>0,AND(K{r}<>"",{parent}>0)),"Held file/folder prefix","Path clear"))))'
    def marker_canon(r):
        d=chr(36);z='COUNTIFS('+','.join(f'{d}{c}{d}6:{c}{r},{crit(f"{c}{r}")}' for c in 'BCM')+')'
        return f'IF(OR(M{r}="",{missing(f"B{r}",f"C{r}")}),"",IF({z}=1,1,0))'
    # All input rows, including missing ID, lexical metadata retained for collision diagnostics; no whole manifest approval.
    fs={9:(lambda r:f'=IF(COUNTA(A{r}:I{r})=0,"",{component(r,1)})',cached(9)),10:(lambda r:f'=IF(COUNTA(A{r}:I{r})=0,"",{component(r,2)})',cached(10)),11:(lambda r:f'=IF(COUNTA(A{r}:I{r})=0,"",{lex(r)})',cached(11)),12:(checked_guard(lambda r:f'IF(L{r}="Lexical valid",LOWER(H{r}),"")','L'),cached(12)),13:(review_guard(gate,'I'),cached(13)),14:(checked_guard(final,'N'),cached(14)),15:(checked_guard(lambda r:marker(r,'BCD','E'),'N'),cached(15)),16:(checked_guard(marker_canon,'N'),cached(16)),17:(checked_guard(lambda r:f'IF(N{r}="Input valid",IF(OR(O{r}="Held canonical duplicate",O{r}="Held file/folder prefix"),1,IF(O{r}="Path clear",0,"")),"")','N'),cached(17))}
    k=[metric('Known required file keys',f'=SUM({rng("P")})',9,'i'),metric('Lexical canonical destinations',f'=SUM({rng("Q")})',6,'i'),metric('Required clear keys',f'=COUNTIFS({rng("P")},1,{rng("O")},"Path clear")',2,'i'),metric('Collision records','='+f'SUM({rng("R")})',4,'i'),metric('Held input rows','='+held_count('O'),7,'i')]
    groups=['Release A','Release B','Release C','Release D','Release E']
    def gs(r,j):
        return f'=SUMIFS({rng("Q" if j==0 else "R")},{rng("B")},B{r})'
    return make('Digital Package Portable Path Collision Audit','digital-package-portable-path-collision-audit','Fictional path metadata only, conservative ASCII lexical profile.',f,rows,fs,{4:options(['Required','Optional']),5:integer(200),6:options(['Complete','Unknown'])},{5:'i',15:'i',16:'i',17:'i'},k,groups,['Distinct canonical','Collision rows'],gs,lambda g,j:sum(x[16+j] or 0 for x in rows if x[1]==g),['One complete declared release/revision manifest row per file key/evidence; relative string 1–2 ASCII components, 1–12 characters each, letters/digits/underscore/hyphen/dot, no leading/trailing dot, DOS base reserved aliases rejected. Slash only separator. Lowercase canonical, duplicate or whole-component prefix collisions held.','Manifest completeness is manual; lexical counts diagnose supplied list, not platform/file validation. No actual path construction, scanning, extraction, access or security claim.'],chart_title='Canonical destinations and collision rows')
def bytes_budget():
    f='Record ID|Release alias|Edition revision|Attachment slot ID|Requirement|Declared required count|Maximum slot count|Per-slot byte ceiling|Total byte ceiling|Raw estimate bytes|Inventory evidence|Observed release|Observed revision|Observed slot|Measured packed bytes|Measurement evidence'.split('|')
    def row(i,g,p,n,raw,actual,st,m=1,rev='V1',maxcount=2,limit=10,total=20,delta='',head='',packed='',groupraw='',grouphead='',final=''):
        return(i,g,'V1',p,'Required',n,maxcount,limit,total,raw,'I'+p,g,rev,p,actual,'EV'+p,st,m,delta,head,packed,groupraw,grouphead,final)
    rows=[row('R1','Release A','S1',2,15,12,'Held per-slot ceiling',delta=-3,head=-2,packed=18,groupraw=21,grouphead=2,final='Held budget'),row('R2','Release A','S2',2,6,6,'Measured slot within ceiling',delta=0,head=4),row('R3','Release B','S3',2,8,8,'Measured slot within ceiling',total=15,delta=0,head=2,packed=16,groupraw=16,grouphead=-1,final='Held budget'),row('R4','Release B','S4',2,8,8,'Measured slot within ceiling',total=15,delta=0,head=2),row('R5','Release C','S5',2,0,0,'Measured slot within ceiling',delta=0,head=10,final='Held incomplete budget'),row('','Release C','S6',2,0,0,'Held missing record ID'),row('R7','Release D','S7',1,4,4,'Held observed key mismatch',rev='V0',final='Held incomplete budget'),row('R8','Release E','S8',1,0,0,'Measured slot within ceiling',delta=0,head=10,packed=0,groupraw=0,grouphead=20,final='Budget within limits')]
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P=[f'{x}{r}' for x in 'BCDEFGHIJKLMNOP']
        return [(anyx(neg(positiveint(F,'200')),neg(positiveint(G,'200')),neg(nonnegative(H,'100000000000')),neg(nonnegative(I,'100000000000')),neg(nonnegative(J,'100000000000')),blank(K)),'Held invalid manifest facts'),(missing(L,M,N,P),'Held missing measurement evidence'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,D],[L,M,N]))),'Held observed key mismatch'),(neg(nonnegative(O,'100000000000')),'Held invalid measured bytes'),(countid('P',P)+'>1','Held repeated measurement evidence'),(O+'>'+H,'Held per-slot ceiling')]
    valid=lambda r:valid_choice(f'Q{r}',['Measured slot within ceiling','Held per-slot ceiling'])
    def first(r):
        d=chr(36);return f'AND(E{r}="Required",R{r}=1,COUNTIFS({d}B{d}6:B{r},{crit(f"B{r}")},{d}C{d}6:C{r},{crit(f"C{r}")},{d}E{d}6:E{r},"Required")=1)'
    def ready(r):
        key=keys(r,'BC');n=group_count(key+[('E',q('Required'))]);params=group_count(key+[('E',q('Required'))]+[(c,crit(f'{c}{r}')) for c in 'FGHI'])
        v='+'.join(group_count(key+[('E',q('Required')),('Q',q(z))]) for z in ['Measured slot within ceiling','Held per-slot ceiling'])
        return allx(first(r),n+f'=F{r}',params+f'=F{r}',f'{v}=F{r}')
    def sumr(r,c):return 'SUMIFS('+rng(c)+','+','.join(rng(k)+','+v for k,v in keys(r,'BC')+[('E',q('Required'))])+')'
    def final(r):return f'IF({first(r)},IF(NOT(ISNUMBER(U{r})),"Held incomplete budget",IF(OR(F{r}>G{r},W{r}<0,{group_count(keys(r,"BC")+[("E",q("Required")),("Q",q("Held per-slot ceiling"))])}>0),"Held budget","Budget within limits")),"")'
    def run():return simple('digital-package-measured-attachment-byte-budget','Digital Package Measured Attachment Byte Budget',f,rows,'BCD','E',ck,['Measured slot within ceiling','Held per-slot ceiling'],['Release A','Release B','Release C','Release D','Release E'],{4:options(['Required','Optional']),5:integer(200),6:integer(200),7:integer(100000000000),8:integer(100000000000),9:integer(100000000000),14:integer(100000000000)},{5:'i',6:'i',7:'i',8:'i',9:'i',14:'i'},['Explicit required attachment count, max slot count, byte ceiling per slot and total ceiling repeated per release/revision; unique required slot key, raw estimate bytes and independently measured packed bytes/evidence. Integers, explicit zero valid. Slot gate and complete group gate separate.','Group packed/raw/total headroom only first required slot when all required measured and declared parameters/count coherent. No compression prediction, actual platform certification, access, uploads or real files.'],[('Packed minus raw bytes',lambda r:f'IF({valid(r)},O{r}-J{r},"")','a'),('Per-slot headroom bytes',lambda r:f'IF({valid(r)},H{r}-O{r},"")','a'),('Complete packed bytes',lambda r:f'IF({ready(r)},{sumr(r,"O")},"")','i'),('Complete raw bytes',lambda r:f'IF(ISNUMBER(U{r}),{sumr(r,"J")},"")','i'),('Complete total headroom bytes',lambda r:f'IF(ISNUMBER(U{r}),I{r}-U{r},"")','a'),('Complete budget review',final,'t')])
    return derived(run,['Measured packed bytes','Raw estimate bytes'],[20,21])

def format_matrix():
    f=['Record ID','Edition alias','Revision','Scenario key','Requirement','Logical item 1','Logical item 2','Required format 1','Required format 2','Claimed logical count','Manifest evidence','Observed edition','Observed revision','Delivered file count','Complete inventory affirmation']
    for i in range(1,5):f += [f'File {i} ID',f'File {i} base',f'File {i} format',f'File {i} version',f'File {i} evidence']
    f += ['Input review','File 1 review','File 2 review','File 3 review','File 4 review','Known required marker','Raw file count','Exact-once combos','Missing combos','Duplicate combos','Complete logical items','Declared distinct items','Final review']
    slots=[('P','Q','R','S','T','AK'),('U','V','W','X','Y','AL'),('Z','AA','AB','AC','AD','AM'),('AE','AF','AG','AH','AI','AN')]
    def row(i,g,p,files,scope='Input valid',mark=1,claim=2,obs='V1'):
        vals=[]
        for j,(base,fmt,ver,gate) in enumerate(files):vals += [p+str(j+1),base,fmt,ver,'E'+p+str(j+1)]
        vals+=['']*(20-len(vals));gs=[x[-1] for x in files]+['']*(4-len(files));ct=[sum(x[:2]==(b,t) and x[-1]=='File valid' for x in files) for b in ['A','B'] for t in ['PDF','XLSX']]
        exactn=ct.count(1);missingn=ct.count(0);dupn=sum(x>1 for x in ct);complete=sum(ct[k]==ct[k+1]==1 for k in [0,2]);valid=(exactn==4 and all(x[-1]=='File valid' for x in files) and claim==2)
        return(i,g,'V1',p,'Required','A','B','PDF','XLSX',claim,'I'+p,g,obs,len(files),'Complete',*vals,scope,*(gs if scope=='Input valid' else ['']*4),mark,*([len(files),exactn,missingn,dupn,complete,2,'Matrix matched' if valid else 'Held matrix'] if scope=='Input valid' else ['']*6+[scope]))
    ok=lambda b,t:(b,t,'V1','File valid')
    rows=[row('R1','Edition A','K1',[ok('A','PDF'),ok('A','PDF'),ok('A','XLSX'),ok('B','PDF')],claim=4),row('R2','Edition A','K2',[ok('A','PDF'),ok('A','XLSX'),ok('B','PDF'),ok('B','XLSX')]),row('R3','Edition B','K3',[ok('A','PDF'),ok('A','XLSX'),ok('B','PDF'),('B','XLSX','V0','Held stale file version')]),row('','Edition B','K4',[ok('A','PDF'),ok('A','XLSX'),ok('B','PDF'),ok('B','XLSX')],scope='Held missing record ID'),row('R5','Edition C','K5',[ok('A','PDF'),ok('A','XLSX'),ok('B','PDF'),ok('B','XLSX')],claim=4),row('R6','Edition C','K6',[ok('A','PDF'),ok('A','XLSX'),ok('B','PDF'),('X','PDF','V1','Held extra item/format')])]
    def gate(r):
        A,B,C,D,E,F,G,H,I,J,K,L,M,N,O=[f'{x}{r}' for x in 'ABCDEFGHIJKLMNO']
        return ladder([(countid('A',A)+'>1','Held duplicate record ID'),(missing(B,C,D,F,G,H,I,K),'Held missing declared matrix'),(neg(valid_choice(E,['Required','Optional'])),'Held unclassified role'),(group_count(keys(r,'BCD'))+'>1','Held duplicate matrix key'),(anyx(exact(F,G),exact(H,I),neg(nonnegative(J,'200')),neg(nonnegative(N,'4'))),'Held invalid matrix claims'),(anyx(neg(exact(B,L)),neg(exact(C,M))),'Held observed edition mismatch'),(neg(exact(O,q('Complete'))),'Held incomplete inventory'),(anyx(*(allx(N+f'<{j+1}',f'COUNTA({a}{r}:{e}{r})>0') for j,(a,b,c,d,e,s) in enumerate(slots))),'Held unexpected file fields')],'Input valid')
    def slot(r,k):
        a,b,c,d,e,s=[f'{x}{r}' for x in slots[k]]
        expr=ladder([(missing(a,b,c,d,e),'Held missing file evidence'),(neg(exact(d,f'C{r}')),'Held stale file version'),(anyx(neg(anyx(exact(b,f'F{r}'),exact(b,f'G{r}'))),neg(anyx(exact(c,f'H{r}'),exact(c,f'I{r}')))),'Held extra item/format'),(anyx(refs_unique(a,[x[0] for x in slots])+'>1',refs_unique(e,[x[4] for x in slots])+'>1'),'Held repeated file/evidence')],'File valid')
        return f'IF(OR(AJ{r}<>"Input valid",N{r}<{k+1}),"",{expr})'
    def combos(r):
        return ['+'.join(f'IF(AND({s}{r}="File valid",EXACT({b}{r},{base}{r}),EXACT({c}{r},{fmt}{r})),1,0)' for a,b,c,d,e,s in slots) for base in 'FG' for fmt in 'HI']
    def cnt(r,op):return '+'.join(f'IF({x}{op},1,0)' for x in combos(r))
    fs={35:(review_guard(gate,'AI'),cached(35))}
    for j in range(4):fs[36+j]=(checked_guard(lambda r,k=j:slot(r,k),'AJ'),cached(36+j))
    fs[40]=(checked_guard(lambda r:marker(r,'BCD','E'),'AJ'),cached(40))
    exprs=[lambda r:f'N{r}',lambda r:cnt(r,'=1'),lambda r:cnt(r,'=0'),lambda r:cnt(r,'>1'),lambda r:'+ٔ'.join([]) if False else '+'.join(f'IF(AND({a}=1,{b}=1),1,0)' for a,b in zip(combos(r)[::2],combos(r)[1::2])),lambda r:'2']
    for j,fn in enumerate(exprs):fs[41+j]=(checked_guard(lambda r,fn=fn:f'IF(AJ{r}="Input valid",{fn(r)},"")','AJ'),cached(41+j))
    fs[47]=(checked_guard(lambda r:f'IF(AJ{r}<>"Input valid",AJ{r},IF(AND(AQ{r}=4,COUNTIF(AK{r}:AN{r},"File valid")=N{r},J{r}=2),"Matrix matched","Held matrix"))','AJ'),cached(47))
    groups=['Edition A','Edition B','Edition C']
    k=[metric('Known required edition matrices',f'=SUM({rng("AO")})',6,'i'),metric('Matched matrices','='+row_count('AV','Matrix matched'),1,'i'),metric('Held matrices','='+held_count('AV'),5,'i')]+[metric(title,f'=SUM({rng(c)})',sum(x[41+j] or 0 for x in rows),'i') for j,(title,c) in enumerate(zip(['Raw file records','Exact-once combos','Missing combos','Duplicate combos','Fully complete logical items','Declared logical items'],['AP','AQ','AR','AS','AT','AU']))]
    def gs(r,j):return f'=SUMIFS({rng(["AQ","AR","AS"][j])},{rng("B")},B{r})'
    return make('Digital Edition Logical Item Format Count Reconcile','digital-edition-logical-item-format-count-reconcile','Compare independent logical count claim and exact item-format coverage.',f,rows,fs,{4:options(['Required','Optional']),9:integer(200),13:integer(4),14:options(['Complete','Unknown'])},{9:'i',13:'i',40:'i',41:'i',42:'i',43:'i',44:'i',45:'i',46:'i'},k,groups,['Exact-once combos','Missing combos','Duplicate combos'],gs,lambda g,j:sum(x[42+j] or 0 for x in rows if x[1]==g),['Fixed v1 exactly two distinct declared logical item aliases × two distinct required format aliases (four combinations). Complete observed edition/revision and 0–4 independent physical file records with ID/base/format/version/evidence. Duplicate combo cannot replace missing combo. Extra/stale/duplicate file evidence held.','Declared logical count always two per valid matrix; compare independent claimed count. Count exact combos, complete logical items and raw files separately. No actual files or marketing claim.'],chart_title='Exact, missing and duplicate combinations')
def parity():
    f='Record ID|Release alias|Revision|Worksheet alias|Field ID|Requirement|Declared role|Expected opaque token|Inventory evidence|Blank record ID|Blank observed release|Blank observed revision|Blank observed worksheet|Blank observed field|Blank role|Blank state|Blank token|Blank evidence|Demo record ID|Demo observed release|Demo observed revision|Demo observed worksheet|Demo observed field|Demo role|Demo state|Demo token|Demo evidence'.split('|')
    def row(i,g,p,role,bstate,dstate,st,m=1,bt='',dt='',exp='',rev='V1'):
        return(i,g,'V1','Sheet A',p,'Required',role,exp,'I'+p,'B'+p,g,'V1','Sheet A',p,role,bstate,bt,'BE'+p,'D'+p,g,rev,'Sheet A',p,role,dstate,dt,'DE'+p,st,m,1 if st=='Role pair matched' else 0 if st.startswith('Held') and st!='Held missing record ID' else '')
    rows=[row('R1','Release A','F1','INPUT_SAMPLE','EMPTY','SAMPLE','Role pair matched'),row('R2','Release A','F2','INPUT_SAMPLE','SAMPLE','SAMPLE','Held blank sample leak'),row('R3','Release B','F3','FORMULA','FORMULA','FORMULA','Held structural token mismatch',bt='Token A',dt='Token B',exp='Token A'),row('R4','Release B','F4','FIXED','FIXED','FIXED','Role pair matched',bt='Token C',dt='Token C',exp='Token C'),row('','Release B','F5','INPUT_EMPTY','EMPTY','EMPTY','Held missing record ID'),row('R6','Release C','F6','LABEL','LABEL','LABEL','Held observed scope/role mismatch',bt='Token D',dt='Token D',exp='Token D',rev='V0'),row('R7','Release C','F7','INPUT_SAMPLE','EMPTY','EMPTY','Held role/state mismatch'),row('R8','Release C','F8','INPUT_EMPTY','EMPTY','SAMPLE','Role pair matched')]
    def ck(r):
        cs=[f'{x}{r}' for x in ['B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z','AA']]
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W,X,Y,Z,AA=cs
        inp=valid_choice(G,['INPUT_EMPTY','INPUT_SAMPLE'])
        return [(neg(valid_choice(G,['INPUT_EMPTY','INPUT_SAMPLE','FIXED','LABEL','FORMULA'])),'Held unknown role'),(missing(I,J,K,L,M,N,O,P,R,S,T,U,V,W,X,Y,AA),'Held missing pair evidence'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,D,E,G],[K,L,M,N,O])),*(neg(exact(a,b)) for a,b in zip([B,C,D,E,G],[T,U,V,W,X]))),'Held observed scope/role mismatch'),(anyx(refs_unique(J,['J','S'])+'>1',refs_unique(S,['J','S'])+'>1',refs_unique(R,['R','AA'])+'>1',refs_unique(AA,['R','AA'])+'>1'),'Held repeated record/evidence'),(allx(inp,exact(P,q('SAMPLE'))),'Held blank sample leak'),(allx(inp,anyx(neg(exact(P,q('EMPTY'))),neg(valid_choice(Y,['EMPTY','SAMPLE'])),allx(exact(G,q('INPUT_SAMPLE')),neg(exact(Y,q('SAMPLE')))),neg(blank(H)),neg(blank(Q)),neg(blank(Z)))),'Held role/state mismatch'),(allx(neg(inp),anyx(neg(exact(G,P)),neg(exact(G,Y)))),'Held role/state mismatch'),(allx(neg(inp),anyx(blank(H),neg(exact(H,Q)),neg(exact(H,Z)))),'Held structural token mismatch')]
    def run():return simple('digital-workbook-blank-demo-role-parity-audit','Digital Workbook Blank Demo Role Parity Audit',f,rows,'BCDE','F',ck,['Role pair matched','Held blank sample leak','Held structural token mismatch'],['Release A','Release B','Release C'],{5:options(['Required','Optional']),6:options(['INPUT_EMPTY','INPUT_SAMPLE','FIXED','LABEL','FORMULA']),15:options(['EMPTY','SAMPLE','FIXED','LABEL','FORMULA']),24:options(['EMPTY','SAMPLE','FIXED','LABEL','FORMULA'])},{},['Exact release/revision/worksheet/field role, distinct independently recorded blank/demo IDs, observed key, role/state and evidence. INPUT_EMPTY blank EMPTY, demo EMPTY or SAMPLE; INPUT_SAMPLE blank EMPTY, demo SAMPLE. Input tokens blank. Structural roles both exact state and declared opaque token.','Blank sample leak distinct structural mismatch. No actual workbook, cell content, formula or file inspection.'],[('Valid role pair count',lambda r:f'IF(AB{r}="Role pair matched",1,IF(AB{r}="Held missing record ID","",0))','i')])
    return run()

def graph():
    f=['Record ID','Release alias','Revision','Graph key','Requirement','Start node','N1 required','N2 required','N3 required','N4 required','Guide checkpoint','Observed release','Observed revision','Edge count','Complete affirmation']
    for i in range(1,5):f += [f'Edge {i} ID',f'Edge {i} from',f'Edge {i} to',f'Edge {i} evidence']
    # A:AE input, AF gate, AG:AJ slots, AK marker, AL:BA adjacency, BB:BE distances, BF:BI cycle, BJ:BM aggregates, BN final
    f += ['Scope gate']+[f'Edge {i} review' for i in range(1,5)]+['Known required marker']+[f'Adjacency N{i} to N{j}' for i in range(1,5) for j in range(1,5)]+[f'Minimum hops N{i}' for i in range(1,5)]+[f'Cycle member N{i}' for i in range(1,5)]+['Required reachable','Required disconnected','Cycle member count','Disconnected cycle members','Final graph review']+[f'Via guide N{i}' for i in range(1,5)]+[f'Bypass guide N{i}' for i in range(1,5)]+['Required via guide','Required bypass diagnostic']
    slots=[('P','Q','R','S','AG'),('T','U','V','W','AH'),('X','Y','Z','AA','AI'),('AB','AC','AD','AE','AJ')]
    nodes=['N1','N2','N3','N4']
    def row(i,g,p,edge,scope='Scope valid',mark=1,start='N1'):
        vals=[]
        for j,(a,b,st) in enumerate(edge):vals += [p+str(j),a,b,'EV'+p+str(j)]
        vals+=['']*(16-len(vals));gs=[x[-1] for x in edge]+['']*(4-len(edge))
        adj=[[int(any(a==n and b==m and s=='Edge valid' for a,b,s in edge)) for m in nodes] for n in nodes]
        dist=[0 if x==start else '' for x in nodes];front=[nodes.index(start)]
        for hop in range(1,4):
            nxt=[]
            for a in front:
                for b in range(4):
                    if adj[a][b] and dist[b]=='':dist[b]=hop;nxt.append(b)
            front=nxt
        cyc=[]
        for n in range(4):
            curr={n};has=False
            for _ in range(4):
                curr={j for k in curr for j in range(4) if adj[k][j]}
                has=has or n in curr
            cyc.append(int(has))
        def closure(s,forbid=None):
            found={s};front={s}
            for _ in range(3):
                front={j for i in front for j in range(4) if adj[i][j] and j!=forbid}-found;found |= front
            return found
        req=[2,3]; reach=sum(dist[j]!='' for j in req);guide=1
        via=['','']+[int(dist[guide]!='' and j in closure(guide)) for j in req];bypass=['','']+[int(j in closure(nodes.index(start),guide)) for j in req]
        agg=[reach,2-reach,sum(cyc),sum(c and d=='' for c,d in zip(cyc,dist))]
        final='Reachability matched' if reach==sum(via[2:])==2 and all(x[-1]=='Edge valid' for x in edge) else 'Held graph'
        return(i,g,'V1',p,'Required',start,'No','No','Yes','Yes','N2',g,'V1',len(edge),'Complete',*vals,scope,*(gs if scope=='Scope valid' else ['']*4),mark,*([x for row in adj for x in row]+[x if x!='' else 'Unreachable' for x in dist]+cyc+agg+[final]+via+bypass+[sum(via[2:]),sum(bypass[2:])] if scope=='Scope valid' else ['']*28+[scope]+['']*10))
    e=lambda a,b,s='Edge valid':(a,b,s)
    rows=[row('R1','Release A','G1',[e('N1','N2'),e('N3','N4'),e('N4','N3')]),row('R2','Release A','G2',[e('N1','N2'),e('N2','N3'),e('N3','N4'),e('N4','N3')]),row('R3','Release B','G3',[e('N1','N2','Held repeated edge pair'),e('N1','N2','Held repeated edge pair'),e('N2','N3')]),row('','Release B','G4',[e('N1','N2'),e('N2','N3'),e('N3','N4')],scope='Held missing record ID'),row('R5','Release C','G5',[e('N1','N3'),e('N1','N2'),e('N3','N4'),e('N4','N3')]),row('R6','Release C','G6',[e('N1','N2'),e('N2','N3'),e('N3','N4')])]
    def gate(r):
        A,B,C,D,E,F,G,H,I,J,K,L,M,N,O=[f'{x}{r}' for x in 'ABCDEFGHIJKLMNO']
        return ladder([(countid('A',A)+'>1','Held duplicate record ID'),(missing(B,C,D,K),'Held missing graph key'),(neg(valid_choice(E,['Required','Optional'])),'Held unclassified role'),(group_count(keys(r,'BCD'))+'>1','Held duplicate graph key'),(anyx(neg(valid_choice(F,nodes)),neg(valid_choice(K,nodes)),exact(F,K),*(allx(anyx(exact(F,q(nodes[j])),exact(K,q(nodes[j]))),exact(c,q('Yes'))) for j,c in enumerate([G,H,I,J])),*(neg(valid_choice(c,['Yes','No'])) for c in [G,H,I,J]),f'COUNTIF(G{r}:J{r},"Yes")=0',neg(nonnegative(N,'4'))),'Held invalid node/required set'),(anyx(neg(exact(B,L)),neg(exact(C,M))),'Held observed scope mismatch'),(neg(exact(O,q('Complete'))),'Held incomplete edge inventory'),(anyx(*(allx(N+f'<{j+1}',f'COUNTA({a}{r}:{d}{r})>0') for j,(a,b,c,d,s) in enumerate(slots))),'Held unexpected edge fields')],'Scope valid')
    def slot(r,k):
        a,b,c,d,s=[f'{x}{r}' for x in slots[k]]
        dup='+'.join(f'IF(AND(EXACT({x[1]}{r},{b}),EXACT({x[2]}{r},{c})),1,0)' for x in slots)
        expr=ladder([(missing(a,b,c,d),'Held missing edge evidence'),(anyx(neg(valid_choice(b,nodes)),neg(valid_choice(c,nodes))),'Held unknown edge node'),(anyx(refs_unique(a,[x[0] for x in slots])+'>1',refs_unique(d,[x[3] for x in slots])+'>1'),'Held repeated edge/evidence'),(dup+'>1','Held repeated edge pair')],'Edge valid')
        return f'IF(OR(AF{r}<>"Scope valid",N{r}<{k+1}),"",{expr})'
    def adj(r,a,b):return '+'.join(f'IF(AND({s}{r}="Edge valid",{x}{r}="N{a+1}",{y}{r}="N{b+1}"),1,0)' for i,x,y,z,s in slots)
    A=lambda r,i,j:f'{col(37+4*i+j)}{r}'
    def direct(r,j,start='F'):return '+'.join(f'IF({start}{r}="N{i+1}",{A(r,i,j)},0)' for i in range(4))
    def dist(r,j):
        d1=direct(r,j);d2='+'.join(f'({direct(r,k)})*{A(r,k,j)}' for k in range(4))
        # factored paths of length three (no unbounded recursion)
        d3='+'.join(f'({direct(r,k)})*('+'+'.join(f'{A(r,k,l)}*{A(r,l,j)}' for l in range(4))+')' for k in range(4))
        return f'IF(F{r}="N{j+1}",0,IF({d1}>0,1,IF({d2}>0,2,IF({d3}>0,3,"Unreachable"))))'
    def cycle(r,j):
        d1=A(r,j,j);d2='+'.join(f'{A(r,j,k)}*{A(r,k,j)}' for k in range(4))
        d3='+'.join(f'{A(r,j,k)}*{A(r,k,l)}*{A(r,l,j)}' for k in range(4) for l in range(4))
        d4='+'.join('('+'+'.join(f'{A(r,j,l)}*{A(r,l,k)}' for l in range(4))+')*('+'+'.join(f'{A(r,k,l)}*{A(r,l,j)}' for l in range(4))+')' for k in range(4))
        return f'IF({d1}+{d2}+{d3}+{d4}>0,1,0)'
    def on(r,x):return f'IF(AF{r}="Scope valid",{x},"")'
    fs={31:(review_guard(gate,'AE'),cached(31))}
    for j in range(4):fs[32+j]=(checked_guard(lambda r,k=j:slot(r,k),'AF'),cached(32+j))
    fs[36]=(checked_guard(lambda r:marker(r,'BCD','E'),'AF'),cached(36))
    for i in range(16):fs[37+i]=(checked_guard(lambda r,k=i:on(r,adj(r,k//4,k%4)),'AF'),cached(37+i))
    for j in range(4):
        fs[53+j]=(checked_guard(lambda r,k=j:on(r,dist(r,k)),'AF'),cached(53+j));fs[57+j]=(checked_guard(lambda r,k=j:on(r,cycle(r,k)),'AF'),cached(57+j))
    reach=lambda r:'+'.join(f'IF(AND({col(6+j)}{r}="Yes",ISNUMBER({col(53+j)}{r})),1,0)' for j in range(4))
    disconnected=lambda r:f'COUNTIF(G{r}:J{r},"Yes")-BJ{r}'
    det=lambda r:'+'.join(f'IF(AND({col(57+j)}{r}=1,{col(53+j)}{r}="Unreachable"),1,0)' for j in range(4))
    for j,fn in enumerate([reach,disconnected,lambda r:f'SUM(BF{r}:BI{r})',det]):fs[61+j]=(checked_guard(lambda r,fn=fn:on(r,fn(r)),'AF'),cached(61+j))
    def through(r,j):
        d1=direct(r,j,'K');d2='+'.join(f'({direct(r,k,"K")})*{A(r,k,j)}' for k in range(4))
        d3='+'.join(f'({direct(r,k,"K")})*('+'+'.join(f'{A(r,k,l)}*{A(r,l,j)}' for l in range(4))+')' for k in range(4))
        reached='OR('+','.join(f'AND(K{r}="N{i+1}",ISNUMBER({col(53+i)}{r}))' for i in range(4))+')'
        return f'IF({col(6+j)}{r}="Yes",IF(AND({reached},{d1}+{d2}+{d3}>0),1,0),"")'
    def bypass(r,j):
        d1=direct(r,j);d2='+'.join(f'IF(K{r}<>"N{k+1}",({direct(r,k)})*{A(r,k,j)},0)' for k in range(4))
        return f'IF({col(6+j)}{r}="Yes",IF({d1}+{d2}>0,1,0),"")'
    fs[65]=(checked_guard(lambda r:f'IF(AF{r}<>"Scope valid",AF{r},IF(AND(BK{r}=0,BW{r}=COUNTIF(G{r}:J{r},"Yes"),COUNTIF(AG{r}:AJ{r},"Edge valid")=N{r}),"Reachability matched","Held graph"))','AF'),cached(65))
    for j in range(4):
        fs[66+j]=(checked_guard(lambda r,k=j:on(r,through(r,k)),'AF'),cached(66+j))
        fs[70+j]=(checked_guard(lambda r,k=j:on(r,bypass(r,k)),'AF'),cached(70+j))
    fs[74]=(checked_guard(lambda r:on(r,f'SUM(BO{r}:BR{r})'),'AF'),cached(74))
    fs[75]=(checked_guard(lambda r:on(r,f'SUM(BS{r}:BV{r})'),'AF'),cached(75))
    k=[metric('Known required graph keys',f'=SUM({rng("AK")})',6,'i'),metric('Complete reachable graphs','='+row_count('BN','Reachability matched'),2,'i'),metric('Held graphs','='+held_count('BN'),4,'i')]+[metric(title,f'=SUM({rng(c)})',sum(x[61+j] or 0 for x in rows),'i') for j,(title,c) in enumerate(zip(['Required reachable nodes','Required disconnected nodes','Cycle member count','Detached cycle members'],['BJ','BK','BL','BM']))]+[metric('Required targets via guide',f'=SUM({rng("BW")})',sum(x[74] or 0 for x in rows),'i'),metric('Required targets bypass guide',f'=SUM({rng("BX")})',sum(x[75] or 0 for x in rows),'i')]
    groups=['Release A','Release B','Release C']
    def gs(r,j):return f'=SUMIFS({rng(["BJ","BW","BX"][j])},{rng("B")},B{r})'
    return make('Digital Package Start Node Reachability Audit','digital-package-start-node-reachability-audit','Finite fictional directed graph closure, no navigation or files.',f,rows,fs,{**{j:options(nodes) for j in [10,16,17,20,21,24,25,28,29]},4:options(['Required','Optional']),5:options(nodes),6:options(['Yes','No']),7:options(['Yes','No']),8:options(['Yes','No']),9:options(['Yes','No']),13:integer(4),14:options(['Complete','Unknown'])},{13:'i',36:'i',**{j:'i' for j in range(37,53)},**{j:'i' for j in range(57,65)}},k,groups,['Raw reachable','Via guide','Bypass diagnostic'],gs,lambda g,j:sum(x[[61,74,75][j]] or 0 for x in rows if x[1]==g),['Exactly four fixed synthetic nodes N1..N4, explicit distinct start and guide/checkpoint plus Yes/No required flags (neither start nor guide required), complete inventory 0–4 independently evidenced directed edge records. Shared explicit observed release/revision. Unknown/duplicate edge pair/ID/evidence held and excluded. Minimum hops 0..3 or Unreachable; cycles detected by paths of length 1..4, independently of reachability.','A disconnected directed cycle remains detached despite locally valid links. Mandatory guide coverage requires reachability start-to-guide AND guide-to-target; bypass-only reach held even if raw reach passes. Bypass path diagnostic excludes guide (two hops suffice for remaining three nodes). Cycles not inherently disqualifying if all required reachable via guide. No actual URLs, navigation, files, access or security claim.'],chart_title='Raw, via-checkpoint and bypass target counts')
def route():
    f=['Record ID','Release alias','Revision','Scenario alias','Requirement','Required capability 1','Required capability 2','Required capability 3','Route A alias','Route B alias','Inventory evidence','Observed release','Observed revision','Observed scenario','Complete affirmation']
    for r in range(2):
        for c in range(3):f += [f'Route {r+1} cap {c+1} observed route',f'Route {r+1} cap {c+1} observed capability',f'Route {r+1} cap {c+1} state',f'Route {r+1} cap {c+1} evidence']
    # 39 inputs A:AM; AN gate AO:AT cell gate AU marker AV:BA counts; BB eligible BC union BD final
    f+=['Scope gate']+[f'Observation {j+1} gate' for j in range(6)]+['Known required marker','Route A supported','Route A unsupported','Route A unknown/held','Route B supported','Route B unsupported','Route B unknown/held','Fully eligible route count','Union supported diagnostic','Final route review']
    slots=[tuple(col(15+4*j+k) for k in range(4)) for j in range(6)]
    def row(i,g,p,states,scope='Scope valid',mark=1,obs='V1'):
        vals=[];gates=[]
        for j,s in enumerate(states):
            st,ev=s if isinstance(s,tuple) else (s,'E'+p+str(j))
            vals += ['Route A' if j<3 else 'Route B',['OPEN','EDIT','FREE'][j%3],st,ev]
            gates.append('Held missing capability evidence' if not ev else 'Observation valid')
        counts=[]
        for j in [0,3]:
            ss=[x if isinstance(x,str) else x[0] for x in states[j:j+3]];gr=gates[j:j+3]
            a=sum(x=='SUPPORTED' and y=='Observation valid' for x,y in zip(ss,gr));b=sum(x=='UNSUPPORTED' and y=='Observation valid' for x,y in zip(ss,gr));counts += [a,b,3-a-b]
        eligible=sum(counts[j]==3 for j in [0,3]);union=sum(any((states[k] if isinstance(states[k],str) else states[k][0])=='SUPPORTED' and gates[k]=='Observation valid' for k in [j,j+3]) for j in range(3))
        final='Route conjunction recorded' if eligible>0 and all(x=='Observation valid' for x in gates) and counts[2]+counts[5]==0 else 'Held route review'
        return(i,g,'V1',p,'Required','OPEN','EDIT','FREE','Route A','Route B','I'+p,g,obs,p,'Complete',*vals,scope,*(gates if scope=='Scope valid' else ['']*6),mark,*([*counts,eligible,union,final] if scope=='Scope valid' else ['']*8+[scope]))
    rows=[row('R1','Release A','S1',['SUPPORTED','UNSUPPORTED','SUPPORTED','SUPPORTED','SUPPORTED','UNSUPPORTED']),row('R2','Release A','S2',['SUPPORTED','UNSUPPORTED','SUPPORTED','SUPPORTED','SUPPORTED','SUPPORTED']),row('R3','Release B','S3',['SUPPORTED','UNKNOWN','SUPPORTED','SUPPORTED','SUPPORTED',('SUPPORTED','')]),row('','Release B','S4',['SUPPORTED']*6,scope='Held missing record ID'),row('R5','Release C','S5',['SUPPORTED']*6,scope='Held observed scope mismatch',obs='V0'),row('R6','Release C','S6',['SUPPORTED']*6)]
    def gate(r):
        A,B,C,D,E,F,G,H,I,J,K,L,M,N,O=[f'{x}{r}' for x in 'ABCDEFGHIJKLMNO']
        return ladder([(countid('A',A)+'>1','Held duplicate record ID'),(missing(B,C,D,F,G,H,I,J,K),'Held missing declared route/capability'),(neg(valid_choice(E,['Required','Optional'])),'Held unclassified role'),(group_count(keys(r,'BCD'))+'>1','Held duplicate scenario key'),(anyx(exact(F,G),exact(F,H),exact(G,H),exact(I,J)),'Held duplicate declared route/capability'),(anyx(neg(exact(B,L)),neg(exact(C,M)),neg(exact(D,N))),'Held observed scope mismatch'),(neg(exact(O,q('Complete'))),'Held incomplete matrix')],'Scope valid')
    def slot(r,k):
        a,b,c,d=[f'{x}{r}' for x in slots[k]];routecol='I' if k<3 else 'J';cap='FGH'[k%3]
        expr=ladder([(missing(a,b,c,d),'Held missing capability evidence'),(anyx(neg(exact(a,f'{routecol}{r}')),neg(exact(b,f'{cap}{r}'))),'Held observed route/capability mismatch'),(neg(valid_choice(c,['SUPPORTED','UNSUPPORTED','UNKNOWN'])),'Held unknown status'),(refs_unique(d,[x[3] for x in slots])+'>1','Held duplicate evidence')],'Observation valid')
        return f'IF(AN{r}="Scope valid",{expr},"")'
    def count(r,a,s):return '+'.join(f'IF(AND({col(40+j)}{r}="Observation valid",{slots[j][2]}{r}="{s}"),1,0)' for j in range(a,a+3))
    def on(r,x):return f'IF(AN{r}="Scope valid",{x},"")'
    fs={39:(review_guard(gate,'AM'),cached(39))}
    for j in range(6):fs[40+j]=(checked_guard(lambda r,k=j:slot(r,k),'AN'),cached(40+j))
    fs[46]=(checked_guard(lambda r:marker(r,'BCD','E'),'AN'),cached(46))
    ex=[lambda r:count(r,0,'SUPPORTED'),lambda r:count(r,0,'UNSUPPORTED'),lambda r:f'3-AV{r}-AW{r}',lambda r:count(r,3,'SUPPORTED'),lambda r:count(r,3,'UNSUPPORTED'),lambda r:f'3-AY{r}-AZ{r}',lambda r:f'IF(AV{r}=3,1,0)+IF(AY{r}=3,1,0)',lambda r:'+'.join(f'IF(OR(AND({col(40+j)}{r}="Observation valid",{slots[j][2]}{r}="SUPPORTED"),AND({col(43+j)}{r}="Observation valid",{slots[j+3][2]}{r}="SUPPORTED")),1,0)' for j in range(3))]
    for j,fn in enumerate(ex):fs[47+j]=(checked_guard(lambda r,fn=fn:on(r,fn(r)),'AN'),cached(47+j))
    fs[55]=(checked_guard(lambda r:f'IF(AN{r}<>"Scope valid",AN{r},IF(AND(BB{r}>0,AX{r}+BA{r}=0,COUNTIF(AO{r}:AT{r},"Observation valid")=6),"Route conjunction recorded","Held route review"))','AN'),cached(55))
    groups=['Release A','Release B','Release C']
    k=[metric('Known required scenario keys',f'=SUM({rng("AU")})',6,'i'),metric('Scenarios with complete route evidence','='+row_count('BD','Route conjunction recorded'),2,'i'),metric('Held scenarios','='+held_count('BD'),4,'i'),metric('Fully eligible routes',f'=SUM({rng("BB")})',3,'i'),metric('Union-only capability diagnostic',f'=SUM({rng("BC")})',12,'i')]
    def gs(r,j):return f'=SUMIFS({rng(["BB","BC"][j])},{rng("B")},B{r})' if j==0 else f'=SUMIFS({rng("BC")},{rng("B")},B{r})'
    # Chart measures comparable route counts, not capability units.
    def gs(r,j):return f'=SUMIFS({rng("BB")},{rng("B")},B{r})' if j==0 else f'=2*COUNTIFS({rng("B")},B{r},{rng("AN")},"Scope valid")-SUMIFS({rng("BB")},{rng("B")},B{r})'
    def gv(g,j):
        vals=[x[53] for x in rows if x[1]==g and x[39]=='Scope valid'];return sum(vals) if j==0 else 2*len(vals)-sum(vals)
    return make('Digital Buyer Same Route Capability Conjunction','digital-buyer-same-route-capability-conjunction','Opaque fictional route/capability matrix, conjunction per route.',f,rows,fs,{4:options(['Required','Optional']),14:options(['Complete','Unknown']),**{17+4*j:options(['SUPPORTED','UNSUPPORTED','UNKNOWN']) for j in range(6)}},{46:'i',**{j:'i' for j in range(47,55)}},k,groups,['Fully eligible routes','Other assessed routes'],gs,gv,['Fixed v1 two distinct explicit alternative route aliases × three distinct required capability aliases. Complete explicit expected matrix and independent observed route/capability/status/evidence per cell. UNKNOWN distinct from UNSUPPORTED; invalid/duplicate evidence held.','Route eligible only all three independently supported on same route. Union across alternatives diagnostic only, never eligibility. No software, account, access, permissions, actual compatibility or licensing claim.'],chart_title='Eligible versus other assessed route counts')
FUNCS=[paths,bytes_budget,format_matrix,parity,graph,route]
REFS=['https://learn.microsoft.com/en-gb/windows/win32/fileio/naming-a-file','https://help.etsy.com/hc/en-us/articles/115015628347-How-to-Manage-Your-Digital-Listings/?segment=selling','https://genesize.io/blog/how-to-package-digital-products','https://www.etsy.com/listing/4559913154/etsy-digital-product-qa-system-excel','https://honekit.dev/guides/digital-product-launch-checklist','https://sensecentral.com/digital-product-refresh-checklist/']
_original_make=make
EXPECT={}
def make(*args,**kwargs):
    title,slug,desc,headers,rows,formulas,validation,types,metrics,groups,series,gs,gv,instructions=args[:14]
    EXPECT[slug]={'metrics':[x[2] for x in metrics],'rows':{col(j):[row[j] for row in rows] for j in formulas},'groups':groups,'series':[[gv(g,j) for g in groups] for j in range(len(series))]}
    return _original_make(*args,**kwargs)
if __name__=='__main__':
    entries=[]
    for fn,ref in zip(FUNCS,REFS):
        e=fn();e['workflow_family']=e['slug'];e['demand_reference']=ref;e['dedup_note']='Other formats of this workflow are not separate independent workflow families.';entries.append(e)
    (OUT/'manifest.json').write_text(json.dumps(entries,indent=2)+'\n')
    (OUT/'expected.json').write_text(json.dumps(EXPECT,indent=2)+'\n')
