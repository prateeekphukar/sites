#!/usr/bin/env python3
"""Six original fictional order-return arithmetic workbook templates by Peedeefff; requires XlsxWriter."""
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
        if 'slack' in headers[j].lower():
            tracker.conditional_format(START-1,j,END-1,j,{'type':'cell','criteria':'<','value':0,'format':attention})
        if types.get(j)=='p':
            tracker.conditional_format(START-1,j,END-1,j,{'type':'data_bar','bar_color':'#29B5AA'})
        elif types.get(j,'t')=='t':
            for word in (('Graph complete','Guide reachable','Edge valid') if slug=='digital-package-start-node-reachability-audit' else ('Allocation matched','Origin caps matched','Linked net matched','Cohort matched','Recovery arithmetic matched','Input valid')):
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
def on(r,st,states,x):return f'IF({valid_choice(f"{st}{r}",states)},{x},"")'
def distinct(cs):return allx(*(neg(exact(a,b)) for i,a in enumerate(cs) for b in cs[i+1:]))
def discount():
    f=['Record ID','Scenario group','Revision','Order alias','Requirement','Order discount minor units','Order evidence']
    slots=[tuple(col(7+5*j+k) for k in range(5)) for j in range(3)]
    for j in range(3):f += [f'Line {j+1} alias',f'Line {j+1} gross minor units',f'Line {j+1} priority',f'Line {j+1} claimed discount',f'Line {j+1} evidence']
    def row(i,g,p,D,items,st,m=1,calc=('',)*14):
        vals=[]
        for j,(gross,priority,claim) in enumerate(items):vals += [p+'L'+str(j),gross,priority,claim,'E'+p+str(j)]
        return(i,g,'V1',p,'Required',D,'ORDER'+p,*vals,st,m,*calc)
    # gross total, baseline floors 1..3, remainder numerators 1..3, leftover count, exact allocations 1..3, net per line.
    rows=[row('R1','Group A','O1',2,[(100,1,1),(100,2,1),(100,3,0)],'Allocation matched',calc=(300,0,0,0,200,200,200,2,1,1,0,99,99,100)),row('R2','Group A','O2',2,[(100,1,0),(100,2,1),(100,3,1)],'Held claimed allocation mismatch',calc=(300,0,0,0,200,200,200,2,1,1,0,99,99,100)),row('R3','Group B','O3',7,[(100,1,1),(200,2,2),(300,3,4)],'Allocation matched',calc=(600,1,2,3,100,200,300,1,1,2,4,99,198,296)),row('R4','Group B','O4',0,[(0,1,0),(50,2,0),(50,3,0)],'Allocation matched',calc=(100,0,0,0,0,0,0,0,0,0,0,0,50,50)),row('','Group B','O5',2,[(100,1,1),(100,2,1),(100,3,0)],'Held missing record ID'),row('R6','Group C','O6',2,[(100,1,1),(100,1,1),(100,3,0)],'Held duplicate priority'),row('R7','Group C','O7',1,[(0,1,0),(0,2,0),(0,3,0)],'Held invalid gross/discount'),row('R8','Group C','O8',3,[(0,1,0),(1,2,1),(1,3,1)],'Held invalid gross/discount')]
    total=lambda r:'SUM('+','.join(f'{x[1]}{r}' for x in slots)+')'
    def fl(r,j):return f'QUOTIENT(F{r}*{slots[j][1]}{r},{total(r)})'
    def rem(r,j):return f'MOD(F{r}*{slots[j][1]}{r},{total(r)})'
    def left(r):return f'F{r}-('+ '+'.join(fl(r,j) for j in range(3))+')'
    def rank(r,j):
        terms=[]
        for k in range(3):
            if j==k:continue
            terms.append(f'IF(OR({rem(r,k)}>{rem(r,j)},AND({rem(r,k)}={rem(r,j)},{slots[k][2]}{r}<{slots[j][2]}{r})),1,0)')
        return '1+'+'+'.join(terms)
    def alloc(r,j):return f'{fl(r,j)}+IF({rank(r,j)}<={left(r)},1,0)'
    def ck(r):
        return [(anyx(blank(f'G{r}'),neg(nn(f'F{r}','3000000')),*(neg(nn(f'{s[1]}{r}')) for s in slots),total(r)+'=0',f'F{r}>'+total(r)),'Held invalid gross/discount'),(anyx(*(missing(f'{s[0]}{r}',f'{s[4]}{r}') for s in slots),*(neg(positiveint(f'{s[2]}{r}','3')) for s in slots),*(neg(nn(f'{s[3]}{r}','3000000')) for s in slots)),'Held invalid line facts'),(neg(distinct([f'{s[0]}{r}' for s in slots])),'Held duplicate line alias'),(anyx(*(f'{slots[j][2]}{r}={slots[k][2]}{r}' for j in range(3) for k in range(j+1,3))),'Held duplicate priority'),(anyx(*(refs_unique(f'{s[4]}{r}',[x[4] for x in slots])+'>1' for s in slots),countid('G',f'G{r}')+'>1'),'Held repeated evidence'),(anyx(*(alloc(r,j)+f'<>{s[3]}{r}' for j,s in enumerate(slots))),'Held claimed allocation mismatch')]
    states=['Allocation matched','Held claimed allocation mismatch'];v=lambda r,x:on(r,'W',states,x)
    extra=[('Gross total minor units',lambda r:v(r,total(r)),'i')]+[(f'Line {j+1} floor allocation',lambda r,j=j:v(r,fl(r,j)),'i') for j in range(3)]+[(f'Line {j+1} remainder numerator',lambda r,j=j:v(r,rem(r,j)),'i') for j in range(3)]+[('Leftover minor units',lambda r:v(r,left(r)),'i')]+[(f'Line {j+1} final allocated discount',lambda r,j=j:v(r,alloc(r,j)),'i') for j in range(3)]+[(f'Line {j+1} net minor units',lambda r,j=j:v(r,f'{slots[j][1]}{r}-({alloc(r,j)})'),'i') for j in range(3)]
    def run():return simple('return-order-discount-largest-remainder-audit','Return Order Discount Largest Remainder Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:integer(3000000),**{8+5*j:integer(1000000) for j in range(3)},**{9+5*j:integer(3) for j in range(3)},**{10+5*j:integer(3000000) for j in range(3)}},{5:'i',**{7+5*j+k:'i' for j in range(3) for k in [1,2,3]}},['Exactly three distinct fictional lines, gross 0–1e6 each, sum positive, disclosed integer discount 0..sum. Distinct priority permutation 1–3 (lower wins tie). Floor D×gross/sum via integer quotient, remainder numerator via mod; distribute leftover one unit by descending remainder, ascending priority. Compare each independent claimed line allocation.','Per-line net gross minus allocated; no actual prices, discounts, refunds, money movement, tax or accounting advice.'],extra)
    return derived(run,['Line 1 allocation','Line 2 allocation','Line 3 allocation'],[32,33,34])
def cumulative():
    f='Record ID|Scenario group|Revision|Order line alias|Requirement|Original net minor units|Original quantity|Original evidence|First event alias|First sequence|First quantity|First claimed units|First evidence|Second event alias|Second sequence|Second quantity|Second claimed units|Second evidence'.split('|')
    def row(i,g,p,n,q,q1,q2,c1,c2,st,m=1,seq2=2,calc=('',)*6):
        return(i,g,'V1',p,'Required',n,q,'BASE'+p,p+'E1',1,q1,c1,'E1'+p,p+'E2',seq2,q2,c2,'E2'+p,st,m,*calc)
    rows=[row('R1','Group A','O1',100,3,1,2,33,67,'Allocation matched',calc=(33,100,67,100,0,0)),row('R2','Group A','O2',100,3,1,2,33,66,'Held claimed allocation mismatch',calc=(33,100,67,100,0,0)),row('R3','Group B','O3',100,3,1,1,33,33,'Allocation matched',calc=(33,66,33,66,34,1)),row('R4','Group B','O4',0,3,0,0,0,0,'Allocation matched',calc=(0,0,0,0,0,3)),row('','Group B','O5',100,3,1,2,33,67,'Held missing record ID'),row('R6','Group C','O6',100,3,2,2,66,34,'Held invalid quantity/chronology'),row('R7','Group C','O7',100,3,1,2,33,67,'Held invalid quantity/chronology',seq2=1)]
    first=lambda r:f'QUOTIENT(F{r}*K{r},G{r})';cum=lambda r:f'QUOTIENT(F{r}*(K{r}+P{r}),G{r})';second=lambda r:f'{cum(r)}-{first(r)}'
    def ck(r):
        F,G,H,I,J,K,L,M,N,O,P,Q,R=[f'{x}{r}' for x in 'FGHIJKLMNOPQR']
        return [(anyx(neg(nn(F)),neg(positiveint(G,'1000')),missing(H,I,M,N,R),exact(I,N)),'Held invalid original/event facts'),(anyx(neg(positiveint(J,'1000000')),neg(positiveint(O,'1000000')),J+'>='+O,neg(nn(K,'1000')),neg(nn(P,'1000')),K+'+'+P+'>'+G),'Held invalid quantity/chronology'),(anyx(neg(nn(L)),neg(nn(Q))),'Held invalid recorded allocation'),(anyx(*(refs_unique(x,cols)+'>1' for x,cols in [(I,['I','N']),(N,['I','N']),(M,['M','R']),(R,['M','R'])]),countid('H',H)+'>1'),'Held repeated event/evidence'),(anyx(first(r)+'<>'+L,second(r)+'<>'+Q),'Held claimed allocation mismatch')]
    states=['Allocation matched','Held claimed allocation mismatch'];v=lambda r,x:on(r,'S',states,x)
    def run():return simple('return-partial-quantity-cumulative-minor-unit-allocation','Return Partial Quantity Cumulative Minor Unit Allocation',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:integer(1000000),6:integer(1000),9:integer(1000000),10:integer(1000),11:integer(1000000),14:integer(1000000),15:integer(1000),16:integer(1000000)},{**{j:'i' for j in [5,6,9,10,11,14,15,16]}},['Fictional original net minor units N and quantity Q, two distinct chronological event records with positive increasing sequence, explicit nonnegative quantities and separate claims/evidence. Sum quantity ≤ Q. Exact cumulative floor formula: first floor(N×q1/Q), second floor(N×(q1+q2)/Q) − first.','Residual original units and quantity separate; no actual return eligibility, refunds or accounting advice.'],[('First calculated units',lambda r:v(r,first(r)),'i'),('Cumulative allocated units',lambda r:v(r,cum(r)),'i'),('Second calculated units',lambda r:v(r,second(r)),'i'),('Total allocated units',lambda r:v(r,f'U{r}+W{r}'),'i'),('Remaining original units',lambda r:v(r,f'F{r}-V{r}'),'i'),('Remaining quantity',lambda r:v(r,f'G{r}-K{r}-P{r}'),'i')])
    return derived(run,['First allocated units','Second allocated units','Remaining original units'],[20,22,24])
def tender():
    f='Record ID|Scenario group|Revision|Order alias|Requirement|Tender A alias|A captured minor units|A prior settled units|A later recorded units|Tender A evidence|Tender B alias|B captured minor units|B prior settled units|B later recorded units|Tender B evidence|Scope evidence'.split('|')
    def row(i,g,p,a,b,c,d,e,f,st,m=1,calc=('',)*8):
        return(i,g,'V1',p,'Required','Tender A',a,b,c,'EA'+p,'Tender B',d,e,f,'EB'+p,'S'+p,st,m,*calc)
    rows=[row('R1','Group A','O1',60,50,20,40,0,10,'Held origin cap excess',calc=(10,40,10,0,50,30,1,0)),row('R2','Group A','O2',60,50,10,40,0,20,'Origin caps matched',calc=(10,40,0,0,50,30,1,1)),row('R3','Group B','O3',0,0,0,0,0,0,'Origin caps matched',calc=(0,0,0,0,0,0,1,1)),row('R4','Group B','O4',60,50,20,40,0,45,'Held origin cap excess',calc=(10,40,10,5,50,65,0,0)),row('','Group B','O5',60,50,10,40,0,20,'Held missing record ID'),row('R6','Group C','O6',60,70,0,40,0,0,'Held invalid tender facts'),row('R7','Group C','O7',60,50,'',40,0,20,'Held invalid tender facts')]
    r1=lambda r:f'G{r}-H{r}';r2=lambda r:f'L{r}-M{r}';e1=lambda r:f'MAX(0,I{r}-({r1(r)}))';e2=lambda r:f'MAX(0,N{r}-({r2(r)}))'
    def ck(r):
        F,G,H,I,J,K,L,M,N,O,P=[f'{x}{r}' for x in 'FGHIJKLMNOP']
        return [(anyx(missing(F,J,K,O,P),exact(F,K),*(neg(nn(x)) for x in [G,H,I,L,M,N]),H+'>'+G,M+'>'+L),'Held invalid tender facts'),(anyx(refs_unique(J,['J','O','P'])+'>1',refs_unique(O,['J','O','P'])+'>1',refs_unique(P,['J','O','P'])+'>1'),'Held repeated evidence'),(anyx(e1(r)+'>0',e2(r)+'>0'),'Held origin cap excess')]
    states=['Origin caps matched','Held origin cap excess'];v=lambda r,x:on(r,'Q',states,x)
    def run():return simple('return-split-tender-origin-cap-audit','Return Split Tender Origin Cap Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**{j:integer(1000000) for j in [6,7,8,11,12,13]}},{**{j:'i' for j in [6,7,8,11,12,13]}},['Exactly two distinct fictional origin aliases, captured, prior settled and later recorded nonnegative integer minor units, prior ≤ capture per alias. Separate evidence. Remaining per origin and positive excess individually. Compare pooled totals only as diagnostic; no reallocating between origins.','No method advice, actual authorization, customer, payments, refunds, eligibility, tax or accounting guidance.'],[('A remaining units',lambda r:v(r,r1(r)),'i'),('B remaining units',lambda r:v(r,r2(r)),'i'),('A excess units',lambda r:v(r,e1(r)),'i'),('B excess units',lambda r:v(r,e2(r)),'i'),('Pooled remaining units',lambda r:v(r,f'({r1(r)})+({r2(r)})'),'i'),('Pooled later recorded units',lambda r:v(r,f'I{r}+N{r}'),'i'),('Pooled comparison passes flag',lambda r:v(r,f'IF(I{r}+N{r}<=W{r},1,0)'),'i'),('Both origin caps pass flag',lambda r:v(r,f'IF(U{r}+V{r}=0,1,0)'),'i')])
    return derived(run,['Pooled remaining units','Pooled later units','A excess units','B excess units'],[22,23,20,21])

def ledger():
    f='Record ID|Scenario group|Revision|Ledger alias|Requirement|Fictional unit alias|Settled 1 alias|Settled 1 scope|Settled 1 unit|Settled 1 sequence|Settled 1 units|Settled 1 evidence|Settled 2 alias|Settled 2 scope|Settled 2 unit|Settled 2 sequence|Settled 2 units|Settled 2 evidence|Compensation alias|Compensation linked original|Compensation scope|Compensation unit|Compensation sequence|Compensation units|Compensation evidence|Claim net settled 1|Claim net settled 2|Claim combined net|Claim evidence'.split('|')
    def row(i,g,p,a,b,comp,link,c1,c2,ct,st,m=1,seq=3,obs=None,calc=('',)*4):
        return(i,g,'V1',p,'Required','UNIT','S1'+p,p,'UNIT',1,a,'EA'+p,'S2'+p,p,'UNIT',2,b,'EB'+p,'C'+p,link+p,obs or p,'UNIT',seq,comp,'EC'+p,c1,c2,ct,'REP'+p,st,m,*calc)
    rows=[row('R1','Group A','L1',100,60,40,'S2',100,20,120,'Linked net matched',calc=(100,20,120,40)),row('R2','Group A','L2',100,60,40,'S2',60,60,120,'Held linked claim mismatch',calc=(100,20,120,40)),row('R3','Group B','L3',100,60,100,'S1',0,60,60,'Linked net matched',calc=(0,60,60,100)),row('','Group B','L4',100,60,40,'S2',100,20,120,'Held missing record ID'),row('R5','Group C','L5',100,60,61,'S2',100,0,100,'Held compensation exceeds linked original'),row('R6','Group C','L6',100,60,40,'S2',100,20,120,'Held invalid chronology',seq=2),row('R7','Group C','L7',100,60,40,'UNKNOWN',100,20,120,'Held unknown linked original'),row('R8','Group C','L8',100,60,40,'S2',100,20,120,'Held scope/unit mismatch',obs='Wrong')]
    n1=lambda r:f'K{r}-IF(EXACT(T{r},G{r}),X{r},0)';n2=lambda r:f'Q{r}-IF(EXACT(T{r},M{r}),X{r},0)'
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W,X,Y,Z,AA,AB,AC=[f'{x}{r}' for x in ['B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z','AA','AB','AC']]
        return [(anyx(missing(F,G,H,I,L,M,N,O,R,S,T,U,V,Y,AC),neg(distinct([G,M,S])),neg(positiveint(K,'1000000')),neg(positiveint(Q,'1000000')),neg(positiveint(X,'1000000'))),'Held invalid ledger facts'),(anyx(*(neg(exact(D,x)) for x in [H,N,U]),*(neg(exact(F,x)) for x in [I,O,V])),'Held scope/unit mismatch'),(anyx(*(neg(positiveint(x,'1000000')) for x in [J,P,W]),J+'='+P,W+'<='+J,W+'<='+P),'Held invalid chronology'),(neg(anyx(exact(T,G),exact(T,M))),'Held unknown linked original'),(f'{X}>IF(EXACT({T},{G}),{K},{Q})','Held compensation exceeds linked original'),(anyx(*(refs_unique(x,['G','M','S'])+'>1' for x in [G,M,S]),*(refs_unique(x,['L','R','Y','AC'])+'>1' for x in [L,R,Y,AC])),'Held repeated alias/evidence'),(anyx(neg(nn(Z)),neg(nn(AA)),neg(nn(AB,'2000000'))),'Held invalid claim'),(anyx(n1(r)+'<>'+Z,n2(r)+'<>'+AA,f'{n1(r)}+{n2(r)}<>{AB}'),'Held linked claim mismatch')]
    states=['Linked net matched','Held linked claim mismatch'];v=lambda r,x:on(r,'AD',states,x)
    def run():return simple('return-linked-ledger-compensation-reference-audit','Return Linked Ledger Compensation Reference Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**{j:integer(1000000) for j in [9,10,15,16,22,23,25,26]},27:integer(2000000)},{**{j:'i' for j in [9,10,15,16,22,23,25,26,27]}},['Two distinct settled fictional aliases and one distinct positive compensation record, same explicit scope/unit. Positive original amounts, distinct sequence, compensation sequence strictly later than both, exact linked alias and amount ≤ linked original. Independent net claims for both originals and combined with evidence.','Compensation subtracts only from linked original, never the other. No actual ledger, bank, transfer, transaction, payment, refund, charge or accounting guidance.'],[('Calculated original 1 net units',lambda r:v(r,n1(r)),'i'),('Calculated original 2 net units',lambda r:v(r,n2(r)),'i'),('Calculated combined net units',lambda r:v(r,f'{n1(r)}+{n2(r)}'),'i'),('Linked compensation units',lambda r:v(r,f'X{r}'),'i')])
    return derived(run,['Original 1 net units','Original 2 net units','Linked compensation units'],[31,32,34])
def cohort():
    f=['Record ID','Scenario group','Revision','Cohort alias','Requirement','Sale cohort start day','Sale cohort end exclusive','Observation cutoff inclusive','Complete inventory evidence']
    slots=[tuple(col(9+7*j+k) for k in range(7)) for j in range(3)]
    for j in range(3):f += [f'Order {j+1} alias',f'Order {j+1} sale day',f'Order {j+1} sold qty',f'Order {j+1} sale evidence',f'Order {j+1} return day',f'Order {j+1} returned qty',f'Order {j+1} return evidence']
    f += ['Claimed cohort sold qty','Claimed cohort returned qty','Claimed rate whole bps','Claim evidence']
    def row(i,g,p,items,claimd,claimn,claimr,st,m=1,start=0,end=10,cut=30,calc=('',)*5):
        vals=[]
        for j,(day,qty,rd,rq) in enumerate(items):vals += [p+'O'+str(j),day,qty,'S'+p+str(j),rd,rq,'R'+p+str(j)]
        return(i,g,'V1',p,'Required',start,end,cut,'INV'+p,*vals,claimd,claimn,claimr,'REP'+p,st,m,*calc)
    sample=[(5,5,25,2),(12,7,20,3),(8,3,40,1)]
    rows=[row('R1','Group A','C1',sample,8,2,2500,'Cohort matched',calc=(8,2,3,1,2500)),row('R2','Group A','C2',sample,8,5,6250,'Held cohort claim mismatch',calc=(8,2,3,1,2500)),row('R3','Group B','C3',[(5,0,5,0),(12,7,20,3),(3,0,40,0)],0,0,'','Cohort matched',calc=(0,0,3,0,'')),row('R4','Group B','C4',sample,8,3,3750,'Cohort matched',cut=40,calc=(8,3,3,0,3750)),row('','Group B','C5',sample,8,2,2500,'Held missing record ID'),row('R6','Group C','C6',[(5,5,4,2),(12,7,20,3),(3,3,40,1)],8,2,2500,'Held invalid order/return facts'),row('R7','Group C','C7',[(5,5,25,6),(12,7,20,3),(3,3,40,1)],8,2,2500,'Held invalid order/return facts'),row('R8','Group C','C8',sample,8,2,2500,'Held invalid cohort/cutoff',cut=9)]
    inside=lambda r,s:allx(f'{s[1]}{r}>=F{r}',f'{s[1]}{r}<G{r}')
    def denom(r):return '+'.join(f'IF({inside(r,s)},{s[2]}{r},0)' for s in slots)
    def num(r):return '+'.join(f'IF(AND({inside(r,s)},{s[4]}{r}<=H{r}),{s[5]}{r},0)' for s in slots)
    def outside(r):return '+'.join(f'IF(NOT({inside(r,s)}),{s[5]}{r},0)' for s in slots)
    def late(r):return '+'.join(f'IF(AND({inside(r,s)},{s[4]}{r}>H{r}),{s[5]}{r},0)' for s in slots)
    def rate(r):return f'IF(({denom(r)})=0,"",QUOTIENT(10000*({num(r)}),{denom(r)}))'
    def cross_count(key,cols):return '+'.join(f'SUMPRODUCT(--({rng(c)}={key}))' for c in cols)
    def ck(r):
        F,G,H,I,AE,AF,AG,AH=[f'{x}{r}' for x in ['F','G','H','I','AE','AF','AG','AH']]
        def bad(s):
            a,b,c,d,e,f,g=[f'{x}{r}' for x in s]
            return anyx(missing(a,d,g),neg(nn(b,'3650')),neg(nn(e,'3650')),e+'<'+b,neg(nn(c,'1000')),neg(nn(f,'1000')),f+'>'+c)
        return [(anyx(*(neg(nn(x,'3650')) for x in [F,G,H]),F+'>='+G,H+'<'+G,missing(I,AH)),'Held invalid cohort/cutoff'),(anyx(*(bad(s) for s in slots)),'Held invalid order/return facts'),(anyx(*(cross_count(f'{s[0]}{r}',[x[0] for x in slots])+'>1' for s in slots),*(cross_count(f'{s[k]}{r}',[x[z] for x in slots for z in [3,6]])+'>1' for s in slots for k in [3,6]),countid('AH',AH)+'>1'),'Held repeated order/evidence'),(anyx(neg(nn(AE,'3000')),neg(nn(AF,'3000')),allx(f'({denom(r)})=0',neg(blank(AG))),allx(f'({denom(r)})>0',neg(nn(AG,'10000')))),'Held invalid cohort claim'),(anyx(denom(r)+'<>'+AE,num(r)+'<>'+AF,allx(f'({denom(r)})>0',rate(r)+'<>'+AG)),'Held cohort claim mismatch')]
    states=['Cohort matched','Held cohort claim mismatch'];v=lambda r,x:on(r,'AI',states,x)
    def run():return simple('return-original-sale-cohort-unit-rate-reconcile','Return Original Sale Cohort Unit Rate Reconcile',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:integer(3650),6:integer(3650),7:integer(3650),**{9+7*j+k:integer(3650 if k in [1,4] else 1000) for j in range(3) for k in [1,2,4,5]},30:integer(3000),31:integer(3000),32:integer(10000)},{5:'i',6:'i',7:'i',**{9+7*j+k:'i' for j in range(3) for k in [1,2,4,5]},30:'i',31:'i',32:'i'},['Exactly three distinct fictional original order records and one explicitly linked return per order (including numeric zero with evidence), sold qty 0–1000 and return qty ≤ sold; integer sale/return day 0–3650 with return≥sale. Original sale cohort [start,end), cutoff inclusive ≥end.','Denominator sold original cohort; numerator original cohort returns through cutoff even outside sale window. All outside-original-cohort return units regardless of cutoff, and original-cohort returns after cutoff separately (disjoint). Zero denominator rate blank, else exact floor bps. Independent claimed denominator/numerator/rate/evidence. No actual customer/return or financial advice.'],[('Cohort original sold qty',lambda r:v(r,denom(r)),'i'),('Cohort returned through cutoff qty',lambda r:v(r,num(r)),'i'),('Outside original cohort return qty',lambda r:v(r,outside(r)),'i'),('Original-cohort after cutoff qty',lambda r:v(r,late(r)),'i'),('Cohort rate whole bps',lambda r:v(r,rate(r)),'i')])
    return derived(run,['Cohort sold units','Cohort through-cutoff returns','Outside original-cohort returns','Cohort after-cutoff returns'],[36,37,38,39])
def cash():
    f='Record ID|Scenario group|Revision|Recovery alias|Requirement|Fictional unit|Observed unit|Refund recorded units|Freight recorded units|Processing recorded units|Received cash fee credit|Noncash recovery units|Independent recovery evidence|Claimed cash cost signed units|Claimed adjusted impact signed units|Claim evidence'.split('|')
    def row(i,g,p,a,b,c,d,e,claim,adj,st,m=1,obs='UNIT',calc=('',)*5):
        return(i,g,'V1',p,'Required','UNIT',obs,a,b,c,d,e,'REC'+p,claim,adj,'REP'+p,st,m,*calc)
    rows=[row('R1','Group A','C1',1000,200,100,50,400,1250,850,'Recovery arithmetic matched',calc=(1300,50,400,1250,850)),row('R2','Group A','C2',1000,200,100,50,400,850,850,'Held cash/adjusted claim mismatch',calc=(1300,50,400,1250,850)),row('R3','Group B','C3',0,0,0,50,100,-50,-150,'Recovery arithmetic matched',calc=(0,50,100,-50,-150)),row('R4','Group B','C4',0,0,0,0,0,0,0,'Recovery arithmetic matched',calc=(0,0,0,0,0)),row('','Group B','C5',1000,200,100,50,400,1250,850,'Held missing record ID'),row('R6','Group C','C6',1000,200,100,50,400,1250,850,'Held unit mismatch',obs='OTHER'),row('R7','Group C','C7',1000,200,100,50,'',1250,850,'Held invalid recovery facts')]
    gross=lambda r:f'SUM(H{r}:J{r})';cashcost=lambda r:f'{gross(r)}-K{r}';adj=lambda r:f'{cashcost(r)}-L{r}'
    def ck(r):
        F,G,H,I,J,K,L,M,N,O,P=[f'{x}{r}' for x in 'FGHIJKLMNOP']
        return [(anyx(missing(F,G,M,P),*(neg(nn(x)) for x in [H,I,J,K,L]),neg(valid_num(N,'-1000000','3000000',True)),neg(valid_num(O,'-2000000','3000000',True))),'Held invalid recovery facts'),(neg(exact(F,G)),'Held unit mismatch'),(anyx(refs_unique(M,['M','P'])+'>1',refs_unique(P,['M','P'])+'>1'),'Held repeated evidence'),(anyx(cashcost(r)+'<>'+N,adj(r)+'<>'+O),'Held cash/adjusted claim mismatch')]
    states=['Recovery arithmetic matched','Held cash/adjusted claim mismatch'];v=lambda r,x:on(r,'Q',states,x)
    def run():return simple('return-cash-versus-noncash-recovery-reconcile','Return Cash Versus Noncash Recovery Reconcile',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**{j:integer(1000000) for j in [7,8,9,10,11]},13:{'validate':'integer','criteria':'between','minimum':-1000000,'maximum':3000000},14:{'validate':'integer','criteria':'between','minimum':-2000000,'maximum':3000000}},{**{j:'i' for j in [7,8,9,10,11]},13:'a',14:'a'},['Same explicit fictional unit. Nonnegative integer independent refund/freight/processing/received cash fee credit/noncash recovery components. Signed cash cost = refund + freight + processing − received cash credit. Signed adjusted impact = cash cost − noncash recovery. Compare both independently claimed signed amounts.','Chart shows nonnegative component quantities only; signed outputs preserved (can be negative) without claiming cash recovery from noncash. No actual refunds, payment, inventory valuation, tax or accounting advice.'],[('Gross recorded cash outflow units',lambda r:v(r,gross(r)),'i'),('Comparable received cash credit units',lambda r:v(r,f'K{r}'),'i'),('Comparable noncash recovery units',lambda r:v(r,f'L{r}'),'i'),('Signed cash cost units',lambda r:v(r,cashcost(r)),'a'),('Signed adjusted impact units',lambda r:v(r,adj(r)),'a')])
    return derived(run,['Gross cash outflow','Received cash credit','Noncash recovery'],[18,19,20])
FUNCS=[discount,cumulative,tender,ledger,cohort,cash]
REFS=['https://www.etsy.com/listing/1783472296/refund-return-tracker-template-refund','https://woocommerce.com/document/woocommerce-refunds/','https://www.etsy.com/listing/4570606867/return-refund-tracker-spreadsheet-excel','https://payhip.com/b/WRZP7','https://woocommerce.com/document/role-based-analytics-for-woocommerce/understanding-sales-reports-by-user-role/understand-sales-metrics-and-report-totals/','https://www.notion.com/templates/e-commerce-returns-refund-resolution-tracker']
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
