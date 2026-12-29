#!/usr/bin/env python3
"""Six original fictional floral stem record arithmetic workbook templates by Peedeefff; requires XlsxWriter."""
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
            for word in (('Graph complete','Guide reachable','Edge valid') if slug=='digital-package-start-node-reachability-audit' else ('Basis claims matched','Cover claims matched','Cycle claims matched','Ratio claims matched','Balance claims matched','Coverage claims matched','Input valid')):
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
def obs(r,start):
    X,Y,Z,U,E=[f'{col(start+k)}{r}' for k in range(5)]
    return [(missing(X,Y,Z,U,E),'Held missing observation evidence'),(anyx(neg(exact(f'F{r}',q('unit'))),neg(exact(f'B{r}',X)),neg(exact(f'C{r}',Y)),neg(exact(f'D{r}',Z)),neg(exact(f'F{r}',U))),'Held observed scope/version/unit mismatch'),(countid(col(start+4),E)+'>1','Held repeated observation evidence')]
def iv(js,hi=1000000):return {j:integer(hi) for j in js}
def ceildiv(a,b):return f'QUOTIENT(({a})+({b})-1,{b})'
def loss():
    f='Record ID|Scenario group|Revision|Basis alias|Requirement|Unit alias|Required usable count|Loss basis points|Claim additive count|Claim grossed-up count|Claim gap|Observed group|Observed revision|Observed basis alias|Observed unit|Observation evidence'.split('|')
    def row(i,g,p,n,bps,a,b,gap,st,m=1,rev='V1',calc=('',)*3):return(i,g,'V1',p,'Required','unit',n,bps,a,b,gap,g,rev,p,'unit','E'+p,st,m,*calc)
    rows=[row('R1','Group A','L1',90,1000,99,100,1,'Basis claims matched',calc=(99,100,1)),row('R2','Group A','L2',90,1000,99,99,0,'Held basis claim mismatch',calc=(99,100,1)),row('R3','Group B','L3',0,9999,0,0,0,'Basis claims matched',calc=(0,0,0)),row('R4','Group B','L4',100,0,100,100,0,'Basis claims matched',calc=(100,100,0)),row('','Group B','L5',90,1000,99,100,1,'Held missing record ID'),row('R6','Group C','L6',90,10000,180,0,0,'Held invalid basis/claims'),row('R7','Group C','L7',90,1000,99,100,1,'Held observed scope/version/unit mismatch',rev='V0')]
    additive=lambda r:ceildiv(f'G{r}*(10000+H{r})','10000');gross=lambda r:ceildiv(f'G{r}*10000',f'(10000-H{r})');gap=lambda r:f'({gross(r)})-({additive(r)})'
    def ck(r):
        G,H,I,J,K=[f'{x}{r}' for x in 'GHIJK']
        return [(anyx(neg(nn(G)),neg(nn(H,'9999')),*(neg(nn(c,'10000000000')) for c in [I,J,K])),'Held invalid basis/claims')]+obs(r,11)+[(anyx(additive(r)+'<>'+I,gross(r)+'<>'+J,gap(r)+'<>'+K),'Held basis claim mismatch')]
    states=['Basis claims matched','Held basis claim mismatch'];v=lambda r,z:on(r,'Q',states,z)
    def run():return simple('floral-loss-basis-grossup-vs-additive-audit','Floral Loss Basis Grossup Versus Additive Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['unit']),6:integer(1000000),7:integer(9999),**iv([8,9,10],10000000000),14:options(['unit'])},{**{j:'i' for j in range(6,11)}},['Fictional usable count N≥0 and supplied loss basis p integer bps 0..9999. Exact additive ceil(N×(10000+p)/10000) vs gross-up ceil(N×10000/(10000−p)); gap gross-up minus additive. Compare independent three claims and exact scope/revision/unit evidence.','Arithmetic only, no actual stem loss estimate, material requirement, floral advice, purchase, pricing or allocation action.'],[('Calculated additive count',lambda r:v(r,additive(r)),'i'),('Calculated gross-up count',lambda r:v(r,gross(r)),'i'),('Calculated gap',lambda r:v(r,gap(r)),'i')])
    return derived(run,['Additive count','Gross-up count','Gap count'],[18,19,20])
def cover():
    f='Record ID|Scenario group|Revision|Cover alias|Requirement|Unit alias|Pack A alias|Pack A size|Pack A cap|Pack A evidence|Pack B alias|Pack B size|Pack B cap|Pack B evidence|Required demand count|Claim A packs|Claim B packs|Claim total units|Claim excess units|Claim feasibility|Observed group|Observed revision|Observed cover alias|Observed unit|Observation evidence|Input review|Known required marker'.split('|')
    # helper candidate j and lex rank score per i (0..6), then exact selection and final
    f += [f'Min B packs for A={j}' for j in range(7)]+[f'Feasible lex score A={j}' for j in range(7)]+['Chosen A packs','Chosen B packs','Covered count','Excess count','Feasible flag','Final review']
    def row(i,g,p,a,b,ca,cb,D,claims,gate='Input valid',mark=1,id2=None,rev='V1'):
        vals=[];scores=[]
        for k in range(7):
            j=max(0,(D-k*a+b-1)//b) if gate=='Input valid' else ''
            good=gate=='Input valid' and k<=ca and j<=cb
            vals.append(j if gate=='Input valid' else '')
            scores.append((k*a+j*b-D)*1000+(k+j)*10+k if good else '')
        feasible=any(isinstance(x,int) for x in scores)
        if feasible:
            ii=min(range(7),key=lambda k:scores[k] if isinstance(scores[k],int) else 10**20);jj=vals[ii];total=ii*a+jj*b;excess=total-D;chosen=[ii,jj,total,excess,'YES']
        else:chosen=['','','','','NO'] if gate=='Input valid' else ['']*5
        status=('Cover claims matched' if feasible and tuple(chosen)==tuple(claims) else 'Held infeasible cover' if not feasible else 'Held cover claim mismatch') if gate=='Input valid' else gate
        return(i,g,'V1',p,'Required','unit',p+'A',a,ca,'EA'+p,id2 or p+'B',b,cb,'EB'+p,D,*claims,g,rev,p,'unit','E'+p,gate,mark,*vals,*scores,*chosen,status)
    rows=[row('R1','Group A','C1',8,11,3,3,29,(1,2,30,1,'YES')),row('R2','Group A','C2',8,11,3,3,29,(2,2,38,9,'YES')),row('R3','Group B','C3',8,11,3,3,0,(0,0,0,0,'YES')),row('R4','Group B','C4',8,11,1,1,30,('','','','','NO')),row('R5','Group B','C5',10,10,2,2,20,(0,2,20,0,'YES')),row('','Group C','C6',8,11,3,3,29,(1,2,30,1,'YES'),gate='Held missing record ID'),row('R7','Group C','C7',8,11,3,3,29,(1,2,30,1,'YES'),gate='Held duplicate pack alias',id2='C7A'),row('R8','Group C','C8',8,11,3,3,29,(1,2,30,1,'YES'),gate='Held observed scope/version/unit mismatch',rev='V0')]
    # A:Y inputs (25), Z gate, AA marker, AB:AH j candidates, AI:AO score, AP:AT chosen, AU final.
    def gate(r):
        A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T=[f'{x}{r}' for x in 'ABCDEFGHIJKLMNOPQRST']
        return ladder([(countid('A',A)+'>1','Held duplicate record ID'),(missing(B,C,D,G,J,K,N),'Held missing pack/scope evidence'),(neg(valid_choice(E,['Required','Optional'])),'Held unclassified role'),(group_count(keys(r,'BCD'))+'>1','Held duplicate cover key'),(exact(G,K),'Held duplicate pack alias'),(anyx(neg(pp(H,'1000')),neg(pp(L,'1000')),neg(nn(I,'6')),neg(nn(M,'6')),neg(nn(O,'12000')),neg(valid_choice(T,['YES','NO']))),'Held invalid cover facts'),(anyx(refs_unique(J,['J','N','Y'])+'>1',refs_unique(N,['J','N','Y'])+'>1'),'Held repeated pack evidence')]+obs(r,20)+[(allx(exact(T,q('YES')),anyx(neg(nn(P,'6')),neg(nn(Q,'6')),neg(nn(R,'12000')),neg(nn(S,'12000')))),'Held invalid feasible claim'),(allx(exact(T,q('NO')),anyx(*(neg(blank(c)) for c in [P,Q,R,S]))),'Held contradictory infeasible claim')],'Input valid')
    def jcalc(r,i):return f'MAX(0,{ceildiv(f"MAX(0,O{r}-{i}*H{r})",f"L{r}")})'
    def scorecalc(r,i):
        j=f'{col(27+i)}{r}';total=f'{i}*H{r}+{j}*L{r}'
        return f'IF(AND({i}<=I{r},{j}<=M{r},{total}>=O{r}),({total}-O{r})*1000+({i}+{j})*10+{i},"")'
    def onr(r,x):return f'IF(Z{r}="Input valid",{x},"")'
    fs={25:(review_guard(gate,'Y'),cached(25)),26:(checked_guard(lambda r:marker(r,'BCD','E'),'Z'),cached(26))}
    for i in range(7):
        fs[27+i]=(checked_guard(lambda r,k=i:onr(r,jcalc(r,k)),'Z'),cached(27+i));fs[34+i]=(checked_guard(lambda r,k=i:onr(r,scorecalc(r,k)),'Z'),cached(34+i))
    # AP41..AT45; MATCH MIN ignores blanks; encoded score mod10 gives i directly and avoids MATCH blank pitfalls.
    fs[41]=(checked_guard(lambda r:onr(r,f'IF(COUNT(AI{r}:AO{r})=0,"",MOD(MIN(AI{r}:AO{r}),10))'),'Z'),cached(41))
    fs[42]=(checked_guard(lambda r:onr(r,f'IF(ISNUMBER(AP{r}),{jcalc(r,f"AP{r}")},"")'),'Z'),cached(42))
    fs[43]=(checked_guard(lambda r:onr(r,f'IF(ISNUMBER(AP{r}),AP{r}*H{r}+AQ{r}*L{r},"")'),'Z'),cached(43))
    fs[44]=(checked_guard(lambda r:onr(r,f'IF(ISNUMBER(AR{r}),AR{r}-O{r},"")'),'Z'),cached(44))
    fs[45]=(checked_guard(lambda r:onr(r,f'IF(ISNUMBER(AP{r}),"YES","NO")'),'Z'),cached(45))
    fs[46]=(checked_guard(lambda r:f'IF(Z{r}<>"Input valid",Z{r},IF(AT{r}="NO","Held infeasible cover",IF(AND(T{r}="YES",AP{r}=P{r},AQ{r}=Q{r},AR{r}=R{r},AS{r}=S{r}),"Cover claims matched","Held cover claim mismatch")))','Z'),cached(46))
    groups=['Group A','Group B','Group C']
    k=[metric('Known required cover keys',f'=SUM({rng("AA")})',8,'i'),metric('Matched feasible covers','='+row_count('AU','Cover claims matched'),3,'i'),metric('Claim mismatch rows','='+row_count('AU','Held cover claim mismatch'),1,'i'),metric('Infeasible covers','='+row_count('AU','Held infeasible cover'),1,'i'),metric('Held input rows','='+held_count('AU'),5,'i')]
    def gs(r,j):
        n=f'COUNTIFS({rng("B")},B{r},{rng("AT")},"YES")'
        return f'=IF({n}=0,"",SUMIFS({rng(["AR","O","AS"][j])},{rng("B")},B{r},{rng("AT")},"YES"))'
    def gv(g,j):
        vals=[x[[43,14,44][j]] for x in rows if x[1]==g and x[45]=='YES'];return sum(vals) if vals else ''
    return make('Floral Two Bunch Size Bounded Cover Claim Audit','floral-two-bunch-size-bounded-cover-claim-audit','Fictional two-size integer cover under explicit caps.',f,rows,fs,{4:options(['Required','Optional']),5:options(['unit']),7:integer(1000),8:integer(6),11:integer(1000),12:integer(6),14:integer(12000),15:integer(6),16:integer(6),17:integer(12000),18:integer(12000),19:options(['YES','NO']),23:options(['unit'])},{**{j:'i' for j in [7,8,11,12,14,15,16,17,18,26,*range(27,45)]}},k,groups,['Covered units','Required units','Excess units'],gs,gv,['Two distinct fictional pack aliases and evidence, positive integer sizes ≤1000, caps0..6 and demand0..12000. For each i=0..6, minimal j=max(0,ceil((D−i×a)/b)); reject over cap. Choose feasible min lex excess, then total packs, then lowest i. Score excess×1000+(i+j)×10+i is exact with caps≤6.','Infeasible numeric fields blank and NO, held even truthful. Chart only comparable feasible cases. No actual allocation, purchasing, flower selection or pricing advice.'],chart_title='Feasible cover, demand and excess units')
def cycle():
    f='Record ID|Scenario group|Revision|Cycle alias|Requirement|Unit alias|Variety A alias|A demand per cycle|A bunch size|A evidence|Variety B alias|B demand per cycle|B bunch size|B evidence|Claim A period|Claim B period|Claim joint cycle|Claim A bunches|Claim B bunches|Observed group|Observed revision|Observed cycle alias|Observed unit|Observation evidence'.split('|')
    def row(i,g,p,a,b,c,d,claim,st,m=1,id2=None,rev='V1',calc=('',)*5):return(i,g,'V1',p,'Required','unit',p+'A',a,b,'EA'+p,id2 or p+'B',c,d,'EB'+p,*claim,g,rev,p,'unit','E'+p,st,m,*calc)
    rows=[row('R1','Group A','C1',6,10,4,12,(5,3,15,9,5),'Cycle claims matched',calc=(5,3,15,9,5)),row('R2','Group A','C2',6,10,4,12,(5,3,8,5,3),'Held cycle claim mismatch',calc=(5,3,15,9,5)),row('R3','Group B','C3',2,2,3,3,(1,1,1,1,1),'Cycle claims matched',calc=(1,1,1,1,1)),row('R4','Group B','C4',2,4,3,6,(2,2,2,1,1),'Cycle claims matched',calc=(2,2,2,1,1)),row('','Group B','C5',6,10,4,12,(5,3,15,9,5),'Held missing record ID'),row('R6','Group C','C6',6,0,4,12,(5,3,15,9,5),'Held invalid cycle facts'),row('R7','Group C','C7',6,10,4,12,(5,3,15,9,5),'Held duplicate variety alias',id2='C7A'),row('R8','Group C','C8',6,10,4,12,(5,3,15,9,5),'Held observed scope/version/unit mismatch',rev='V0')]
    c1=lambda r:f'QUOTIENT(I{r},GCD(H{r},I{r}))';c2=lambda r:f'QUOTIENT(M{r},GCD(L{r},M{r}))';joint=lambda r:f'LCM({c1(r)},{c2(r)})';b1=lambda r:f'QUOTIENT(({joint(r)})*H{r},I{r})';b2=lambda r:f'QUOTIENT(({joint(r)})*L{r},M{r})'
    def ck(r):
        G,H,I,J,K,L,M,N,O,P,Q,R,S=[f'{x}{r}' for x in 'GHIJKLMNOPQRS']
        return [(anyx(missing(G,J,K,N),*(neg(pp(c,'1000')) for c in [H,I,L,M]),*(neg(nn(c,'1000000000')) for c in [O,P,Q,R,S])),'Held invalid cycle facts'),(exact(G,K),'Held duplicate variety alias'),(anyx(refs_unique(J,['J','N','X'])+'>1',refs_unique(N,['J','N','X'])+'>1'),'Held repeated variety evidence')]+obs(r,19)+[(anyx(*(fn(r)+'<>'+c for fn,c in zip([c1,c2,joint,b1,b2],[O,P,Q,R,S]))),'Held cycle claim mismatch')]
    states=['Cycle claims matched','Held cycle claim mismatch'];v=lambda r,z:on(r,'Y',states,z)
    def run():return simple('floral-two-variety-zero-remainder-cycle-audit','Floral Two Variety Zero Remainder Cycle Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['unit']),**iv([7,8,11,12],1000),**iv([14,15,16,17,18],1000000000),22:options(['unit'])},{**{j:'i' for j in [7,8,11,12,14,15,16,17,18]}},['Two distinct fictional variety aliases and evidence, positive per-cycle demand a and bunch b ≤1000. Minimum zero-remainder period b/GCD(a,b) each; common period LCM(c1,c2), exact bunch counts L×a/b. Independent five claims.','Integer arithmetic only, no real procurement, variety selection, floral advice, order or pricing.'],[(label,lambda r,fn=fn:v(r,fn(r)),'i') for label,fn in [('A zero-remainder period',c1),('B zero-remainder period',c2),('Joint zero-remainder cycle',joint),('Calculated A bunches',b1),('Calculated B bunches',b2)]])
    return derived(run,['A period cycles','B period cycles','Joint period cycles'],[26,27,28])

def substitution():
    f='Record ID|Scenario group|Revision|Substitution alias|Requirement|Unit alias|Primary role alias|Required count N|Primary assigned P|Primary evidence|Substitute role alias|Available substitute A|Primary equivalence ratio r|Substitute consumption ratio s|Substitute evidence|Claim whole bundles|Claim equivalent count|Claim used substitute|Claim unmet primary|Claim unused substitute|Observed group|Observed revision|Observed substitution alias|Observed unit|Observation evidence'.split('|')
    def row(i,g,p,N,P,A,r,s,claim,st,m=1,id2=None,rev='V1',calc=('',)*5):return(i,g,'V1',p,'Required','unit',p+'P',N,P,'EP'+p,id2 or p+'S',A,r,s,'ES'+p,*claim,g,rev,p,'unit','E'+p,st,m,*calc)
    rows=[row('R1','Group A','S1',17,8,10,2,3,(3,6,9,3,1),'Ratio claims matched',calc=(3,6,9,3,1)),row('R2','Group A','S2',17,8,10,2,3,(3,9,9,0,1),'Held residual claim mismatch',calc=(3,6,9,3,1)),row('R3','Group B','S3',10,10,20,2,3,(0,0,0,0,20),'Ratio claims matched',calc=(0,0,0,0,20)),row('R4','Group B','S4',0,0,0,2,3,(0,0,0,0,0),'Ratio claims matched',calc=(0,0,0,0,0)),row('','Group B','S5',17,8,10,2,3,(3,6,9,3,1),'Held missing record ID'),row('R6','Group C','S6',17,18,10,2,3,(0,0,0,0,10),'Held invalid ratio facts'),row('R7','Group C','S7',17,8,10,0,3,(3,6,9,3,1),'Held invalid ratio facts'),row('R8','Group C','S8',17,8,10,2,3,(3,6,9,3,1),'Held duplicate role alias',id2='S8P')]
    k=lambda r:f'MIN(QUOTIENT(H{r}-I{r},M{r}),QUOTIENT(L{r},N{r}))';eq=lambda r:f'({k(r)})*M{r}';used=lambda r:f'({k(r)})*N{r}';unmet=lambda r:f'H{r}-I{r}-({eq(r)})';unused=lambda r:f'L{r}-({used(r)})'
    def ck(r):
        G,H,I,J,K,L,M,N,O,P,Q,R,S,T=[f'{x}{r}' for x in 'GHIJKLMNOPQRST']
        return [(anyx(missing(G,J,K,O),neg(nn(H)),neg(nn(I)),I+'>'+H,neg(nn(L)),neg(pp(M,'1000')),neg(pp(N,'1000')),*(neg(nn(c)) for c in [P,Q,R,S,T])),'Held invalid ratio facts'),(exact(G,K),'Held duplicate role alias'),(anyx(refs_unique(J,['J','O','Y'])+'>1',refs_unique(O,['J','O','Y'])+'>1'),'Held repeated role evidence')]+obs(r,20)+[(anyx(*(fn(r)+'<>'+c for fn,c in zip([k,eq,used,unmet,unused],[P,Q,R,S,T]))),'Held residual claim mismatch')]
    states=['Ratio claims matched','Held residual claim mismatch'];v=lambda r,z:on(r,'Z',states,z)
    def run():return simple('floral-integer-substitution-ratio-residual-audit','Floral Integer Substitution Ratio Residual Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['unit']),**iv([7,8,11,15,16,17,18,19]),**iv([12,13],1000),23:options(['unit'])},{**{j:'i' for j in [7,8,11,12,13,15,16,17,18,19]}},['Two distinct fictional primary/substitute roles with independent evidence. Required N≥0, primary assigned P≤N, substitute available A≥0, positive integer r,s≤1000. Whole bundles k=min(floor((N−P)/r),floor(A/s)); equivalent k×r, used k×s, unmet/unused residuals. Independent five claims.','This is explicit arithmetic, not actual substitution, flower suitability, procurement, pricing or allocation advice.'],[(label,lambda r,fn=fn:v(r,fn(r)),'i') for label,fn in [('Whole ratio bundles',k),('Equivalent primary units',eq),('Used substitute units',used),('Unmet primary units',unmet),('Unused substitute units',unused)]])
    return derived(run,['Equivalent primary units','Unmet primary units'],[28,30])
def balanced():
    f='Record ID|Scenario group|Revision|Balance alias|Requirement|Unit alias|Total count T|Group count N|Lower count bound|Upper count bound|Claim quotient|Claim remainder|Claim low-count groups|Claim high-count groups|Claim maximum group count|Claim within bounds|Observed group|Observed revision|Observed balance alias|Observed unit|Observation evidence'.split('|')
    def row(i,g,p,T,N,lo,hi,claim,st,m=1,rev='V1',calc=('',)*6):return(i,g,'V1',p,'Required','unit',T,N,lo,hi,*claim,g,rev,p,'unit','E'+p,st,m,*calc)
    rows=[row('R1','Group A','B1',47,8,5,6,(5,7,1,7,6,'YES'),'Balance claims matched',calc=(5,7,1,7,6,1)),row('R2','Group A','B2',47,8,5,5,(5,7,1,7,6,'NO'),'Held bounds exceedance',calc=(5,7,1,7,6,0)),row('R3','Group B','B3',47,8,5,6,(6,0,8,0,6,'YES'),'Held balance claim mismatch',calc=(5,7,1,7,6,1)),row('R4','Group B','B4',0,8,0,0,(0,0,8,0,0,'YES'),'Balance claims matched',calc=(0,0,8,0,0,1)),row('','Group B','B5',47,8,5,6,(5,7,1,7,6,'YES'),'Held missing record ID'),row('R6','Group C','B6',47,0,5,6,(0,0,0,0,0,'NO'),'Held invalid balance facts'),row('R7','Group C','B7',48,8,6,6,(6,0,8,0,6,'YES'),'Balance claims matched',calc=(6,0,8,0,6,1)),row('R8','Group C','B8',47,8,5,6,(5,7,1,7,6,'YES'),'Held observed scope/version/unit mismatch',rev='V0')]
    q0=lambda r:f'QUOTIENT(G{r},H{r})';rem=lambda r:f'MOD(G{r},H{r})';low=lambda r:f'H{r}-{rem(r)}';mx=lambda r:f'{q0(r)}+IF({rem(r)}>0,1,0)';fits=lambda r:allx(q0(r)+f'>=I{r}',mx(r)+f'<=J{r}')
    def ck(r):
        G,H,I,J,K,L,M,N,O,P=[f'{x}{r}' for x in 'GHIJKLMNOP'
        ]
        return [(anyx(neg(nn(G)),neg(pp(H,'1000')),neg(nn(I)),neg(nn(J)),I+'>'+J,*(neg(nn(c)) for c in [K,L,M,N,O]),neg(valid_choice(P,['YES','NO']))),'Held invalid balance facts')]+obs(r,16)+[(anyx(*(fn(r)+'<>'+c for fn,c in zip([q0,rem,low,rem,mx],[K,L,M,N,O])),neg(exact(f'IF({fits(r)},"YES","NO")',P))),'Held balance claim mismatch'),(neg(fits(r)),'Held bounds exceedance')]
    states=['Balance claims matched','Held balance claim mismatch','Held bounds exceedance'];v=lambda r,z:on(r,'V',states,z)
    def run():return simple('floral-balanced-stem-count-quotient-remainder-audit','Floral Balanced Stem Count Quotient Remainder Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['unit']),6:integer(1000000),7:integer(1000),**iv([8,9,10,11,12,13,14]),15:options(['YES','NO']),19:options(['unit'])},{**{j:'i' for j in range(6,15)}},['Fictional total T nonnegative, positive group count N≤1000; explicit lower/upper bounds. q=floor(T/N), r=T mod N, N−r groups at q and r groups at q+1 (if r>0), max=q+(r>0). Compare all six claims including inclusive within bounds (q≥lo and max≤hi).','Truthful out-of-bounds remains held. No actual stem grouping, arrangement, flower procurement, pricing or recommendations.'],[('Calculated quotient',lambda r:v(r,q0(r)),'i'),('Calculated remainder',lambda r:v(r,rem(r)),'i'),('Groups with quotient count',lambda r:v(r,low(r)),'i'),('Groups with one extra count',lambda r:v(r,rem(r)),'i'),('Calculated maximum per group',lambda r:v(r,mx(r)),'i'),('Within bounds flag',lambda r:v(r,f'IF({fits(r)},1,0)'),'i')])
    return derived(run,['Groups at quotient','Groups with one extra'],[25,26])
def flex():
    f='Record ID|Scenario group|Revision|Coverage alias|Requirement|Unit alias|Role A alias|A demand|A dedicated capacity|A evidence|Role B alias|B demand|B dedicated capacity|B evidence|Flexible pool alias|Flexible count S|Flexible evidence|Claim deficit A|Claim deficit B|Claim unavoidable unmet|Claim unused flexible|Claim covered total|Observed group|Observed revision|Observed coverage alias|Observed unit|Observation evidence'.split('|')
    def row(i,g,p,da,db,xa,xb,s,claim,st,m=1,id2=None,rev='V1',calc=('',)*5):return(i,g,'V1',p,'Required','unit',p+'A',da,xa,'EA'+p,id2 or p+'B',db,xb,'EB'+p,p+'F',s,'EF'+p,*claim,g,rev,p,'unit','E'+p,st,m,*calc)
    rows=[row('R1','Group A','C1',10,9,7,3,5,(3,6,4,0,15),'Held unavoidable unmet',calc=(3,6,4,0,15)),row('R2','Group A','C2',10,9,7,3,5,(3,6,0,0,19),'Held coverage claim mismatch',calc=(3,6,4,0,15)),row('R3','Group B','C3',10,9,7,3,9,(3,6,0,0,19),'Coverage claims matched',calc=(3,6,0,0,19)),row('R4','Group B','C4',10,9,12,10,5,(0,0,0,5,19),'Coverage claims matched',calc=(0,0,0,5,19)),row('','Group B','C5',10,9,7,3,5,(3,6,4,0,15),'Held missing record ID'),row('R6','Group C','C6',10,9,7,3,5,(3,6,4,0,15),'Held duplicate role/pool alias',id2='C6A'),row('R7','Group C','C7',10,9,7,3,'',(3,6,4,0,15),'Held invalid coverage facts'),row('R8','Group C','C8',0,0,0,0,0,(0,0,0,0,0),'Coverage claims matched',calc=(0,0,0,0,0))]
    a=lambda r:f'MAX(0,H{r}-I{r})';b=lambda r:f'MAX(0,L{r}-M{r})';u=lambda r:f'MAX(0,({a(r)})+({b(r)})-P{r})';v0=lambda r:f'MAX(0,P{r}-({a(r)})-({b(r)}))';covered=lambda r:f'H{r}+L{r}-({u(r)})'
    def ck(r):
        G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V=[f'{x}{r}' for x in 'GHIJKLMNOPQRSTUV']
        return [(anyx(missing(G,J,K,N,O,Q),*(neg(nn(c)) for c in [H,I,L,M,P]),*(neg(nn(c,'2000000')) for c in [R,S,T,U,V])),'Held invalid coverage facts'),(anyx(exact(G,K),exact(G,O),exact(K,O)),'Held duplicate role/pool alias'),(anyx(*(refs_unique(c,['J','N','Q','AA'])+'>1' for c in [J,N,Q])),'Held repeated role/pool evidence')]+obs(r,22)+[(anyx(*(fn(r)+'<>'+c for fn,c in zip([a,b,u,v0,covered],[R,S,T,U,V]))),'Held coverage claim mismatch'),(u(r)+'>0','Held unavoidable unmet')]
    states=['Coverage claims matched','Held coverage claim mismatch','Held unavoidable unmet'];v=lambda r,z:on(r,'AB',states,z)
    def run():return simple('floral-two-role-flex-pool-coverage-bound-audit','Floral Two Role Flex Pool Coverage Bound Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['unit']),**iv([7,8,11,12,15]),**iv([17,18,19,20,21],2000000),25:options(['unit'])},{**{j:'i' for j in [7,8,11,12,15,17,18,19,20,21]}},['Distinct fictional roles A/B and separate flexible pool alias/evidence. Explicit nonnegative demands, dedicated capacities and shared pool. Dedicated deficits a=max(0,dA−xA), b similarly. Unavoidable unmet=max(0,a+b−S), unused flexible=max(0,S−a−b), covered demand=dA+dB−unmet. Do not choose actual distribution.','Compare five independent claims; truthful unmet remains held. No actual allocation, flower procurement, suitability, pricing or advice.'],[(label,lambda r,fn=fn:v(r,fn(r)),'i') for label,fn in [('A dedicated deficit',a),('B dedicated deficit',b),('Unavoidable unmet',u),('Unused flexible',v0),('Covered demand total',covered)]])
    return derived(run,['Covered demand units','Unavoidable unmet units','Unused flexible units'],[33,31,32])
FUNCS=[loss,cover,cycle,substitution,balanced,flex]
REFS=['https://www.etsy.com/listing/1848209006/wedding-florist-all-in-one-spreadsheet','https://labelshelf.com/free/flower-bunch-calculator','https://mathjs.org/docs/reference/functions/lcm.html','https://payhip.com/b/UNHQc','https://getstemwork.com/flower-stem-calculator','https://shopmulberryandmoss.com/products/floral-pricing-ordering-spreadsheet']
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
