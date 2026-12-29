#!/usr/bin/env python3
"""Six original fictional review record arithmetic workbook templates by Peedeefff; requires XlsxWriter."""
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
            for word in (('Graph complete','Guide reachable','Edge valid') if slug=='digital-package-start-node-reachability-audit' else ('Drift claims matched','Spacing claims matched','Mask claims matched','FIFO claims matched','Mask offset matched','Run claims matched','Input valid')):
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













def nn(c,hi='100000'):return nonnegative(c,hi)
def pp(c,hi='100000'):return positiveint(c,hi)
def on(r,st,states,x):return f'IF({valid_choice(f"{st}{r}",states)},{x},"")'
def obs(r,start,unit):
    X,Y,Z,U,E=[f'{col(start+k)}{r}' for k in range(5)]
    return [(missing(X,Y,Z,U,E),'Held missing observation evidence'),(anyx(neg(exact(f'F{r}',q(unit))),neg(exact(f'B{r}',X)),neg(exact(f'C{r}',Y)),neg(exact(f'D{r}',Z)),neg(exact(f'F{r}',U))),'Held observed scope/version/unit mismatch'),(countid(col(start+4),E)+'>1','Held repeated observation evidence')]
def iv(js,hi=100000):return {j:integer(hi) for j in js}
def drift():
    f='Record ID|Scenario group|Revision|Anchor alias|Requirement|Unit alias|Planned anchor record ID|Anchor day D0|Planned anchor evidence|Actual record ID|Actual day C|Actual evidence|Interval 1 days|Interval 2 days|Claim first planned day|Claim next planned day|Claim actual-based next day|Claim signed drift days|Observed group|Observed revision|Observed anchor alias|Observed unit|Observation evidence'.split('|')
    def row(i,g,p,D,i1,i2,C,claim,st,m=1,id2=None,rev='V1',calc=('',)*6):return(i,g,'V1',p,'Required','day',p+'P',D,'EP'+p,id2 or p+'A',C,'EA'+p,i1,i2,*claim,g,rev,p,'day','E'+p,st,m,*calc)
    rows=[row('R1','Group A','S1',10,3,7,15,(13,20,22,2),'Drift claims matched',calc=(13,20,22,2,0,2)),row('R2','Group A','S2',10,3,7,15,(13,20,20,0),'Held drift claim mismatch',calc=(13,20,22,2,0,2)),row('R3','Group B','S3',10,3,7,12,(13,20,19,-1),'Drift claims matched',calc=(13,20,19,-1,1,0)),row('R4','Group B','S4',0,1,1,1,(1,2,2,0),'Drift claims matched',calc=(1,2,2,0,0,0)),row('','Group B','S5',10,3,7,15,(13,20,22,2),'Held missing record ID'),row('R6','Group C','S6',10,3,7,9,(13,20,16,-4),'Held invalid anchor/interval'),row('R7','Group C','S7',10,3,7,15,(13,20,22,2),'Held duplicate anchor identity',id2='S7P'),row('R8','Group C','S8',10,3,7,15,(13,20,22,2),'Held observed scope/version/unit mismatch',rev='V0')]
    first=lambda r:f'H{r}+M{r}';nxt=lambda r:f'H{r}+M{r}+N{r}';actual=lambda r:f'K{r}+N{r}';delta=lambda r:f'K{r}-({first(r)})'
    def ck(r):
        G,H,I,J,K,L,M,N,O,P,Q,R=[f'{x}{r}' for x in 'GHIJKLMNOPQR']
        return [(anyx(missing(G,I,J,L),neg(nn(H)),neg(nn(K)),K+'<'+H,neg(pp(M,'365')),neg(pp(N,'365')),*(neg(nn(c,'100730')) for c in [O,P,Q]),neg(valid_num(R,'-100730','100730',True))),'Held invalid anchor/interval'),(exact(G,J),'Held duplicate anchor identity'),(anyx(refs_unique(I,['I','L','W'])+'>1',refs_unique(L,['I','L','W'])+'>1'),'Held repeated record evidence')]+obs(r,18,'day')+[(anyx(first(r)+'<>'+O,nxt(r)+'<>'+P,actual(r)+'<>'+Q,delta(r)+'<>'+R),'Held drift claim mismatch')]
    states=['Drift claims matched','Held drift claim mismatch'];v=lambda r,z:on(r,'X',states,z)
    def run():return simple('study-planned-vs-actual-anchor-review-drift-audit','Study Planned Versus Actual Anchor Review Drift Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['day']),**iv([7,10]),**iv([12,13],365),**iv([14,15,16],100730),17:{'validate':'integer','criteria':'between','minimum':-100730,'maximum':100730},21:options(['day'])},{**{j:'i' for j in [7,10,12,13,14,15,16]},17:'a'},['Explicit fictional day indices D0,C with C≥D0, distinct planned and actual record IDs and evidence, positive intervals 1..365. F=D0+i1, N=F+i2, R=C+i2; signed drift R−N. Compare all four independent claims and exact scope/revision/unit.','Negative early drift retained, magnitude shown separately from late drift; no real student, schedule, notification, recommendation or academic prediction.'],[('Calculated first planned day',lambda r:v(r,first(r)),'i'),('Calculated next planned day',lambda r:v(r,nxt(r)),'i'),('Calculated actual-based next day',lambda r:v(r,actual(r)),'i'),('Signed drift days',lambda r:v(r,delta(r)),'a'),('Early drift magnitude days',lambda r:v(r,f'MAX(0,-({delta(r)}))'),'i'),('Late drift magnitude days',lambda r:v(r,f'MAX(0,{delta(r)})'),'i')])
    return derived(run,['Early drift magnitude days','Late drift magnitude days'],[29,30])
def backward():
    f='Record ID|Scenario group|Revision|Backward alias|Requirement|Unit alias|Deadline day E|Supplied start boundary S|Buffer days|Gap 1 days|Gap 2 days|Claim day r1|Claim day r2|Claim day r3|Claim signed slack|Claim feasible|Observed group|Observed revision|Observed backward alias|Observed unit|Observation evidence'.split('|')
    def row(i,g,p,E,S,b,g1,g2,claim,st,m=1,rev='V1',calc=('',)*7):return(i,g,'V1',p,'Required','day',E,S,b,g1,g2,*claim,g,rev,p,'day','E'+p,st,m,*calc)
    rows=[row('R1','Group A','B1',40,26,2,7,3,(28,35,38,2,'YES'),'Spacing claims matched',calc=(28,35,38,2,1,2,0)),row('R2','Group A','B2',40,29,2,7,3,(28,35,38,-1,'NO'),'Held infeasible slack',calc=(28,35,38,-1,0,0,1)),row('R3','Group B','B3',40,26,2,7,3,(30,35,38,4,'YES'),'Held spacing claim mismatch',calc=(28,35,38,2,1,2,0)),row('R4','Group B','B4',0,0,0,1,1,(-2,-1,0,-2,'NO'),'Held infeasible slack',calc=(-2,-1,0,-2,0,0,2)),row('','Group B','B5',40,26,2,7,3,(28,35,38,2,'YES'),'Held missing record ID'),row('R6','Group C','B6',40,26,2,0,3,(35,35,38,9,'YES'),'Held invalid spacing facts'),row('R7','Group C','B7',40,28,2,7,3,(28,35,38,0,'YES'),'Spacing claims matched',calc=(28,35,38,0,1,0,0)),row('R8','Group C','B8',40,26,2,7,3,(28,35,38,2,'YES'),'Held observed scope/version/unit mismatch',rev='V0')]
    r3=lambda r:f'G{r}-I{r}';r2=lambda r:f'{r3(r)}-K{r}';r1=lambda r:f'{r2(r)}-J{r}';slack=lambda r:f'{r1(r)}-H{r}'
    def ck(r):
        G,H,I,J,K,L,M,N,O,P=[f'{x}{r}' for x in 'GHIJKLMNOP']
        return [(anyx(neg(nn(G)),neg(nn(H)),neg(nn(I,'365')),neg(pp(J,'365')),neg(pp(K,'365')),*(neg(valid_num(c,'-101095','100000',True)) for c in [L,M,N,O]),neg(valid_choice(P,['YES','NO']))),'Held invalid spacing facts')]+obs(r,16,'day')+[(anyx(r1(r)+'<>'+L,r2(r)+'<>'+M,r3(r)+'<>'+N,slack(r)+'<>'+O,neg(exact(f'IF({slack(r)}>=0,"YES","NO")',P))),'Held spacing claim mismatch'),(slack(r)+'<0','Held infeasible slack')]
    states=['Spacing claims matched','Held spacing claim mismatch','Held infeasible slack'];v=lambda r,z:on(r,'V',states,z)
    def run():return simple('study-deadline-backward-spacing-slack-audit','Study Deadline Backward Spacing Slack Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['day']),**iv([6,7]),**iv([8,9,10],365),**{j:{'validate':'integer','criteria':'between','minimum':-101095,'maximum':100000} for j in [11,12,13,14]},15:options(['YES','NO']),19:options(['day'])},{**{j:'i' for j in [6,7,8,9,10]},**{j:'a' for j in [11,12,13,14]}},['Fictional deadline E and supplied start boundary S day indices, buffer b0..365 and gaps g1/g2 positive 1..365. Derive r3=E−b, r2=r3−g2, r1=r2−g1, signed slack=r1−S; feasibility slack≥0. Compare five independent claims. Negative indices/slack not clipped.','Truthful infeasible case held; no actual schedule, notification, academic or study advice.'],[('Calculated r1 day',lambda r:v(r,r1(r)),'a'),('Calculated r2 day',lambda r:v(r,r2(r)),'a'),('Calculated r3 day',lambda r:v(r,r3(r)),'a'),('Signed slack days',lambda r:v(r,slack(r)),'a'),('Feasible flag',lambda r:v(r,f'IF({slack(r)}>=0,1,0)'),'i'),('Nonnegative slack days',lambda r:v(r,f'MAX(0,{slack(r)})'),'i'),('Shortfall magnitude days',lambda r:v(r,f'MAX(0,-({slack(r)}))'),'i')])
    return derived(run,['Nonnegative slack days','Shortfall days'],[28,29])
def capacity():
    f=['Record ID','Scenario group','Revision','Capacity alias','Requirement','Unit alias','Capacity minutes']
    slots=[tuple(col(7+5*j+k) for k in range(5)) for j in range(3)]
    for j in range(3):f += [f'Item {j+1} ID',f'Item {j+1} position',f'Item {j+1} minutes',f'Item {j+1} priority',f'Item {j+1} evidence']
    f+=['Claim selected mask','Claim priority total','Claim selected count','Claim selected minutes','Observed group','Observed revision','Observed capacity alias','Observed unit','Observation evidence','Input review','Known required marker']
    f += [f'Candidate mask {j} lex score' for j in range(8)]+['Calculated best mask','Calculated priority','Calculated item count','Calculated minutes','Final review']
    # 31 input A:AE; AF gate, AG marker, AH:AO score, AP:AS choices AT final
    def row(i,g,p,cap,items,claim,gate='Input valid',m=1,id3=None,rev='V1'):
        vals=[]
        for j,(pos,mins,prio) in enumerate(items):vals += [id3 if j==2 and id3 else p+'I'+str(j+1),pos,mins,prio,'E'+p+str(j)]
        scores=[]
        for mask in range(8):
            sel=[x for j,x in enumerate(items) if mask&(1<<j)];mi=sum(x[1] for x in sel);pr=sum(x[2] for x in sel);ct=len(sel)
            scores.append(pr*100000000+ct*10000000+(3000-mi)*10+7-mask if mi<=cap and gate=='Input valid' else '')
        if gate=='Input valid':
            best=max(range(8),key=lambda j:scores[j] if isinstance(scores[j],int) else -1);sel=[x for j,x in enumerate(items) if best&(1<<j)];out=(best,sum(x[2] for x in sel),len(sel),sum(x[1] for x in sel));st='Mask claims matched' if out==claim else 'Held mask claim mismatch'
        else:out=('','','','');st=gate
        return(i,g,'V1',p,'Required','minute',cap,*vals,*claim,g,rev,p,'minute','OBS'+p,gate,m,*scores,*out,st)
    sample=[(1,20,8),(2,15,6),(3,10,6)]
    rows=[row('R1','Group A','C1',25,sample,(6,12,2,25)),row('R2','Group A','C2',25,sample,(1,8,1,20)),row('R3','Group B','C3',0,sample,(0,0,0,0)),row('R4','Group B','C4',10,[(1,10,5),(2,10,5),(3,10,5)],(1,5,1,10)),row('','Group B','C5',25,sample,(6,12,2,25),'Held missing record ID'),row('R6','Group C','C6',25,[(1,20,8),(1,15,6),(3,10,6)],(6,12,2,25),'Held invalid item/positions'),row('R7','Group C','C7',25,sample,(6,12,2,25),'Held duplicate item alias',id3='C7I1'),row('R8','Group C','C8',25,sample,(6,12,2,25),'Held observed scope/version/unit mismatch',rev='V0')]
    def gate(r):
        A,B,C,D,E,F,G=[f'{x}{r}' for x in 'ABCDEFG']
        ids=[f'{s[0]}{r}' for s in slots];evs=[f'{s[4]}{r}' for s in slots]
        return ladder([(countid('A',A)+'>1','Held duplicate record ID'),(missing(B,C,D),'Held missing scenario key'),(neg(valid_choice(E,['Required','Optional'])),'Held unclassified role'),(group_count(keys(r,'BCD'))+'>1','Held duplicate scenario key'),(anyx(neg(nn(G,'3000')),missing(*ids,*evs),*(anyx(neg(pp(f'{s[1]}{r}','3')),f'{s[1]}{r}<>{j+1}',neg(pp(f'{s[2]}{r}','1000')),neg(nn(f'{s[3]}{r}','100'))) for j,s in enumerate(slots)),neg(nn(f'W{r}','7')),neg(nn(f'X{r}','300')),neg(nn(f'Y{r}','3')),neg(nn(f'Z{r}','3000'))),'Held invalid item/positions'),(anyx(*(exact(a,b) for j,a in enumerate(ids) for b in ids[j+1:])),'Held duplicate item alias'),(anyx(*(refs_unique(e,[s[4] for s in slots]+['AE'])+'>1' for e in evs)),'Held repeated item evidence')]+obs(r,26,'minute'),'Input valid')
    def val(r,mask,j):return '+'.join(f'{s[j]}{r}' for k,s in enumerate(slots) if mask&(1<<k)) or '0'
    def score(r,mask):
        mi=val(r,mask,2);pr=val(r,mask,3);ct=sum(bool(mask&(1<<k)) for k in range(3))
        return f'IF(({mi})<=G{r},({pr})*100000000+{ct}*10000000+(3000-({mi}))*10+7-{mask},"")'
    def onr(r,z):return f'IF(AF{r}="Input valid",{z},"")'
    fs={31:(review_guard(gate,'AE'),cached(31)),32:(checked_guard(lambda r:marker(r,'BCD','E'),'AF'),cached(32))}
    for j in range(8):fs[33+j]=(checked_guard(lambda r,k=j:onr(r,score(r,k)),'AF'),cached(33+j))
    fs[41]=(checked_guard(lambda r:onr(r,f'7-MOD(MAX(AH{r}:AO{r}),10)'),'AF'),cached(41))
    def decode(r,j):
        if j==0:return '+'.join(f'IF(MOD(QUOTIENT(AP{r},{1<<k}),2)=1,1,0)' for k in range(3))
        return '+'.join(f'IF(MOD(QUOTIENT(AP{r},{1<<k}),2)=1,{s[j]}{r},0)' for k,s in enumerate(slots))
    fs[42]=(checked_guard(lambda r:onr(r,decode(r,3)),'AF'),cached(42));fs[43]=(checked_guard(lambda r:onr(r,decode(r,0)),'AF'),cached(43));fs[44]=(checked_guard(lambda r:onr(r,decode(r,2)),'AF'),cached(44))
    fs[45]=(checked_guard(lambda r:f'IF(AF{r}<>"Input valid",AF{r},IF(AND(AP{r}=W{r},AQ{r}=X{r},AR{r}=Y{r},AS{r}=Z{r}),"Mask claims matched","Held mask claim mismatch"))','AF'),cached(45))
    groups=['Group A','Group B','Group C'];k=[metric('Known required scenario keys',f'=SUM({rng("AG")})',8,'i'),metric('Matched mask scenarios','='+row_count('AT','Mask claims matched'),3,'i'),metric('Held scenarios','='+held_count('AT'),5,'i')]
    def gs(r,j):
        n=f'COUNTIFS({rng("B")},B{r},{rng("AF")},"Input valid")'
        return f'=IF({n}=0,"",SUMIFS({rng("AS" if j==0 else "G")},{rng("B")},B{r},{rng("AF")},"Input valid"))'
    def gv(g,j):
        vals=[x[44 if j==0 else 6] for x in rows if x[1]==g and x[31]=='Input valid'];return sum(vals) if vals else ''
    return make('Study Three Item Indivisible Capacity Mask Audit','study-three-item-indivisible-capacity-mask-audit','Synthetic three-item mask arithmetic only.',f,rows,fs,{4:options(['Required','Optional']),5:options(['minute']),6:integer(3000),**iv([8,13,18],3),**iv([9,14,19],1000),**iv([10,15,20],100),22:integer(7),23:integer(300),24:integer(3),25:integer(3000),29:options(['minute'])},{**{j:'i' for j in [6,8,9,10,13,14,15,18,19,20,22,23,24,25,*range(32,45)]}},k,groups,['Selected minutes','Capacity minutes'],gs,gv,['Exactly three synthetic indivisible items, distinct IDs/evidence and explicit positions1–3, weights 1,2,4. Positive minutes1–1000, priority0–100, cap0–3000. Enumerate all masks0–7; max priority, then count, then min minutes and lowest mask. Integer encoded score pr×1e8+count×1e7+(3000−minutes)×10+7−mask; invalid candidates blank.','Empty mask valid; compare independent mask/priority/count/minute claims. No actual recommendation, study planning, schedule, academic record or predictions.'],chart_title='Selected minutes vs supplied capacity')

def fifo():
    f='Record ID|Scenario group|Revision|Cohort alias|Requirement|Unit alias|Opening cohort ID|Opening backlog count|Opening evidence|Day 1 cohort ID|Day 1 arrivals|Day 1 capacity|Day 1 evidence|Day 2 cohort ID|Day 2 arrivals|Day 2 capacity|Day 2 evidence|Claim opening remaining|Claim day1 cohort remaining|Claim day2 cohort remaining|Claim end day1|Claim end day2|Claim unused capacity day1|Claim unused capacity day2|Observed group|Observed revision|Observed cohort alias|Observed unit|Observation evidence'.split('|')
    def row(i,g,p,B,A1,A2,C1,C2,claim,st,m=1,id2=None,rev='V1',calc=('',)*10):return(i,g,'V1',p,'Required','count',p+'OPEN',B,'EO'+p,p+'D1',A1,C1,'E1'+p,id2 or p+'D2',A2,C2,'E2'+p,*claim,g,rev,p,'count','OBS'+p,st,m,*calc)
    rows=[row('R1','Group A','B1',6,5,4,8,5,(0,0,2,3,2,0,0),'FIFO claims matched',calc=(0,3,3,0,0,2,2,0,0,13)),row('R2','Group A','B2',1,1,6,5,2,(0,0,4,0,4,3,0),'FIFO claims matched',calc=(0,0,0,0,0,4,4,3,0,4)),row('R3','Group B','B3',1,1,6,5,2,(0,0,1,0,1,3,0),'Held FIFO claim mismatch',calc=(0,0,0,0,0,4,4,3,0,4)),row('R4','Group B','B4',5,2,3,0,0,(5,2,3,7,10,0,0),'FIFO claims matched',calc=(5,2,7,5,2,3,10,0,0,0)),row('','Group B','B5',6,5,4,8,5,(0,0,2,3,2,0,0),'Held missing record ID'),row('R6','Group C','B6',6,5,4,8,5,(0,0,2,3,2,0,0),'Held duplicate cohort identity',id2='B6D1'),row('R7','Group C','B7',6,5,4,'',5,(0,0,2,3,2,0,0),'Held invalid cohort facts'),row('R8','Group C','B8',6,5,4,8,5,(0,0,2,3,2,0,0),'Held observed scope/version/unit mismatch',rev='V0')]
    o1=lambda r:f'MAX(0,H{r}-L{r})';a1=lambda r:f'MAX(0,K{r}-MAX(0,L{r}-H{r}))';end1=lambda r:f'{o1(r)}+{a1(r)}';u1=lambda r:f'MAX(0,L{r}-H{r}-K{r})'
    o2=lambda r:f'MAX(0,({o1(r)})-P{r})';a12=lambda r:f'MAX(0,({a1(r)})-MAX(0,P{r}-({o1(r)})))';a2=lambda r:f'MAX(0,O{r}-MAX(0,P{r}-({o1(r)})-({a1(r)})))';end2=lambda r:f'{o2(r)}+{a12(r)}+{a2(r)}';u2=lambda r:f'MAX(0,P{r}-({end1(r)})-O{r})'
    served=lambda r:f'H{r}+K{r}+O{r}-({end2(r)})'
    def ck(r):
        G,H,I,J,K,L,M,N,O,P,Q=[f'{x}{r}' for x in 'GHIJKLMNOPQ']
        return [(anyx(missing(G,I,J,M,N,Q),*(neg(nn(c,'1000000')) for c in [H,K,L,O,P]),*(neg(nn(f'{c}{r}','3000000')) for c in ['R','S','T','U','V','W','X'])),'Held invalid cohort facts'),(anyx(exact(G,J),exact(G,N),exact(J,N)),'Held duplicate cohort identity'),(anyx(*(refs_unique(c,['I','M','Q','AC'])+'>1' for c in [I,M,Q])),'Held repeated cohort evidence')]+obs(r,24,'count')+[(anyx(*(fn(r)+f'<>{c}{r}' for fn,c in zip([o2,a12,a2,end1,end2,u1,u2],'RSTUVWX'))),'Held FIFO claim mismatch')]
    states=['FIFO claims matched','Held FIFO claim mismatch'];v=lambda r,z:on(r,'AD',states,z)
    def run():return simple('study-two-day-fifo-review-backlog-cohort-audit','Study Two Day FIFO Review Backlog Cohort Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['count']),**iv([7,10,11,14,15],1000000),**iv(range(17,24),3000000),27:options(['count'])},{**{j:'i' for j in [7,10,11,14,15,*range(17,24)]}},['Fictional opening, day1, day2 independent distinct cohort IDs/evidence, explicit nonnegative counts/capacities. Day1 FIFO opening then new day1. Day2 remaining opening then day1 then day2, unused day1 capacity not carried. Compute each remaining cohort and both day-end counts, unused capacity and served count.','Seven independent claims and exact scope/version/unit. No real review task, actual schedule, recommendation, student record or notifications.'],[(label,lambda r,fn=fn:v(r,fn(r)),'i') for label,fn in [('Opening remaining day 1',o1),('Day1 cohort remaining day 1',a1),('End day1 backlog',end1),('Opening remaining day2',o2),('Day1 cohort remaining day2',a12),('Day2 cohort remaining',a2),('End day2 backlog',end2),('Unused capacity day1',u1),('Unused capacity day2',u2),('Total served count',served)]])
    return derived(run,['End day 1 backlog','End day 2 backlog'],[33,37])
def week():
    f=['Record ID','Scenario group','Revision','Mask alias','Requirement','Unit alias','Anchor day D','Eligible day offset K']+[f'Flag weekday {j}' for j in range(7)]+['Claim eligible count m','Claim full weeks q','Claim eligible offset rank r','Claim elapsed days','Claim due day','Observed group','Observed revision','Observed mask alias','Observed unit','Observation evidence','Input review','Known required marker']
    f += [f'Cumulative eligible through next offset {j}' for j in range(1,8)]+['Calculated eligible count m','Calculated full weeks q','Calculated rank r','Calculated offset h','Calculated elapsed days','Calculated due day','Final review']
    # 25 inputs A:Y, Z gate AA marker, AB:AH cum, AI m AJ q AK r AL h AM elapsed AN due AO final.
    def row(i,g,p,D,K,mask,claim,gate='Input valid',m=1,rev='V1'):
        if gate=='Input valid':
            cnt=sum(mask);q=(K-1)//cnt;r=(K-1)%cnt+1;vals=[];curr=0
            for k in range(1,8):curr+=mask[(D+k)%7];vals.append(curr)
            h=vals.index(r)+1;elapsed=7*q+h;due=D+elapsed;out=(cnt,q,r,elapsed,due);st='Mask offset matched' if out==claim else 'Held offset claim mismatch';tail=vals+[cnt,q,r,h,elapsed,due,st]
        else:tail=['']*13+[gate]
        return(i,g,'V1',p,'Required','day',D,K,*mask,*claim,g,rev,p,'day','E'+p,gate,m,*tail)
    mask=[1,1,1,1,1,0,0]
    rows=[row('R1','Group A','W1',4,3,mask,(5,0,3,5,9)),row('R2','Group A','W2',4,3,mask,(5,0,3,3,7)),row('R3','Group B','W3',0,7,[1]*7,(7,0,7,7,7)),row('R4','Group B','W4',0,2,[1,0,0,0,0,0,0],(1,1,1,14,14)),row('','Group B','W5',4,3,mask,(5,0,3,5,9),'Held missing record ID'),row('R6','Group C','W6',4,3,[0]*7,(0,0,0,0,0),'Held all-zero mask'),row('R7','Group C','W7',4,3,[1,2,1,1,1,0,0],(5,0,3,5,9),'Held invalid flags/claims'),row('R8','Group C','W8',4,3,mask,(5,0,3,5,9),'Held observed scope/version/unit mismatch',rev='V0')]
    def gate(r):
        A,B,C,D,E,F,G,H=[f'{x}{r}' for x in 'ABCDEFGH']
        return ladder([(countid('A',A)+'>1','Held duplicate record ID'),(missing(B,C,D),'Held missing mask key'),(neg(valid_choice(E,['Required','Optional'])),'Held unclassified role'),(group_count(keys(r,'BCD'))+'>1','Held duplicate mask key'),(anyx(neg(nn(G)),neg(pp(H,'1000')),*(neg(nn(f'{c}{r}','1')) for c in 'IJKLMNO'),neg(nn(f'P{r}','7')),neg(nn(f'Q{r}','1000')),neg(nn(f'R{r}','7')),neg(nn(f'S{r}','7000')),neg(nn(f'T{r}','107000'))),'Held invalid flags/claims')]+obs(r,20,'day')+[(f'SUM(I{r}:O{r})=0','Held all-zero mask')],'Input valid')
    onr=lambda r,z:f'IF(Z{r}="Input valid",{z},"")'
    fs={25:(review_guard(gate,'Y'),cached(25)),26:(checked_guard(lambda r:marker(r,'BCD','E'),'Z'),cached(26))}
    for j in range(7):fs[27+j]=(checked_guard(lambda r,k=j+1:onr(r,'+'.join(f'INDEX(I{r}:O{r},1,MOD(G{r}+{n},7)+1)' for n in range(1,k+1))),'Z'),cached(27+j))
    fs[34]=(checked_guard(lambda r:onr(r,f'SUM(I{r}:O{r})'),'Z'),cached(34))
    fs[35]=(checked_guard(lambda r:onr(r,f'QUOTIENT(H{r}-1,AI{r})'),'Z'),cached(35))
    fs[36]=(checked_guard(lambda r:onr(r,f'MOD(H{r}-1,AI{r})+1'),'Z'),cached(36))
    fs[37]=(checked_guard(lambda r:onr(r,f'MATCH(AK{r},AB{r}:AH{r},0)'),'Z'),cached(37))
    fs[38]=(checked_guard(lambda r:onr(r,f'7*AJ{r}+AL{r}'),'Z'),cached(38))
    fs[39]=(checked_guard(lambda r:onr(r,f'G{r}+AM{r}'),'Z'),cached(39))
    fs[40]=(checked_guard(lambda r:f'IF(Z{r}<>"Input valid",Z{r},IF(AND(AI{r}=P{r},AJ{r}=Q{r},AK{r}=R{r},AM{r}=S{r},AN{r}=T{r}),"Mask offset matched","Held offset claim mismatch"))','Z'),cached(40))
    groups=['Group A','Group B','Group C'];k=[metric('Known required mask keys',f'=SUM({rng("AA")})',8,'i'),metric('Matched offset records','='+row_count('AO','Mask offset matched'),3,'i'),metric('Held rows','='+held_count('AO'),5,'i')]
    def gs(r,j):
        n=f'COUNTIFS({rng("B")},B{r},{rng("Z")},"Input valid")'
        return f'=IF({n}=0,"",SUMIFS({rng(["AM","S"][j])},{rng("B")},B{r},{rng("Z")},"Input valid"))'
    def gv(g,j):
        vals=[x[[38,18][j]] for x in rows if x[1]==g and x[25]=='Input valid'];return sum(vals) if vals else ''
    return make('Study Week Mask Eligible Day Offset Audit','study-week-mask-eligible-day-offset-audit','Fictional day-index mask arithmetic only.',f,rows,fs,{4:options(['Required','Optional']),5:options(['day']),6:integer(100000),7:integer(1000),**{j:options(['0','1']) for j in []},**iv(range(8,15),1),15:integer(7),16:integer(1000),17:integer(7),18:integer(7000),19:integer(107000),23:options(['day'])},{**{j:'i' for j in [6,7,*range(8,20),*range(26,40)]}},k,groups,['Calculated elapsed days','Claimed elapsed days'],gs,gv,['Explicit synthetic day index D≥0, seven numeric flags 0/1 for day-index modulo7 (weekday labels 0..6), at least one 1, and Kth eligible day strictly after D (K1..1000). m=sum flags, q=floor((K−1)/m), r=(K−1)%m+1. First cumulative eligible offset reaching r among next seven days, h; elapsed 7q+h, due D+elapsed.','Five independent claims and scope/version/unit. No real calendar, studying, academic plan, recommendation or notification.'],chart_title='Calculated versus claimed elapsed days')
def runs():
    f=['Record ID','Scenario group','Revision','Sequence alias','Requirement','Unit alias','Role A alias','Role B alias','Maximum run bound']
    slots=[tuple(col(9+4*j+k) for k in range(4)) for j in range(6)]
    for j in range(6):f += [f'Position {j+1} record ID',f'Position {j+1} index',f'Position {j+1} role alias',f'Position {j+1} evidence']
    f+=['Claim role A count','Claim role B count','Claim transitions','Claim longest run','Claim within bound','Observed group','Observed revision','Observed sequence alias','Observed unit','Observation evidence']
    def row(i,g,p,seq,bound,claim,st,m=1,id6=None,rev='V1',calc=('',)*5):
        vals=[]
        for j,a in enumerate(seq):vals += [id6 if j==5 and id6 else p+'I'+str(j+1),j+1,a,'E'+p+str(j)]
        return(i,g,'V1',p,'Required','position','A','B',bound,*vals,*claim,g,rev,p,'position','OBS'+p,st,m,*calc)
    rows=[row('R1','Group A','S1','AABABB',2,(3,3,3,2,'YES'),'Run claims matched',calc=(3,3,3,2,1)),row('R2','Group A','S2','AABABB',1,(3,3,3,2,'NO'),'Held run bound exceedance',calc=(3,3,3,2,0)),row('R3','Group B','S3','AABABB',2,(3,3,2,2,'YES'),'Held run claim mismatch',calc=(3,3,3,2,1)),row('R4','Group B','S4','AAAAAA',6,(6,0,0,6,'YES'),'Run claims matched',calc=(6,0,0,6,1)),row('','Group B','S5','AABABB',2,(3,3,3,2,'YES'),'Held missing record ID'),row('R6','Group C','S6','AABABB',2,(3,3,3,2,'YES'),'Held duplicate record identity',id6='S6I1'),row('R7','Group C','S7','AABXBB',2,(3,3,3,2,'YES'),'Held invalid slot/role'),row('R8','Group C','S8','ABABAB',1,(3,3,5,1,'YES'),'Run claims matched',calc=(3,3,5,1,1))]
    roles=lambda r:[f'{s[2]}{r}' for s in slots]
    count=lambda r,c:'+'.join(f'IF(EXACT({a},{c}{r}),1,0)' for a in roles(r))
    transitions=lambda r:'+'.join(f'IF(NOT(EXACT({a},{b})),1,0)' for a,b in zip(roles(r),roles(r)[1:]))
    def longest(r):
        rr=roles(r);terms=['1']
        for j in range(5):
            z=str(6-j)
            for k in reversed(range(j,5)):z=f'IF({exact(rr[k],rr[k+1])},{z},{k-j+1})'
            terms.append(z)
        return 'MAX('+','.join(terms)+')'
    def ck(r):
        G,H,I=[f'{x}{r}' for x in 'GHI'];ids=[f'{s[0]}{r}' for s in slots];evs=[f'{s[3]}{r}' for s in slots]
        # exact literal short criteria; wildcard characters explicitly held; no >8192 formula from repeated escaping.
        safe_ids=ids+evs+[f'AQ{r}'];joined='&'.join(safe_ids)
        badchar=anyx(*(f'ISNUMBER(FIND("{ch}",{joined}))' for ch in '*?~'))
        short=lambda c,cols:'+'.join(f'COUNTIF({rng(x).split("!")[-1]},"="&{c})' for x in cols)
        return [(anyx(missing(G,H,*ids,*evs),exact(G,H),neg(pp(I,'6')),badchar,*(neg(pp(f'{s[1]}{r}','6')) for s in slots),*(f'{s[1]}{r}<>{j+1}' for j,s in enumerate(slots)),*(neg(anyx(exact(v,G),exact(v,H))) for v in roles(r)),*(neg(nn(f'{c}{r}','6')) for c in ['AH','AI','AJ','AK']),neg(valid_choice(f'AL{r}',['YES','NO']))),'Held invalid slot/role'),(anyx(*(short(a,[s[0] for s in slots])+'>1' for a in ids)),'Held duplicate record identity'),(anyx(*(short(e,[s[3] for s in slots]+['AQ'])+'>1' for e in evs)),'Held repeated slot evidence')]+obs(r,38,'position')+[(anyx(count(r,'G')+f'<>AH{r}',count(r,'H')+f'<>AI{r}',transitions(r)+f'<>AJ{r}',longest(r)+f'<>AK{r}',neg(exact(f'IF({longest(r)}<=I{r},"YES","NO")',f'AL{r}'))),'Held run claim mismatch'),(longest(r)+f'>I{r}','Held run bound exceedance')]
    states=['Run claims matched','Held run claim mismatch','Held run bound exceedance'];v=lambda r,z:on(r,'AR',states,z)
    def run():return simple('study-six-position-topic-run-transition-audit','Study Six Position Topic Run Transition Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['position']),8:integer(6),**{10+4*j:integer(6) for j in range(6)},**iv([33,34,35,36],6),37:options(['YES','NO']),41:options(['position'])},{8:'i',**{10+4*j:'i' for j in range(6)},**{j:'i' for j in [33,34,35,36]}},['Exactly six fictional ordered position records, IDs/evidence distinct, indices 1..6 explicit. Two distinct role aliases, each slot exactly one role. Wildcard * ? ~ in record ID/evidence held. Count A/B, adjacent changes, longest contiguous same-role run, compare bound 1..6 and all five independent claims.','Truthful out-of-bound held. No recommendation about learning order, real students, study schedules, notifications or outcomes.'],[('Role A count',lambda r:v(r,count(r,'G')),'i'),('Role B count',lambda r:v(r,count(r,'H')),'i'),('Adjacent transitions',lambda r:v(r,transitions(r)),'i'),('Longest same-role run',lambda r:v(r,longest(r)),'i'),('Within bound flag',lambda r:v(r,f'IF({longest(r)}<=I{r},1,0)'),'i')])
    return derived(run,['Role A positions','Role B positions','Longest run positions'],[45,46,48])
FUNCS=[drift,backward,capacity,fifo,week,runs]
REFS=['https://www.reddit.com/r/studying/comments/1xbnr6c/app_to_track_when_i_need_to_revise_for_spaced/','https://payhip.com/b/QHK0q','https://aneshram.gumroad.com/l/exam_study_tracker','https://www.notion.com/en-gb/templates/spaced-repetition-scheduler','https://examdecoded.io/tools/templates/spaced-repetition-tracker/','https://www.etsy.com/listing/4558012025/exam-study-planner-excel-google-sheets']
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
