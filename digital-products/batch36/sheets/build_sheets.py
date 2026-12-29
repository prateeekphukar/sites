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
            for word in (('Graph complete','Guide reachable','Edge valid') if slug=='digital-package-start-node-reachability-audit' else ('Grid claims matched','Pivot representations matched','Quarter-turn matched','Padded bounds matched','Center extents matched','Cycle matched','Input valid')):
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








def nn(c,hi='10000'):return nonnegative(c,hi)
def pp(c,hi='10000'):return positiveint(c,hi)
def on(r,st,states,x):return f'IF({valid_choice(f"{st}{r}",states)},{x},"")'
def obs(r,start):
    X,Y,Z,E=[f'{col(start+k)}{r}' for k in range(4)]
    return [(missing(X,Y,Z,E),'Held missing observation evidence'),(anyx(neg(exact(f'B{r}',X)),neg(exact(f'C{r}',Y)),neg(exact(f'D{r}',Z))),'Held observed scope/version mismatch'),(countid(col(start+3),E)+'>1','Held repeated observation evidence')]
def iv(js,hi=10000):return {j:integer(hi) for j in js}
def grid():
    f='Record ID|Scenario group|Revision|Grid alias|Requirement|Atlas width px|Atlas height px|Cell width px|Cell height px|Margin left px|Margin right px|Margin top px|Margin bottom px|Horizontal gap px|Vertical gap px|Zero-based index|Claim columns|Claim rows|Claim capacity|Claim row index|Claim column index|Claim x px|Claim y px|Observed group|Observed revision|Observed grid|Observation evidence'.split('|')
    def row(i,g,p,W,H,cw,ch,marg,gap,index,claim,st,m=1,rev='V1',calc=('',)*9):return(i,g,'V1',p,'Required',W,H,cw,ch,*marg,*gap,index,*claim,g,rev,p,'E'+p,st,m,*calc)
    params=(70,54,16,12,(2,3,1,2),(1,2))
    rows=[row('R1','Group A','G1',*params,5,(3,3,9,1,2,36,15),'Grid claims matched',calc=(65,51,3,3,9,1,2,36,15)),row('R2','Group A','G2',*params,5,(4,4,16,1,1,19,15),'Held grid/index claim mismatch',calc=(65,51,3,3,9,1,2,36,15)),row('R3','Group B','G3',32,24,16,12,(0,0,0,0),(0,0),0,(2,2,4,0,0,0,0),'Grid claims matched',calc=(32,24,2,2,4,0,0,0,0)),row('R4','Group B','G4',*params,8,(3,3,9,2,2,36,29),'Grid claims matched',calc=(65,51,3,3,9,2,2,36,29)),row('','Group B','G5',*params,5,(3,3,9,1,2,36,15),'Held missing record ID'),row('R6','Group C','G6',*params,9,(3,3,9,3,0,2,43),'Held index outside capacity'),row('R7','Group C','G7',10,54,16,12,(2,3,1,2),(1,2),0,(0,3,0,0,0,0,0),'Held no complete cell'),row('R8','Group C','G8',*params,5,(3,3,9,1,2,36,15),'Held observed scope/version mismatch',rev='V0')]
    uw=lambda r:f'F{r}-J{r}-K{r}';uh=lambda r:f'G{r}-L{r}-M{r}';cols=lambda r:f'QUOTIENT({uw(r)}+N{r},H{r}+N{r})';rs=lambda r:f'QUOTIENT({uh(r)}+O{r},I{r}+O{r})'
    cap=lambda r:f'({cols(r)})*({rs(r)})';ri=lambda r:f'QUOTIENT(P{r},{cols(r)})';ci=lambda r:f'MOD(P{r},{cols(r)})'
    x=lambda r:f'J{r}+({ci(r)})*(H{r}+N{r})';y=lambda r:f'L{r}+({ri(r)})*(I{r}+O{r})'
    def ck(r):
        F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W=[f'{x}{r}' for x in 'FGHIJKLMNOPQRSTUVW']
        return [(anyx(*(neg(pp(c)) for c in [F,G,H,I]),*(neg(nn(c)) for c in [J,K,L,M,N,O]),neg(nn(P,'100000000')),neg(nn(S,'100000000')),*(neg(nn(c)) for c in [Q,R,T,U,V,W])),'Held invalid geometry/claim')]+obs(r,23)+[(anyx(uw(r)+'<'+H,uh(r)+'<'+I),'Held no complete cell'),(P+'>='+cap(r),'Held index outside capacity'),(anyx(cols(r)+'<>'+Q,rs(r)+'<>'+R,cap(r)+'<>'+S,ri(r)+'<>'+T,ci(r)+'<>'+U,x(r)+'<>'+V,y(r)+'<>'+W),'Held grid/index claim mismatch')]
    states=['Grid claims matched','Held grid/index claim mismatch'];v=lambda r,z:on(r,'AB',states,z)
    def run():return simple('sprite-grid-row-major-index-origin-audit','Sprite Grid Row Major Index Origin Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**iv(range(5,15)),15:integer(100000000),16:integer(10000),17:integer(10000),18:integer(100000000),**iv(range(19,23))},{**{j:'i' for j in range(5,23)}},['Fictional integer pixel atlas and cell size positive, four margins and two gaps nonnegative. Usable W/H subtract margins. Whole columns/rows floor((usable+gap)/(cell+gap)); require complete cell and zero-based index below capacity. Row-major quotient/remainder then origin from margin+index×stride. Independent seven claims and exact scope/revision evidence.','No actual sprites, files, art, texture extraction or engine import.'],[(label,lambda r,fn=fn:v(r,fn(r)),'i') for label,fn in [('Usable width px',uw),('Usable height px',uh),('Calculated columns',cols),('Calculated rows',rs),('Calculated capacity',cap),('Calculated row index',ri),('Calculated column index',ci),('Calculated x px',x),('Calculated y px',y)]])
    return derived(run,['Calculated columns','Calculated rows'],[31,32])
def trim():
    f='Record ID|Scenario group|Revision|Trim alias|Requirement|Source width px|Source height px|Crop width px|Crop height px|Crop offset x px|Crop offset y px|Recorded source anchor x px|Recorded source anchor y px|Recorded crop-local anchor x px|Recorded crop-local anchor y px|Observed group|Observed revision|Observed trim alias|Observation evidence'.split('|')
    def row(i,g,p,sw,sh,cw,ch,ox,oy,sx,sy,lx,ly,st,m=1,rev='V1',calc=('',)*6):return(i,g,'V1',p,'Required',sw,sh,cw,ch,ox,oy,sx,sy,lx,ly,g,rev,p,'E'+p,st,m,*calc)
    rows=[row('R1','Group A','T1',32,40,20,24,6,8,16,35,10,27,'Pivot representations matched',calc=(10,27,16,35,1,0)),row('R2','Group A','T2',32,40,20,24,6,8,16,35,10,23,'Held pivot representation mismatch',calc=(10,27,16,31,1,1)),row('R3','Group B','T3',32,40,20,24,6,8,2,3,-4,-5,'Pivot representations matched',calc=(-4,-5,2,3,1,0)),row('R4','Group B','T4',32,40,20,24,6,8,16,20,10,12,'Pivot representations matched',calc=(10,12,16,20,1,1)),row('','Group B','T5',32,40,20,24,6,8,16,35,10,27,'Held missing record ID'),row('R6','Group C','T6',32,40,30,24,6,8,16,35,10,27,'Held invalid crop bounds'),row('R7','Group C','T7',32,40,20,24,6,8,16,35,10,40,'Held reconstructed source outside',calc=(10,27,16,48,0,0)),row('R8','Group C','T8',32,40,20,24,6,8,16,35,10,27,'Held observed scope/version mismatch',rev='V0')]
    ex=lambda r:f'L{r}-J{r}';ey=lambda r:f'M{r}-K{r}';rx=lambda r:f'J{r}+N{r}';ry=lambda r:f'K{r}+O{r}'
    src=lambda r:allx(rx(r)+'>=0',rx(r)+f'<F{r}',ry(r)+'>=0',ry(r)+f'<G{r}')
    local=lambda r:allx(f'N{r}>=0',f'N{r}<H{r}',f'O{r}>=0',f'O{r}<I{r}')
    def ck(r):
        F,G,H,I,J,K,L,M,N,O=[f'{x}{r}' for x in 'FGHIJKLMNO']
        return [(anyx(*(neg(pp(c)) for c in [F,G,H,I]),*(neg(nn(c)) for c in [J,K,L,M]),neg(valid_num(N,'-10000','10000',True)),neg(valid_num(O,'-10000','10000',True))),'Held invalid geometry/claims'),(anyx(J+'+'+H+'>'+F,K+'+'+I+'>'+G,L+'>='+F,M+'>='+G),'Held invalid crop bounds')]+obs(r,15)+[(neg(src(r)),'Held reconstructed source outside'),(anyx(ex(r)+'<>'+N,ey(r)+'<>'+O),'Held pivot representation mismatch')]
    states=['Pivot representations matched','Held pivot representation mismatch','Held reconstructed source outside'];v=lambda r,z:on(r,'T',states,z)
    def run():return simple('sprite-trim-pivot-source-reconstruction-audit','Sprite Trim Pivot Source Reconstruction Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**iv(range(5,13)),13:{'validate':'integer','criteria':'between','minimum':-10000,'maximum':10000},14:{'validate':'integer','criteria':'between','minimum':-10000,'maximum':10000}},{**{j:'i' for j in range(5,13)},13:'a',14:'a'},['Fictional source/crop dimensions and offsets in integer px. Crop must fit source; supplied source anchor inside source pixel indices. Independently recorded crop-local anchor signed (may be outside crop), reconstruct source by plus offset and compare both representations. No clamping.','Reported crop-local outside may be correct. Distinguish source reconstruction bounds and local-inside-crop diagnostic. No actual sprites, image files, art or engine operations.'],[('Expected crop-local x px',lambda r:v(r,ex(r)),'a'),('Expected crop-local y px',lambda r:v(r,ey(r)),'a'),('Reconstructed source x px',lambda r:v(r,rx(r)),'a'),('Reconstructed source y px',lambda r:v(r,ry(r)),'a'),('Reconstructed source fits flag',lambda r:v(r,f'IF({src(r)},1,0)'),'i'),('Recorded local inside crop flag',lambda r:v(r,f'IF({local(r)},1,0)'),'i')])
    return derived(run,['Reconstructed source fits','Recorded local inside crop'],[25,26])
def rotation():
    f='Record ID|Scenario group|Revision|Turn alias|Requirement|Source width px|Source height px|Source local u px|Source local v px|Atlas origin x px|Atlas origin y px|Claim packed width px|Claim packed height px|Claim absolute x px|Claim absolute y px|Observed group|Observed revision|Observed turn alias|Observation evidence'.split('|')
    def row(i,g,p,w,h,u,v,ox,oy,pw,ph,x,y,st,m=1,rev='V1',calc=('',)*8):return(i,g,'V1',p,'Required',w,h,u,v,ox,oy,pw,ph,x,y,g,rev,p,'E'+p,st,m,*calc)
    rows=[row('R1','Group A','R1',5,3,1,2,10,20,3,5,10,21,'Quarter-turn matched',calc=(3,5,0,1,10,21,1,2)),row('R2','Group A','R2',5,3,1,2,10,20,3,5,11,21,'Held quarter-turn claim mismatch',calc=(3,5,0,1,10,21,1,1)),row('R3','Group B','R3',5,3,0,0,0,0,3,5,2,0,'Quarter-turn matched',calc=(3,5,2,0,2,0,0,0)),row('','Group B','R4',5,3,1,2,10,20,3,5,10,21,'Held missing record ID'),row('R5','Group C','R5',5,3,5,2,10,20,3,5,10,25,'Held invalid source/claims'),row('R6','Group C','R6',5,3,1,2,10,20,5,3,10,21,'Held quarter-turn claim mismatch',calc=(3,5,0,1,10,21,1,2)),row('R7','Group C','R7',1,1,0,0,0,0,1,1,0,0,'Quarter-turn matched',calc=(1,1,0,0,0,0,0,0))]
    lx=lambda r:f'G{r}-1-I{r}';ly=lambda r:f'H{r}';ax=lambda r:f'J{r}+({lx(r)})';ay=lambda r:f'K{r}+H{r}';iu=lambda r:f'O{r}-K{r}';ivv=lambda r:f'G{r}-1-(N{r}-J{r})'
    def ck(r):
        F,G,H,I,J,K,L,M,N,O=[f'{x}{r}' for x in 'FGHIJKLMNO']
        return [(anyx(neg(pp(F)),neg(pp(G)),*(neg(nn(c)) for c in [H,I,J,K]),H+'>='+F,I+'>='+G,neg(pp(L)),neg(pp(M)),neg(nn(N,'20000')),neg(nn(O,'20000'))),'Held invalid source/claims')]+obs(r,15)+[(anyx(G+'<>'+L,F+'<>'+M,ax(r)+'<>'+N,ay(r)+'<>'+O,iu(r)+'<>'+H,ivv(r)+'<>'+I),'Held quarter-turn claim mismatch')]
    states=['Quarter-turn matched','Held quarter-turn claim mismatch'];v=lambda r,z:on(r,'T',states,z)
    def run():return simple('sprite-clockwise-quarter-turn-pixel-coordinate-audit','Sprite Clockwise Quarter Turn Pixel Coordinate Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**iv(range(5,13)),13:integer(20000),14:integer(20000)},{**{j:'i' for j in range(5,15)}},['Fictional source w,h and pixel-index u,v, y-down clockwise 90°: packed dimensions h,w; local (h−1−v,u), atlas absolute origin+local. Compare independently recorded packed dims and absolute coordinates; inverse from independently claimed absolute returns source u,v.','Coordinate metadata only, no actual pixels/image rotation, graphics files, engine import or copyrighted art.'],[('Calculated packed width px',lambda r:v(r,f'G{r}'),'i'),('Calculated packed height px',lambda r:v(r,f'F{r}'),'i'),('Calculated local x px',lambda r:v(r,lx(r)),'i'),('Calculated local y px',lambda r:v(r,ly(r)),'i'),('Calculated absolute x px',lambda r:v(r,ax(r)),'i'),('Calculated absolute y px',lambda r:v(r,ay(r)),'i'),('Inverse from claimed absolute u px',lambda r:v(r,iu(r)),'a'),('Inverse from claimed absolute v px',lambda r:v(r,ivv(r)),'a')])
    return derived(run,['Packed width px','Packed height px'],[21,22])

def padded():
    f='Record ID|Scenario group|Revision|Pair alias|Requirement|Atlas width px|Atlas height px|Rect A alias|Rect A x px|Rect A y px|Rect A width px|Rect A height px|Rect A padding px|Rect B alias|Rect B x px|Rect B y px|Rect B width px|Rect B height px|Rect B padding px|Claim expanded A fits|Claim expanded B fits|Claim disjoint|Claim overlap area px²|Observed group|Observed revision|Observed pair|Observation evidence'.split('|')
    def row(i,g,p,W,H,a,b,claims,st,m=1,rev='V1',calc=('',)*7):return(i,g,'V1',p,'Required',W,H,p+'A',*a,p+'B',*b,*claims,g,rev,p,'E'+p,st,m,*calc)
    a=(2,2,16,12,2)
    rows=[row('R1','Group A','P1',64,32,a,(22,2,16,12,2),('YES','YES','YES',0),'Padded bounds matched',calc=(1,1,0,0,1,320,320)),row('R2','Group A','P2',64,32,a,(21,2,16,12,2),('YES','YES','YES',0),'Held flags/overlap claim mismatch',calc=(1,1,1,16,0,320,320)),row('R3','Group B','P3',64,32,a,(21,2,16,12,2),('YES','YES','NO',16),'Held padded overlap',calc=(1,1,1,16,0,320,320)),row('R4','Group B','P4',64,32,(1,2,16,12,2),(22,2,16,12,2),('NO','YES','YES',0),'Held expanded atlas bounds',calc=(0,1,0,0,1,320,320)),row('','Group B','P5',64,32,a,(22,2,16,12,2),('YES','YES','YES',0),'Held missing record ID'),row('R6','Group C','P6',64,32,(2,2,0,12,2),(22,2,16,12,2),('YES','YES','YES',0),'Held invalid rectangle/claims'),row('R7','Group C','P7',64,32,a,(22,2,16,12,2),('YES','YES','YES',0),'Padded bounds matched',calc=(1,1,0,0,1,320,320))]
    # Half-open padded rect: x-pad .. x+w+pad, y-pad .. y+h+pad.
    fitA=lambda r:allx(f'I{r}-M{r}>=0',f'J{r}-M{r}>=0',f'I{r}+K{r}+M{r}<=F{r}',f'J{r}+L{r}+M{r}<=G{r}')
    fitB=lambda r:allx(f'O{r}-S{r}>=0',f'P{r}-S{r}>=0',f'O{r}+Q{r}+S{r}<=F{r}',f'P{r}+R{r}+S{r}<=G{r}')
    ox=lambda r:f'MAX(0,MIN(I{r}+K{r}+M{r},O{r}+Q{r}+S{r})-MAX(I{r}-M{r},O{r}-S{r}))'
    oy=lambda r:f'MAX(0,MIN(J{r}+L{r}+M{r},P{r}+R{r}+S{r})-MAX(J{r}-M{r},P{r}-S{r}))'
    area=lambda r:f'({ox(r)})*({oy(r)})'
    def ck(r):
        F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W=[f'{x}{r}' for x in 'FGHIJKLMNOPQRSTUVW']
        return [(anyx(missing(H,N),exact(H,N),*(neg(pp(c)) for c in [F,G,K,L,Q,R]),*(neg(nn(c)) for c in [I,J,M,O,P,S]),*(neg(valid_choice(c,['YES','NO'])) for c in [T,U,V]),neg(nn(W,'900000000'))),'Held invalid rectangle/claims')]+obs(r,23)+[(anyx(neg(exact(f'IF({fitA(r)},"YES","NO")',T)),neg(exact(f'IF({fitB(r)},"YES","NO")',U)),neg(exact(f'IF({area(r)}=0,"YES","NO")',V)),area(r)+'<>'+W),'Held flags/overlap claim mismatch'),(anyx(neg(fitA(r)),neg(fitB(r))),'Held expanded atlas bounds'),(area(r)+'>0','Held padded overlap')]
    states=['Padded bounds matched','Held flags/overlap claim mismatch','Held expanded atlas bounds','Held padded overlap']
    v=lambda r,z:on(r,'AB',states,z)
    # Show three recognized outcomes and other held; four series derived replacement avoids generic chart limit.
    def run():return simple('sprite-padded-rectangle-disjoint-bounds-audit','Sprite Padded Rectangle Disjoint Bounds Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**iv([5,6,8,9,10,11,12,14,15,16,17,18]),19:options(['YES','NO']),20:options(['YES','NO']),21:options(['YES','NO']),22:integer(900000000)},{**{j:'i' for j in [5,6,8,9,10,11,12,14,15,16,17,18,22]}},['Two distinct fictional axis-aligned rectangles in positive atlas, all integer px. Expand half-open x−p..x+w+p and y−p..y+h+p, independently verify both expanded bounds inside atlas and intersection area; touching edge is zero area. Independent fit/disjoint flags and area claims.','Both fit AND zero overlap required, even if observed claims accurate. No actual packing/extraction, image data, game engines, or art.'],[('Calculated A fits flag',lambda r:v(r,f'IF({fitA(r)},1,0)'),'i'),('Calculated B fits flag',lambda r:v(r,f'IF({fitB(r)},1,0)'),'i'),('Positive overlap flag',lambda r:v(r,f'IF({area(r)}>0,1,0)'),'i'),('Expanded overlap area px²',lambda r:v(r,area(r)),'i'),('Disjoint flag',lambda r:v(r,f'IF({area(r)}=0,1,0)'),'i'),('Expanded A area px²',lambda r:v(r,f'(K{r}+2*M{r})*(L{r}+2*M{r})'),'i'),('Expanded B area px²',lambda r:v(r,f'(Q{r}+2*S{r})*(R{r}+2*S{r})'),'i')])
    return derived(run,['Expanded overlap area px²','Expanded A area px²','Expanded B area px²'],[32,34,35])
def slice9():
    f='Record ID|Scenario group|Revision|Slice alias|Requirement|Source width px|Source height px|Target width px|Target height px|Left margin px|Right margin px|Top margin px|Bottom margin px|Claim source center width px|Claim source center height px|Claim target center width px|Claim target center height px|Observed group|Observed revision|Observed slice alias|Observation evidence'.split('|')
    def row(i,g,p,sw,sh,tw,th,marg,claims,st,m=1,rev='V1',calc=('',)*4):return(i,g,'V1',p,'Required',sw,sh,tw,th,*marg,*claims,g,rev,p,'E'+p,st,m,*calc)
    rows=[row('R1','Group A','S1',32,24,50,30,(5,7,4,6),(20,14,38,20),'Center extents matched',calc=(20,14,38,20)),row('R2','Group A','S2',32,24,50,30,(5,7,4,6),(20,14,40,20),'Held center extent claim mismatch',calc=(20,14,38,20)),row('R3','Group B','S3',32,24,12,10,(5,7,4,6),(20,14,0,0),'Center extents matched',calc=(20,14,0,0)),row('','Group B','S4',32,24,50,30,(5,7,4,6),(20,14,38,20),'Held missing record ID'),row('R5','Group C','S5',12,24,50,30,(5,7,4,6),(0,14,38,20),'Held nonpositive source center'),row('R6','Group C','S6',32,24,11,10,(5,7,4,6),(20,14,0,0),'Held negative target center',calc=(20,14,-1,0)),row('R7','Group C','S7',32,24,50,30,(0,0,0,0),(32,24,50,30),'Center extents matched',calc=(32,24,50,30))]
    sw=lambda r:f'F{r}-J{r}-K{r}';sh=lambda r:f'G{r}-L{r}-M{r}';tw=lambda r:f'H{r}-J{r}-K{r}';th=lambda r:f'I{r}-L{r}-M{r}'
    def ck(r):
        F,G,H,I,J,K,L,M,N,O,P,Q=[f'{x}{r}' for x in 'FGHIJKLMNOPQ']
        return [(anyx(*(neg(pp(c)) for c in [F,G,H,I]),*(neg(nn(c)) for c in [J,K,L,M,N,O,P,Q])),'Held invalid extent/claims')]+obs(r,17)+[(anyx(sw(r)+'<=0',sh(r)+'<=0'),'Held nonpositive source center'),(anyx(tw(r)+'<0',th(r)+'<0'),'Held negative target center'),(anyx(sw(r)+'<>'+N,sh(r)+'<>'+O,tw(r)+'<>'+P,th(r)+'<>'+Q),'Held center extent claim mismatch')]
    states=['Center extents matched','Held center extent claim mismatch','Held negative target center'];v=lambda r,z:on(r,'V',states,z)
    def run():return simple('sprite-nine-slice-fixed-edge-center-extent-audit','Sprite Nine Slice Fixed Edge Center Extent Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**iv(range(5,17))},{**{j:'i' for j in range(5,17)}},['Fictional source/target positive integer pixel dimensions and fixed nonnegative edge margins (same margins applied both). Source center extent strictly positive; target center extent nonnegative, zero collapse explicitly valid abstract convention. Compare separate source/target axis claims.','Arithmetic only; no actual nine-slice asset behavior, engine configuration, image work or art.'],[('Source center width px',lambda r:v(r,sw(r)),'i'),('Source center height px',lambda r:v(r,sh(r)),'i'),('Target center width px',lambda r:v(r,tw(r)),'a'),('Target center height px',lambda r:v(r,th(r)),'a')])
    # For identical population across all chart quantities, exclude invalid negative target row from all plotted series.
    old=globals()['make']
    def wrap(*args,**kw):
        a=list(args);rows=a[4];a[10]=['Source width px','Target width px','Source height px','Target height px'];cs=['X','Z','Y','AA']
        def gs(r,j):
            x=cs[j];return f'=IF(COUNTIFS({rng("B")},B{r},{rng("V")},"Center extents matched")+COUNTIFS({rng("B")},B{r},{rng("V")},"Held center extent claim mismatch")=0,"",SUMIFS({rng(x)},{rng("B")},B{r},{rng("V")},"Center extents matched")+SUMIFS({rng(x)},{rng("B")},B{r},{rng("V")},"Held center extent claim mismatch"))'
        def gv(g,j):
            vals=[r[[23,25,24,26][j]] for r in rows if r[1]==g and r[21] in states[:2]];return sum(vals) if vals else ''
        a[11]=gs;a[12]=gv;kw['chart_title']='Nonnegative center extents (comparable cases)';return old(*a,**kw)
    globals()['make']=wrap
    try:return run()
    finally:globals()['make']=old
def pingpong():
    f='Record ID|Scenario group|Revision|Cycle alias|Requirement|Frame 1 alias|Frame 1 duration ms|Frame 2 alias|Frame 2 duration ms|Frame 3 alias|Frame 3 duration ms|Claim entry 1|Claim entry 2|Claim entry 3|Claim entry 4|Claim entry count|Claim total duration ms|Observed group|Observed revision|Observed cycle alias|Observation evidence'.split('|')
    def row(i,g,p,durs,order,cnt,dur,st,m=1,alias=('A','B','C'),rev='V1',calc=('',)*7):
        return(i,g,'V1',p,'Required',alias[0],durs[0],alias[1],durs[1],alias[2],durs[2],*order,cnt,dur,g,rev,p,'E'+p,st,m,*calc)
    rows=[row('R1','Group A','C1',(80,120,150),('A','B','C','B'),4,470,'Cycle matched',calc=('A','B','C','B',4,470,4)),row('R2','Group A','C2',(80,120,150),('A','B','C','C'),4,470,'Held cycle claim mismatch',calc=('A','B','C','B',4,470,3)),row('R3','Group B','C3',(80,120,150),('A','B','C','B'),4,350,'Held cycle claim mismatch',calc=('A','B','C','B',4,470,4)),row('R4','Group B','C4',(1,1,1),('A','B','C','B'),4,4,'Cycle matched',calc=('A','B','C','B',4,4,4)),row('','Group B','C5',(80,120,150),('A','B','C','B'),4,470,'Held missing record ID'),row('R6','Group C','C6',(80,120,150),('A','B','C','B'),4,470,'Held invalid frame/claim',alias=('A','B','B')),row('R7','Group C','C7',(80,0,150),('A','B','C','B'),4,230,'Held invalid frame/claim'),row('R8','Group C','C8',(80,120,150),('A','B','C','B'),5,470,'Held cycle claim mismatch',calc=('A','B','C','B',4,470,4))]
    dur=lambda r:f'G{r}+2*I{r}+K{r}'
    def ck(r):
        F,G,H,I,J,K,L,M,N,O,P,Q=[f'{x}{r}' for x in 'FGHIJKLMNOPQ']
        return [(anyx(missing(F,H,J,L,M,N,O),exact(F,H),exact(F,J),exact(H,J),*(neg(pp(c,'1000000')) for c in [G,I,K]),neg(nn(P,'100')),neg(nn(Q,'4000000'))),'Held invalid frame/claim')]+obs(r,17)+[(anyx(*(neg(exact(a,b)) for a,b in zip([F,H,J,H],[L,M,N,O])),P+'<>4',dur(r)+'<>'+Q),'Held cycle claim mismatch')]
    states=['Cycle matched','Held cycle claim mismatch'];v=lambda r,z:on(r,'V',states,z)
    extra=[(f'Calculated entry {j+1}',lambda r,c=c:v(r,f'{c}{r}'),'t') for j,c in enumerate('FHJH')]+[('Calculated cycle entries',lambda r:v(r,'4'),'i'),('Calculated duration ms',lambda r:v(r,dur(r)),'i'),('Matching ordered alias entries',lambda r:v(r,'+'.join(f'IF(EXACT({a}{r},{b}{r}),1,0)' for a,b in zip('FHJH','LMNO'))),'i')]
    def run():return simple('sprite-pingpong-endpoint-duration-cycle-audit','Sprite Pingpong Endpoint Duration Cycle Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),6:integer(1000000),8:integer(1000000),10:integer(1000000),15:integer(100),16:integer(4000000)},{6:'i',8:'i',10:'i',15:'i',16:'i'},['Exactly three distinct fictional frame aliases and positive integer durations in ms; endpoint-excluded pingpong cycle is A,B,C,B, exactly four ordered entries, duration dA+2dB+dC. Independently recorded order, count and duration; compare all.','No actual asset, animation rendering, engine import, timing advice, game content or copyrighted art.'],extra)
    return derived(run,['Matching ordered entries','Expected ordered entries'],[29,27])
FUNCS=[grid,trim,rotation,padded,slice9,pingpong]
REFS=['https://www.reddit.com/r/gamedev/comments/v030wt','https://www.reddit.com/r/godot/comments/186tq63','https://medpub.gumroad.com/l/SpriteSheetPacker','https://spritetriage.itch.io/spritetriage-studio','https://docs.godotengine.org/en/stable/classes/class_ninepatchrect.html','https://aseprite.org/docs/frame-duration/']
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
