#!/usr/bin/env python3
"""Six original fictional timecode number record workbook templates by Peedeefff; requires XlsxWriter."""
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
            for word in (('Graph complete','Guide reachable','Edge valid') if slug=='digital-package-start-node-reachability-audit' else ('Drop label index matched','Rollover claim matched','Rounding drift claim matched','Count duration claim matched','Nominal clock claim matched','Sample boundary claim matched','IDs clear','Evidence clear')):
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
    def run():return guarded_records(slug,title,f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],rules,types,notes+['Each declared input group and claim has a separate record ID and evidence alias; all belong to the independently observed exact scope. Whole records only; examples are fabricated, not actual media, music, content or editing.'],extra,ids,evs,lits)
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


# Exact integer quotient/remainder, one rounding operation per declared boundary.
def half(n,d):return 'QUOTIENT('+n+','+d+')+IF(2*MOD('+n+','+d+')>='+d+',1,0)'
def drop():
    good='Drop label index matched';bad='Held label index claim mismatch'
    rec=[('Label',[I('h','Hour',0,23),I('m','Minute',0,59),I('s','Second',0,59),I('f','Frame label',0,29)]),('Rate definition',[I('r','Nominal rate',30,30),I('n','Actual numerator',30000,30000),I('d','Actual denominator',1001,1001),C('mode',['DF'],'Label convention')])]
    claims=[I('cn','Claim nominal count',0,3000000),I('cs','Claim skipped labels',0,3000),I('ci','Claim exact index',0,3000000)]
    nominal='(3600*{h}+60*{m}+{s})*30+{f}';skip='2*((60*{h}+{m})-QUOTIENT(60*{h}+{m},10))';index='('+nominal+')-('+skip+')'
    raw=[nominal,skip,index]
    defs=[O('nom','Nominal label count',nominal),O('skip','Skipped label count',skip),O('index','Zero-based exact index',index)]
    b=dict(h=0,m=10,s=0,f=0,r=30,n=30000,d=1001,mode='DF',cn=18000,cs=18,ci=17982)
    v=(18000,18,17982)
    fixtures=examples(b,{'ci':18000},{'m':1},good,bad,v,v,3)
    fixtures.append((dict(b,m=1,f=2,cn=1802,cs=2,ci=1800),good,(1802,2,1800),''))
    return book('timecode-2997-drop-label-index-audit','Timecode Drop Label Index Audit','frame-label',rec,claims,defs,[('AND({s}=0,MOD({m},10)<>0,{f}<2)','Held invalid structure'),('OR('+','.join('{'+x[0]+'}<>'+y for x,y in zip(claims,raw))+')',bad)],good,bad,fixtures,[('nom','Nominal label count'),('index','Exact frame index')],['Fixed abstract 30-label nominal, actual rational 30000/1001 DF convention. At non-tenth minute boundaries labels 00 and 01 are not permitted. This audits synthetic numerical labels only, not actual media or timing.'])
def rollover():
    good='Rollover claim matched';bad='Held rollover claim mismatch'
    rec=[('Start index',[I('s','Start index',0,2073599)]),('End index',[I('e','End index',0,2073599)]),('Declared convention',[I('r','Nominal rate',24,24),C('mode',['NDF'],'Label mode'),C('wrap',['YES','NO'],'Explicit single rollover')])]
    claims=[I('ce','Claim normalized end',0,4147199),I('cx','Claim end-exclusive count',0,2073600),I('ci','Claim end-inclusive count',1,2073601)]
    norm='({e}+IF({wrap}="YES",2073600,0))';exclusive=norm+'-{s}';inclusive='('+exclusive+')+1'
    defs=[O('end','Normalized end index',norm),O('exc','End-exclusive count',exclusive),O('inc','End-inclusive count',inclusive)]
    b=dict(s=2073599,e=1,r=24,mode='NDF',wrap='YES',ce=2073601,cx=2,ci=3)
    v=(2073601,2,3)
    fixtures=examples(b,{'cx':3},{'wrap':'NO'},good,bad,v,v,3)
    fixtures.append((dict(b,s=100,e=100,wrap='NO',ce=100,cx=0,ci=1),good,(100,0,1),''))
    return book('timecode-24h-single-rollover-duration-audit','Timecode Single Rollover Duration Audit','frame-index',rec,claims,defs,[('OR(AND({wrap}="YES",{e}>={s}),AND({wrap}="NO",{e}<{s}))','Held invalid structure'),('OR({ce}<>'+norm+', {cx}<>'+exclusive+', {ci}<>'+inclusive+')',bad)],good,bad,fixtures,[('exc','End-exclusive count'),('inc','End-inclusive count')],['Exactly one 24-hour nominal 24 NDF day of 2,073,600 abstract index positions. YES permitted only when end precedes start; otherwise NO. Equal indices without rollover mean zero end-exclusive and one inclusive. No actual media or editing.'])
def rates():
    return [('Source rate',[I('sn','Source numerator',1,60000),I('sd','Source denominator',1,1001)]),('Target rate',[I('tn','Target numerator',1,60000),I('td','Target denominator',1,1001)])]
def seg():
    good='Rounding drift claim matched';bad='Held rounding drift mismatch'
    rec=rates()+[('Segment '+str(j),[I('f'+str(j),'Source count '+str(j),0,1000000)]) for j in range(1,4)]
    claims=[I('c'+str(j),'Claim converted count '+str(j),0,61000000000000) for j in range(1,4)]+[I('cs','Claim sum of rounded counts',0,183000000000000),I('ca','Claim aggregate rounded count',0,183000000000000),I('cd','Claim signed rounding delta',-3,3)]
    d='({sn}*{td})';scaled=['({f'+str(j)+'}*{sd}*{tn})' for j in range(1,4)]
    raw=[half(x,d) for x in scaled];summed='+'.join('('+x+')' for x in raw);ag=half('(({f1}+{f2}+{f3})*{sd}*{tn})',d);delta='('+summed+')-('+ag+')'
    defs=[O('o'+str(j),'Converted count '+str(j),x) for j,x in enumerate(raw,1)]+[O('sum','Summed converted count','{o1}+{o2}+{o3}'),O('agg','Aggregate rounded count',ag),O('delta','Signed rounding drift','{sum}-{agg}')]
    b=dict(sn=24,sd=1,tn=30,td=1,f1=2,f2=2,f3=2,c1=3,c2=3,c3=3,cs=9,ca=8,cd=1)
    v=(3,3,3,9,8,1)
    fixtures=examples(b,{'ca':9},{'sn':0,'_typed':True},good,bad,v,v,6)
    fixtures.append((dict(b,f1=0,f2=0,f3=0,c1=0,c2=0,c3=0,cs=0,ca=0,cd=0),good,(0,0,0,0,0,0),''))
    return book('timecode-three-segment-rational-rounding-drift-audit','Timecode Three Segment Rounding Drift Audit','frame-count',rec,claims,defs,[('OR('+','.join('{'+x[0]+'}<>('+y+')' for x,y in zip(claims,raw+[summed,ag,delta]))+')',bad)],good,bad,fixtures,[('sum','Sum of per-segment counts'),('agg','Aggregate rounded count')],['Exactly three independent synthetic nonnegative counts. Convert with rational numerator F×source denominator×target numerator and denominator source numerator×target denominator, nearest integer half-up by quotient/remainder. Separately convert their total once; signed drift is sum−aggregate. No actual media or editing.'])

def preserve():
    good='Count duration claim matched';bad='Held count duration mismatch'
    rec=rates()+[('Original count',[I('f','Frame count',0,1000000)])]
    claims=[I('cc','Claim duration-preserving target count',0,61000000000000),I('cs','Claim source milliseconds',0,1001000000000),I('ct','Claim unchanged-count target milliseconds',0,1001000000000),I('cd','Claim signed duration delta ms',-1001000000000,1001000000000)]
    conv=half('({f}*{sd}*{tn})','({sn}*{td})');source=half('({f}*{sd}*1000)','{sn}');target=half('({f}*{td}*1000)','{tn}');delta='('+target+')-('+source+')'
    raw=[conv,source,target,delta]
    defs=[O('count','Duration-preserving target count',conv),O('source','Source elapsed ms',source),O('target','Unchanged-count target elapsed ms',target),O('delta','Signed elapsed difference ms','{target}-{source}')]
    b=dict(sn=24000,sd=1001,tn=25,td=1,f=24000,cc=25025,cs=1001000,ct=960000,cd=-41000)
    v=(25025,1001000,960000,-41000)
    fixtures=examples(b,{'tn':30},{'td':0,'_typed':True},good,bad,v,(30030,1001000,800000,-201000),4)
    fixtures.append((dict(b,tn=30,cc=30030,cs=1001000,ct=800000,cd=-201000),good,(30030,1001000,800000,-201000),''))
    return book('timecode-preserve-count-vs-duration-ratio-audit','Timecode Preserve Count vs Duration Audit','rational-rate',rec,claims,defs,[('OR('+','.join('{'+x[0]+'}<>('+y+')' for x,y in zip(claims,raw))+')',bad)],good,bad,fixtures,[('source','Source elapsed ms'),('target','Unchanged-count target elapsed ms')],['Duration-preserving target count uses exact rational half-up; unchanged-count target elapsed and source elapsed each rounded once to nearest integer milliseconds by quotient/remainder. Signed difference = target estimate minus source estimate. Numerical record check only; no actual content retiming or media.'])
def ndf():
    good='Nominal clock claim matched';bad='Held nominal clock mismatch'
    rec=[('Nominal convention',[I('r','Nominal rate',24,60),C('mode',['NDF'],'Mode'),I('an','Actual multiplier numerator',1000,1000),I('ad','Actual multiplier denominator',1001,1001)]),('Frame count observation',[I('f','Frame count',0,1000000)])]
    claims=[I('cn','Claim nominal elapsed ms',0,1000000000),I('ca','Claim actual elapsed ms',0,1000000000),I('cd','Claim signed drift ms',-1000000000,1000000000)]
    nominal=half('({f}*1000)','{r}');actual=half('({f}*1001)','{r}');drift='('+actual+')-('+nominal+')'
    raw=[nominal,actual,drift]
    defs=[O('nom','Nominal elapsed ms',nominal),O('actual','Actual elapsed ms',actual),O('drift','Signed drift ms','{actual}-{nom}')]
    b=dict(r=30,mode='NDF',an=1000,ad=1001,f=108000,cn=3600000,ca=3603600,cd=3600)
    v=(3600000,3603600,3600)
    fixtures=examples(b,{'cd':0},{'r':25},good,bad,v,v,3)
    fixtures.append((dict(b,f=0,cn=0,ca=0,cd=0),good,(0,0,0),''))
    return book('timecode-ndf-nominal-clock-drift-audit','Timecode NDF Nominal Clock Drift Audit','millisecond',rec,claims,defs,[('NOT(OR({r}=24,{r}=30,{r}=60))','Held invalid structure'),('OR('+','.join('{'+x[0]+'}<>('+y+')' for x,y in zip(claims,raw))+')',bad)],good,bad,fixtures,[('nom','Nominal elapsed ms'),('actual','Actual elapsed ms')],['Explicit nominal 24, 30 or 60 and fixed actual rational rate nominal×1000/1001. Compare integer elapsed millisecond estimates rounded once using exact half-up; signed actual−nominal difference is a record diagnostic, not actual clock/synchronization proof.'])
def sample():
    good='Sample boundary claim matched';bad='Held sample boundary mismatch'
    rec=[('Frame rate',[I('n','Rate numerator',1,60000),I('d','Rate denominator',1,1001)]),('Boundary observation',[I('f','Abstract frame index',0,1000000)]),('Sample rate record',[I('s','Synthetic samples per second',1,96000)])]
    claims=[I('cd','Claim denominator',1,60000),I('cf','Claim floor boundary',0,100000000000000),I('cr','Claim remainder numerator',0,59999),I('cc','Claim ceil boundary',0,100000000000000),I('cn','Claim nearest boundary',0,100000000000000)]
    n='({f}*{d}*{s})';d='{n}';fl='QUOTIENT('+n+','+d+')';rem='MOD('+n+','+d+')';ceil=fl+'+IF('+rem+'>0,1,0)';nearest=half(n,d)
    raw=[d,fl,rem,ceil,nearest]
    defs=[O('den','Remainder denominator',d),O('floor','Floor sample boundary',fl),O('rem','Remainder numerator',rem),O('ceil','Ceil sample boundary','{floor}+IF({rem}>0,1,0)'),O('near','Nearest sample boundary','{floor}+IF(2*{rem}>={den},1,0)')]
    b=dict(f=3,n=30000,d=1001,s=48000,cd=30000,cf=4804,cr=24000,cc=4805,cn=4805)
    v=(30000,4804,24000,4805,4805)
    fixtures=examples(b,{'cn':4804},{'n':0,'_typed':True},good,bad,v,v,5)
    fixtures.append((dict(b,f=5,cf=8008,cr=0,cc=8008,cn=8008),good,(30000,8008,0,8008,8008),''))
    return book('timecode-frame-to-sample-boundary-rational-audit','Timecode Frame to Sample Rational Boundary Audit','sample-index',rec,claims,defs,[('OR('+','.join('{'+x[0]+'}<>('+y+')' for x,y in zip(claims,raw))+')',bad)],good,bad,fixtures,[('floor','Floor sample boundary'),('ceil','Ceil sample boundary'),('near','Nearest sample boundary')],['Synthetic zero-based frame index at rational rate N/D and sample count per second S. Exact quotient and remainder of F×D×S/N; ceil adds one only for nonzero remainder, nearest half-up adds one if 2×remainder≥N. Numerical placeholders only; no audio/video/content, editing or synchronization.'])
FUNCS=[drop,rollover,seg,preserve,ndf,sample]
REFS=['https://timecodeapp.com/tools/timecode-calculator.html','https://reloop.so/tools/timecode-calculator/','https://developer.apple.com/documentation/professional-video-applications/timing-attributes','https://www.creatorunits.com/tools/video/fps-calculator','https://support.apple.com/en-by/guide/final-cut-pro/ver90ba496f/mac','https://apps.avid.com/ProToolsHelp/version2025.12/enu/Content/Pro%20Tools%20Reference%20Guide/Part11_Sync_and_Video/Troubleshooting_Timecode_Synchronization.htm']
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
