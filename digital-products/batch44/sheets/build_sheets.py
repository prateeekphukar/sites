#!/usr/bin/env python3
"""Six original fictional salon resource record arithmetic workbook templates by Peedeefff; requires XlsxWriter."""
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
    # Input rows with a held final review receive a light warning; editable fields remain visible.
    status_idx=next((j for j,h in enumerate(headers) if h=='Final review'),next((j for j,h in enumerate(headers) if h=='Review state'),None))
    input_end=min(formulas)-1
    if status_idx is not None and input_end>=0:
        tracker.conditional_format(START-1,0,END-1,input_end,{'type':'formula','criteria':f'LEFT(${col(status_idx)}{START},4)="Held"','format':attention})
    for j in formulas:
        if headers[j].startswith('Path '):
            tracker.conditional_format(START-1,j,END-1,j,{'type':'cell','criteria':'==','value':1,'format':good})
        elif headers[j].startswith('Candidate minus source'):
            tracker.conditional_format(START-1,j,END-1,j,{'type':'cell','criteria':'!=','value':0,'format':attention})
        elif any(z in headers[j].lower() for z in ('mismatch count','excess','mismatched letter','uncovered','shortfall','deficit','absolute doubled')):
            tracker.conditional_format(START-1,j,END-1,j,{'type':'cell','criteria':'>','value':0,'format':attention})
        if 'slack' in headers[j].lower() or 'surplus' in headers[j].lower() or 'signed fresh' in headers[j].lower():
            tracker.conditional_format(START-1,j,END-1,j,{'type':'cell','criteria':'<','value':0,'format':attention})
        if types.get(j)=='p':
            tracker.conditional_format(START-1,j,END-1,j,{'type':'data_bar','bar_color':'#29B5AA'})
        elif types.get(j,'t')=='t':
            for word in (('Graph complete','Guide reachable','Edge valid') if slug=='digital-package-start-node-reachability-audit' else ('Occupancy claim matched','Grid claim matched','Matching claim eligible','Parallel span claim matched','Override claim matched','Addon closure claim matched','IDs clear','Evidence clear')):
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














def nn(c,hi='1000000'):return nonnegative(c,hi)
def pp(c,hi='1000000'):return positiveint(c,hi)
def on(r,st,states,x):return f'IF({valid_choice(f"{st}{r}",states)},{x},"")'
def iv(js,hi=1000000):return {j:integer(hi) for j in js}
def observed(r,start,unit):
    X,Y,Z,U,E=[f'{col(start+k)}{r}' for k in range(5)]
    return [(missing(X,Y,Z,U,E),'Held missing observation scope'),(anyx(neg(exact(f'F{r}',q(unit))),neg(exact(f'B{r}',X)),neg(exact(f'C{r}',Y)),neg(exact(f'D{r}',Z)),neg(exact(f'F{r}',U))),'Held observed scope/version/unit mismatch')]
def guarded_records(slug,title,f,rows,seq,role,ck,states,groups,valid,types,instructions,extra,idcols,evcols,literalcols):
    # Separate independent identity and evidence gates avoid Excel formula-length overflow even with many literal checks.
    # Expected helper values computed from authored raw fixture identifiers, not formula outputs.
    from collections import Counter
    def idx(c):
        n=0
        for ch in c:n=n*26+ord(ch)-64
        return n-1
    def raw(row,c):return str(row[idx(c)] if row[idx(c)] is not None else '').strip()
    idcount=Counter(raw(x,c).casefold() for x in rows for c in idcols if raw(x,c))
    evcount=Counter(raw(x,c).casefold() for x in rows for c in evcols if raw(x,c))
    def id_expected(row):
        if any(not raw(row,c) for c in idcols):return 'Held missing record ID'
        if any(not isinstance(row[idx(c)],str) for c in literalcols if raw(row,c)):return 'Held nontext identifier'
        if any(ch in raw(row,c) for c in literalcols for ch in '*?~'):return 'Held wildcard identifier'
        if any(idcount[raw(row,c).casefold()]>1 for c in idcols):return 'Held repeated record identity'
        return 'IDs clear'
    def ev_expected(row):
        if any(not raw(row,c) for c in evcols):return 'Held missing record evidence'
        if any(ch in raw(row,c) for c in evcols for ch in '*?~'):return 'Held wildcard evidence'
        if any(evcount[raw(row,c).casefold()]>1 for c in evcols):return 'Held repeated record evidence'
        return 'Evidence clear'
    rows=[x+(id_expected(x),ev_expected(x)) for x in rows]
    n=len(f)+2+len(extra);last=col(len(f)-1);ic=col(n);ec=col(n+1)
    def short(c,cols):return '+'.join(f'COUNTIF({rng(k).split("!")[-1]},"="&{c})' for k in cols)
    def literal(r,cs):return 'OR('+','.join(f'ISNUMBER(FIND("{ch}",'+'&'.join(f'{c}{r}' for c in cs)+'))' for ch in '*?~')+')'
    def id_gate(r):
        return ladder([(missing(*(f'{c}{r}' for c in idcols)),'Held missing record ID'),(anyx(*(neg('ISTEXT('+c+str(r)+')') for c in literalcols)),'Held nontext identifier'),(literal(r,literalcols),'Held wildcard identifier'),(anyx(*(short(f'{c}{r}',idcols)+'>1' for c in idcols)),'Held repeated record identity')],'IDs clear')
    def ev_gate(r):
        return ladder([(missing(*(f'{c}{r}' for c in evcols)),'Held missing record evidence'),(literal(r,evcols),'Held wildcard evidence'),(anyx(*(short(f'{c}{r}',evcols)+'>1' for c in evcols)),'Held repeated record evidence')],'Evidence clear')
    def gate(r):
        # Return direct helper text for exact status; ladder accepts status string so enumerate.
        return [(f'{ic}{r}="{st}"',st) for st in ['Held missing record ID','Held nontext identifier','Held wildcard identifier','Held repeated record identity']]+[(f'{ec}{r}="{st}"',st) for st in ['Held missing record evidence','Held wildcard evidence','Held repeated record evidence']]+ck(r)
    old=globals()['make']
    def wrap(*args,**kwargs):
        a=list(args);fs=dict(a[5]);fs[n]=(lambda r:f'=IF(COUNTA(A{r}:{last}{r})=0,"",{id_gate(r)})',cached(n));fs[n+1]=(lambda r:f'=IF(COUNTA(A{r}:{last}{r})=0,"",{ev_gate(r)})',cached(n+1));a[5]=fs
        return old(*a,**kwargs)
    globals()['make']=wrap
    try:return simple(slug,title,f,rows,seq,role,gate,states,groups,valid,types,instructions+['Literal identifiers cannot contain * ? ~; record IDs and evidence aliases each checked globally across all prepared records. Duplicate checks conservative case-insensitive; observed scope/version exact.'],extra+[('Independent literal identity gate',lambda r:'""','t'),('Independent record evidence gate',lambda r:'""','t')])
    finally:globals()['make']=old

# Every logical data group has a distinct record ID and evidence reference.
# Claims form another independent record; observed scope binds all supplied records.
def book(slug,title,unit,records,claims,derived_defs,checks,good,bad,fixtures,chart,notes):
    f=['Record ID','Scenario group','Revision','Scenario alias','Requirement','Unit alias']
    pos={}; rules={4:options(['Required','Optional']),5:options([unit])}; types={}; ids=['A']; evs=[]; lits=['A','B','C','D','F']; allfields=[]
    for name,fields in records+[('Independent claim',claims)]:
        ids.append(col(len(f)));f.append(name+' ID')
        evs.append(col(len(f)));f.append(name+' evidence')
        for key,label,kind,lo,hi in fields:
            pos[key]=col(len(f));allfields.append((key,kind,lo,hi))
            if kind=='i':rules[len(f)]={'validate':'integer','criteria':'between','minimum':lo,'maximum':hi};types[len(f)]='i'
            elif kind=='choice':rules[len(f)]=options(lo)
            elif kind=='endpoint':
                c=col(len(f))+'6'
                rules[len(f)]={'validate':'custom','value':f'=OR(EXACT({c},"NONE"),IF(ISNUMBER({c}),AND({c}=INT({c}),{c}>=0,{c}<=1000000),FALSE))'}
            elif kind=='folio':
                # Numeric integer or literal BLANK; no implicit empty-cell sentinel.
                c=col(len(f))+'6'
                rules[len(f)]={'validate':'custom','value':f'=OR(EXACT({c},"BLANK"),IF(ISNUMBER({c}),AND({c}=INT({c}),{c}>=1,{c}<=1000000),FALSE))'}
            if kind=='alias':lits.append(col(len(f)))
            f.append(label)
    obs=len(f);f+=['Observed group','Observed revision','Observed scenario alias','Observed unit','Observation evidence'];rules[obs+3]=options([unit]);evs.append(col(obs+4))
    lits+=ids+evs+[col(obs+j) for j in range(4)]
    st=col(len(f));mk=col(len(f)+1);outs={k:col(len(f)+2+i) for i,(k,_,_,_) in enumerate(derived_defs)}
    def subst(s,r):return s.format_map({k:v+str(r) for k,v in {**pos,**outs}.items()})
    def row(i,data,state,result,mode=''):
        p='B'+str(i+1);g=['Group A','Group A','Group B','Group B','Group C','Group C','Group C','Group A'][i]
        vals=['' if mode=='missing' else 'R'+str(i+1),g,'V1',p,'Required',unit]
        for j,(name,fields) in enumerate(records+[('Independent claim',claims)]):
            vals.extend([p+'ID'+str(j),p+'EV'+str(j)])
            for key,*_ in fields:vals.append(data[key])
        vals.extend([g,'V0' if mode=='stale' else 'V1',p,unit,p+'OBS'])
        if mode=='wild':vals[6]+='*'
        if mode=='dup':vals[6]=vals[6+2+len(records[0][1])]
        return tuple(vals)+(state,1,*result)
    rows=[]
    for i,(data,state,result,mode) in enumerate(fixtures):rows.append(row(i,data,state,result,mode))
    states=[good,bad]
    def ck(r):
        tests=[]
        for key,kind,lo,hi in allfields:
            a=pos[key]+str(r)
            if kind=='i':v=valid_num(a,str(lo),str(hi),True)
            elif kind=='choice':v=valid_choice(a,lo)
            elif kind=='endpoint':v=anyx(exact(a,q('NONE')),nn(a,'1000000'))
            elif kind=='folio':v=anyx(exact(a,q('BLANK')),positiveint(a,'1000000'))
            else:v=allx('ISTEXT('+a+')',neg(blank(a)))
            tests.append(neg(v))
        return [(anyx(*tests),'Held invalid typed input')]+observed(r,obs,unit)+[(subst(test,r),state) for test,state in checks]
    extra=[]
    for key,label,expression,kind in derived_defs:
        extra.append((label,lambda r,e=expression:on(r,st,states,subst(e,r)),kind))
    def run():return guarded_records(slug,title,f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],rules,types,notes+['Each declared input group and claim has a separate record ID and evidence alias; all belong to the independently observed exact scope. Whole records only; examples are fabricated, not real appointments or treatment advice.'],extra,ids,evs,lits)
    print(slug, 'input map',pos,'status',st,'marker',mk,'derived map',outs,'gates',col(len(f)+2+len(extra)),col(len(f)+3+len(extra)))
    return derived(run,[label for _,label in chart],[len(f)+2+next(i for i,(k,*_) in enumerate(derived_defs) if k==key) for key,_ in chart])
def I(k,label=None,lo=0,hi=1000000):return(k,label or k,'i',lo,hi)
def C(k,choices,label=None):return(k,label or k,'choice',choices,None)
def A(k,label=None):return(k,label or k,'alias',None,None)
def V(k,label=None):return(k,label or k,'folio',None,None)
def E(k,label=None):return(k,label or k,'endpoint',None,None)
def O(k,label,expr,kind='i'):return(k,label,expr,kind)
def examples(base,adverse,invalid,good,bad,vals,adversevals,n):
    z=('',)*n
    return [(base,good,vals,''),(dict(base,**adverse),bad,adversevals,''),(dict(base,**invalid),'Held invalid typed input' if invalid.get('_typed') else 'Held invalid structure',z,''),(base,'Held missing record ID',z,'missing'),(base,'Held observed scope/version/unit mismatch',z,'stale'),(base,'Held repeated record identity',z,'dup'),(base,'Held wildcard identifier',z,'wild')]

def occupancy():
    good='Occupancy claim matched';bad='Held occupancy claim mismatch'
    rec=[('Start observation',[I('s','Start minute',0,100000)]),('Active phase A',[I('a','Phase A minutes',1,1000)]),('Released gap',[I('g','Gap minutes',0,1000),C('release',['RELEASED'],'Staff release evidence state')]),('Active phase F',[I('f','Phase F minutes',1,1000)]),('Closure phase',[I('c','Closure minutes',0,1000)])]
    claims=[I('cl','Claim gap start'),I('ch','Claim gap end'),I('ce','Claim end'),I('ct','Claim station minutes'),I('cs','Claim staff minutes'),I('cr','Claim released minutes')]
    raw=['{s}+{a}','{s}+{a}+{g}','{s}+{a}+{g}+{f}+{c}','{a}+{g}+{f}+{c}','{a}+{f}+{c}','{g}']
    defs=[O(k,l,x) for k,l,x in zip(('lo','hi','end','station','staff','released'),('Gap start','Gap end','End minute','Station occupied minutes','Staff occupied minutes','Released minutes'),raw)]
    b=dict(s=10,a=15,g=30,release='RELEASED',f=10,c=5,cl=25,ch=55,ce=70,ct=60,cs=30,cr=30)
    v=(25,55,70,60,30,30)
    return book('salon-three-phase-staff-vs-station-occupancy-audit','Salon Phase Staff and Station Occupancy Audit','minute',rec,claims,defs,[('OR('+','.join('{'+x[0]+'}<>'+y for x,y in zip(claims,raw))+')',bad)],good,bad,examples(b,{'cs':60},{'g':-1,'_typed':True},good,bad,v,v,6),[('station','Station occupied minutes'),('staff','Staff occupied minutes'),('released','Released minutes')],['Three synthetic active phases A/F/closure, separated by an explicitly evidenced released gap. Station held throughout; staff excludes only that gap. This is supplied interval arithmetic, not actual treatment or staffing advice.'])
def slots():
    good='Grid claim matched';bad='Held grid claim mismatch'
    rec=[('Staff interval',[I('a','Staff start',0,100000),I('b','Staff end',0,100000)]),('Station interval',[I('c','Station start',0,100000),I('d','Station end',0,100000)]),('Grid definition',[I('dur','Duration',1,100000),I('g','Grid pitch',0,10000),I('o','Grid origin',0,100000)])]
    claims=[I('cl','Claim common start'),I('ch','Claim common end'),I('cn','Claim count'),E('cf','Claim first start or NONE'),E('cz','Claim last start or NONE')]
    lo='MAX({a},{c})';hi='MIN({b},{d})';first='({o}+{g}*CEILING(('+lo+'-{o})/{g},1))';last='({o}+{g}*FLOOR(('+hi+'-{dur}-{o})/{g},1))'
    # CEILING/FLOOR negative conventions differ by engine. INT(x) is floor, -INT(-x) ceil.
    first='({o}+{g}*MAX(0,-INT(({o}-'+lo+')/{g})))';last='({o}+{g}*INT(('+hi+'-{dur}-{o})/{g}))'
    count='MAX(0,INT(('+last+'-'+first+')/{g})+1)'
    raw=[lo,hi,count,f'IF({count}=0,"NONE",{first})',f'IF({count}=0,"NONE",{last})']
    # No slot endpoint remains an empty formula cell; claims require literal NONE.
    defs=[O('lo','Common start',lo),O('hi','Common end',hi),O('count','Feasible start count',count),O('first','Earliest start',f'IF({{count}}=0,"",{first})'),O('last','Latest start',f'IF({{count}}=0,"",{last})')]
    b=dict(a=10,b=90,c=25,d=100,dur=30,g=15,o=0,cl=25,ch=90,cn=3,cf=30,cz=60)
    v=(25,90,3,30,60)
    ck=[('OR({a}>={b},{c}>={d},{g}=0)','Held invalid structure'),('OR({cl}<>'+lo+', {ch}<>'+hi+', {cn}<>'+count+',NOT(EXACT({cf},'+raw[3]+')),NOT(EXACT({cz},'+raw[4]+')))',bad)]
    # Canonical no-overlap or no fitting slot is not malformed if intervals themselves are positive.
    fixtures=examples(b,{'dur':70},{'g':0},good,bad,v,(25,90,0,'',''),5)
    zero=dict(b,dur=70,cn=0,cf='NONE',cz='NONE')
    fixtures.append((zero,good,(25,90,0,'',''),''))
    return book('salon-two-resource-grid-slot-intersection-audit','Salon Two Resource Grid Slot Intersection Audit','minute',rec,claims,defs,ck,good,bad,fixtures,[('count','Feasible starts')],['Half-open supplied intervals; a start is origin+k×pitch for nonnegative integer k and must fit the complete duration at both resources. Only first/last/count are returned, not a real booking. No fit means true zero and blank calculated endpoints; claim endpoints must explicitly read NONE. Disjoint windows retain raw common start/end bounds.'])
def matching():
    good='Matching claim eligible';bad='Held matching claim mismatch'
    rec=[('Request '+str(j),[A('req'+str(j),'Request alias '+str(j))]+[I('m'+str(j)+str(k),'Allowed '+str(j)+' / station '+str(k),0,1) for k in range(1,4)]) for j in range(1,4)]
    rec += [('Station '+str(k),[A('st'+str(k),'Station alias '+str(k))]) for k in range(1,4)]
    claims=[A('c'+str(j),'Claim station for request '+str(j)) for j in range(1,4)]
    rec += [('Claim assignment '+str(j),[x]) for j,x in enumerate(claims,1)]
    perms=[(1,2,3),(1,3,2),(2,1,3),(2,3,1),(3,1,2),(3,2,1)]
    terms=['AND('+','.join('{m'+str(j)+str(k)+'}=1' for j,k in enumerate(p,1))+')' for p in perms]
    count='+'.join('IF('+x+',1,0)' for x in terms)
    first=[]
    for j in range(3):
        z='""'
        for p,x in reversed(list(zip(perms,terms))):z='IF('+x+',{st'+str(p[j])+'},'+z+')'
        first.append(z)
    eligible='OR('+','.join('AND('+term+','+','.join('EXACT({c'+str(j)+'},{st'+str(k)+'})' for j,k in enumerate(p,1))+')' for p,term in zip(perms,terms))+')'
    dup='OR('+','.join('EXACT({'+key+str(i)+'},{'+key+str(j)+'})' for key in ['req','st','c'] for i in range(1,4) for j in range(i+1,4))+')'
    unknown='OR('+','.join('NOT(OR('+','.join('EXACT({c'+str(j)+'},{st'+str(k)+'})' for k in range(1,4))+'))' for j in range(1,4))+')'
    defs=[O('count','Feasible assignment count',count)]+[O('first'+str(j),'First feasible station for request '+str(j),x,'t') for j,x in enumerate(first,1)]+[O('eligible','Claim eligible flag','IF('+eligible+',1,0)')]
    b=dict(req1='A',req2='B',req3='C',st1='X',st2='Y',st3='Z',m11=1,m12=1,m13=0,m21=0,m22=1,m23=1,m31=1,m32=0,m33=1,c1='X',c2='Y',c3='Z')
    v=(2,'X','Y','Z',1)
    return book('salon-three-request-distinct-station-matching-audit','Salon Three Request Distinct Station Matching Audit','assignment',rec,[],defs,[(dup,'Held invalid structure'),(unknown,'Held invalid structure'),('NOT('+eligible+')',bad)],good,bad,examples(b,{'c1':'Y','c2':'X'},{'m11':2,'_typed':True},good,bad,v,(2,'X','Y','Z',0),5),[('count','Feasible assignments'),('eligible','Eligible recorded claims')],['Exactly three requests, three distinct stations, nine independently supplied binary eligibility values. Enumerate all six permutations; lexicographic by declared station position order, not alias spelling. Proposed claim must be known distinct and eligible; no real assignment or scheduling.'])

def precedence():
    good='Parallel span claim matched';bad='Held span claim mismatch'
    rec=[('Opening',[I('s','Start minute',0,100000)]),('A phase',[A('ra','A resource alias'),I('a','A duration',0,1000)]),('B phase',[A('rb','B resource alias'),I('b','B duration',0,1000)]),('C phase',[A('rc','C resource alias'),I('c','C duration',0,1000)])]
    claims=[I('ca','Claim A end'),I('cb','Observed B start'),I('ce','Claim B end'),I('cc','Claim C end'),I('ct','Claim elapsed'),I('cs','Claim sum duration'),I('co','Claim overlap')]
    raw=['{s}+{a}','{s}+{a}','{s}+{a}+{b}','{s}+{c}','MAX({a}+{b},{c})','{a}+{b}+{c}','MIN({a}+{b},{c})']
    defs=[O(k,l,x) for k,l,x in zip(('aend','bstart','bend','cend','span','sum','overlap'),('A end','B start','B end','C end','Elapsed span minutes','Summed phase minutes','Overlap minutes'),raw)]
    b=dict(s=10,ra='X',rb='X',rc='Y',a=20,b=35,c=40,ca=30,cb=30,ce=65,cc=50,ct=55,cs=95,co=40)
    v=(30,30,65,50,55,95,40)
    return book('salon-three-service-precedence-parallel-span-audit','Salon Three Service Precedence Parallel Span Audit','minute',rec,claims,defs,[('OR({a}=0,{b}=0,{c}=0,EXACT({rc},{ra}),EXACT({rc},{rb}))','Held invalid structure'),('OR('+','.join('{'+x[0]+'}<>'+y for x,y in zip(claims,raw))+')',bad)],good,bad,examples(b,{'cb':29},{'a':0},good,bad,v,v,7),[('span','Elapsed span minutes'),('sum','Summed phase minutes'),('overlap','Overlap minutes')],['Synthetic start and three explicit durations. A precedes B, C starts concurrently with A and uses a distinct resource from both A and B. No actual treatments, timing recommendations or schedules.'])
def overrides():
    good='Override claim matched';bad='Held override claim mismatch'
    rec=[('Default snapshot',[A('cur','Current snapshot revision'),I('d','Default minutes',1,1000)]),('Provider override',[C('ps',['PRESENT','ABSENT'],'Provider state'),E('p','Provider minutes or NONE')]),('Appointment override',[C('aps',['PRESENT','ABSENT'],'Appointment state'),E('ap','Appointment minutes or NONE')]),('Immutable historical snapshot',[A('old','Historical revision'),I('h','Historical minutes',1,1000)])]
    claims=[I('ce','Claim effective minutes',1,1000),C('cs',['default','provider','appointment'],'Claim effective source'),I('ch','Claim historical minutes',1,1000),I('cd','Claim absolute delta',0,1000)]
    effective='IF({aps}="PRESENT",{ap},IF({ps}="PRESENT",{p},{d}))'
    source='IF({aps}="PRESENT","appointment",IF({ps}="PRESENT","provider","default"))'
    # Signed delta may be negative; chart only the two same-unit duration values.
    claims[-1]=I('cd','Claim signed delta',-1000,1000)
    raw=[effective,source,'{h}','('+effective+')-{h}']
    defs=[O('eff','Effective minutes',effective),O('source','Effective source',source,'t'),O('hist','Historical minutes','{h}'),O('delta','Signed change minutes',raw[-1])]
    b=dict(cur='R2',d=45,ps='PRESENT',p=60,aps='ABSENT',ap='NONE',old='R1',h=45,ce=60,cs='provider',ch=45,cd=15)
    v=(60,'provider',45,15)
    ck=[('OR(EXACT({cur},{old}),AND({ps}="ABSENT",NOT(EXACT({p},"NONE"))),AND({aps}="ABSENT",NOT(EXACT({ap},"NONE"))),AND({ps}="PRESENT",NOT(IF(ISNUMBER({p}),AND({p}>=1,{p}<=1000),FALSE))),AND({aps}="PRESENT",NOT(IF(ISNUMBER({ap}),AND({ap}>=1,{ap}<=1000),FALSE))))','Held invalid structure'),('OR({ce}<>'+effective+',NOT(EXACT({cs},'+source+')),{ch}<>{h},{cd}<>'+raw[-1]+')',bad)]
    fixtures=examples(b,{'ch':60},{'ap':50},good,bad,v,v,4)
    fixtures.append((dict(b,aps='PRESENT',ap=50,ce=50,cs='appointment',cd=5),good,(50,'appointment',45,5),''))
    return book('salon-duration-snapshot-override-precedence-audit','Salon Duration Snapshot Override Precedence Audit','minute',rec,claims,defs,ck,good,bad,fixtures,[('eff','Effective minutes'),('hist','Historical minutes')],['Declared precedence appointment > provider > default. Override presence is explicit PRESENT/ABSENT, absent must carry literal NONE; present must be positive integer minutes. Historical snapshot revision differs from current, its recorded minutes never rewritten. Signed delta effective minus historical; no actual bookings or duration advice.'])
def addons():
    good='Addon closure claim matched';bad='Held addon closure mismatch'
    rec=[('Base duration',[I('b','Base minutes',1,10000)])]+[(f'Addon {j}',[A('alias'+str(j),'Addon alias '+str(j)),I('e'+str(j),'Eligibility '+str(j),0,1),I('i'+str(j),'Included '+str(j),0,1),I('q'+str(j),'Selected qty '+str(j),0,100),I('u'+str(j),'Unit minutes '+str(j),1,1000)]) for j in range(1,4)]
    claims=[I('c'+str(j),'Claim extra minutes '+str(j),0,1000000) for j in range(1,4)]+[I('ca','Claim total added minutes',0,3000000),I('ct','Claim total minutes',0,3010000),I('cq','Claim selected units',0,3000),I('ci','Claim included units',0,3000)]
    extra=['IF({i'+str(j)+'}=1,0,{q'+str(j)+'}*{u'+str(j)+'})' for j in range(1,4)]
    added='+'.join(extra);total='{b}+'+added;qty='{q1}+{q2}+{q3}';included='{i1}*{q1}+{i2}*{q2}+{i3}*{q3}'
    raw=extra+[added,total,qty,included]
    defs=[O('x'+str(j),'Extra minutes '+str(j),x) for j,x in enumerate(extra,1)]+[O('added','Total added minutes',added),O('total','Total minutes',total),O('qty','Selected units',qty),O('included','Included units',included)]
    invalid='OR('+','.join('AND({e'+str(j)+'}=0,{q'+str(j)+'}>0)' for j in range(1,4))+',EXACT({alias1},{alias2}),EXACT({alias1},{alias3}),EXACT({alias2},{alias3}))'
    b=dict(b=40,alias1='A',alias2='B',alias3='C',e1=1,e2=1,e3=1,i1=1,i2=0,i3=0,q1=1,q2=2,q3=0,u1=10,u2=5,u3=8,c1=0,c2=10,c3=0,ca=10,ct=50,cq=3,ci=1)
    v=(0,10,0,10,50,3,1)
    return book('salon-three-addon-included-minute-closure-audit','Salon Three Addon Included Minute Closure Audit','minute',rec,claims,defs,[(invalid,'Held invalid structure'),('OR('+','.join('{'+x[0]+'}<>'+y for x,y in zip(claims,raw))+')',bad)],good,bad,examples(b,{'ct':60},{'e2':0},good,bad,v,v,7),[('added','Added minutes'),('total','Total recorded minutes')],['Exactly three distinct addon aliases. Selected quantity positive requires eligibility. Included flag covers all selected units of that addon; nonincluded contributes quantity×unit minutes. No actual service/treatment duration, staffing or booking advice.'])
FUNCS=[occupancy,slots,matching,precedence,overrides,addons]
REFS=['https://support.vagaro.com/hc/en-us/articles/360010299394-Manage-Gap-Processing-Time-During-a-Service','https://www.fresha.com/for-business/features','https://support.vagaro.com/hc/en-us/articles/204347960-Add-Resources-to-Services-and-Classes','https://www.saloon.nl/en/help/articles/services-at-the-same-time','https://support.vagaro.com/hc/en-us/articles/360034831093-Edit-the-Duration-of-a-Service','https://support.vagaro.com/hc/en-us/articles/360038357414-Book-a-Service-Bundle']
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
