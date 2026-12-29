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
        if 'slack' in headers[j].lower() or 'surplus' in headers[j].lower() or 'signed fresh' in headers[j].lower():
            tracker.conditional_format(START-1,j,END-1,j,{'type':'cell','criteria':'<','value':0,'format':attention})
        if types.get(j)=='p':
            tracker.conditional_format(START-1,j,END-1,j,{'type':'data_bar','bar_color':'#29B5AA'})
        elif types.get(j,'t')=='t':
            for word in (('Graph complete','Guide reachable','Edge valid') if slug=='digital-package-start-node-reachability-audit' else ('Equivalence matched','Basis claims matched','Closure matched','Class residual matched','Both stage claims matched','Ratio/reserve matched','Input valid')):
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
    X,Y,Z,EV=[f'{col(start+k)}{r}' for k in range(4)]
    return [(missing(X,Y,Z,EV),'Held missing observation evidence'),(anyx(neg(exact(f'B{r}',X)),neg(exact(f'C{r}',Y)),neg(exact(f'D{r}',Z))),'Held observed scope/version mismatch'),(countid(col(start+3),EV)+'>1','Held repeated observation evidence')]
def ints(js,hi=1000000):return {j:integer(hi) for j in js}
def substitution():
    f='Record ID|Scenario group|Revision|Arithmetic alias|Requirement|Old starter mass g|Old starter hydration bps|New hydration bps|Old added water g|Claim new starter mass g|Claim new added water g|Observed group|Observed revision|Observed arithmetic alias|Observation evidence'.split('|')
    def row(i,g,p,m,h1,h2,w,sm,aw,st,mark=1,rev='V1',calc=('',)*6):return(i,g,'V1',p,'Required',m,h1,h2,w,sm,aw,g,rev,p,'E'+p,st,mark,*calc)
    rows=[row('R1','Group A','S1',170,7000,10000,300,200,270,'Equivalence matched',calc=(100,70,100,200,270,370)),row('R2','Group A','S2',170,7000,10000,300,200,300,'Held substitution claim mismatch',calc=(100,70,100,200,270,370)),row('R3','Group B','S3',100,0,0,0,100,0,'Equivalence matched',calc=(100,0,0,100,0,0)),row('R4','Group B','S4',171,7000,10000,300,200,270,'Held fractional division'),row('','Group B','S5',170,7000,10000,300,200,270,'Held missing record ID'),row('R6','Group C','S6',170,7000,10000,0,200,0,'Held negative residual'),row('R7','Group C','S7',170,7000,10000,300,200,270,'Held observed scope/version mismatch',rev='V0'),row('R8','Group C','S8',125,2500,5000,75,150,50,'Equivalence matched',calc=(100,25,50,150,50,100))]
    denom=lambda r:f'10000+G{r}'
    flour=lambda r:f'QUOTIENT(F{r}*10000,{denom(r)})'
    oldwater=lambda r:f'F{r}-{flour(r)}'
    newwater=lambda r:f'QUOTIENT(({flour(r)})*H{r},10000)'
    newmass=lambda r:f'{flour(r)}+{newwater(r)}'
    added=lambda r:f'I{r}+({oldwater(r)})-{newwater(r)}'
    def ck(r):
        F,G,H,I,J,K=[f'{x}{r}' for x in 'FGHIJK']
        return [(anyx(neg(pp(F)),neg(nn(G,'100000')),neg(nn(H,'100000')),neg(nn(I)),neg(nn(J,'11000000')),neg(nn(K,'11000000'))),'Held invalid supplied facts')]+obs(r,11)+[(anyx(f'MOD({F}*10000,{denom(r)})<>0',f'MOD(({flour(r)})*{H},10000)<>0'),'Held fractional division'),(added(r)+'<0','Held negative residual'),(anyx(newmass(r)+'<>'+J,added(r)+'<>'+K),'Held substitution claim mismatch')]
    states=['Equivalence matched','Held substitution claim mismatch'];v=lambda r,x:on(r,'P',states,x)
    def run():return simple('bread-starter-hydration-substitution-equivalence-audit','Bread Starter Hydration Substitution Equivalence Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:integer(1000000),6:integer(100000),7:integer(100000),8:integer(1000000),9:integer(11000000),10:integer(11000000)},{**{j:'i' for j in range(5,11)}},['Fictional component records, whole grams and explicit nonnegative hydration basis points (bounded ≤100000). Old flour = old mass×10000/(10000+old bps) only exact; old water residual; new water = same flour×new bps/10000 exact. New mass and added-water conservation compared to independent scoped claims.','Negative added-water residual or any fractional division held, never rounded. Arithmetic equivalence only; no actual recipe, preparation/feeding, food safety, ingredient or purchase advice.'],[('Preserved starter flour g',lambda r:v(r,flour(r)),'i'),('Calculated old starter water g',lambda r:v(r,oldwater(r)),'i'),('Calculated new starter water g',lambda r:v(r,newwater(r)),'i'),('Calculated new starter mass g',lambda r:v(r,newmass(r)),'i'),('Calculated new added water g',lambda r:v(r,added(r)),'i'),('Invariant total water g',lambda r:v(r,f'I{r}+({oldwater(r)})'),'i')])
    return derived(run,['Old starter water g','New starter water g','New added water g'],[18,19,21])
def total_basis():
    f='Record ID|Scenario group|Revision|Arithmetic alias|Requirement|Added flour g|Added water g|Starter flour g|Starter water g|Salt g|Claim total flour g|Claim total water g|Claim hydration bps|Claim salt bps|Observed group|Observed revision|Observed arithmetic alias|Observation evidence'.split('|')
    def row(i,g,p,F,W,SF,SW,S,cf,cw,ch,cs,st,mark=1,rev='V1',calc=('',)*6):return(i,g,'V1',p,'Required',F,W,SF,SW,S,cf,cw,ch,cs,g,rev,p,'E'+p,st,mark,*calc)
    rows=[row('R1','Group A','T1',400,280,50,50,9,450,330,7333,200,'Basis claims matched',calc=(450,330,7333,200,7000,225)),row('R2','Group A','T2',400,280,50,50,9,450,330,7000,225,'Held full-basis claim mismatch',calc=(450,330,7333,200,7000,225)),row('R3','Group B','T3',0,0,100,70,0,100,70,7000,0,'Basis claims matched',calc=(100,70,7000,0,'','')),row('R4','Group B','T4',100,0,0,0,0,100,0,0,0,'Basis claims matched',calc=(100,0,0,0,0,0)),row('','Group B','T5',400,280,50,50,9,450,330,7333,200,'Held missing record ID'),row('R6','Group C','T6',0,0,0,70,0,0,70,0,0,'Held undefined flour basis'),row('R7','Group C','T7',400,280,50,50,'',450,330,7333,200,'Held invalid component/claims'),row('R8','Group C','T8',400,280,50,50,9,450,330,7333,200,'Held observed scope/version mismatch',rev='V0')]
    tf=lambda r:f'F{r}+H{r}';tw=lambda r:f'G{r}+I{r}';hydr=lambda r:f'QUOTIENT(10000*({tw(r)}),{tf(r)})';salt=lambda r:f'QUOTIENT(10000*J{r},{tf(r)})'
    def ck(r):
        F,G,H,I,J,K,L,M,N=[f'{x}{r}' for x in 'FGHIJKLMN']
        return [(anyx(*(neg(nn(c)) for c in [F,G,H,I,J]),neg(nn(K,'2000000')),neg(nn(L,'2000000')),neg(nn(M,'20000000000')),neg(nn(N,'10000000000'))),'Held invalid component/claims')]+obs(r,14)+[(tf(r)+'=0','Held undefined flour basis'),(anyx(tf(r)+'<>'+K,tw(r)+'<>'+L,hydr(r)+'<>'+M,salt(r)+'<>'+N),'Held full-basis claim mismatch')]
    states=['Basis claims matched','Held full-basis claim mismatch'];v=lambda r,x:on(r,'S',states,x)
    def run():return simple('bread-total-flour-basis-hydration-salt-audit','Bread Total Flour Basis Hydration Salt Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**ints(range(5,10)),**ints([10,11],2000000),12:integer(20000000000),13:integer(10000000000)},{**{j:'i' for j in range(5,14)}},['Fictional recorded whole grams: added flour/water, independently supplied starter flour/water, salt. Full basis total F = added flour + starter flour, W similarly. Hydration and salt whole bps both floor(component×10000/total flour). Total flour must be positive. Independent F/W and both full-basis rate claims.','Added-only denominator rates shown only when added flour positive, diagnostic not equivalent. No actual recipe, ingredient, nutrition, preparation or food safety advice.'],[('Total flour g',lambda r:v(r,tf(r)),'i'),('Total water g',lambda r:v(r,tw(r)),'i'),('Full hydration whole bps',lambda r:v(r,hydr(r)),'i'),('Full salt whole bps',lambda r:v(r,salt(r)),'i'),('Added-only hydration whole bps',lambda r:v(r,f'IF(F{r}>0,QUOTIENT(10000*G{r},F{r}),"")'),'i'),('Added-only salt whole bps',lambda r:v(r,f'IF(F{r}>0,QUOTIENT(10000*J{r},F{r}),"")'),'i')])
    return derived(run,['Total flour g','Total water g'],[20,21])
def inverse():
    f='Record ID|Scenario group|Revision|Mass closure alias|Requirement|Target total mass g|Hydration basis points|Salt basis points|Extra basis points|Claim flour g|Claim water g|Claim salt g|Claim extra g|Observed group|Observed revision|Observed closure alias|Observation evidence'.split('|')
    def row(i,g,p,M,H,S,X,f,w,s,x,st,mark=1,rev='V1',calc=('',)*5):return(i,g,'V1',p,'Required',M,H,S,X,f,w,s,x,g,rev,p,'E'+p,st,mark,*calc)
    rows=[row('R1','Group A','M1',1800,7000,200,800,1000,700,20,80,'Closure matched',calc=(1000,700,20,80,1800)),row('R2','Group A','M2',1800,7000,200,800,1000,700,80,20,'Held component claim mismatch',calc=(1000,700,20,80,1800)),row('R3','Group B','M3',100,0,0,0,100,0,0,0,'Closure matched',calc=(100,0,0,0,100)),row('R4','Group B','M4',1801,7000,200,800,1000,700,20,80,'Held fractional division'),row('','Group B','M5',1800,7000,200,800,1000,700,20,80,'Held missing record ID'),row('R6','Group C','M6',3,5000,0,0,2,1,0,0,'Closure matched',calc=(2,1,0,0,3)),row('R7','Group C','M7',3,5000,1000,0,2,1,0,0,'Held fractional division'),row('R8','Group C','M8',1800,7000,200,800,1000,700,20,80,'Held observed scope/version mismatch',rev='V0')]
    den=lambda r:f'10000+G{r}+H{r}+I{r}';fl=lambda r:f'QUOTIENT(F{r}*10000,{den(r)})'
    comp=lambda r,c:f'QUOTIENT(({fl(r)})*{c}{r},10000)'
    def ck(r):
        F,G,H,I,J,K,L,M=[f'{x}{r}' for x in 'FGHIJKLM']
        return [(anyx(neg(pp(F)),neg(nn(G,'100000')),neg(nn(H,'10000')),neg(nn(I,'10000')),*(neg(nn(c)) for c in [J,K,L,M])),'Held invalid mass/rates/claims')]+obs(r,13)+[(anyx(f'MOD({F}*10000,{den(r)})<>0',*(f'MOD(({fl(r)})*{c},10000)<>0' for c in [G,H,I])),'Held fractional division'),(anyx(fl(r)+'<>'+J,comp(r,'G')+'<>'+K,comp(r,'H')+'<>'+L,comp(r,'I')+'<>'+M),'Held component claim mismatch')]
    states=['Closure matched','Held component claim mismatch'];v=lambda r,x:on(r,'R',states,x)
    def run():return simple('bread-inverse-total-mass-percentage-closure-audit','Bread Inverse Total Mass Percentage Closure Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:integer(1000000),6:integer(100000),7:integer(10000),8:integer(10000),**ints([9,10,11,12])},{**{j:'i' for j in range(5,13)}},['Fictional supplied total mass whole grams positive, nonnegative basis-point ratios H,S,X. Exact flour M×10000/(10000+H+S+X), then each component flour×bps/10000. Require every division integer; no rounding. Independent four component claims and exact scope/version.','Arithmetic mass closure only, not an actual recipe, baking/ingredient, safety, feeding or purchasing recommendation.'],[('Calculated flour g',lambda r:v(r,fl(r)),'i'),('Calculated water g',lambda r:v(r,comp(r,'G')),'i'),('Calculated salt g',lambda r:v(r,comp(r,'H')),'i'),('Calculated extra g',lambda r:v(r,comp(r,'I')),'i'),('Calculated total g',lambda r:v(r,f'{fl(r)}+{comp(r,"G")}+{comp(r,"H")}+{comp(r,"I")}'),'i')])
    return derived(run,['Flour g','Water g','Salt g','Extra g'],[19,20,21,22])

def classes():
    f='Record ID|Scenario group|Revision|Class residual alias|Requirement|Target total flour g|Class A basis points|Starter class A flour g|Starter class B flour g|Claim fresh A g|Claim fresh B g|Claim total fresh g|Observed group|Observed revision|Observed residual alias|Observation evidence'.split('|')
    def row(i,g,p,T,A,SA,SB,cfa,cfb,ct,st,m=1,rev='V1',calc=('',)*7):return(i,g,'V1',p,'Required',T,A,SA,SB,cfa,cfb,ct,g,rev,p,'E'+p,st,m,*calc)
    rows=[row('R1','Group A','F1',500,3000,100,50,50,300,350,'Class residual matched',calc=(150,350,100,50,50,300,350)),row('R2','Group A','F2',500,3000,100,50,150,350,500,'Held fresh claim mismatch',calc=(150,350,100,50,50,300,350)),row('R3','Group B','F3',500,3000,200,50,0,300,300,'Held negative residual',calc=(150,350,200,50,-50,300,250)),row('R4','Group B','F4',100,10000,100,0,0,0,0,'Class residual matched',calc=(100,0,100,0,0,0,0)),row('','Group B','F5',500,3000,100,50,50,300,350,'Held missing record ID'),row('R6','Group C','F6',501,3000,100,50,50,300,350,'Held fractional target split'),row('R7','Group C','F7',500,3000,100,50,50,300,350,'Held observed scope/version mismatch',rev='V0'),row('R8','Group C','F8',100,0,0,20,0,80,80,'Class residual matched',calc=(0,100,0,20,0,80,80))]
    a=lambda r:f'QUOTIENT(F{r}*G{r},10000)';b=lambda r:f'F{r}-{a(r)}'
    fa=lambda r:f'{a(r)}-H{r}';fb=lambda r:f'{b(r)}-I{r}'
    def ck(r):
        F,G,H,I,J,K,L=[f'{x}{r}' for x in 'FGHIJKL']
        return [(anyx(neg(pp(F)),neg(nn(G,'10000')),*(neg(nn(c)) for c in [H,I,J,K,L])),'Held invalid class facts/claims')]+obs(r,12)+[(f'MOD({F}*{G},10000)<>0','Held fractional target split'),(anyx(fa(r)+'<0',fb(r)+'<0'),'Held negative residual'),(anyx(fa(r)+'<>'+J,fb(r)+'<>'+K,f'{fa(r)}+{fb(r)}<>{L}'),'Held fresh claim mismatch')]
    states=['Class residual matched','Held fresh claim mismatch','Held negative residual'];v=lambda r,x:on(r,'Q',states,x)
    def run():return simple('bread-flour-class-including-starter-residual-audit','Bread Flour Class Including Starter Residual Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:integer(1000000),6:integer(10000),**ints(range(7,12))},{**{j:'i' for j in range(5,12)}},['Fictional total flour grams and explicit class A allocation bps; require exact integer split. Class B complementary target. Subtract independently supplied starter class A/B flour separately. Signed residuals shown, negative held (not clipped). Compare all fresh A/B/total claims and scope/version evidence.','Arithmetic record only; no actual flour selection, recipe, ingredient substitution, feeding or food safety guidance.'],[('Class A target g',lambda r:v(r,a(r)),'i'),('Class B target g',lambda r:v(r,b(r)),'i'),('Comparable starter A g',lambda r:v(r,f'H{r}'),'i'),('Comparable starter B g',lambda r:v(r,f'I{r}'),'i'),('Signed fresh A residual g',lambda r:v(r,fa(r)),'a'),('Signed fresh B residual g',lambda r:v(r,fb(r)),'a'),('Signed total fresh residual g',lambda r:v(r,f'{fa(r)}+{fb(r)}'),'a')])
    return derived(run,['Class A target g','Starter A g','Class B target g','Starter B g'],[18,20,19,21])
def stages():
    f='Record ID|Scenario group|Revision|Ledger alias|Requirement|Initial flour g|Initial water g|Initial record evidence|Stage 1 alias|Stage 1 sequence|Stage 1 removed flour g|Stage 1 removed water g|Stage 1 added flour g|Stage 1 added water g|Stage 1 claimed flour g|Stage 1 claimed water g|Stage 1 evidence|Stage 2 alias|Stage 2 sequence|Stage 2 removed flour g|Stage 2 removed water g|Stage 2 added flour g|Stage 2 added water g|Stage 2 claimed flour g|Stage 2 claimed water g|Stage 2 evidence|Observed group|Observed revision|Observed ledger alias|Observation evidence'.split('|')
    def row(i,g,p,f,w,a,c1,b,c2,st,m=1,seq2=2,rev='V1',calc=('',)*8):return(i,g,'V1',p,'Required',f,w,'I'+p,p+'1',1,*a,*c1,'E1'+p,p+'2',seq2,*b,*c2,'E2'+p,g,rev,p,'OBS'+p,st,m,*calc)
    a=(30,20,60,40);b=(40,30,20,50)
    rows=[row('R1','Group A','L1',100,70,a,(130,90),b,(110,110),'Both stage claims matched',calc=(130,90,110,110,0,0,0,0)),row('R2','Group A','L2',100,70,a,(120,90),b,(110,110),'Held stage component claim mismatch',calc=(130,90,110,110,10,0,0,0)),row('R3','Group B','L3',100,70,a,(130,90),b,(100,110),'Held stage component claim mismatch',calc=(130,90,110,110,0,0,10,0)),row('R4','Group B','L4',0,0,(0,0,0,0),(0,0),(0,0,0,0),(0,0),'Both stage claims matched',calc=(0,0,0,0,0,0,0,0)),row('','Group B','L5',100,70,a,(130,90),b,(110,110),'Held missing record ID'),row('R6','Group C','L6',100,70,(101,20,60,40),(59,90),b,(39,110),'Held stage 1 excessive component removal'),row('R7','Group C','L7',100,70,a,(130,90),(131,30,20,50),(19,110),'Held stage 2 excessive component removal'),row('R8','Group C','L8',100,70,a,(130,90),b,(110,110),'Held invalid stage chronology',seq2=1)]
    f1=lambda r:f'F{r}-K{r}+M{r}';w1=lambda r:f'G{r}-L{r}+N{r}'
    f2=lambda r:f'{f1(r)}-T{r}+V{r}';w2=lambda r:f'{w1(r)}-U{r}+W{r}'
    def ck(r):
        F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W,X,Y,Z=[f'{x}{r}' for x in 'FGHIJKLMNOPQRSTUVWXYZ']
        return [(anyx(missing(H,I,Q,R,Z),exact(I,R),*(neg(nn(c)) for c in [F,G,K,L,M,N,T,U,V,W]),*(neg(nn(c,'3000000')) for c in [O,P,X,Y])),'Held invalid component facts'),(anyx(neg(pp(J)),neg(pp(S)),J+'>='+S),'Held invalid stage chronology'),(anyx(refs_unique(I,['I','R'])+'>1',refs_unique(R,['I','R'])+'>1',*(refs_unique(c,['H','Q','Z'])+'>1' for c in [H,Q,Z])),'Held repeated stage/evidence')]+obs(r,26)+[(anyx(K+'>'+F,L+'>'+G),'Held stage 1 excessive component removal'),(anyx(T+'>'+f1(r),U+'>'+w1(r)),'Held stage 2 excessive component removal'),(anyx(f1(r)+'<>'+O,w1(r)+'<>'+P,f2(r)+'<>'+X,w2(r)+'<>'+Y),'Held stage component claim mismatch')]
    states=['Both stage claims matched','Held stage component claim mismatch'];v=lambda r,x:on(r,'AE',states,x)
    def run():return simple('bread-two-stage-component-conservation-ledger','Bread Two Stage Component Conservation Ledger',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**ints([5,6,9,10,11,12,13,18,19,20,21,22]),**ints([14,15,23,24],3000000)},{**{j:'i' for j in [5,6,9,10,11,12,13,14,15,18,19,20,21,22,23,24]}},['Fictional whole flour/water component records; exactly two distinct ordered stage aliases/evidence after initial record. Explicit removal/addition per component. Each removal ≤ computed prior component. Stage1 = initial−remove+add; stage2 starts from calculated stage1, not independent claim.','Compare independent flour/water claims after BOTH stages and exact observed scope/version. No actual feeding, discard, recipe, timings, safety or ingredient advice.'],[('Stage 1 calculated flour g',lambda r:v(r,f1(r)),'i'),('Stage 1 calculated water g',lambda r:v(r,w1(r)),'i'),('Stage 2 calculated flour g',lambda r:v(r,f2(r)),'i'),('Stage 2 calculated water g',lambda r:v(r,w2(r)),'i'),('Stage 1 flour claim difference',lambda r:v(r,f'{f1(r)}-O{r}'),'a'),('Stage 1 water claim difference',lambda r:v(r,f'{w1(r)}-P{r}'),'a'),('Stage 2 flour claim difference',lambda r:v(r,f'{f2(r)}-X{r}'),'a'),('Stage 2 water claim difference',lambda r:v(r,f'{w2(r)}-Y{r}'),'a')])
    return derived(run,['Stage 1 flour g','Stage 2 flour g','Stage 1 water g','Stage 2 water g'],[32,34,33,35])
def ratio():
    f='Record ID|Scenario group|Revision|Ratio alias|Requirement|Total mass g|Ratio component 1|Ratio component 2|Ratio component 3|Use amount g|Reserved amount g|Claim component 1 g|Claim component 2 g|Claim component 3 g|Claim leftover g|Observed group|Observed revision|Observed ratio alias|Observation evidence'.split('|')
    def row(i,g,p,T,a,b,c,u,res,ca,cb,cc,cl,st,m=1,rev='V1',calc=('',)*5):return(i,g,'V1',p,'Required',T,a,b,c,u,res,ca,cb,cc,cl,g,rev,p,'E'+p,st,m,*calc)
    rows=[row('R1','Group A','F1',250,1,2,2,180,50,50,100,100,20,'Ratio/reserve matched',calc=(50,100,100,230,20)),row('R2','Group A','F2',250,1,2,2,180,50,50,100,100,70,'Held component/leftover claim mismatch',calc=(50,100,100,230,20)),row('R3','Group B','F3',250,1,2,2,180,70,50,100,100,0,'Ratio/reserve matched',calc=(50,100,100,250,0)),row('R4','Group B','F4',251,1,2,2,180,50,50,100,100,21,'Held fractional division'),row('','Group B','F5',250,1,2,2,180,50,50,100,100,20,'Held missing record ID'),row('R6','Group C','F6',250,1,2,2,220,50,50,100,100,0,'Held use/reserve exceeds total'),row('R7','Group C','F7',250,0,2,2,180,50,0,125,125,20,'Held invalid ratio/facts'),row('R8','Group C','F8',3,1,1,1,0,0,1,1,1,3,'Ratio/reserve matched',calc=(1,1,1,0,3))]
    den=lambda r:f'G{r}+H{r}+I{r}'
    c=lambda r,j:f'QUOTIENT(F{r}*{j}{r},{den(r)})'
    def ck(r):
        F,G,H,I,J,K,L,M,N,O=[f'{x}{r}' for x in 'FGHIJKLMNO']
        return [(anyx(neg(pp(F)),*(neg(pp(x,'1000')) for x in [G,H,I]),*(neg(nn(x)) for x in [J,K,L,M,N,O])),'Held invalid ratio/facts')]+obs(r,15)+[(J+'+'+K+'>'+F,'Held use/reserve exceeds total'),(anyx(*(f'MOD({F}*{x},{den(r)})<>0' for x in [G,H,I])),'Held fractional division'),(anyx(*(c(r,x)+'<>'+y for x,y in zip('GHI',[L,M,N])),F+'-'+J+'-'+K+'<>'+O),'Held component/leftover claim mismatch')]
    states=['Ratio/reserve matched','Held component/leftover claim mismatch'];v=lambda r,x:on(r,'T',states,x)
    def run():return simple('bread-feed-ratio-integer-reserve-closure-audit','Bread Feed Ratio Integer Reserve Closure Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:integer(1000000),**ints([6,7,8],1000),**ints([9,10,11,12,13,14])},{**{j:'i' for j in range(5,15)}},['Fictional supplied total mass positive integer grams and three explicit positive integer ratio parts ≤1000; allocate exact total×part/sum, every division integer; no rounding. Separate recorded use and reserve nonnegative, sum ≤ total. Compare all three component claims and residual total−use−reserve with exact scope/version.','Ratio arithmetic only, not a recipe, actual feeding, schedule, handling, safety or purchase guidance.'],[(f'Calculated component {j+1} g',lambda r,a=a:v(r,c(r,a)),'i') for j,a in enumerate('GHI')]+[('Total use plus reserve g',lambda r:v(r,f'J{r}+K{r}'),'i'),('Calculated leftover g',lambda r:v(r,f'F{r}-J{r}-K{r}'),'i')])
    return derived(run,['Component 1 g','Component 2 g','Component 3 g'],[21,22,23])
FUNCS=[substitution,total_basis,inverse,classes,stages,ratio]
REFS=['https://www.etsy.com/listing/4593793060/sourdough-bread-calculator-excel','https://www.etsy.com/listing/4381751827/sourdough-bread-starter-recipe','https://payhip.com/b/WpLlX','https://foodgeek.io/en/bread-calculator/','https://www.etsy.com/listing/1782693775/printable-sourdough-baking-journal','https://sourdoughy.com/en/calculator']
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
