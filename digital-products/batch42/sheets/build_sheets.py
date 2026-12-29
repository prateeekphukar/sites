#!/usr/bin/env python3
"""Six original fictional repair-counter record arithmetic workbook templates by Peedeefff; requires XlsxWriter."""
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
            for word in (('Graph complete','Guide reachable','Edge valid') if slug=='digital-package-start-node-reachability-audit' else ('Custody partition recorded','Crosswalk classified','Receipt closure recorded','Reservation closure recorded','Lineage matched','Exclusive clock recorded','IDs clear','Evidence clear','Input valid')):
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
        return ladder([(missing(*(f'{c}{r}' for c in idcols)),'Held missing record ID'),(literal(r,literalcols),'Held wildcard identifier'),(anyx(*(short(f'{c}{r}',idcols)+'>1' for c in idcols)),'Held repeated record identity')],'IDs clear')
    def ev_gate(r):
        return ladder([(missing(*(f'{c}{r}' for c in evcols)),'Held missing record evidence'),(literal(r,evcols),'Held wildcard evidence'),(anyx(*(short(f'{c}{r}',evcols)+'>1' for c in evcols)),'Held repeated record evidence')],'Evidence clear')
    def gate(r):
        # Return direct helper text for exact status; ladder accepts status string so enumerate.
        return [(f'{ic}{r}="{st}"',st) for st in ['Held missing record ID','Held wildcard identifier','Held repeated record identity']]+[(f'{ec}{r}="{st}"',st) for st in ['Held missing record evidence','Held wildcard evidence','Held repeated record evidence']]+ck(r)
    old=globals()['make']
    def wrap(*args,**kwargs):
        a=list(args);fs=dict(a[5]);fs[n]=(lambda r:f'=IF(COUNTA(A{r}:{last}{r})=0,"",{id_gate(r)})',cached(n));fs[n+1]=(lambda r:f'=IF(COUNTA(A{r}:{last}{r})=0,"",{ev_gate(r)})',cached(n+1));a[5]=fs
        return old(*a,**kwargs)
    globals()['make']=wrap
    try:return simple(slug,title,f,rows,seq,role,gate,states,groups,valid,types,instructions+['Literal identifiers cannot contain * ? ~; record IDs and evidence aliases each checked globally across all prepared records. Duplicate checks conservative case-insensitive; observed scope/version exact.'],extra+[('Independent literal identity gate',lambda r:'""','t'),('Independent record evidence gate',lambda r:'""','t')])
    finally:globals()['make']=old
def accessories():
    f=['Record ID','Scenario group','Revision','Custody alias','Requirement','Unit alias']
    slots=[tuple(col(6+11*j+k) for k in range(11)) for j in range(3)]
    for j in range(3):f += [f'Accessory {j+1} alias',f'Intake {j+1} ID',f'Intake {j+1} count',f'Intake {j+1} evidence',f'Return {j+1} ID',f'Return {j+1} count',f'Return {j+1} evidence',f'Retention {j+1} ID',f'Retention {j+1} state',f'Retention {j+1} count',f'Retention {j+1} evidence']
    f+=['Observed group','Observed revision','Observed custody alias','Observed unit','Observation evidence']
    def row(i,g,p,items,st,m=1,alias3=None,wild=False,calc=('',)*8):
        vals=[]
        for j,(a,b,c,state) in enumerate(items):
            vals += [alias3 if j==2 and alias3 else p+'ACC'+str(j),p+'I'+str(j),a,'EI'+p+str(j),p+'R'+str(j),b,'ER'+p+str(j),p+'T'+str(j),state,c,'ET'+p+str(j)]
        if wild:vals[1]+='*'
        return(i,g,'V1',p,'Required','count',*vals,g,'V1',p,'count','OBS'+p,st,m,*calc)
    rows=[row('R1','Group A','C1',[(3,1,1,'DOCUMENTED'),(2,2,0,'NONE'),(4,1,0,'NONE')],'Custody partition recorded',calc=(1,0,3,0,0,0,4,0)),row('R2','Group A','C2',[(3,4,0,'NONE'),(2,0,0,'NONE'),(4,4,0,'NONE')],'Held per-accessory excess',calc=(0,2,0,1,0,0,2,1)),row('R3','Group B','C3',[(0,0,0,'NONE')]*3,'Custody partition recorded',calc=(0,0,0,0,0,0,0,0)),row('','Group B','C4',[(3,1,1,'DOCUMENTED'),(2,2,0,'NONE'),(4,1,0,'NONE')],'Held missing record ID'),row('R5','Group C','C5',[(3,1,1,'NONE'),(2,2,0,'NONE'),(4,1,0,'NONE')],'Held invalid retained state/count'),row('R6','Group C','C6',[(3,1,1,'DOCUMENTED'),(2,2,0,'NONE'),(4,1,0,'NONE')],'Held duplicate accessory alias',alias3='C6ACC0'),row('R7','Group C','C7',[(3,1,1,'DOCUMENTED'),(2,2,0,'NONE'),(4,1,0,'NONE')],'Held wildcard identifier',wild=True)]
    # input44 A:AR; status AS44 marker AT45 extras AU46:BB53, helper BC54 BD55.
    def out(r,j):s=slots[j];return f'MAX(0,{s[2]}{r}-{s[5]}{r}-{s[9]}{r})'
    def ex(r,j):s=slots[j];return f'MAX(0,{s[5]}{r}+{s[9]}{r}-{s[2]}{r})'
    def ck(r):
        aa=[f'{s[0]}{r}' for s in slots]
        return [(anyx(missing(*aa),*(neg(nn(f'{s[k]}{r}')) for s in slots for k in [2,5,9])),'Held invalid accessory counts'),(anyx(*(exact(a,b) for i,a in enumerate(aa) for b in aa[i+1:])),'Held duplicate accessory alias'),(anyx(*(anyx(neg(valid_choice(f'{s[8]}{r}',['DOCUMENTED','NONE'])),allx(exact(f'{s[8]}{r}',q('NONE')),f'{s[9]}{r}<>0'),allx(exact(f'{s[8]}{r}',q('DOCUMENTED')),f'{s[9]}{r}=0')) for s in slots)),'Held invalid retained state/count')]+observed(r,39,'count')+[(anyx(*(ex(r,j)+'>0' for j in range(3))),'Held per-accessory excess')]
    states=['Custody partition recorded','Held per-accessory excess'];v=lambda r,z:on(r,'AS',states,z)
    extra=[(f'Accessory {j+1} outstanding',lambda r,j=j:v(r,out(r,j)),'i') for j in range(3)]+[(f'Accessory {j+1} excess',lambda r,j=j:v(r,ex(r,j)),'i') for j in range(3)]+[('Total outstanding (no netting)',lambda r:v(r,'+'.join(out(r,j) for j in range(3))),'i'),('Total excess (no netting)',lambda r:v(r,'+'.join(ex(r,j) for j in range(3))),'i')]
    ids=['A']+[s[k] for s in slots for k in [1,4,7]];evs=[s[k] for s in slots for k in [3,6,10]]+['AR'];lit=ids+evs+[s[0] for s in slots]+['B','C','D','AN','AO','AP']
    def run():return guarded_records('repair-accessory-custody-partition-audit','Repair Accessory Custody Partition Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['count']),**iv([6+11*j+k for j in range(3) for k in [2,5,9]]),**{14+11*j:options(['DOCUMENTED','NONE']) for j in range(3)},42:options(['count'])},{**{6+11*j+k:'i' for j in range(3) for k in [2,5,9]}},['Exactly three distinct fictional accessory aliases, explicit separately identified/evidenced intake, return and retention records for each. Whole nonnegative counts; retained positive requires DOCUMENTED, zero requires NONE. Independent common observed scope/revision/count unit applies to all records.','Per alias outstanding=max(0,intake−returned−retained), excess=max(0,returned+retained−intake); excess held even if another alias outstanding. No netting, actual custody/device, repair, warranty or transaction advice.'],extra,ids,evs,lit)
    return derived(run,['Outstanding count','Excess count'],[52,53])

def crosswalk():
    f=['Record ID','Scenario group','Current revision','Estimate alias','Requirement','Unit alias','Declared prior revision','Observed prior group','Observed prior revision','Observed prior estimate','Prior scope evidence']
    cur=[tuple(col(11+4*j+k) for k in range(4)) for j in range(3)]
    for j in range(3):f += [f'Current line {j+1} alias',f'Current row {j+1} ID',f'Current fingerprint {j+1}',f'Current evidence {j+1}']
    prior=[tuple(col(23+5*j+k) for k in range(5)) for j in range(3)]
    for j in range(3):f += [f'Prior line {j+1} alias',f'Prior row {j+1} ID',f'Prior fingerprint {j+1}',f'Prior decision {j+1}',f'Prior evidence {j+1}']
    f+=['Observed group','Observed revision','Observed estimate alias','Observed unit','Observation evidence']
    def row(i,g,p,cu,pr,st,m=1,pver='V1',calc=('',)*7):
        vals=[]
        for j,(a,fp) in enumerate(cu):vals += [a,p+'C'+str(j),fp,'EC'+p+str(j)]
        for j,(a,fp,dec) in enumerate(pr):vals += [a,p+'P'+str(j),fp,dec,'EP'+p+str(j)]
        return(i,g,'V2',p,'Required','record','V1',g,pver,p,'PS'+p,*vals,g,'V2',p,'record','OBS'+p,st,m,*calc)
    cu=[('A','FPA'),('B','FPB2'),('C','FPC')]
    pr=[('B','FPB1','ACCEPTED'),('C','FPC','DECLINED'),('A','FPA','ACCEPTED')]
    rows=[row('R1','Group A','E1',cu,pr,'Crosswalk classified',calc=('Unchanged accepted alignment','Changed fingerprint','Prior nonaccepted',1,1,0,1)),row('R2','Group A','E2',[('A','FPA'),('B','FPB1'),('D','FPD')],pr,'Crosswalk classified',calc=('Unchanged accepted alignment','Unchanged accepted alignment','Unmatched current',2,0,1,0)),row('R3','Group B','E3',[('A','FPA'),('B','FPB1'),('C','FPC')],[('C','FPC','PENDING'),('B','FPB1','ACCEPTED'),('A','FPA','DECLINED')],'Crosswalk classified',calc=('Prior nonaccepted','Unchanged accepted alignment','Prior nonaccepted',1,0,0,2)),row('','Group B','E4',cu,pr,'Held missing record ID'),row('R5','Group C','E5',[('A','FPA'),('A','FPB2'),('C','FPC')],pr,'Held duplicate line alias'),row('R6','Group C','E6',cu,pr,'Held prior scope/revision mismatch',pver='V0'),row('R7','Group C','E7',cu,[('B','FPB1','UNKNOWN'),('C','FPC','DECLINED'),('A','FPA','ACCEPTED')],'Held invalid line/decision facts')]
    # inputs43 A:AQ, status AR43 marker AS44 extras AT45:AZ51
    def cls(r,j):
        a,_,fp,_=cur[j];z=q('Unmatched current')
        for b,_,pf,dec,_ in reversed(prior):
            z=f'IF(EXACT({a}{r},{b}{r}),IF({dec}{r}="ACCEPTED",IF(EXACT({fp}{r},{pf}{r}),"Unchanged accepted alignment","Changed fingerprint"),"Prior nonaccepted"),{z})'
        return z
    def ck(r):
        C,G,H,I,J=[f'{x}{r}' for x in 'CGHIJ']
        alias1=[f'{x[0]}{r}' for x in cur];alias2=[f'{x[0]}{r}' for x in prior]
        return [(anyx(missing(G,H,I,J,*(f'{s[0]}{r}' for s in cur+prior),*(f'{s[2]}{r}' for s in cur+prior)),exact(C,G),*(neg(valid_choice(f'{s[3]}{r}',['ACCEPTED','DECLINED','PENDING'])) for s in prior)),'Held invalid line/decision facts'),(anyx(*(exact(a,b) for seq in [alias1,alias2] for j,a in enumerate(seq) for b in seq[j+1:])),'Held duplicate line alias'),(anyx(neg(exact(f'B{r}',H)),neg(exact(G,I)),neg(exact(f'D{r}',J))),'Held prior scope/revision mismatch')]+observed(r,38,'record')
    states=['Crosswalk classified'];v=lambda r,z:on(r,'AR',states,z)
    labels=['Unchanged accepted alignment','Changed fingerprint','Unmatched current','Prior nonaccepted']
    extra=[(f'Current line {j+1} classification',lambda r,j=j:v(r,cls(r,j)),'t') for j in range(3)]+[(label+' count',lambda r,label=label:v(r,f'COUNTIF(AT{r}:AV{r},"{label}")'),'i') for label in labels]
    ids=['A']+[s[1] for s in cur+prior];evs=['K']+[s[-1] for s in cur+prior]+['AQ'];lit=ids+evs+[s[k] for s in cur+prior for k in [0,2]]+['B','C','D','G','H','I','J','AM','AN','AO']
    def run():return guarded_records('repair-revised-estimate-line-decision-crosswalk','Repair Revised Estimate Line Decision Crosswalk',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['record']),**{26+5*j:options(['ACCEPTED','DECLINED','PENDING']) for j in range(3)},41:options(['record'])},{},['Exactly three distinct current line aliases each with independently identified fingerprint/evidence and three distinct prior line aliases each with independent record ID, fingerprint, prior decision/evidence (order may differ). Explicit distinct prior/current revision and independently observed same group/estimate scope; opaque fingerprints only. Exact alias matches; accepted same fingerprint alignment, accepted changed fingerprint, unmatched, or nonaccepted prior decision distinguished.','Unchanged accepted is alignment only; no current approval, decision, estimate recommendation, repair, warranty, legal advice or transaction.'],extra,ids,evs,lit)
    return derived(run,['Unchanged accepted alignment','Changed fingerprint','Unmatched current','Prior nonaccepted'],[48,49,50,51])
def receipts():
    f=['Record ID','Scenario group','Revision','Order alias','Requirement','Unit alias','Order quantity','Order record ID','Order evidence','Cancellation qty','Cancel record ID','Cancel evidence']
    slots=[tuple(col(12+9*j+k) for k in range(9)) for j in range(2)]
    for j in range(2):f += [f'Receipt {j+1} alias',f'Receipt {j+1} gross qty',f'Receipt {j+1} accepted qty',f'Receipt {j+1} held qty',f'Receipt {j+1} rejected qty',f'Receipt {j+1} evidence',f'Release {j+1} record ID',f'Release {j+1} qty',f'Release {j+1} evidence']
    f+=['Observed group','Observed revision','Observed order alias','Observed unit','Observation evidence']
    def row(i,g,p,order,cancel,recs,st,m=1,calc=('',)*7):
        vals=[]
        for j,(gross,acc,held,rej,rel) in enumerate(recs):vals += [p+'REC'+str(j),gross,acc,held,rej,'ER'+p+str(j),p+'REL'+str(j),rel,'EL'+p+str(j)]
        return(i,g,'V1',p,'Required','count',order,p+'ORDER','EO'+p,cancel,p+'CANCEL','EC'+p,*vals,g,'V1',p,'count','OBS'+p,st,m,*calc)
    rows=[row('R1','Group A','O1',20,2,[(8,4,3,1,2),(6,2,3,1,1)],'Receipt closure recorded',calc=(14,4,9,3,2,1,2)),row('R2','Group A','O2',20,2,[(8,4,3,1,4),(6,2,3,1,1)],'Held release exceeds own hold'),row('R3','Group B','O3',20,0,[(8,4,3,1,0),(6,2,3,1,0)],'Receipt closure recorded',calc=(14,6,6,6,2,3,3)),row('R4','Group B','O4',0,0,[(0,0,0,0,0),(0,0,0,0,0)],'Receipt closure recorded',calc=(0,0,0,0,0,0,0)),row('','Group B','O5',20,2,[(8,4,3,1,2),(6,2,3,1,1)],'Held missing record ID'),row('R6','Group C','O6',20,2,[(8,4,2,1,1),(6,2,3,1,1)],'Held receipt partition mismatch'),row('R7','Group C','O7',10,0,[(8,4,3,1,2),(6,2,3,1,1)],'Held order over-recorded')]
    # inputs35 A:AI; AJ gate35 marker AK36, extra AL37..AR43
    def summ(r,k):return '+'.join(f'{s[k]}{r}' for s in slots)
    def ck(r):
        return [(anyx(*(neg(nn(f'{c}{r}')) for c in ['G','J']),*(neg(nn(f'{s[k]}{r}')) for s in slots for k in [1,2,3,4,7])),'Held invalid receipt/order counts')]+observed(r,30,'count')+[(anyx(*(f'{s[1]}{r}<>{s[2]}{r}+{s[3]}{r}+{s[4]}{r}' for s in slots)),'Held receipt partition mismatch'),(anyx(*(f'{s[7]}{r}>{s[3]}{r}' for s in slots)),'Held release exceeds own hold'),(summ(r,1)+f'+J{r}>G{r}','Held order over-recorded')]
    states=['Receipt closure recorded'];v=lambda r,z:on(r,'AJ',states,z)
    ids=['A','H','K']+[s[k] for s in slots for k in [0,6]];evs=['I','L']+[s[k] for s in slots for k in [5,8]]+['AI'];lit=ids+evs+['B','C','D','AE','AF','AG']
    extra=[('Gross receipts total',lambda r:v(r,summ(r,1)),'i'),('Outstanding order count',lambda r:v(r,f'G{r}-({summ(r,1)})-J{r}'),'i'),('Accepted plus released count',lambda r:v(r,f'({summ(r,2)})+({summ(r,7)})'),'i'),('Held remaining total',lambda r:v(r,f'({summ(r,3)})-({summ(r,7)})'),'i'),('Rejected total',lambda r:v(r,summ(r,4)),'i'),('Receipt 1 held remaining',lambda r:v(r,f'{slots[0][3]}{r}-{slots[0][7]}{r}'),'i'),('Receipt 2 held remaining',lambda r:v(r,f'{slots[1][3]}{r}-{slots[1][7]}{r}'),'i')]
    def run():return guarded_records('repair-two-receipt-hold-release-closure','Repair Two Receipt Hold Release Closure',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['count']),6:integer(1000000),9:integer(1000000),**iv([12+9*j+k for j in range(2) for k in [1,2,3,4,7]]),33:options(['count'])},{**{j:'i' for j in [6,9]+[12+9*j+k for j in range(2) for k in [1,2,3,4,7]]}},['One fictional order with independent order/cancellation evidence and exactly two distinct receipt records each gross=accepted+held+rejected. Separate recorded release for each receipt, including zero, release≤own held. Outstanding order=order−gross receipts−cancel; nonnegative.','Accepted plus released, held remaining, rejected and outstanding separate; no pooling receipt release, approval, real repair/procurement, warranty, transaction or device advice.'],extra,ids,evs,lit)
    return derived(run,['Accepted + released','Held remaining','Rejected','Outstanding order'],[39,40,41,38])
def tickets():
    f=['Record ID','Scenario group','Revision','Reservation alias','Requirement','Unit alias','Opening count','Opening record ID','Opening evidence']
    slots=[tuple(col(9+8*j+k) for k in range(8)) for j in range(2)]
    for j in range(2):f += [f'Ticket {j+1} alias',f'Reserved count {j+1}',f'Reserve evidence {j+1}',f'Issue record {j+1} ID',f'Issued count {j+1}',f'Issue evidence {j+1}',f'Release record {j+1} ID',f'Released count {j+1}']
    f+=['Ticket 1 release evidence','Ticket 2 release evidence','Observed group','Observed revision','Observed reservation alias','Observed unit','Observation evidence']
    def row(i,g,p,o,recs,st,m=1,calc=('',)*5):
        vals=[]
        for j,(r,iss,rel) in enumerate(recs):vals += [p+'T'+str(j),r,'ER'+p+str(j),p+'ISS'+str(j),iss,'EI'+p+str(j),p+'REL'+str(j),rel]
        return(i,g,'V1',p,'Required','count',o,p+'OPEN','EO'+p,*vals,'EL'+p+'0','EL'+p+'1',g,'V1',p,'count','OBS'+p,st,m,*calc)
    rows=[row('R1','Group A','T1',20,[(8,3,2),(6,4,1)],'Reservation closure recorded',calc=(13,3,1,4,9)),row('R2','Group A','T2',20,[(8,7,2),(6,0,0)],'Held issue/release exceeds own reserve'),row('R3','Group B','T3',20,[(8,0,8),(6,0,0)],'Reservation closure recorded',calc=(20,0,6,6,14)),row('R4','Group B','T4',0,[(0,0,0),(0,0,0)],'Reservation closure recorded',calc=(0,0,0,0,0)),row('','Group B','T5',20,[(8,3,2),(6,4,1)],'Held missing record ID'),row('R6','Group C','T6',10,[(8,3,2),(6,4,1)],'Held reserve sum exceeds opening'),row('R7','Group C','T7',20,[(8,3,''),(6,4,1)],'Held invalid reservation counts')]
    # inputs32 A:AF; AG gate, AH marker, AI..AM
    def held(r,j):
        s=slots[j];return f'{s[1]}{r}-{s[4]}{r}-{s[7]}{r}'
    def oh(r):return f'G{r}-{slots[0][4]}{r}-{slots[1][4]}{r}'
    def ck(r):
        return [(anyx(neg(nn(f'G{r}')),*(neg(nn(f'{s[k]}{r}')) for s in slots for k in [1,4,7])),'Held invalid reservation counts')]+observed(r,27,'count')+[(f'{slots[0][1]}{r}+{slots[1][1]}{r}>G{r}','Held reserve sum exceeds opening'),(anyx(*(held(r,j)+'<0' for j in range(2))),'Held issue/release exceeds own reserve')]
    states=['Reservation closure recorded'];v=lambda r,z:on(r,'AG',states,z)
    ids=['A','H']+[s[k] for s in slots for k in [0,3,6]];evs=['I']+[s[k] for s in slots for k in [2,5]]+['Z','AA','AF'];lit=ids+evs+['B','C','D','AB','AC','AD']
    extra=[('On-hand after issues',lambda r:v(r,oh(r)),'i'),('Ticket 1 held count',lambda r:v(r,held(r,0)),'i'),('Ticket 2 held count',lambda r:v(r,held(r,1)),'i'),('Total held reservation',lambda r:v(r,f'({held(r,0)})+({held(r,1)})'),'i'),('Unreserved on-hand',lambda r:v(r,f'{oh(r)}-({held(r,0)})-({held(r,1)})'),'i')]
    def run():return guarded_records('repair-two-ticket-reservation-release-closure','Repair Two Ticket Reservation Release Closure',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['count']),6:integer(1000000),**iv([9+8*j+k for j in range(2) for k in [1,4,7]]),30:options(['count'])},{**{j:'i' for j in [6]+[9+8*j+k for j in range(2) for k in [1,4,7]]}},['One fictional opening count, exactly two distinct ticket reserve records. Each separate issue and release record has independent ID/evidence, explicit zero allowed. Sum reserves≤opening and issue+release≤own reserve. Opening−issues = on-hand; held reservations remain after issue/release; unreserved = on-hand−held.','No reallocating between tickets, actual repair parts, compatibility, order, purchase or transaction advice.'],extra,ids,evs,lit)
    return derived(run,['On-hand count','Held count','Unreserved count'],[34,37,38])

def lineage():
    f='Record ID|Scenario group|Revision|Lineage alias|Requirement|Unit alias|Declared original alias|Declared middle alias|Declared final alias|Link 1 record ID|Link 1 predecessor|Link 1 successor|Link 1 evidence|Link 2 record ID|Link 2 predecessor|Link 2 successor|Link 2 evidence|Terminal observation ID|Observed terminal alias|Terminal evidence|Observed group|Observed revision|Observed lineage alias|Observed unit|Observation evidence'.split('|')
    def row(i,g,p,links,end,st,m=1,alias3=None,rev='V1',calc=('',)*4):
        a=p+'OLD';b=p+'MID';c=alias3 or p+'NEW'
        return(i,g,'V1',p,'Required','record',a,b,c,p+'L1',links[0],links[1],'E1'+p,p+'L2',links[2],links[3],'E2'+p,p+'TERM',end,'TERM'+p,g,rev,p,'record','OBS'+p,st,m,*calc)
    def good(p):return (p+'OLD',p+'MID',p+'MID',p+'NEW')
    rows=[row('R1','Group A','L1',good('L1'),'L1NEW','Lineage matched',calc=(1,1,1,2)),row('R2','Group A','L2',('L2OLD','L2MID','L2OLD','L2NEW'),'L2NEW','Held lineage link mismatch',calc=(1,0,1,1)),row('R3','Group B','L3',good('L3'),'L3MID','Held terminal mismatch',calc=(1,1,0,2)),row('R4','Group B','L4',good('L4'),'L4NEW','Lineage matched',calc=(1,1,1,2)),row('','Group B','L5',good('L5'),'L5NEW','Held missing record ID'),row('R6','Group C','L6',good('L6'),'L6NEW','Held reused declared alias',alias3='L6OLD'),row('R7','Group C','L7',good('L7'),'L7NEW','Held observed scope/version/unit mismatch',rev='V0')]
    l1=lambda r:allx(exact(f'G{r}',f'K{r}'),exact(f'H{r}',f'L{r}'))
    l2=lambda r:allx(exact(f'H{r}',f'O{r}'),exact(f'I{r}',f'P{r}'))
    term=lambda r:exact(f'I{r}',f'S{r}')
    def ck(r):
        G,H,I,K,L,O,P,S=[f'{x}{r}' for x in 'GHIKLOPS']
        return [(missing(G,H,I,K,L,O,P,S),'Held missing alias facts'),(anyx(exact(G,H),exact(G,I),exact(H,I)),'Held reused declared alias')]+observed(r,20,'record')+[(anyx(neg(l1(r)),neg(l2(r))),'Held lineage link mismatch'),(neg(term(r)),'Held terminal mismatch')]
    states=['Lineage matched','Held lineage link mismatch','Held terminal mismatch'];v=lambda r,z:on(r,'Z',states,z)
    extra=[('Link 1 exact alignment flag',lambda r:v(r,f'IF({l1(r)},1,0)'),'i'),('Link 2 exact alignment flag',lambda r:v(r,f'IF({l2(r)},1,0)'),'i'),('Terminal alias alignment flag',lambda r:v(r,f'IF({term(r)},1,0)'),'i'),('Aligned link count',lambda r:v(r,f'AB{r}+AC{r}'),'i')]
    ids=['A','J','N','R'];evs=['M','Q','T','Y'];lit=ids+evs+['B','C','D','G','H','I','K','L','O','P','S','U','V','W']
    def run():return guarded_records('repair-replacement-serial-alias-lineage-audit','Repair Replacement Serial Alias Lineage Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['record']),23:options(['record'])},{},['Exactly three distinct fictional aliases (not actual serials), two separately identified/evidenced predecessor→successor records. Link1 declared original→middle and link2 middle→final, independently observed terminal alias with separate ID/evidence and exact common scope/revision.','Link/terminal mismatch diagnostics are metadata alignment only, no repair action, compatibility, device identity, warranty or legal advice.'],extra,ids,evs,lit)
    # Derived chart uses matched flags across comparable cases
    return derived(run,['Link 1 alignment','Link 2 alignment','Terminal alignment'],[27,28,29])
def waits():
    f='Record ID|Scenario group|Revision|Clock alias|Requirement|Unit alias|Elapsed horizon minutes|Clock record ID|Clock evidence|Approval wait ID|Approval start|Approval end exclusive|Approval evidence|Parts wait ID|Parts start|Parts end exclusive|Parts evidence|Observed group|Observed revision|Observed clock alias|Observed unit|Observation evidence'.split('|')
    def row(i,g,p,h,a,b,c,d,st,m=1,id2=None,rev='V1',calc=('',)*6):return(i,g,'V1',p,'Required','minute',h,p+'CLOCK','EC'+p,p+'A',a,b,'EA'+p,id2 or p+'B',c,d,'EB'+p,g,rev,p,'minute','OBS'+p,st,m,*calc)
    rows=[row('R1','Group A','W1',100,10,60,40,80,'Exclusive clock recorded',calc=(30,20,20,30,70,100)),row('R2','Group A','W2',100,10,40,40,80,'Exclusive clock recorded',calc=(30,40,0,30,70,100)),row('R3','Group B','W3',100,20,20,20,20,'Exclusive clock recorded',calc=(0,0,0,100,0,100)),row('R4','Group B','W4',100,0,100,20,80,'Exclusive clock recorded',calc=(40,0,60,0,100,100)),row('','Group B','W5',100,10,60,40,80,'Held missing record ID'),row('R6','Group C','W6',100,10,110,40,80,'Held invalid interval bounds'),row('R7','Group C','W7',100,10,60,40,80,'Held repeated record identity',id2='W7A'),row('R8','Group C','W8',100,10,60,40,80,'Held observed scope/version/unit mismatch',rev='V0')]
    ov=lambda r:f'MAX(0,MIN(L{r},P{r})-MAX(K{r},O{r}))';a=lambda r:f'L{r}-K{r}-({ov(r)})';b=lambda r:f'P{r}-O{r}-({ov(r)})';union=lambda r:f'L{r}-K{r}+P{r}-O{r}-({ov(r)})';neither=lambda r:f'G{r}-({union(r)})'
    def ck(r):
        G,K,L,O,P=[f'{x}{r}' for x in 'GKLOP']
        return [(anyx(neg(pp(G)),*(neg(nn(c)) for c in [K,L,O,P]),K+'>'+L,O+'>'+P,L+'>'+G,P+'>'+G),'Held invalid interval bounds')]+observed(r,17,'minute')
    states=['Exclusive clock recorded'];v=lambda r,z:on(r,'W',states,z)
    ids=['A','H','J','N'];evs=['I','M','Q','V'];lit=ids+evs+['B','C','D','R','S','T']
    extra=[(label,lambda r,fn=fn:v(r,fn(r)),'i') for label,fn in [('Approval-only minutes',a),('Parts-only minutes',b),('Both wait minutes',ov),('Neither reason minutes',neither),('Union wait minutes',union),('Full partition minutes',lambda r:f'{a(r)}+{b(r)}+{ov(r)}+{neither(r)}')]]
    def run():return guarded_records('repair-two-wait-reason-exclusive-clock-audit','Repair Two Wait Reason Exclusive Clock Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['minute']),**iv([6,10,11,14,15]),20:options(['minute'])},{**{j:'i' for j in [6,10,11,14,15]}},['Fictional positive elapsed horizon 0..H minutes, independent clock and two distinct separately identified/evidenced half-open approval/parts wait intervals within horizon; zero lengths valid. Intersection both, each exclusive=own length−intersection, union=sum−intersection, neither=H−union. Full exclusive partition totals horizon.','No actual repair timing, diagnostic, approval, warranty or device actions.'],extra,ids,evs,lit)
    return derived(run,['Approval-only min','Parts-only min','Both min','Neither min'],[24,25,26,27])
FUNCS=[accessories,crosswalk,receipts,tickets,lineage,waits]
REFS=['https://www.etsy.com/listing/4597186029/','https://www.notion.com/templates/repair-tracker','https://payhip.com/b/ITCUo','https://www.vertex42.com/ExcelTemplates/inventory-control-template.html','https://www.notion.com/templates/repair-tracker','https://www.etsy.com/listing/4597186029/']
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
