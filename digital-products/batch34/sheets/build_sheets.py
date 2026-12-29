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
        if 'slack' in headers[j].lower() or 'surplus' in headers[j].lower():
            tracker.conditional_format(START-1,j,END-1,j,{'type':'cell','criteria':'<','value':0,'format':attention})
        if types.get(j)=='p':
            tracker.conditional_format(START-1,j,END-1,j,{'type':'data_bar','bar_color':'#29B5AA'})
        elif types.get(j,'t')=='t':
            for word in (('Graph complete','Guide reachable','Edge valid') if slug=='digital-package-start-node-reachability-audit' else ('Parity matched','Counts matched','Tier claims matched','Panel axes matched','Closed loop matched','Bundle yield matched','Input valid')):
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






def nat(c,hi='1000000'):return nonnegative(c,hi)
def pos(c,hi='1000000'):return positiveint(c,hi)
def on(r,st,states,x):return f'IF({valid_choice(f"{st}{r}",states)},{x},"")'
def observed(r,start):
    i=start;B,C,D=[f'{x}{r}' for x in 'BCD'];X,Y,Z,EV=[f'{col(i+k)}{r}' for k in range(4)]
    return [(missing(X,Y,Z,EV),'Held missing observation evidence'),(anyx(neg(exact(B,X)),neg(exact(C,Y)),neg(exact(D,Z))),'Held observed scope/version mismatch'),(countid(col(i+3),EV)+'>1','Held repeated observation evidence')]
def baseval(j,hi=1000000):return {k:integer(hi) for k in j}
def checker():
    f='Record ID|Scenario group|Revision|Grid alias|Requirement|Rows|Columns|First block class|Claim A count|Claim B count|Observed group|Observed revision|Observed grid|Observation evidence'.split('|')
    def row(i,g,p,rr,c,first,a,b,st,m=1,rev='V1',calc=('',)*5):return(i,g,'V1',p,'Required',rr,c,first,a,b,g,rev,p,'E'+p,st,m,*calc)
    rows=[row('R1','Group A','G1',3,5,'B',7,8,'Parity matched',calc=(15,8,7,7,8)),row('R2','Group A','G2',3,5,'B',8,7,'Held class count mismatch',calc=(15,8,7,7,8)),row('R3','Group B','G3',4,4,'A',8,8,'Parity matched',calc=(16,8,8,8,8)),row('R4','Group B','G4',1,1,'B',0,1,'Parity matched',calc=(1,1,0,0,1)),row('','Group B','G5',3,5,'B',7,8,'Held missing record ID'),row('R6','Group C','G6',0,5,'B',0,0,'Held invalid grid/claims'),row('R7','Group C','G7',3,5,'A',8,7,'Held observed scope/version mismatch',rev='V0'),row('R8','Group C','G8',3,5,'A',8,7,'Parity matched',calc=(15,8,7,8,7))]
    n=lambda r:f'F{r}*G{r}';high=lambda r:f'QUOTIENT({n(r)}+1,2)';low=lambda r:f'QUOTIENT({n(r)},2)'
    aa=lambda r:f'IF(H{r}="A",{high(r)},{low(r)})';bb=lambda r:f'IF(H{r}="B",{high(r)},{low(r)})'
    def ck(r):
        F,G,H,I,J=[f'{x}{r}' for x in 'FGHIJ']
        return [(anyx(neg(pos(F,'100')),neg(pos(G,'100')),neg(valid_choice(H,['A','B'])),neg(nat(I,'10000')),neg(nat(J,'10000'))),'Held invalid grid/claims')]+observed(r,10)+[(anyx(aa(r)+'<>'+I,bb(r)+'<>'+J),'Held class count mismatch')]
    states=['Parity matched','Held class count mismatch'];v=lambda r,x:on(r,'O',states,x)
    def run():return simple('quilt-block-grid-checkerboard-parity-audit','Quilt Block Grid Checkerboard Parity Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:integer(100),6:integer(100),7:options(['A','B']),8:integer(10000),9:integer(10000)},{5:'i',6:'i',8:'i',9:'i'},['Fictional alternating checkerboard, integer rows/columns 1–100 and explicit upper-left class A/B. Total R×C; starting class ceil(total/2), other floor(total/2); independently observed exact grid/version and separate claimed counts. Same total but swapped counts held.','Arithmetic only; no actual pattern, artwork, block cutting or purchase advice.'],[('Total cells',lambda r:v(r,n(r)),'i'),('Ceiling half',lambda r:v(r,high(r)),'i'),('Floor half',lambda r:v(r,low(r)),'i'),('Calculated class A count',lambda r:v(r,aa(r)),'i'),('Calculated class B count',lambda r:v(r,bb(r)),'i')])
    return derived(run,['Calculated A cells','Calculated B cells'],[19,20])
def sashing():
    f='Record ID|Scenario group|Revision|Grid alias|Requirement|Rows|Columns|Claim horizontal segments|Claim vertical segments|Claim interior cornerstones|Observed group|Observed revision|Observed grid|Observation evidence'.split('|')
    def row(i,g,p,rr,c,h,vv,k,st,m=1,rev='V1',calc=('',)*4):return(i,g,'V1',p,'Required',rr,c,h,vv,k,g,rev,p,'E'+p,st,m,*calc)
    rows=[row('R1','Group A','G1',3,4,8,9,6,'Counts matched',calc=(8,9,6,17)),row('R2','Group A','G2',3,4,9,8,6,'Held segment/corner mismatch',calc=(8,9,6,17)),row('R3','Group B','G3',1,4,0,3,0,'Counts matched',calc=(0,3,0,3)),row('R4','Group B','G4',3,1,2,0,0,'Counts matched',calc=(2,0,0,2)),row('','Group B','G5',3,4,8,9,6,'Held missing record ID'),row('R6','Group C','G6',1,1,0,0,0,'Counts matched',calc=(0,0,0,0)),row('R7','Group C','G7',0,4,0,0,0,'Held invalid grid/claims'),row('R8','Group C','G8',3,4,8,9,6,'Held observed scope/version mismatch',rev='V0')]
    hh=lambda r:f'(F{r}-1)*G{r}';vv=lambda r:f'F{r}*(G{r}-1)';kk=lambda r:f'(F{r}-1)*(G{r}-1)'
    def ck(r):
        F,G,H,I,J=[f'{x}{r}' for x in 'FGHIJ']
        return [(anyx(neg(pos(F,'100')),neg(pos(G,'100')),*(neg(nat(c,'10000')) for c in [H,I,J])),'Held invalid grid/claims')]+observed(r,10)+[(anyx(hh(r)+'<>'+H,vv(r)+'<>'+I,kk(r)+'<>'+J),'Held segment/corner mismatch')]
    states=['Counts matched','Held segment/corner mismatch'];v=lambda r,x:on(r,'O',states,x)
    def run():return simple('quilt-sashing-segment-cornerstone-count-audit','Quilt Sashing Segment Cornerstone Count Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:integer(100),6:integer(100),**baseval([7,8,9],10000)},{**{j:'i' for j in range(5,10)}},['Fictional R×C grid, whole rows/columns 1–100. Interior only: horizontal (R−1)C, vertical R(C−1), cornerstone (R−1)(C−1). Single row or column yields explicit zeros as appropriate. Independent exact grid/version and observed counts.','Outer edge excluded; not a cutting list, pattern or actual sashing recommendation.'],[('Horizontal segments',lambda r:v(r,hh(r)),'i'),('Vertical segments',lambda r:v(r,vv(r)),'i'),('Interior cornerstones',lambda r:v(r,kk(r)),'i'),('Total interior segments',lambda r:v(r,f'{hh(r)}+{vv(r)}'),'i')])
    return derived(run,['Horizontal segments','Vertical segments','Cornerstones'],[16,17,18])
def borders():
    f='Record ID|Scenario group|Revision|Dimension alias|Requirement|Base width mm|Base height mm|Tier 1 left mm|Tier 1 right mm|Tier 1 top mm|Tier 1 bottom mm|Tier 1 claim width mm|Tier 1 claim height mm|Tier 2 left mm|Tier 2 right mm|Tier 2 top mm|Tier 2 bottom mm|Tier 2 claim width mm|Tier 2 claim height mm|Observed group|Observed revision|Observed dimension alias|Observation evidence'.split('|')
    def row(i,g,p,bw,bh,t1,c1,t2,c2,st,m=1,rev='V1',calc=('',)*8):return(i,g,'V1',p,'Required',bw,bh,*t1,*c1,*t2,*c2,g,rev,p,'E'+p,st,m,*calc)
    t1=(10,20,30,40);t2=(5,15,25,35)
    rows=[row('R1','Group A','D1',1000,800,t1,(1030,870),t2,(1050,930),'Tier claims matched',calc=(1030,870,1050,930,0,0,0,0)),row('R2','Group A','D2',1000,800,t1,(1020,870),t2,(1050,930),'Held tier claim mismatch',calc=(1030,870,1050,930,10,0,0,0)),row('R3','Group B','D3',1000,800,t1,(1030,870),t2,(1050,920),'Held tier claim mismatch',calc=(1030,870,1050,930,0,0,0,10)),row('R4','Group B','D4',100,50,(0,0,0,0),(100,50),(0,0,0,0),(100,50),'Tier claims matched',calc=(100,50,100,50,0,0,0,0)),row('','Group B','D5',1000,800,t1,(1030,870),t2,(1050,930),'Held missing record ID'),row('R6','Group C','D6',0,800,t1,(1030,870),t2,(1050,930),'Held invalid dimensions/claims'),row('R7','Group C','D7',1000,800,t1,(1030,870),t2,(1050,930),'Held observed scope/version mismatch',rev='V0')]
    w1=lambda r:f'F{r}+H{r}+I{r}';h1=lambda r:f'G{r}+J{r}+K{r}';w2=lambda r:f'{w1(r)}+N{r}+O{r}';h2=lambda r:f'{h1(r)}+P{r}+Q{r}'
    def ck(r):
        F,G,H,I,J,K,L,M,N,O,P,Q,R,S=[f'{x}{r}' for x in 'FGHIJKLMNOPQRS']
        return [(anyx(neg(pos(F)),neg(pos(G)),*(neg(nat(c)) for c in [H,I,J,K,N,O,P,Q]),*(neg(pos(c,'5000000')) for c in [L,M,R,S])),'Held invalid dimensions/claims')]+observed(r,19)+[(anyx(w1(r)+'<>'+L,h1(r)+'<>'+M,w2(r)+'<>'+R,h2(r)+'<>'+S),'Held tier claim mismatch')]
    states=['Tier claims matched','Held tier claim mismatch'];v=lambda r,x:on(r,'X',states,x)
    def run():return simple('quilt-sequential-border-dimension-provenance','Quilt Sequential Border Dimension Provenance',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**baseval([5,6,7,8,9,10,13,14,15,16]),**baseval([11,12,17,18],5000000)},{**{j:'i' for j in range(5,19)}},['Fictional base positive integer mm (≤1e6), exactly two ordered tiers, each four independent nonnegative side amounts ≤1e6. Tier1 width/base+left/right, height/base+top/bottom; tier2 starts from calculated tier1 values. Compare independent claimed W/H after both tiers to exact observed scope/revision.','Intermediate claim mismatch held even if final dimensions agree. No actual border construction, patterns, cutting or purchase advice.'],[('Tier 1 calculated width mm',lambda r:v(r,w1(r)),'i'),('Tier 1 calculated height mm',lambda r:v(r,h1(r)),'i'),('Tier 2 calculated width mm',lambda r:v(r,w2(r)),'i'),('Tier 2 calculated height mm',lambda r:v(r,h2(r)),'i'),('Tier 1 width claim difference',lambda r:v(r,f'{w1(r)}-L{r}'),'a'),('Tier 1 height claim difference',lambda r:v(r,f'{h1(r)}-M{r}'),'a'),('Tier 2 width claim difference',lambda r:v(r,f'{w2(r)}-R{r}'),'a'),('Tier 2 height claim difference',lambda r:v(r,f'{h2(r)}-S{r}'),'a')])
    return derived(run,['Tier 1 width mm','Tier 2 width mm','Tier 1 height mm','Tier 2 height mm'],[25,27,26,28])

def backing():
    f='Record ID|Scenario group|Revision|Panel assembly alias|Requirement|Panel 1 alias|Panel 1 width mm|Panel 1 height mm|Panel 2 alias|Panel 2 width mm|Panel 2 height mm|Panel 3 alias|Panel 3 width mm|Panel 3 height mm|Join overlap 1–2 mm|Join overlap 2–3 mm|Target width mm|Target height mm|Claim net width mm|Claim net height mm|Observed group|Observed revision|Observed assembly alias|Observation evidence'.split('|')
    def row(i,g,p,ws,hs,o1,o2,tw,th,cw,ch,st,m=1,rev='V1',calc=('',)*8):return(i,g,'V1',p,'Required',p+'P1',ws[0],hs[0],p+'P2',ws[1],hs[1],p+'P3',ws[2],hs[2],o1,o2,tw,th,cw,ch,g,rev,p,'E'+p,st,m,*calc)
    ws=(500,400,300);hs=(900,920,910)
    rows=[row('R1','Group A','P1',ws,hs,20,30,1150,900,1150,900,'Panel axes matched',calc=(1150,900,1150,900,0,0,0,0)),row('R2','Group A','P2',ws,hs,20,30,1151,900,1150,900,'Held target axis shortfall',calc=(1150,900,1151,900,-1,0,0,0)),row('R3','Group B','P3',ws,hs,20,30,1150,901,1150,920,'Held claimed net mismatch',calc=(1150,900,1150,901,0,-1,0,-20)),row('R4','Group B','P4',(100,100,100),(50,60,70),0,0,300,50,300,50,'Panel axes matched',calc=(300,50,300,50,0,0,0,0)),row('','Group B','P5',ws,hs,20,30,1150,900,1150,900,'Held missing record ID'),row('R6','Group C','P6',ws,hs,250,200,1150,900,1150,900,'Held invalid overlap'),row('R7','Group C','P7',ws,hs,20,30,1150,900,1150,900,'Held observed scope/version mismatch',rev='V0'),row('R8','Group C','P8',ws,hs,20,30,1150,901,1150,900,'Held target axis shortfall',calc=(1150,900,1150,901,0,-1,0,0))]
    nw=lambda r:f'G{r}+J{r}+M{r}-O{r}-P{r}';nh=lambda r:f'MIN(H{r},K{r},N{r})'
    def ck(r):
        F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T=[f'{x}{r}' for x in 'FGHIJKLMNOPQRST']
        return [(anyx(missing(F,I,L),exact(F,I),exact(F,L),exact(I,L),*(neg(pos(x)) for x in [G,H,J,K,M,N,Q,R]),neg(pos(S,'3000000')),neg(pos(T,'3000000'))),'Held invalid panel/claim facts'),(anyx(neg(nat(O)),neg(nat(P)),O+'>='+G,O+'>='+J,P+'>='+J,P+'>='+M,O+'+'+P+'>='+J),'Held invalid overlap')]+observed(r,20)+[(anyx(nw(r)+'<>'+S,nh(r)+'<>'+T),'Held claimed net mismatch'),(anyx(nw(r)+'<'+Q,nh(r)+'<'+R),'Held target axis shortfall')]
    states=['Panel axes matched','Held claimed net mismatch','Held target axis shortfall'];v=lambda r,x:on(r,'Y',states,x)
    def run():return simple('quilt-backing-panel-join-overlap-axis-audit','Quilt Backing Panel Join Overlap Axis Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**baseval([6,7,9,10,12,13,14,15,16,17]),**baseval([18,19],3000000)},{**{j:'i' for j in [6,7,9,10,12,13,14,15,16,17,18,19]}},['Exactly three distinct fictional panel aliases, positive integer width/height mm ≤1e6; two supplied nonnegative overlapping widths each strictly less than both adjoining panels, sum less than middle width. Net width=sum widths−overlaps, net common height=min heights.','Independent net width/height claims and supplied targets checked separately; both target axes must fit arithmetically. No actual material, join, sewing, cutting or purchase advice.'],[('Calculated net width mm',lambda r:v(r,nw(r)),'i'),('Calculated common height mm',lambda r:v(r,nh(r)),'i'),('Comparable target width mm',lambda r:v(r,f'Q{r}'),'i'),('Comparable target height mm',lambda r:v(r,f'R{r}'),'i'),('Signed width target surplus mm',lambda r:v(r,f'{nw(r)}-Q{r}'),'a'),('Signed height target surplus mm',lambda r:v(r,f'{nh(r)}-R{r}'),'a'),('Width claim difference mm',lambda r:v(r,f'{nw(r)}-S{r}'),'a'),('Height claim difference mm',lambda r:v(r,f'{nh(r)}-T{r}'),'a')])
    return derived(run,['Net width mm','Target width mm','Net height mm','Target height mm'],[26,28,27,29])
def binding():
    f='Record ID|Scenario group|Revision|Loop alias|Requirement|Width mm|Height mm|Piece count|Each piece length mm|Each overlap mm|Claim closed net mm|Claim perimeter mm|Observed group|Observed revision|Observed loop|Observation evidence'.split('|')
    def row(i,g,p,w,h,n,l,o,net,per,st,m=1,rev='V1',calc=('',)*6):return(i,g,'V1',p,'Required',w,h,n,l,o,net,per,g,rev,p,'E'+p,st,m,*calc)
    rows=[row('R1','Group A','L1',300,200,5,215,15,1000,1000,'Closed loop matched',calc=(5,4,1000,1015,1000,0)),row('R2','Group A','L2',300,200,5,215,15,1015,1000,'Held closed/perimeter claim mismatch',calc=(5,4,1000,1015,1000,0)),row('R3','Group B','L3',300,200,5,210,15,975,1000,'Held closed-loop shortfall',calc=(5,4,975,990,1000,-25)),row('R4','Group B','L4',100,100,2,200,0,400,400,'Closed loop matched',calc=(2,1,400,400,400,0)),row('','Group B','L5',300,200,5,215,15,1000,1000,'Held missing record ID'),row('R6','Group C','L6',300,200,5,15,15,0,1000,'Held invalid loop facts'),row('R7','Group C','L7',300,200,5,215,15,1000,1000,'Held observed scope/version mismatch',rev='V0'),row('R8','Group C','L8',300,200,6,215,15,1200,1000,'Closed loop matched',calc=(6,5,1200,1215,1000,200))]
    closed=lambda r:f'H{r}*(I{r}-J{r})';openl=lambda r:f'H{r}*I{r}-(H{r}-1)*J{r}';per=lambda r:f'2*(F{r}+G{r})'
    def ck(r):
        F,G,H,I,J,K,L=[f'{x}{r}' for x in 'FGHIJKL']
        return [(anyx(neg(pos(F)),neg(pos(G)),neg(pos(H,'1000')),neg(pos(I)),neg(nat(J)),J+'>='+I,neg(nat(K,'1000000000')),neg(nat(L,'4000000'))),'Held invalid loop facts')]+observed(r,12)+[(anyx(closed(r)+'<>'+K,per(r)+'<>'+L),'Held closed/perimeter claim mismatch'),(closed(r)+'<'+per(r),'Held closed-loop shortfall')]
    states=['Closed loop matched','Held closed/perimeter claim mismatch','Held closed-loop shortfall'];v=lambda r,x:on(r,'Q',states,x)
    def run():return simple('quilt-binding-closed-loop-join-length-reconcile','Quilt Binding Closed Loop Join Length Reconcile',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:integer(1000000),6:integer(1000000),7:integer(1000),8:integer(1000000),9:integer(1000000),10:integer(1000000000),11:integer(4000000)},{**{j:'i' for j in range(5,12)}},['Explicit fictional width/height positive integer mm, count 1–1000, equal supplied positive piece length, overlap 0≤overlap<length. Closed loop uses n joins, open diagnostic n−1. Closed net n×(length−overlap), perimeter 2(W+H), signed surplus.','Independent closed/perimeter claims exact scope/version; shortfall or mismatch held. No actual binding, sewing, material, cutting or purchase recommendation.'],[('Closed joins',lambda r:v(r,f'H{r}'),'i'),('Open joins diagnostic',lambda r:v(r,f'H{r}-1'),'i'),('Calculated closed net mm',lambda r:v(r,closed(r)),'i'),('Open diagnostic net mm',lambda r:v(r,openl(r)),'i'),('Required perimeter mm',lambda r:v(r,per(r)),'i'),('Signed closed surplus mm',lambda r:v(r,f'{closed(r)}-{per(r)}'),'a')])
    return derived(run,['Closed net mm','Open diagnostic mm','Perimeter mm'],[20,21,22])
def bundles():
    f='Record ID|Scenario group|Revision|Bundle alias|Requirement|Piece class 1 alias|Class 1 stock count|Class 1 required per bundle|Piece class 2 alias|Class 2 stock count|Class 2 required per bundle|Piece class 3 alias|Class 3 stock count|Class 3 required per bundle|Target bundles|Claim complete capacity|Claim class 1 leftover|Claim class 2 leftover|Claim class 3 leftover|Observed group|Observed revision|Observed bundle|Observation evidence'.split('|')
    def row(i,g,p,stock,req,target,cap,left,st,m=1,rev='V1',calc=('',)*8):return(i,g,'V1',p,'Required','Class A',stock[0],req[0],'Class B',stock[1],req[1],'Class C',stock[2],req[2],target,cap,*left,g,rev,p,'E'+p,st,m,*calc)
    rows=[row('R1','Group A','B1',(11,9,17),(2,3,4),3,3,(5,0,5),'Bundle yield matched',calc=(5,3,4,3,5,0,5,0)),row('R2','Group A','B2',(11,9,17),(2,3,4),4,3,(5,0,5),'Held bundle target shortfall',calc=(5,3,4,3,5,0,5,1)),row('R3','Group B','B3',(11,9,17),(2,3,4),3,4,(3,0,1),'Held yield/leftover claim mismatch',calc=(5,3,4,3,5,0,5,0)),row('R4','Group B','B4',(0,0,0),(1,1,1),0,0,(0,0,0),'Bundle yield matched',calc=(0,0,0,0,0,0,0,0)),row('','Group B','B5',(11,9,17),(2,3,4),3,3,(5,0,5),'Held missing record ID'),row('R6','Group C','B6',(11,9,17),(2,0,4),3,3,(5,0,5),'Held invalid inventory/claims'),row('R7','Group C','B7',(11,9,17),(2,3,4),3,3,(5,0,5),'Held observed scope/version mismatch',rev='V0'),row('R8','Group C','B8',(11,9,17),(2,3,4),0,3,(5,0,5),'Bundle yield matched',calc=(5,3,4,3,5,0,5,0))]
    caps=lambda r:[f'QUOTIENT({a}{r},{b}{r})' for a,b in [('G','H'),('J','K'),('M','N')]]
    cap=lambda r:'MIN('+','.join(caps(r))+')'
    leftovers=lambda r:[f'{a}{r}-({cap(r)})*{b}{r}' for a,b in [('G','H'),('J','K'),('M','N')]]
    def ck(r):
        F,G,H,I,J,K,L,M,N,O,P,Q,R,S=[f'{x}{r}' for x in 'FGHIJKLMNOPQRS']
        return [(anyx(missing(F,I,L),exact(F,I),exact(F,L),exact(I,L),*(neg(nat(x)) for x in [G,J,M,O,P,Q,R,S]),*(neg(pos(x)) for x in [H,K,N])),'Held invalid inventory/claims')]+observed(r,19)+[(anyx(cap(r)+'<>'+P,*(a+'<>'+b for a,b in zip(leftovers(r),[Q,R,S]))),'Held yield/leftover claim mismatch'),(cap(r)+'<'+O,'Held bundle target shortfall')]
    states=['Bundle yield matched','Held yield/leftover claim mismatch','Held bundle target shortfall'];v=lambda r,x:on(r,'X',states,x)
    def run():return simple('quilt-precut-bundle-integer-yield-reconcile','Quilt Precut Bundle Integer Yield Reconcile',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**baseval([6,7,9,10,12,13,14,15,16,17,18])},{**{j:'i' for j in [6,7,9,10,12,13,14,15,16,17,18]}},['Exactly three distinct fictional precut class aliases, explicit whole stock0..1e6 and positive requirement per bundle ≤1e6. Capacity min of integer floors stock/need each; compute all leftovers at complete capacity and shortfall vs stated target. Independent capacity/leftover claim and scope/version evidence.','No optimization of materials, actual patterns, precut instructions, purchase advice or external inventory.'],[(f'Class {j+1} individual capacity',lambda r,j=j:v(r,caps(r)[j]),'i') for j in range(3)]+[('Complete bundle capacity',lambda r:v(r,cap(r)),'i')]+[(f'Class {j+1} leftover count',lambda r,j=j:v(r,leftovers(r)[j]),'i') for j in range(3)]+[('Bundle target shortfall',lambda r:v(r,f'MAX(0,O{r}-({cap(r)}))'),'i')])
    return derived(run,['Class 1 capacity','Class 2 capacity','Class 3 capacity','Complete capacity'],[25,26,27,28])
FUNCS=[checker,sashing,borders,backing,binding,bundles]
REFS=['https://www.etsy.com/listing/936176396/printable-quilt-planner-pdf-with-graph','https://getsashing.com/','https://www.brainfystudio.com/p/quilt-fabric-yardage-calculator','https://www.reddit.com/r/quilting/comments/1sdu0g9','https://quiltwell.app/app/','https://www.etsy.com/listing/1770030279/quilting-project-planner-for-the']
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
