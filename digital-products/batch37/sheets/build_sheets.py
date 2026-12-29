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
            for word in (('Graph complete','Guide reachable','Edge valid') if slug=='digital-package-start-node-reachability-audit' else ('Window claims matched','Airtime claims matched','Playlist claims matched','Partition claims matched','Phase claims matched','Counter claims matched','Input valid')):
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









def nn(c,hi='1000000000'):return nonnegative(c,hi)
def pp(c,hi='1000000000'):return positiveint(c,hi)
def on(r,st,states,x):return f'IF({valid_choice(f"{st}{r}",states)},{x},"")'
def obs(r,start):
    X,Y,Z,E=[f'{col(start+k)}{r}' for k in range(4)]
    return [(missing(X,Y,Z,E),'Held missing observation evidence'),(anyx(neg(exact(f'B{r}',X)),neg(exact(f'C{r}',Y)),neg(exact(f'D{r}',Z))),'Held observed scope/version mismatch'),(countid(col(start+3),E)+'>1','Held repeated observation evidence')]
def iv(js,hi=1000000000):return {j:integer(hi) for j in js}
def periodic():
    f='Record ID|Scenario group|Revision|Slot audit alias|Requirement|Epoch seconds|Cycle seconds|Slot offset seconds|Slot duration seconds|Window start seconds|Window end exclusive seconds|Claim complete play count|Claim first start seconds|Claim last start seconds|Observed group|Observed revision|Observed slot alias|Observation evidence'.split('|')
    def row(i,g,p,e,L,o,d,a,b,cn,cf,cl,st,m=1,rev='V1',calc=('',)*5):return(i,g,'V1',p,'Required',e,L,o,d,a,b,cn,cf,cl,g,rev,p,'E'+p,st,m,*calc)
    rows=[row('R1','Group A','S1',0,60,10,8,17,137,1,70,70,'Window claims matched',calc=(1,1,1,70,70)),row('R2','Group A','S2',0,60,10,8,17,137,2,70,130,'Held window claim mismatch',calc=(1,1,1,70,70)),row('R3','Group B','S3',0,60,10,8,17,138,2,70,130,'Window claims matched',calc=(1,2,2,70,130)),row('R4','Group B','S4',100,60,10,8,0,10,0,'','','Window claims matched',calc=(0,-2,0,'','')),row('','Group B','S5',0,60,10,8,17,137,1,70,70,'Held missing record ID'),row('R6','Group C','S6',0,60,55,8,17,137,1,70,70,'Held invalid slot/window'),row('R7','Group C','S7',0,60,10,8,0,5,0,10,10,'Held contradictory zero-count claim',calc=(0,-1,0,'','')),row('R8','Group C','S8',0,60,10,8,10,18,1,10,10,'Window claims matched',calc=(0,0,1,10,10))]
    base=lambda r:f'F{r}+H{r}'
    kmin=lambda r:f'IF(J{r}<={base(r)},0,QUOTIENT(J{r}-({base(r)})+G{r}-1,G{r}))'
    def kmax(r):
        n=f'K{r}-I{r}-({base(r)})';return f'IF({n}>=0,QUOTIENT({n},G{r}),-QUOTIENT(-({n})+G{r}-1,G{r}))'
    count=lambda r:f'MAX(0,({kmax(r)})-({kmin(r)})+1)'
    first=lambda r:f'{base(r)}+({kmin(r)})*G{r}'
    last=lambda r:f'{base(r)}+({kmax(r)})*G{r}'
    def ck(r):
        F,G,H,I,J,K,L,M,N=[f'{x}{r}' for x in 'FGHIJKLMN']
        return [(anyx(*(neg(nn(c)) for c in [F,H,J,K,L]),neg(pp(G)),neg(pp(I)),H+'+'+I+'>'+G,J+'>='+K),'Held invalid slot/window')]+obs(r,14)+[(allx(L+'=0',anyx(neg(blank(M)),neg(blank(N)))),'Held contradictory zero-count claim'),(allx(L+'>0',anyx(neg(nn(M,'2000000000')),neg(nn(N,'2000000000')))),'Held invalid first/last claim'),(anyx(count(r)+'<>'+L,allx(count(r)+'>0',anyx(first(r)+'<>'+M,last(r)+'<>'+N))),'Held window claim mismatch')]
    states=['Window claims matched','Held window claim mismatch','Held contradictory zero-count claim'];v=lambda r,z:on(r,'S',states,z)
    def run():return simple('signage-periodic-slot-complete-play-window-audit','Signage Periodic Slot Complete Play Window Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**iv(range(5,14),2000000000)},{**{j:'i' for j in range(5,14)}},['Fictional seconds: epoch e≥0, cycle L>0, offset o≥0 and duration d>0, o+d≤L. Starts e+o+kL with integer k≥0. Complete play in half-open observation window [a,b) requires start≥a and end≤b. Exact kMin and kMax via integer ceil/floor; count=max(0,kMax−kMin+1).','First/last start blank if no complete plays; compare independent claimed count and boundary starts. No actual schedule, hardware, advertising, playback or audience claim.'],[('First eligible cycle index',lambda r:v(r,kmin(r)),'i'),('Last eligible cycle index',lambda r:v(r,kmax(r)),'a'),('Calculated complete play count',lambda r:v(r,count(r)),'i'),('Calculated first start seconds',lambda r:v(r,f'IF({count(r)}>0,{first(r)},"")'),'i'),('Calculated last start seconds',lambda r:v(r,f'IF({count(r)}>0,{last(r)},"")'),'i')])
    # Compare counted and independent claimed complete plays only on exactly the assessable rows.
    old=globals()['make']
    def wrap(*args,**kw):
        a=list(args);rows=a[4];a[10]=['Calculated complete plays','Claimed complete plays']
        def gs(r,j):return '='+ '+'.join(f'SUMIFS({rng("W" if j==0 else "L")},{rng("B")},B{r},{rng("S")},{q(s)})' for s in states)
        a[11]=gs;a[12]=lambda g,j:sum(x[22 if j==0 else 11] for x in rows if x[1]==g and x[18] in states);kw['chart_title']='Calculated versus claimed complete-play counts';return old(*a,**kw)
    globals()['make']=wrap
    try:return run()
    finally:globals()['make']=old
def airtime():
    f='Record ID|Scenario group|Revision|Airtime alias|Requirement|Target alias|Target duration seconds|Target occurrences|House alias|House duration seconds|House occurrences|Filler alias|Filler duration seconds|Filler occurrences|Claim target airtime seconds|Claim full airtime seconds|Claim target airtime bps|Observed group|Observed revision|Observed airtime alias|Observation evidence|Target evidence|House evidence|Filler evidence'.split('|')
    def row(i,g,p,d1,c1,d2,c2,d3,c3,n,t,b,st,m=1,rev='V1',calc=('',)*7):return(i,g,'V1',p,'Required','Target',d1,c1,'House',d2,c2,'Filler',d3,c3,n,t,b,g,rev,p,'E'+p,'ET'+p,'EH'+p,'EF'+p,st,m,*calc)
    rows=[row('R1','Group A','A1',10,2,15,1,5,2,20,45,4444,'Airtime claims matched',calc=(20,15,10,45,4444,5,4000)),row('R2','Group A','A2',10,2,15,1,5,2,20,45,4000,'Held airtime claim mismatch',calc=(20,15,10,45,4444,5,4000)),row('R3','Group B','A3',10,0,15,1,5,0,0,15,0,'Airtime claims matched',calc=(0,15,0,15,0,1,0)),row('','Group B','A4',10,2,15,1,5,2,20,45,4444,'Held missing record ID'),row('R5','Group C','A5',10,0,15,0,5,0,0,0,0,'Held zero full airtime'),row('R6','Group C','A6',0,2,15,1,5,2,0,25,0,'Held invalid airtime facts'),row('R7','Group C','A7',10,1,10,1,10,1,10,30,3333,'Airtime claims matched',calc=(10,10,10,30,3333,3,3333))]
    tar=lambda r:f'G{r}*H{r}';house=lambda r:f'J{r}*K{r}';fill=lambda r:f'M{r}*N{r}';full=lambda r:f'{tar(r)}+{house(r)}+{fill(r)}';bps=lambda r:f'QUOTIENT(10000*({tar(r)}),{full(r)})'
    def ck(r):
        F,G,H,I,J,K,L,M,N,O,P,Q=[f'{x}{r}' for x in 'FGHIJKLMNOPQ']
        return [(anyx(missing(F,I,L),exact(F,I),exact(F,L),exact(I,L),*(neg(pp(c,'100000')) for c in [G,J,M]),*(neg(nn(c,'100000')) for c in [H,K,N]),neg(nn(O,'10000000000')),neg(nn(P,'30000000000')),neg(nn(Q,'10000'))),'Held invalid airtime facts') ]+obs(r,17)+[(anyx(missing(f'V{r}',f'W{r}',f'X{r}'),*(refs_unique(f'{c}{r}',['U','V','W','X'])+'>1' for c in 'VWX')),'Held missing/repeated role evidence'),(full(r)+'=0','Held zero full airtime'),(anyx(tar(r)+'<>'+O,full(r)+'<>'+P,bps(r)+'<>'+Q),'Held airtime claim mismatch')]
    states=['Airtime claims matched','Held airtime claim mismatch'];v=lambda r,z:on(r,'Y',states,z)
    def run():return simple('signage-unequal-slot-airtime-denominator-audit','Signage Unequal Slot Airtime Denominator Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**iv([6,7,9,10,12,13],100000),14:integer(10000000000),15:integer(30000000000),16:integer(10000)},{**{j:'i' for j in [6,7,9,10,12,13,14,15,16]}},['Three distinct fictional target/house/filler aliases; positive whole duration seconds per occurrence, explicit nonnegative occurrence count. Multiply each duration×count, full airtime sum positive. Target airtime whole bps floor(10000×target/full), independent target/full/bps claims.','Separate occurrence share diagnostic may differ with unequal durations. No actual advertising schedules, playback counts, audience measurement, billing or hardware.'],[('Target airtime seconds',lambda r:v(r,tar(r)),'i'),('House airtime seconds',lambda r:v(r,house(r)),'i'),('Filler airtime seconds',lambda r:v(r,fill(r)),'i'),('Full airtime seconds',lambda r:v(r,full(r)),'i'),('Target airtime whole bps',lambda r:v(r,bps(r)),'i'),('Full occurrence count',lambda r:v(r,f'H{r}+K{r}+N{r}'),'i'),('Target occurrence-share whole bps',lambda r:v(r,f'QUOTIENT(10000*H{r},H{r}+K{r}+N{r})'),'i')])
    return derived(run,['Target seconds','House seconds','Filler seconds'],[26,27,28])
def nested():
    f='Record ID|Scenario group|Revision|Playlist alias|Requirement|Root A alias|A duration seconds|A count|Child playlist alias|Child repeat count|Child B alias|B duration seconds|B count|Child C alias|C duration seconds|C count|Claim child duration seconds|Claim child item count|Claim root duration seconds|Claim root item count|Observed group|Observed revision|Observed playlist|Observation evidence|Root A evidence|Child edge evidence|Child B evidence|Child C evidence'.split('|')
    def row(i,g,p,a,ac,rep,b,bc,c,cc,cd,cn,rd,rn,st,m=1,rev='V1',calc=('',)*6):return(i,g,'V1',p,'Required','A',a,ac,'Child',rep,'B',b,bc,'C',c,cc,cd,cn,rd,rn,g,rev,p,'E'+p,'EA'+p,'ER'+p,'EB'+p,'EC'+p,st,m,*calc)
    rows=[row('R1','Group A','P1',10,2,2,5,3,7,1,22,4,64,10,'Playlist claims matched',calc=(22,4,44,8,64,10)),row('R2','Group A','P2',10,2,2,5,3,7,1,22,4,42,6,'Held multiplicity claim mismatch',calc=(22,4,44,8,64,10)),row('R3','Group B','P3',10,2,1,5,3,7,1,22,4,42,6,'Playlist claims matched',calc=(22,4,22,4,42,6)),row('','Group B','P4',10,2,2,5,3,7,1,22,4,64,10,'Held missing record ID'),row('R5','Group C','P5',10,2,2,0,3,7,1,7,4,34,10,'Held invalid playlist facts'),row('R6','Group C','P6',10,2,2,5,3,7,1,22,4,64,10,'Held observed scope/version mismatch',rev='V0'),row('R7','Group C','P7',10,1,1,5,1,7,1,12,2,22,3,'Playlist claims matched',calc=(12,2,12,2,22,3))]
    cd=lambda r:f'L{r}*M{r}+O{r}*P{r}';cn=lambda r:f'M{r}+P{r}';repd=lambda r:f'J{r}*({cd(r)})';repn=lambda r:f'J{r}*({cn(r)})';rd=lambda r:f'G{r}*H{r}+{repd(r)}';rn=lambda r:f'H{r}+{repn(r)}'
    def ck(r):
        F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T=[f'{x}{r}' for x in 'FGHIJKLMNOPQRST'];aliases=[F,I,K,N]
        return [(anyx(missing(*aliases),*(exact(a,b) for j,a in enumerate(aliases) for b in aliases[j+1:]),*(neg(pp(c,'10000')) for c in [G,L,O]),*(neg(pp(c,'1000')) for c in [H,J,M,P]),neg(nn(Q,'20000000')),neg(nn(R,'2000')),neg(nn(S,'30000000000')),neg(nn(T,'3000000'))),'Held invalid playlist facts')]+obs(r,20)+[(anyx(missing(*(f'{c}{r}' for c in ['Y','Z','AA','AB'])),*(refs_unique(f'{c}{r}',['X','Y','Z','AA','AB'])+'>1' for c in ['Y','Z','AA','AB'])),'Held missing/repeated item evidence'),(anyx(cd(r)+'<>'+Q,cn(r)+'<>'+R,rd(r)+'<>'+S,rn(r)+'<>'+T),'Held multiplicity claim mismatch')]
    states=['Playlist claims matched','Held multiplicity claim mismatch'];v=lambda r,z:on(r,'AC',states,z)
    def run():return simple('signage-nested-playlist-multiplicity-duration-audit','Signage Nested Playlist Multiplicity Duration Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**iv([6,11,14],10000),**iv([7,9,12,15],1000),16:integer(20000000),17:integer(2000),18:integer(30000000000),19:integer(3000000)},{**{j:'i' for j in [6,7,9,11,12,14,15,16,17,18,19]}},['Fixed fictional root A item duration/count and one distinct child playlist repeated J times; child includes B and C duration/count. Positive integer seconds each and positive counts/repeats. Child one-pass duration/count then multiply by repeats, add root A contribution. No deduplication.','Compare independent child/root durations and item counts with scope/revision evidence; no actual playlist, schedule, playback, advertising or hardware action.'],[('Child duration one pass seconds',lambda r:v(r,cd(r)),'i'),('Child item count one pass',lambda r:v(r,cn(r)),'i'),('Child repeated duration seconds',lambda r:v(r,repd(r)),'i'),('Child repeated item count',lambda r:v(r,repn(r)),'i'),('Root total duration seconds',lambda r:v(r,rd(r)),'i'),('Root total item count',lambda r:v(r,rn(r)),'i')])
    return derived(run,['Child one-pass seconds','Child repeated seconds','Root total seconds'],[30,32,34])

def daypart():
    f='Record ID|Scenario group|Revision|Partition alias|Requirement|Horizon seconds|Default alias|Override B alias|B start seconds|B end exclusive seconds|B priority|Override C alias|C start seconds|C end exclusive seconds|C priority|Claim A duration seconds|Claim B duration seconds|Claim C duration seconds|Claim conflict seconds|Claim total seconds|Observed group|Observed revision|Observed partition alias|Observation evidence'.split('|')
    def row(i,g,p,h,bs,be,bp,cs,ce,cp,claims,st,m=1,rev='V1',calc=('',)*7):return(i,g,'V1',p,'Required',h,'A','B',bs,be,bp,'C',cs,ce,cp,*claims,g,rev,p,'E'+p,st,m,*calc)
    rows=[row('R1','Group A','D1',120,20,80,2,50,100,1,(40,60,20,0,120),'Partition claims matched',calc=(60,50,30,40,60,20,0)),row('R2','Group A','D2',120,20,80,2,50,100,2,(40,30,20,30,120),'Held priority conflict',calc=(60,50,30,40,30,20,30)),row('R3','Group B','D3',120,20,80,2,50,100,1,(40,30,50,0,120),'Held duration claim mismatch',calc=(60,50,30,40,60,20,0)),row('R4','Group B','D4',120,0,60,1,60,120,1,(0,60,60,0,120),'Partition claims matched',calc=(60,60,0,0,60,60,0)),row('','Group B','D5',120,20,80,2,50,100,1,(40,60,20,0,120),'Held missing record ID'),row('R6','Group C','D6',120,20,130,2,50,100,1,(40,60,20,0,120),'Held invalid interval/claims'),row('R7','Group C','D7',120,20,80,2,50,100,1,(40,60,20,0,120),'Held observed scope/version mismatch',rev='V0')]
    bl=lambda r:f'J{r}-I{r}';cl=lambda r:f'N{r}-M{r}';ov=lambda r:f'MAX(0,MIN(J{r},N{r})-MAX(I{r},M{r}))'
    da=lambda r:f'F{r}-(({bl(r)})+({cl(r)})-({ov(r)}))'
    db=lambda r:f'{bl(r)}-({ov(r)})+IF(K{r}>O{r},{ov(r)},0)'
    dc=lambda r:f'{cl(r)}-({ov(r)})+IF(O{r}>K{r},{ov(r)},0)'
    conflict=lambda r:f'IF(K{r}=O{r},{ov(r)},0)'
    def ck(r):
        F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T=[f'{x}{r}' for x in 'FGHIJKLMNOPQRST']
        return [(anyx(missing(G,H,L),exact(G,H),exact(G,L),exact(H,L),neg(pp(F)),*(neg(nn(x)) for x in [I,J,M,N,P,Q,R,S,T]),I+'>='+J,M+'>='+N,J+'>'+F,N+'>'+F,neg(pp(K,'1000')),neg(pp(O,'1000'))),'Held invalid interval/claims')]+obs(r,20)+[(anyx(da(r)+'<>'+P,db(r)+'<>'+Q,dc(r)+'<>'+R,conflict(r)+'<>'+S,F+'<>'+T),'Held duration claim mismatch'),(conflict(r)+'>0','Held priority conflict')]
    states=['Partition claims matched','Held duration claim mismatch','Held priority conflict'];v=lambda r,z:on(r,'Y',states,z)
    def run():return simple('signage-daypart-priority-partition-audit','Signage Daypart Priority Partition Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**iv([5,8,9,12,13,15,16,17,18,19]),10:integer(1000),14:integer(1000)},{**{j:'i' for j in [5,8,9,10,12,13,14,15,16,17,18,19]}},['Fictional positive horizon [0,H), default A and two distinct override aliases B,C with positive-length half-open intervals within horizon and explicit integer priority (higher wins). Partition using intersection: A outside union, B/C exclusively plus overlap if strictly higher, tied overlap conflict.','Compare independent winner/conflict durations and total. Truthful conflict still held; no actual daypart policy, schedule, media, hardware, ad or audience claim.'],[(label,lambda r,z=z:v(r,z(r)),'i') for label,z in [('B raw duration seconds',bl),('C raw duration seconds',cl),('Intersection seconds',ov),('Default A winner seconds',da),('B winner seconds',db),('C winner seconds',dc),('Conflict seconds',conflict)]])
    return derived(run,['A winner seconds','B winner seconds','C winner seconds','Conflict seconds'],[29,30,31,32])
def phase():
    f='Record ID|Scenario group|Revision|Cycle alias|Requirement|Cycle length ms|Elapsed A ms|Elapsed B ms|Tolerance ms|Claim phase A ms|Claim phase B ms|Claim linear distance ms|Claim circular distance ms|Claim within tolerance|Observed group|Observed revision|Observed cycle alias|Observation evidence|Screen A alias|Screen B alias|Screen A elapsed evidence|Screen B elapsed evidence'.split('|')
    def row(i,g,p,L,a,b,t,ca,cb,cl,cc,flag,st,m=1,rev='V1',calc=('',)*5):return(i,g,'V1',p,'Required',L,a,b,t,ca,cb,cl,cc,flag,g,rev,p,'E'+p,'Screen A','Screen B','EA'+p,'EB'+p,st,m,*calc)
    rows=[row('R1','Group A','C1',60000,59500,500,1000,59500,500,59000,1000,'YES','Phase claims matched',calc=(59500,500,59000,1000,1)),row('R2','Group A','C2',60000,59500,500,999,59500,500,59000,1000,'NO','Held tolerance exceedance',calc=(59500,500,59000,1000,0)),row('R3','Group B','C3',60000,59500,500,1000,59500,500,59000,59000,'NO','Held phase claim mismatch',calc=(59500,500,59000,1000,1)),row('R4','Group B','C4',60000,120000,0,0,0,0,0,0,'YES','Phase claims matched',calc=(0,0,0,0,1)),row('','Group B','C5',60000,59500,500,1000,59500,500,59000,1000,'YES','Held missing record ID'),row('R6','Group C','C6',0,59500,500,1000,59500,500,59000,1000,'YES','Held invalid cycle/facts'),row('R7','Group C','C7',60000,59500,500,1000,59500,500,59000,1000,'YES','Held observed scope/version mismatch',rev='V0')]
    pa=lambda r:f'MOD(G{r},F{r})';pb=lambda r:f'MOD(H{r},F{r})';lin=lambda r:f'ABS({pa(r)}-{pb(r)})';circ=lambda r:f'MIN({lin(r)},F{r}-({lin(r)}))'
    def ck(r):
        F,G,H,I,J,K,L,M,N=[f'{x}{r}' for x in 'FGHIJKLMN']
        return [(anyx(neg(pp(F)),*(neg(nn(c)) for c in [G,H,I,J,K,L,M]),I+'*2>'+F,neg(valid_choice(N,['YES','NO']))),'Held invalid cycle/facts')]+obs(r,14)+[(anyx(missing(f'S{r}',f'T{r}',f'U{r}',f'V{r}'),exact(f'S{r}',f'T{r}'),refs_unique(f'U{r}',['R','U','V'])+'>1',refs_unique(f'V{r}',['R','U','V'])+'>1'),'Held invalid screen evidence'),(anyx(pa(r)+'<>'+J,pb(r)+'<>'+K,lin(r)+'<>'+L,circ(r)+'<>'+M,neg(exact(f'IF({circ(r)}<={I},"YES","NO")',N))),'Held phase claim mismatch'),(circ(r)+'>'+I,'Held tolerance exceedance')]
    states=['Phase claims matched','Held phase claim mismatch','Held tolerance exceedance'];v=lambda r,z:on(r,'W',states,z)
    def run():return simple('signage-cycle-phase-circular-distance-audit','Signage Cycle Phase Circular Distance Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**iv(range(5,13)),13:options(['YES','NO'])},{**{j:'i' for j in range(5,13)}},['Fictional positive cycle length integer ms, two explicit elapsed nonnegative ms, tolerance 0..floor(cycle/2). Phase=elapsed mod L; linear absolute separation; circular distance=min(linear,L−linear), within tolerance inclusive. Compare independent phase/distance/flag claims.','Truthful out-of-tolerance observation remains held. No actual device synchronization, hardware, timing or playback recommendation.'],[('Phase A ms',lambda r:v(r,pa(r)),'i'),('Phase B ms',lambda r:v(r,pb(r)),'i'),('Linear distance ms',lambda r:v(r,lin(r)),'i'),('Circular distance ms',lambda r:v(r,circ(r)),'i'),('Within tolerance flag',lambda r:v(r,f'IF({circ(r)}<=I{r},1,0)'),'i')])
    return derived(run,['Linear distance ms','Circular distance ms'],[26,27])
def counter():
    f='Record ID|Scenario group|Revision|Counter alias|Requirement|Previous observation alias|Previous counter alias|Previous generation|Previous sequence|Previous value|Previous evidence|Current observation alias|Current counter alias|Current generation|Current sequence|Current value|Current evidence|Reset record alias|Reset counter alias|Reset previous generation|Reset current generation|Reset sequence|Previous generation terminal|New generation opening|Reset evidence|Claim pre-reset delta|Claim post-reset delta|Claim total delta|Observed group|Observed revision|Observed counter alias|Observation evidence'.split('|')
    def row(i,g,p,prev,curr,g1,g2,reset,claim,st,m=1,rev='V1',calc=('',)*3):
        return(i,g,'V1',p,'Required',p+'OLD',p,g1,1,prev,'EOLD'+p,p+'NEW',p,g2,3,curr,'ENEW'+p,*reset,*claim,g,rev,p,'REP'+p,st,m,*calc)
    none=('',)*8
    def reset(p,terminal=130,opening=0,seq=2,old='G1',new='G2'):return(p+'RESET',p,old,new,seq,terminal,opening,'ER'+p)
    rows=[row('R1','Group A','C1',100,120,'G1','G1',none,(20,0,20),'Counter claims matched',calc=(20,0,20)),row('R2','Group A','C2',100,20,'G1','G2',reset('C2'),(30,20,50),'Counter claims matched',calc=(30,20,50)),row('R3','Group B','C3',100,20,'G1','G2',reset('C3'),(0,20,20),'Held delta claim mismatch',calc=(30,20,50)),row('R4','Group B','C4',100,120,'G1','G1',reset('C4'),(20,0,20),'Held contradictory reset fields'),row('','Group B','C5',100,120,'G1','G1',none,(20,0,20),'Held missing record ID'),row('R6','Group C','C6',100,20,'G1','G2',none,(0,20,20),'Held missing reset evidence'),row('R7','Group C','C7',100,20,'G1','G2',reset('C7',terminal=90),(0,20,20),'Held negative reset segment'),row('R8','Group C','C8',100,100,'G1','G1',none,(0,0,0),'Counter claims matched',calc=(0,0,0))]
    pre=lambda r:f'IF(EXACT(H{r},N{r}),P{r}-J{r},W{r}-J{r})'
    post=lambda r:f'IF(EXACT(H{r},N{r}),0,P{r}-X{r})'
    total=lambda r:f'{pre(r)}+{post(r)}'
    def ck(r):
        D,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W,X,Y,Z,AA,AB=[f'{x}{r}' for x in ['D','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z','AA','AB']]
        same=exact(H,N)
        return [(anyx(missing(F,G,H,K,L,M,N,Q),exact(F,L),neg(exact(D,G)),neg(exact(D,M)),neg(pp(I)),neg(pp(O)),I+'>='+O,neg(nn(J)),neg(nn(P)),*(neg(nn(c,'2000000000')) for c in [Z,AA,AB])),'Held invalid counter facts'),(anyx(refs_unique(F,['F','L','R'])+'>1',refs_unique(L,['F','L','R'])+'>1',refs_unique(K,['K','Q','Y','AF'])+'>1',refs_unique(Q,['K','Q','Y','AF'])+'>1'),'Held repeated observation/evidence')]+obs(r,28)+[(allx(same,f'COUNTA(R{r}:Y{r})>0'),'Held contradictory reset fields'),(allx(same,P+'<'+J),'Held negative same-generation delta'),(allx(neg(same),missing(R,S,T,U,V,W,X,Y)),'Held missing reset evidence'),(allx(neg(same),anyx(neg(exact(D,S)),neg(exact(H,T)),neg(exact(N,U)),neg(pp(V)),V+'<='+I,V+'>='+O,neg(nn(W)),neg(nn(X)),X+'<>0')),'Held invalid linked reset'),(allx(neg(same),anyx(refs_unique(R,['F','L','R'])+'>1',refs_unique(Y,['K','Q','Y','AF'])+'>1')),'Held repeated reset/evidence'),(allx(neg(same),anyx(W+'<'+J,P+'<'+X)),'Held negative reset segment'),(anyx(pre(r)+'<>'+Z,post(r)+'<>'+AA,total(r)+'<>'+AB),'Held delta claim mismatch')]
    states=['Counter claims matched','Held delta claim mismatch'];v=lambda r,z:on(r,'AG',states,z)
    def run():return simple('signage-counter-generation-reset-delta-audit','Signage Counter Generation Reset Delta Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**iv([8,9,14,15,21,22,23]),**iv([25,26,27],2000000000)},{**{j:'i' for j in [8,9,14,15,21,22,23,25,26,27]}},['Fictional same logical counter alias, distinct ordered previous/current observation aliases/evidence and explicit generation. Same generation: current−previous, reset fields completely blank. Different generation: exactly one separately evidenced reset linking same counter and exact old/new generations, sequence between observations, previous terminal≥previous, new opening≤current. Pre=terminal−previous, post=current−opening; sum.','Compare independent pre/post/total claims and exact observed scope/revision. No actual device reset, playback, audience, billing, schedules or hardware access.'],[('Calculated pre-reset or same-generation delta',lambda r:v(r,pre(r)),'i'),('Calculated post-reset delta',lambda r:v(r,post(r)),'i'),('Calculated total delta',lambda r:v(r,total(r)),'i')])
    return derived(run,['Pre or same-generation delta','Post-reset delta'],[34,35])
FUNCS=[periodic,airtime,nested,daypart,phase,counter]
REFS=['https://www.maramtechnologies.in/digital-signage-playlist-calculator','https://dayparter.com/calculators/share-of-time-calculator','https://www.reddit.com/r/digitalsignage/comments/1sgak26','https://www.reddit.com/r/digitalsignage/comments/1sneg48/how_are_you_guys_handling_scheduling_with/','https://www.reddit.com/r/digitalsignage/comments/1kl0qoz','https://help.screencloud.com/en/articles/10120931-proof-of-play-tracking-and-logging-content-displaying-on-your-digital-screens']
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
