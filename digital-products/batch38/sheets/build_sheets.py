#!/usr/bin/env python3
"""Six original fictional parcel record arithmetic workbook templates by Peedeefff; requires XlsxWriter."""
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
            for word in (('Graph complete','Guide reachable','Edge valid') if slug=='digital-package-start-node-reachability-audit' else ('Volume claims matched','Proxy claims matched','Axis claims matched','Interval claims matched','Hierarchy claims matched','Snapshot claims matched','Input valid')):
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
def obs(r,start,unit):
    X,Y,Z,U,E=[f'{col(start+k)}{r}' for k in range(5)]
    return [(missing(X,Y,Z,U,E),'Held missing observation evidence'),(anyx(neg(exact(f'F{r}',q(unit))),neg(exact(f'B{r}',X)),neg(exact(f'C{r}',Y)),neg(exact(f'D{r}',Z)),neg(exact(f'F{r}',U))),'Held observed scope/version/unit mismatch'),(countid(col(start+4),E)+'>1','Held repeated observation evidence')]
def iv(js,hi):return {j:integer(hi) for j in js}
def axisgrid():
    f='Record ID|Scenario group|Revision|Parcel alias|Requirement|Unit alias|Axis 1 mm|Axis 2 mm|Axis 3 mm|Grid mm|Claim raw volume mm³|Claim quantized volume mm³|Claim volume delta mm³|Observed group|Observed revision|Observed parcel alias|Observed unit|Observation evidence'.split('|')
    def row(i,g,p,a,b,c,k,cr,cq,cd,st,m=1,rev='V1',obsunit='mm',calc=('',)*6):return(i,g,'V1',p,'Required','mm',a,b,c,k,cr,cq,cd,g,rev,p,obsunit,'E'+p,st,m,*calc)
    rows=[row('R1','Group A','P1',101,203,299,10,6130397,6930000,799603,'Volume claims matched',calc=(110,210,300,6130397,6930000,799603)),row('R2','Group A','P2',101,203,299,10,6130397,6130397,0,'Held volume claim mismatch',calc=(110,210,300,6130397,6930000,799603)),row('R3','Group B','P3',100,200,300,10,6000000,6000000,0,'Volume claims matched',calc=(100,200,300,6000000,6000000,0)),row('R4','Group B','P4',1,1,1,1,1,1,0,'Volume claims matched',calc=(1,1,1,1,1,0)),row('','Group B','P5',101,203,299,10,6130397,6930000,799603,'Held missing record ID'),row('R6','Group C','P6',101,203,299,0,6130397,6930000,799603,'Held invalid dimensions/claims'),row('R7','Group C','P7',101,203,299,10,6130397,6930000,799603,'Held observed scope/version/unit mismatch',obsunit='cm')]
    axis=lambda r,c:f'QUOTIENT({c}{r}+J{r}-1,J{r})*J{r}'
    raw=lambda r:f'G{r}*H{r}*I{r}';quant=lambda r:'*'.join(f'({axis(r,c)})' for c in 'GHI');delta=lambda r:f'({quant(r)})-{raw(r)}'
    def ck(r):
        G,H,I,J,K,L,M=[f'{x}{r}' for x in 'GHIJKLM']
        return [(anyx(*(neg(pp(c,'10000')) for c in [G,H,I]),neg(pp(J,'1000')),*(neg(nn(c,'2000000000000')) for c in [K,L,M])),'Held invalid dimensions/claims')]+obs(r,13,'mm')+[(anyx(raw(r)+'<>'+K,quant(r)+'<>'+L,delta(r)+'<>'+M),'Held volume claim mismatch')]
    states=['Volume claims matched','Held volume claim mismatch'];v=lambda r,z:on(r,'S',states,z)
    def run():return simple('parcel-outer-axis-grid-volume-claim-audit','Parcel Outer Axis Grid Volume Claim Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['mm']),**iv([6,7,8],10000),9:integer(1000),**iv([10,11,12],2000000000000),16:options(['mm'])},{**{j:'i' for j in range(6,13)}},['Fictional outer axes positive whole mm ≤10000, supplied positive grid step ≤1000. Quantize each axis upward independently via exact quotient then multiply; raw volume, grid volume and delta in cubic mm, independent three claims and exact scope/version/unit evidence.','No real carrier rule/rate, shipment, fee, dispute, packing or measurement advice.'],[(f'Quantized axis {j+1} mm',lambda r,c=c:v(r,axis(r,c)),'i') for j,c in enumerate('GHI')]+[('Raw volume mm³',lambda r:v(r,raw(r)),'i'),('Grid volume mm³',lambda r:v(r,quant(r)),'i'),('Grid volume delta mm³',lambda r:v(r,delta(r)),'i')])
    return derived(run,['Raw volume mm³','Grid volume mm³'],[23,24])
def piecegroup():
    f='Record ID|Scenario group|Revision|Group alias|Requirement|Fictional proxy unit alias|Parcel 1 alias|Parcel 1 actual proxy|Parcel 1 dimensional proxy|Parcel 1 evidence|Parcel 2 alias|Parcel 2 actual proxy|Parcel 2 dimensional proxy|Parcel 2 evidence|Claim piece max sum|Claim grouped max|Claim gap|Observed group|Observed revision|Observed group alias|Observed unit|Observation evidence'.split('|')
    def row(i,g,p,a,b,c,d,cp,cg,gap,st,m=1,id2=None,ev2=None,rev='V1',calc=('',)*7):return(i,g,'V1',p,'Required','proxy',p+'A',a,b,'EA'+p,id2 or p+'B',c,d,ev2 or 'EB'+p,cp,cg,gap,g,rev,p,'proxy','E'+p,st,m,*calc)
    rows=[row('R1','Group A','P1',8,3,2,9,17,12,5,'Proxy claims matched',calc=(8,9,10,12,17,12,5)),row('R2','Group A','P2',8,3,2,9,12,12,0,'Held proxy claim mismatch',calc=(8,9,10,12,17,12,5)),row('R3','Group B','P3',0,0,0,0,0,0,0,'Proxy claims matched',calc=(0,0,0,0,0,0,0)),row('R4','Group B','P4',8,3,9,2,17,17,0,'Proxy claims matched',calc=(8,9,17,5,17,17,0)),row('','Group B','P5',8,3,2,9,17,12,5,'Held missing record ID'),row('R6','Group C','P6',8,3,2,9,17,12,5,'Held duplicate parcel alias',id2='P6A'),row('R7','Group C','P7',8,3,2,9,17,12,5,'Held repeated parcel evidence',ev2='EAP7'),row('R8','Group C','P8',8,3,2,9,17,12,5,'Held observed scope/version/unit mismatch',rev='V0')]
    p1=lambda r:f'MAX(H{r},I{r})';p2=lambda r:f'MAX(L{r},M{r})';a=lambda r:f'H{r}+L{r}';d=lambda r:f'I{r}+M{r}';P=lambda r:f'{p1(r)}+{p2(r)}';G=lambda r:f'MAX({a(r)},{d(r)})';gap=lambda r:f'({P(r)})-({G(r)})'
    def ck(r):
        F,Gh,H,I,J,K,L,M,N,O,Pc,Q=[f'{x}{r}' for x in 'FGHIJKLMNOPQ']
        return [(anyx(missing(Gh,J,K,N),*(neg(nn(c)) for c in [H,I,L,M]),*(neg(nn(c,'2000000')) for c in [O,Pc,Q])),'Held invalid proxy facts/claims'),(exact(Gh,K),'Held duplicate parcel alias'),(anyx(refs_unique(J,['J','N','V'])+'>1',refs_unique(N,['J','N','V'])+'>1'),'Held repeated parcel evidence')]+obs(r,17,'proxy')+[(anyx(P(r)+'<>'+O,G(r)+'<>'+Pc,gap(r)+'<>'+Q),'Held proxy claim mismatch')]
    states=['Proxy claims matched','Held proxy claim mismatch'];v=lambda r,z:on(r,'W',states,z)
    def run():return simple('parcel-piece-vs-group-max-claim-audit','Parcel Piece Versus Group Max Claim Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['proxy']),**iv([7,8,11,12],1000000),**iv([14,15,16],2000000),20:options(['proxy'])},{**{j:'i' for j in [7,8,11,12,14,15,16]}},['Exactly two distinct fictional parcel aliases and distinct evidence, actual- and dimensional-proxy nonnegative whole values (0..1e6) in common abstract proxy unit. P=sum of individual maxima; G=max of two column sums; gap=P−G. Independent P/G/gap claims.','No parcel weight policy, conversion, price, actual carrier charge, fee, shipment or packing recommendation.'],[(label,lambda r,fn=fn:v(r,fn(r)),'i') for label,fn in [('Parcel 1 individual max',p1),('Parcel 2 individual max',p2),('Actual proxy sum',a),('Dimensional proxy sum',d),('Piece max sum',P),('Grouped max',G),('Difference gap',gap)]])
    return derived(run,['Piece max sum','Grouped max','Difference gap'],[28,29,30])
def girth():
    f='Record ID|Scenario group|Revision|Parcel alias|Requirement|Unit alias|Axis 1 mm|Axis 2 mm|Axis 3 mm|Claim longest mm|Claim girth mm|Claim total mm|Observed group|Observed revision|Observed parcel alias|Observed unit|Observation evidence'.split('|')
    def row(i,g,p,a,b,c,L,G,T,st,m=1,rev='V1',calc=('',)*3):return(i,g,'V1',p,'Required','mm',a,b,c,L,G,T,g,rev,p,'mm','E'+p,st,m,*calc)
    rows=[row('R1','Group A','P1',210,100,300,300,620,920,'Axis claims matched',calc=(300,620,920)),row('R2','Group A','P2',210,100,300,210,800,1010,'Held axis claim mismatch',calc=(300,620,920)),row('R3','Group B','P3',300,300,100,300,800,1100,'Axis claims matched',calc=(300,800,1100)),row('R4','Group B','P4',1,1,1,1,4,5,'Axis claims matched',calc=(1,4,5)),row('','Group B','P5',210,100,300,300,620,920,'Held missing record ID'),row('R6','Group C','P6',0,100,300,300,200,500,'Held invalid axes/claims'),row('R7','Group C','P7',210,100,300,300,620,920,'Held observed scope/version/unit mismatch',rev='V0')]
    longest=lambda r:f'MAX(G{r}:I{r})';g=lambda r:f'2*(SUM(G{r}:I{r})-{longest(r)})';t=lambda r:f'{longest(r)}+{g(r)}'
    def ck(r):
        G,H,I,J,K,L=[f'{x}{r}' for x in 'GHIJKL']
        return [(anyx(*(neg(pp(c,'10000')) for c in [G,H,I]),*(neg(nn(c,'50000')) for c in [J,K,L])),'Held invalid axes/claims')]+obs(r,12,'mm')+[(anyx(longest(r)+'<>'+J,g(r)+'<>'+K,t(r)+'<>'+L),'Held axis claim mismatch')]
    states=['Axis claims matched','Held axis claim mismatch'];v=lambda r,z:on(r,'R',states,z)
    def run():return simple('parcel-sorted-axis-length-girth-audit','Parcel Sorted Axis Length Girth Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['mm']),**iv([6,7,8],10000),**iv([9,10,11],50000),15:options(['mm'])},{**{j:'i' for j in range(6,12)}},['Three fictional positive integer outer axes mm ≤10000. Longest=max of dimensions, girth defined here as 2×(sum−longest), combined longest+girth. Compare independent claims with scope/revision/unit evidence. Tied longest values arithmetically unambiguous.','Not a carrier rule or eligibility, packing, shipment, rate, fee or dispute advice.'],[('Calculated longest mm',lambda r:v(r,longest(r)),'i'),('Calculated girth mm',lambda r:v(r,g(r)),'i'),('Calculated combined mm',lambda r:v(r,t(r)),'i')])
    return derived(run,['Longest mm','Girth mm','Combined mm'],[19,20,21])

def interval():
    f='Record ID|Scenario group|Revision|Volume interval alias|Requirement|Unit alias|Axis 1 lower mm|Axis 1 upper mm|Axis 2 lower mm|Axis 2 upper mm|Axis 3 lower mm|Axis 3 upper mm|Threshold mm³|Claim minimum volume mm³|Claim maximum volume mm³|Claim classification|Observed group|Observed revision|Observed interval alias|Observed unit|Observation evidence'.split('|')
    def row(i,g,p,a,b,c,d,e,f,T,cm,cx,cs,st,m=1,rev='V1',calc=('',)*4):return(i,g,'V1',p,'Required','mm',a,b,c,d,e,f,T,cm,cx,cs,g,rev,p,'mm','E'+p,st,m,*calc)
    rows=[row('R1','Group A','P1',10,12,20,22,30,32,7000,6000,8448,'STRADDLES','Interval claims matched',calc=(6000,8448,7000,'STRADDLES')),row('R2','Group A','P2',10,12,20,22,30,32,7000,6000,8448,'BELOW','Held threshold claim mismatch',calc=(6000,8448,7000,'STRADDLES')),row('R3','Group B','P3',10,12,20,22,30,32,8449,6000,8448,'BELOW','Interval claims matched',calc=(6000,8448,8449,'BELOW')),row('R4','Group B','P4',10,12,20,22,30,32,6000,6000,8448,'AT_OR_ABOVE','Interval claims matched',calc=(6000,8448,6000,'AT_OR_ABOVE')),row('R5','Group B','P5',10,12,20,22,30,32,8448,6000,8448,'STRADDLES','Interval claims matched',calc=(6000,8448,8448,'STRADDLES')),row('','Group C','P6',10,12,20,22,30,32,7000,6000,8448,'STRADDLES','Held missing record ID'),row('R7','Group C','P7',12,10,20,22,30,32,7000,6000,8448,'STRADDLES','Held invalid bounds/claims'),row('R8','Group C','P8',10,12,20,22,30,32,7000,6000,8448,'STRADDLES','Held observed scope/version/unit mismatch',rev='V0')]
    mn=lambda r:f'G{r}*I{r}*K{r}';mx=lambda r:f'H{r}*J{r}*L{r}';cl=lambda r:f'IF({mx(r)}<M{r},"BELOW",IF({mn(r)}>=M{r},"AT_OR_ABOVE","STRADDLES"))'
    def ck(r):
        G,H,I,J,K,L,M,N,O,P=[f'{x}{r}' for x in 'GHIJKLMNOP']
        return [(anyx(*(neg(pp(c,'10000')) for c in [G,H,I,J,K,L]),G+'>'+H,I+'>'+J,K+'>'+L,neg(pp(M,'1000000000000')),neg(nn(N,'1000000000000')),neg(nn(O,'1000000000000')),neg(valid_choice(P,['BELOW','AT_OR_ABOVE','STRADDLES']))),'Held invalid bounds/claims')]+obs(r,16,'mm')+[(anyx(mn(r)+'<>'+N,mx(r)+'<>'+O,neg(exact(cl(r),P))),'Held threshold claim mismatch')]
    states=['Interval claims matched','Held threshold claim mismatch'];v=lambda r,z:on(r,'V',states,z)
    def run():return simple('parcel-volume-interval-threshold-audit','Parcel Volume Interval Threshold Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['mm']),**iv(range(6,12),10000),**iv([12,13,14],1000000000000),15:options(['BELOW','AT_OR_ABOVE','STRADDLES']),19:options(['mm'])},{**{j:'i' for j in range(6,15)}},['Three fictional inclusive positive integer axis intervals with lower≤upper, max10000mm. Exact min/max volume via endpoint products; positive explicit threshold up to 10^12 cubic mm. BELOW when max<T; AT_OR_ABOVE when min≥T; otherwise STRADDLES (including upper endpoint=T with lower<T). Independent min/max/class claims and scope/version/unit.','No actual carrier limits, rates, decisions, shipment, packing, fee or eligibility advice.'],[('Calculated minimum volume mm³',lambda r:v(r,mn(r)),'i'),('Calculated maximum volume mm³',lambda r:v(r,mx(r)),'i'),('Comparable threshold mm³',lambda r:v(r,f'M{r}'),'i'),('Calculated classification',lambda r:v(r,cl(r)),'t')])
    return derived(run,['Min volume mm³','Max volume mm³','Threshold mm³'],[23,24,25])
def hierarchy():
    f=['Record ID','Scenario group','Revision','Hierarchy alias','Requirement','Unit alias']
    # explicit fixed two parents, two children each; independent ID/evidence for all six
    slots=[tuple(col(6+3*j+k) for k in range(3)) for j in range(6)]
    for j,label in enumerate(['Parent A','A child 1','A child 2','Parent B','B child 1','B child 2']):f += [label+' alias',label+' gross g',label+' evidence']
    f+=['Claim A residual g','Claim B residual g','Claim parent-only gross g','Claim mixed total g','Claim double count g','Observed group','Observed revision','Observed hierarchy alias','Observed unit','Observation evidence']
    def row(i,g,p,masses,claims,st,m=1,alias2=None,evidence2=None,rev='V1',calc=('',)*5):
        vals=[]
        for j,x in enumerate(masses):vals += [alias2 if j==5 and alias2 is not None else p+'ID'+str(j),x,evidence2 if j==5 and evidence2 is not None else 'E'+p+str(j)]
        return(i,g,'V1',p,'Required','g',*vals,*claims,g,rev,p,'g','OBS'+p,st,m,*calc)
    masses=[1000,300,400,800,200,300]
    rows=[row('R1','Group A','H1',masses,[300,300,1800,3000,1200],'Hierarchy claims matched',calc=(300,300,1800,3000,1200)),row('R2','Group A','H2',masses,[300,300,3000,3000,0],'Held hierarchy claim mismatch',calc=(300,300,1800,3000,1200)),row('R3','Group B','H3',[700,300,400,500,200,300],[0,0,1200,2400,1200],'Hierarchy claims matched',calc=(0,0,1200,2400,1200)),row('','Group B','H4',masses,[300,300,1800,3000,1200],'Held missing record ID'),row('R5','Group C','H5',masses,[300,300,1800,3000,1200],'Held repeated hierarchy alias',alias2='H5ID0'),row('R6','Group C','H6',masses,[300,300,1800,3000,1200],'Held repeated hierarchy evidence',evidence2='EH60'),row('R7','Group C','H7',[600,300,400,800,200,300],[0,300,1400,2600,1200],'Held child sum exceeds parent'),row('R8','Group C','H8',masses,[300,300,1800,3000,1200],'Held observed scope/version/unit mismatch',rev='V0')]
    mass=[s[1] for s in slots]
    ra=lambda r:f'{mass[0]}{r}-{mass[1]}{r}-{mass[2]}{r}'
    rb=lambda r:f'{mass[3]}{r}-{mass[4]}{r}-{mass[5]}{r}'
    parent=lambda r:f'{mass[0]}{r}+{mass[3]}{r}'
    mixed=lambda r:'+'.join(f'{c}{r}' for c in mass)
    dup=lambda r:'+'.join(f'{mass[j]}{r}' for j in [1,2,4,5])
    def short_ref(x,cols):
        return '+'.join(f'COUNTIF({rng(c)},"="&{x})' for c in cols)
    def ck(r):
        aliases=[f'{x[0]}{r}' for x in slots];evs=[f'{x[2]}{r}' for x in slots]
        safe_ids=aliases+evs+[f'AH{r}']
        invalid_char=anyx(*(f'ISNUMBER(FIND("{ch}",{a}))' for a in safe_ids for ch in ['*','?','~']))
        return [(anyx(missing(*aliases,*evs),invalid_char,*(neg(pp(f'{c}{r}')) for c in mass),*(neg(nn(f'{col(j)}{r}','6000000')) for j in range(24,29))),'Held invalid hierarchy facts/claims'),(anyx(*(short_ref(a,[s[0] for s in slots])+'>1' for a in aliases)),'Held repeated hierarchy alias'),(anyx(*(short_ref(e,[s[2] for s in slots]+['AH'])+'>1' for e in evs)),'Held repeated hierarchy evidence')]+obs(r,29,'g')+[(anyx(ra(r)+'<0',rb(r)+'<0'),'Held child sum exceeds parent'),(anyx(*(fn(r)+f'<>{col(j)}{r}' for j,fn in zip(range(24,29),[ra,rb,parent,mixed,dup]))),'Held hierarchy claim mismatch')]
    states=['Hierarchy claims matched','Held hierarchy claim mismatch'];v=lambda r,z:on(r,'AI',states,z)
    def run():return simple('parcel-parent-child-gross-aggregation-audit','Parcel Parent Child Gross Aggregation Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['g']),**iv([s[1] and 7+3*j for j,s in enumerate(slots)],1000000),**iv(range(24,29),6000000),32:options(['g'])},{**{j:'i' for j in [7+3*k for k in range(6)]+list(range(24,29))}},['Exactly two explicit fictional parent slots, two children each. ALL six aliases/evidence distinct; wildcard identifier characters * ? ~ are held; positive integer gram masses ≤1e6. Each parent gross ≥ sum its own children. Residual parent minus own children, parent-only gross total, mixed total including child masses, double-count difference. Independent five claims with observed scope/revision/unit.','No inference about real packaging, tare, shipments, fees, carrier rules, customer, disputes or finance.'],[(label,lambda r,fn=fn:v(r,fn(r)),'i') for label,fn in [('Parent A residual g',ra),('Parent B residual g',rb),('Parent-only gross total g',parent),('Mixed gross total g',mixed),('Double-count child mass g',dup)]])
    return derived(run,['Parent-only gross g','Mixed gross g','Double-count child g'],[38,39,40])
def snapshots():
    f='Record ID|Scenario group|Revision|Snapshot pair alias|Requirement|Unit alias|Snapshot 1 alias|Snapshot 1 axis 1 mm|Snapshot 1 axis 2 mm|Snapshot 1 axis 3 mm|Snapshot 1 evidence|Snapshot 2 alias|Snapshot 2 axis 1 mm|Snapshot 2 axis 2 mm|Snapshot 2 axis 3 mm|Snapshot 2 evidence|Tolerance mm|Claim sorted short-axis delta mm|Claim sorted middle-axis delta mm|Claim sorted long-axis delta mm|Claim maximum delta mm|Claim within tolerance|Observed group|Observed revision|Observed pair alias|Observed unit|Observation evidence'.split('|')
    def row(i,g,p,a,b,t,claims,st,m=1,id2=None,ev2=None,rev='V1',calc=('',)*11):return(i,g,'V1',p,'Required','mm',p+'S1',*a,'EA'+p,id2 or p+'S2',*b,ev2 or 'EB'+p,t,*claims,g,rev,p,'mm','OBS'+p,st,m,*calc)
    rows=[row('R1','Group A','S1',(100,200,300),(302,199,101),2,(1,1,2,2,'YES'),'Snapshot claims matched',calc=(100,200,300,101,199,302,1,1,2,2,1)),row('R2','Group A','S2',(100,200,300),(302,199,101),1,(1,1,2,2,'NO'),'Held tolerance exceedance',calc=(100,200,300,101,199,302,1,1,2,2,0)),row('R3','Group B','S3',(100,200,300),(302,199,101),2,(202,1,199,202,'NO'),'Held snapshot claim mismatch',calc=(100,200,300,101,199,302,1,1,2,2,1)),row('R4','Group B','S4',(1,1,1),(1,1,1),0,(0,0,0,0,'YES'),'Snapshot claims matched',calc=(1,1,1,1,1,1,0,0,0,0,1)),row('','Group B','S5',(100,200,300),(302,199,101),2,(1,1,2,2,'YES'),'Held missing record ID'),row('R6','Group C','S6',(100,200,300),(302,199,101),2,(1,1,2,2,'YES'),'Held duplicate snapshot alias',id2='S6S1'),row('R7','Group C','S7',(100,200,300),(302,199,101),2,(1,1,2,2,'YES'),'Held repeated snapshot evidence',ev2='EAS7'),row('R8','Group C','S8',(100,200,300),(302,199,101),2,(1,1,2,2,'YES'),'Held observed scope/version/unit mismatch',rev='V0')]
    def sort(r,a,b,j):
        lo=f'MIN({a}{r}:{b}{r})';hi=f'MAX({a}{r}:{b}{r})'
        return [lo,f'SUM({a}{r}:{b}{r})-{lo}-{hi}',hi][j]
    delta=lambda r,j:f'ABS(({sort(r,"H","J",j)})-({sort(r,"M","O",j)}))'
    maxd=lambda r:'MAX('+','.join(delta(r,j) for j in range(3))+')'
    def ck(r):
        G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V=[f'{x}{r}' for x in 'GHIJKLMNOPQRSTUV']
        return [(anyx(missing(G,K,L,P),*(neg(pp(c,'10000')) for c in [H,I,J,M,N,O]),*(neg(nn(c,'10000')) for c in [Q,R,S,T,U]),neg(valid_choice(V,['YES','NO']))),'Held invalid snapshot/claims'),(exact(G,L),'Held duplicate snapshot alias'),(anyx(refs_unique(K,['K','P','AA'])+'>1',refs_unique(P,['K','P','AA'])+'>1'),'Held repeated snapshot evidence')]+obs(r,22,'mm')+[(anyx(*(delta(r,j)+'<>'+c for j,c in enumerate([R,S,T])),maxd(r)+'<>'+U,neg(exact(f'IF({maxd(r)}<={Q},"YES","NO")',V))),'Held snapshot claim mismatch'),(maxd(r)+'>'+Q,'Held tolerance exceedance')]
    states=['Snapshot claims matched','Held snapshot claim mismatch','Held tolerance exceedance'];v=lambda r,z:on(r,'AB',states,z)
    def run():return simple('parcel-sorted-snapshot-axis-delta-audit','Parcel Sorted Snapshot Axis Delta Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['mm']),**iv([7,8,9,12,13,14,16,17,18,19,20],10000),21:options(['YES','NO']),25:options(['mm'])},{**{j:'i' for j in [7,8,9,12,13,14,16,17,18,19,20]}},['Two distinct fictional snapshot aliases and evidence, shared scope/revision/mm. Each three positive integer axes ≤10000. Sort ascending independently via min, sum−min−max, max. Absolute paired differences, max difference vs explicitly supplied inclusive tolerance 0..10000. Independent three axis-delta/max/flag claims.','Truthful out-of-tolerance case held; no real measurement challenge, carrier dispute, shipment or packing advice.'],[(f'Snapshot {side} sorted axis {j+1} mm',lambda r,a=a,b=b,j=j:v(r,sort(r,a,b,j)),'i') for side,a,b in [(1,'H','J'),(2,'M','O')] for j in range(3)]+[(f'Absolute sorted axis {j+1} delta mm',lambda r,j=j:v(r,delta(r,j)),'i') for j in range(3)]+[('Maximum sorted axis delta mm',lambda r:v(r,maxd(r)),'i'),('Within tolerance flag',lambda r:v(r,f'IF({maxd(r)}<=Q{r},1,0)'),'i')])
    return derived(run,['Short-axis delta mm','Middle-axis delta mm','Long-axis delta mm','Max delta mm'],[35,36,37,38])
FUNCS=[axisgrid,piecegroup,girth,interval,hierarchy,snapshots]
REFS=['https://help.shopify.com/en/manual/fulfillment/setup/packaging/packages-and-weights','https://cartpado.net/','https://www.mfgcalcs.com/templates/dimensional-weight','https://shippingmath.com/batch-shipping-audit/','https://www.jikelogistics.com/resources/packing-list-calculator/','https://www.shiprocket.in/zero-weight-discrepancy/']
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
