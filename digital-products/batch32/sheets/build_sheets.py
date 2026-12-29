#!/usr/bin/env python3
"""Six original recreational club record QA workbook templates by Peedeefff; requires XlsxWriter."""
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
        elif any(z in headers[j].lower() for z in ('mismatch count','excess overlap','mismatched letter','uncovered','shortfall','deficit','absolute doubled')):
            tracker.conditional_format(START-1,j,END-1,j,{'type':'cell','criteria':'>','value':0,'format':attention})
        if 'slack' in headers[j].lower():
            tracker.conditional_format(START-1,j,END-1,j,{'type':'cell','criteria':'<','value':0,'format':attention})
        if types.get(j)=='p':
            tracker.conditional_format(START-1,j,END-1,j,{'type':'data_bar','bar_color':'#29B5AA'})
        elif types.get(j,'t')=='t':
            for word in (('Graph complete','Guide reachable','Edge valid') if slug=='digital-package-start-node-reachability-audit' else ('Aggregate matched','Mini table matched','Rank vector matched','Final provenance matched','Schedule matched','Rotation matched','Input valid')):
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




def score(c):return nonnegative(c,'10000')
def on(r,st,states,x):return f'IF({valid_choice(f"{st}{r}",states)},{x},"")'
def pair(a,b,c,d):return anyx(allx(exact(a,c),exact(b,d)),allx(exact(a,d),exact(b,c)))
def distinct(cs):return allx(*(neg(exact(a,b)) for i,a in enumerate(cs) for b in cs[i+1:]))
def twoleg():
    f='Record ID|Club example group|Revision|Tie alias|Requirement|Team A alias|Team B alias|Leg 1 home alias|Leg 1 away alias|Leg 1 home score|Leg 1 away score|Leg 1 evidence|Leg 2 home alias|Leg 2 away alias|Leg 2 home score|Leg 2 away score|Leg 2 evidence|Claim A alias|Claim B alias|Claim A total|Claim B total|Claim evidence'.split('|')
    def row(i,g,p,x,y,u,v,ca,cb,st,m=1,swap=True,calc=('','','','')):
        return(i,g,'V1',p,'Required','Team A','Team B','Team A','Team B',x,y,'E1'+p,'Team B' if swap else 'Team A','Team A' if swap else 'Team B',u,v,'E2'+p,'Team A','Team B',ca,cb,'REP'+p,st,m,*calc,('Team A' if calc[0]>calc[1] else 'Team B' if calc[1]>calc[0] else '') if calc[0]!='' else '')
    rows=[row('R1','Group A','T1',1,2,0,3,4,2,'Aggregate matched',calc=(4,2,2,'Unequal totals')),row('R2','Group A','T2',1,2,0,3,1,5,'Held claimed aggregate mismatch',calc=(4,2,2,'Unequal totals')),row('R3','Group B','T3',1,0,1,0,1,1,'Tie unresolved',calc=(1,1,0,'Tie unresolved')),row('','Group B','T4',1,2,0,3,4,2,'Held missing record ID'),row('R5','Group C','T5',1,2,0,3,4,2,'Held side orientation mismatch',swap=False),row('R6','Group C','T6',1,'',0,3,4,2,'Held invalid score'),row('R7','Group C','T7',0,0,0,0,0,0,'Tie unresolved',calc=(0,0,0,'Tie unresolved'))]
    def total(r,c):return f'IF(H{r}={c}{r},J{r},K{r})+IF(M{r}={c}{r},O{r},P{r})'
    def ck(r):
        F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V=[f'{x}{r}' for x in 'FGHIJKLMNOPQRSTUV']
        return [(anyx(missing(F,G,H,I,L,M,N,Q,R,S,V),exact(F,G)),'Held missing/duplicate team evidence'),(anyx(neg(pair(F,G,H,I)),neg(exact(H,N)),neg(exact(I,M))),'Held side orientation mismatch'),(anyx(*(neg(score(c)) for c in [J,K,O,P]),neg(nonnegative(T,'20000')),neg(nonnegative(U,'20000'))),'Held invalid score'),(anyx(neg(exact(F,R)),neg(exact(G,S))),'Held claimed identity mismatch'),(anyx(refs_unique(L,['L','Q','V'])+'>1',refs_unique(Q,['L','Q','V'])+'>1',refs_unique(V,['L','Q','V'])+'>1'),'Held repeated evidence'),(anyx(total(r,'F')+'<>'+T,total(r,'G')+'<>'+U),'Held claimed aggregate mismatch'),(total(r,'F')+'='+total(r,'G'),'Tie unresolved')]
    states=['Aggregate matched','Held claimed aggregate mismatch','Tie unresolved'];v=lambda r,x:on(r,'W',states,x)
    def run():return simple('club-two-leg-swapped-side-aggregate-audit','Club Two Leg Swapped Side Aggregate Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**{j:integer(10000) for j in [9,10,14,15]},19:integer(20000),20:integer(20000)},{**{j:'i' for j in [9,10,14,15,19,20]}},['Two distinct fictional team aliases, two complete supplied games with exact swapped home/away identities. Integer score 0–10000, separate evidence and claimed totals linked to exact team aliases. Aggregate by identity not home column.','Tie unresolved, no advancement, tie-break rule, actual result/ranking, gambling or predictions.'],[('Calculated team A total',lambda r:v(r,total(r,'F')),'i'),('Calculated team B total',lambda r:v(r,total(r,'G')),'i'),('Signed A minus B total',lambda r:v(r,f'Y{r}-Z{r}'),'a'),('Tie diagnostic',lambda r:v(r,f'IF(Y{r}=Z{r},"Tie unresolved","Unequal totals")'),'t'),('Higher aggregate alias (arithmetic only)',lambda r:v(r,f'IF(Y{r}>Z{r},F{r},IF(Z{r}>Y{r},G{r},""))'),'t')])
    return derived(run,['Calculated A score','Calculated B score'],[24,25])
def trio():
    f=['Record ID','Club example group','Revision','Mini-table alias','Requirement','Team A alias','Team B alias','Team C alias','Overall points A','Overall points B','Overall points C','Overall tie evidence']
    games=[tuple(col(12+5*j+k) for k in range(5)) for j in range(3)]
    for j in range(3):f += [f'Game {j+1} home alias',f'Game {j+1} away alias',f'Game {j+1} home score',f'Game {j+1} away score',f'Game {j+1} evidence']
    f+=['Claimed mini points A','Claimed mini points B','Claimed mini points C','Claimed mini difference A','Claimed mini difference B','Claimed mini difference C','Claim evidence']
    def row(i,g,p,ga,pts,diffs,st,m=1,overall=(8,8,8),calc=('',)*12):
        vals=[]
        for j,(home,away,h,a) in enumerate(ga):vals += [home,away,h,a,'G'+p+str(j)]
        return(i,g,'V1',p,'Required','A','B','C',*overall,'TIE'+p,*vals,*pts,*diffs,'REP'+p,st,m,*calc)
    ga=[('A','B',3,0),('B','C',2,0),('C','A',1,0)]
    vals=(3,3,1,2,3,2,3,-1,3,1,2,-1)
    rows=[row('R1','Group A','T1',ga,[3,3,3],[2,-1,-1],'Mini table matched',calc=vals),row('R2','Group A','T2',ga,[3,3,3],[3,-2,-1],'Held mini table mismatch',calc=vals),row('R3','Group B','T3',[('B','A',0,3),('C','B',0,2),('A','C',0,1)],[3,3,3],[2,-1,-1],'Mini table matched',calc=vals),row('','Group B','T4',ga,[3,3,3],[2,-1,-1],'Held missing record ID'),row('R5','Group C','T5',[('A','B',3,0),('B','C',2,0),('A','B',1,0)],[3,3,3],[2,-1,-1],'Held repeated pair'),row('R6','Group C','T6',ga,[3,3,3],[2,-1,-1],'Held unequal overall points',overall=(8,8,7)),row('R7','Group C','T7',[('A','B',0,0),('B','C',0,0),('C','A',0,0)],[2,2,2],[0,0,0],'Mini table matched',calc=(2,0,0,0,2,0,0,0,2,0,0,0))]
    def gf(r,t,against=False):
        return '+'.join(f'IF(EXACT({t}{r},{a}{r}),{d if against else c}{r},IF(EXACT({t}{r},{b}{r}),{c if against else d}{r},0))' for a,b,c,d,e in games)
    def points(r,t):
        return '+'.join(f'IF(EXACT({t}{r},{a}{r}),IF({c}{r}>{d}{r},3,IF({c}{r}={d}{r},1,0)),IF(EXACT({t}{r},{b}{r}),IF({d}{r}>{c}{r},3,IF({d}{r}={c}{r},1,0)),0))' for a,b,c,d,e in games)
    def diff(r,t):return f'({gf(r,t)})-({gf(r,t,True)})'
    def ck(r):
        F,G,H,I,J,K,L=[f'{x}{r}' for x in 'FGHIJKL'];teams=[F,G,H]
        bad=[]
        for a,b,c,d,e in games:
            aa,bb,cc,dd,ee=[f'{x}{r}' for x in [a,b,c,d,e]]
            bad.append(anyx(neg(anyx(*(exact(aa,t) for t in teams))),neg(anyx(*(exact(bb,t) for t in teams))),exact(aa,bb),neg(score(cc)),neg(score(dd)),blank(ee)))
        dup=anyx(*(pair(f'{a}{r}',f'{b}{r}',f'{c}{r}',f'{d}{r}') for j,(a,b,_,_,_) in enumerate(games) for c,d,_,_,_ in games[j+1:]))
        return [(anyx(missing(F,G,H,L,f'AH{r}'),neg(distinct(teams)),*(neg(score(x)) for x in [I,J,K])),'Held invalid tied group'),(anyx(I+'<>'+J,J+'<>'+K),'Held unequal overall points'),(anyx(*bad),'Held invalid game'),(dup,'Held repeated pair'),(anyx(*(refs_unique(f'{s[4]}{r}',[x[4] for x in games])+'>1' for s in games),countid('AH',f'AH{r}')+'>1'),'Held repeated evidence'),(anyx(*(neg(nonnegative(f'{c}{r}','6')) for c in ['AB','AC','AD']),*(neg(valid_num(f'{c}{r}','-20000','20000',True)) for c in ['AE','AF','AG'])),'Held invalid mini claim'),(anyx(*(points(r,t)+f'<>{c}{r}' for t,c in zip('FGH',['AB','AC','AD'])),*(diff(r,t)+f'<>{c}{r}' for t,c in zip('FGH',['AE','AF','AG']))),'Held mini table mismatch')]
    states=['Mini table matched','Held mini table mismatch'];v=lambda r,x:on(r,'AI',states,x)
    extra=[]
    for t in 'FGH':
        extra += [(f'Team {t} mini points',lambda r,t=t:v(r,points(r,t)),'i'),(f'Team {t} goals for',lambda r,t=t:v(r,gf(r,t)),'i'),(f'Team {t} goals against',lambda r,t=t:v(r,gf(r,t,True)),'i'),(f'Team {t} signed difference',lambda r,t=t:v(r,diff(r,t)),'a')]
    def run():return simple('club-tied-trio-mini-table-audit','Club Tied Trio Mini Table Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**{j:integer(10000) for j in [8,9,10,14,15,19,20,24,25]},**{j:integer(6) for j in [27,28,29]},**{j:{'validate':'integer','criteria':'between','minimum':-20000,'maximum':20000} for j in [30,31,32]}},{**{j:'i' for j in [8,9,10,14,15,19,20,24,25,27,28,29]},**{j:'a' for j in [30,31,32]}},['Exactly three distinct fictional teams with equal supplied overall points; exactly three complete independently evidenced oriented games, each unordered pair once. Arithmetic fictional win3/draw1/loss0; mini points, for/against and signed difference by identity; compare claimed mini points/differences.','No rank or tie-break decision, actual results, official rules, prediction or wagering.'],extra)
    return derived(run,['Team A mini points','Team B mini points','Team C mini points'],[36,40,44])

def ranks():
    f=['Record ID','Club example group','Revision','Ranking scenario','Requirement','Complete inventory evidence']
    slots=[tuple(col(6+6*j+k) for k in range(6)) for j in range(4)]
    for j in range(4):f += [f'Team {j+1} alias',f'Team {j+1} points',f'Team {j+1} goals for',f'Team {j+1} goals against',f'Team {j+1} claimed rank',f'Team {j+1} evidence']
    def row(i,g,p,items,st,m=1,calc=('',)*9):
        vals=[]
        for j,x in enumerate(items):vals += [*x,'E'+p+str(j)]
        return(i,g,'V1',p,'Required','INV'+p,*vals,st,m,*calc)
    basic=[('A',8,10,5,1),('B',8,10,5,1),('C',8,9,4,3),('D',7,15,1,4)]
    rows=[row('R1','Group A','S1',basic,'Rank vector matched',calc=(5,5,5,14,1,1,3,4,4)),row('R2','Group A','S2',[('A',8,10,5,1),('B',8,10,5,2),('C',8,9,4,3),('D',7,15,1,4)],'Held rank mismatch',calc=(5,5,5,14,1,1,3,4,3)),row('R3','Group B','S3',[('A',0,0,0,1),('B',0,0,0,1),('C',0,0,0,1),('D',0,0,0,1)],'Rank vector matched',calc=(0,0,0,0,1,1,1,1,4)),row('','Group B','S4',basic,'Held missing record ID'),row('R5','Group C','S5',[('A',8,10,5,1),('A',8,10,5,1),('C',8,9,4,3),('D',7,15,1,4)],'Held repeated team alias'),row('R6','Group C','S6',[('A',8,10,5,0),('B',8,10,5,1),('C',8,9,4,3),('D',7,15,1,4)],'Held invalid points/rank'),row('R7','Group C','S7',[('A',5,0,2,4),('B',5,3,1,1),('C',5,2,1,2),('D',5,1,1,3)],'Rank vector matched',calc=(-2,2,1,0,4,1,2,3,4))]
    def diff(r,j):return f'({slots[j][2]}{r}-{slots[j][3]}{r})'
    def rank(r,j):
        p=f'{slots[j][1]}{r}';f=f'{slots[j][2]}{r}';d=diff(r,j)
        terms=[]
        for k in range(4):
            if k==j:continue
            pp=f'{slots[k][1]}{r}';ff=f'{slots[k][2]}{r}';dd=diff(r,k)
            above=anyx(pp+'>'+p,allx(pp+'='+p,dd+'>'+d),allx(pp+'='+p,dd+'='+d,ff+'>'+f))
            terms.append(f'IF({above},1,0)')
        return '1+'+'+'.join(terms)
    def ck(r):
        return [(blank(f'F{r}'),'Held missing inventory evidence'),(anyx(*(missing(f'{s[0]}{r}',f'{s[5]}{r}') for s in slots),*(neg(score(f'{s[k]}{r}')) for s in slots for k in [1,2,3]),*(neg(positiveint(f'{s[4]}{r}','4')) for s in slots)),'Held invalid points/rank'),(neg(distinct([f'{s[0]}{r}' for s in slots])),'Held repeated team alias'),(anyx(*(refs_unique(f'{s[5]}{r}',[x[5] for x in slots])+'>1' for s in slots)),'Held repeated evidence'),(anyx(*(rank(r,j)+f'<>{s[4]}{r}' for j,s in enumerate(slots))),'Held rank mismatch')]
    states=['Rank vector matched','Held rank mismatch'];v=lambda r,x:on(r,'AE',states,x)
    def run():return simple('club-shared-competition-rank-reconcile','Club Shared Competition Rank Reconcile',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**{6+6*j+k:integer(10000) for j in range(4) for k in [1,2,3]},**{10+6*j:integer(4) for j in range(4)}},{**{6+6*j+k:'i' for j in range(4) for k in [1,2,3,4]}},['Exactly four distinct fictional team aliases, supplied whole points, for/against, claimed rank and independent evidence. Derive signed difference. Arithmetic rank = 1 + count of teams strictly higher in lexicographic points, difference, goals for. Exact tuple ties share rank and the following rank skips.','This is explicit synthetic competition arithmetic, not official ranking, actual league rules, results or wagers.'],[(f'Team {j+1} signed difference',lambda r,j=j:v(r,diff(r,j)),'a') for j in range(4)]+[(f'Team {j+1} computed rank',lambda r,j=j:v(r,rank(r,j)),'i') for j in range(4)]+[('Matched rank entries',lambda r:v(r,'+'.join(f'IF({col(36+j)}{r}={s[4]}{r},1,0)' for j,s in enumerate(slots))),'i')])
    # Chart uses matched entries vs full 4 reference, add expected count visual through local wrapper.
    old=globals()['make']
    def wrap(*args,**kw):
        a=list(args);rows=a[4];a[10]=['Matched rank entries','Expected rank entries']
        def gs(r,j):return f'=SUMIFS({rng("AO")},{rng("B")},B{r})' if j==0 else f'=4*(COUNTIFS({rng("B")},B{r},{rng("AE")},"Rank vector matched")+COUNTIFS({rng("B")},B{r},{rng("AE")},"Held rank mismatch"))'
        a[11]=gs;a[12]=lambda g,j:sum(x[40] for x in rows if x[1]==g and x[30] in states) if j==0 else 4*sum(x[1]==g and x[30] in states for x in rows);kw['chart_title']='Matched versus expected rank entries';return old(*a,**kw)
    globals()['make']=wrap
    try:return run()
    finally:globals()['make']=old
def semifinals():
    f='Record ID|Club example group|Revision|Bracket alias|Requirement|Seed A|Seed B|Seed C|Seed D|Semi 1 side 1 score|Semi 1 side 2 score|Semi 1 evidence|Semi 2 side 1 score|Semi 2 side 2 score|Semi 2 evidence|Recorded final slot 1 alias|Recorded final slot 2 alias|Final evidence'.split('|')
    def row(i,g,p,a,b,c,d,x,y,st,m=1,calc=('','','')):
        return(i,g,'V1',p,'Required','A','B','C','D',a,b,'SEM1'+p,c,d,'SEM2'+p,x,y,'FINAL'+p,st,m,*calc)
    rows=[row('R1','Group A','S1',2,1,0,3,'A','D','Final provenance matched',calc=('A','D',2)),row('R2','Group A','S2',2,1,0,3,'A','C','Held final participant mismatch',calc=('A','D',1)),row('R3','Group B','S3',0,2,3,0,'B','C','Final provenance matched',calc=('B','C',2)),row('','Group B','S4',2,1,0,3,'A','D','Held missing record ID'),row('R5','Group C','S5',1,1,0,3,'A','D','Held unresolved semifinal tie'),row('R6','Group C','S6','',1,0,3,'A','D','Held invalid semifinal score'),row('R7','Group C','S7',2,1,0,3,'D','A','Held final participant mismatch',calc=('A','D',0))]
    w1=lambda r:f'IF(J{r}>K{r},F{r},G{r})';w2=lambda r:f'IF(M{r}>N{r},H{r},I{r})'
    def ck(r):
        F,G,H,I,J,K,L,M,N,O,P,Q,R=[f'{x}{r}' for x in 'FGHIJKLMNOPQR']
        return [(anyx(missing(F,G,H,I,L,O,P,Q,R),neg(distinct([F,G,H,I]))),'Held invalid seed/evidence'),(anyx(*(neg(score(x)) for x in [J,K,M,N])),'Held invalid semifinal score'),(anyx(J+'='+K,M+'='+N),'Held unresolved semifinal tie'),(anyx(*(refs_unique(x,['L','O','R'])+'>1' for x in [L,O,R])),'Held repeated evidence'),(anyx(neg(exact(w1(r),P)),neg(exact(w2(r),Q))),'Held final participant mismatch')]
    states=['Final provenance matched','Held final participant mismatch'];v=lambda r,x:on(r,'S',states,x)
    def run():return simple('club-semifinal-final-participant-provenance','Club Semifinal Final Participant Provenance',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**{j:integer(10000) for j in [9,10,12,13]}},{**{j:'i' for j in [9,10,12,13]}},['Four distinct fictional seed aliases, two complete fixed semis A/B and C/D with independent score evidence. Unequal integer scores required; tie unresolved, no inferred winner. Recorded final slots must match winner of semi 1 and semi 2 respectively, not unordered membership alone.','No actual tournament action, official result, winner prediction, advancement recommendation or wagers.'],[('Calculated semi 1 winner alias',lambda r:v(r,w1(r)),'t'),('Calculated semi 2 winner alias',lambda r:v(r,w2(r)),'t'),('Matching final slots',lambda r:v(r,f'IF(EXACT({w1(r)},P{r}),1,0)+IF(EXACT({w2(r)},Q{r}),1,0)'),'i')])
    old=globals()['make']
    def wrap(*args,**kw):
        a=list(args);rows=a[4];a[10]=['Matching final slots','Expected final slots']
        def gs(r,j):return f'=SUMIFS({rng("W")},{rng("B")},B{r})' if j==0 else f'=2*(COUNTIFS({rng("B")},B{r},{rng("S")},"Final provenance matched")+COUNTIFS({rng("B")},B{r},{rng("S")},"Held final participant mismatch"))'
        a[11]=gs;a[12]=lambda g,j:sum(x[22] for x in rows if x[1]==g and x[18] in states) if j==0 else 2*sum(x[1]==g and x[18] in states for x in rows);kw['chart_title']='Matched versus expected final slots';return old(*a,**kw)
    globals()['make']=wrap
    try:return run()
    finally:globals()['make']=old

def bye():
    f=['Record ID','Club example group','Revision','Round schedule alias','Requirement','Team A alias','Team B alias','Team C alias','Complete inventory evidence']
    rounds=[tuple(col(9+4*j+k) for k in range(4)) for j in range(3)]
    for j in range(3):f += [f'Round {j+1} played alias 1',f'Round {j+1} played alias 2',f'Round {j+1} recorded bye alias',f'Round {j+1} evidence']
    def row(i,g,p,rs,st,m=1,calc=('',)*9):
        vals=[]
        for j,x in enumerate(rs):vals += [*x,'E'+p+str(j)]
        return(i,g,'V1',p,'Required','A','B','C','INV'+p,*vals,st,m,*calc,*([sum(t in x[:2] for x in rs) for t in 'ABC'] if calc[0]!='' else ['','','']))
    rows=[row('R1','Group A','S1',[('A','B','C'),('A','C','B'),('B','C','A')],'Schedule matched',calc=(1,1,1,1,1,1,3,3,3)),row('R2','Group A','S2',[('A','B','B'),('A','C','B'),('B','C','A')],'Held partition mismatch',calc=(1,1,1,1,2,0,2,3,1)),row('R3','Group B','S3',[('B','A','C'),('C','A','B'),('C','B','A')],'Schedule matched',calc=(1,1,1,1,1,1,3,3,3)),row('','Group B','S4',[('A','B','C'),('A','C','B'),('B','C','A')],'Held missing record ID'),row('R5','Group C','S5',[('A','B','C'),('A','C','B'),('A','B','C')],'Held pair/bye frequency',calc=(2,1,0,0,1,2,3,1,1)),row('R6','Group C','S6',[('A','B','C'),('A','C','B'),('B','X','A')],'Held unknown team/evidence'),row('R7','Group C','S7',[('A','C','B'),('B','C','A'),('A','B','C')],'Schedule matched',calc=(1,1,1,1,1,1,3,3,3))]
    pairs=[('F','G'),('F','H'),('G','H')]
    pc=lambda r,a,b:'+'.join(f'IF({pair(f"{x}{r}",f"{y}{r}",f"{a}{r}",f"{b}{r}")},1,0)' for x,y,z,e in rounds)
    bc=lambda r,a:'+'.join(f'IF(EXACT({z}{r},{a}{r}),1,0)' for x,y,z,e in rounds)
    part=lambda r:'+'.join(f'IF({distinct([f"{x}{r}",f"{y}{r}",f"{z}{r}"])},1,0)' for x,y,z,e in rounds)
    def ck(r):
        teams=[f'{x}{r}' for x in 'FGH']
        return [(anyx(missing(*teams,f'I{r}'),neg(distinct(teams))),'Held invalid team inventory'),(anyx(*(anyx(*(neg(anyx(*(exact(f'{c}{r}',t) for t in teams))) for c in s[:3]),blank(f'{s[3]}{r}')) for s in rounds)),'Held unknown team/evidence'),(anyx(*(refs_unique(f'{s[3]}{r}',[x[3] for x in rounds])+'>1' for s in rounds)),'Held repeated round evidence'),(part(r)+'<>3','Held partition mismatch'),(anyx(*(pc(r,a,b)+'<>1' for a,b in pairs),*(bc(r,a)+'<>1' for a in 'FGH')),'Held pair/bye frequency')]
    states=['Schedule matched','Held partition mismatch','Held pair/bye frequency'];v=lambda r,x:on(r,'V',states,x)
    extra=[(f'Played pair {label} count',lambda r,a=a,b=b:v(r,pc(r,a,b)),'i') for label,(a,b) in zip(['AB','AC','BC'],pairs)]+[(f'Team {label} bye count',lambda r,a=a:v(r,bc(r,a)),'i') for label,a in zip('ABC','FGH')]+[('Valid round partition count',lambda r:v(r,part(r)),'i'),('Pairs occurring exactly once',lambda r:v(r,'+'.join(f'IF({pc(r,a,b)}=1,1,0)' for a,b in pairs)),'i'),('Teams with exactly one bye',lambda r:v(r,'+'.join(f'IF({bc(r,a)}=1,1,0)' for a in 'FGH')),'i')]+[(f'Team {label} played count',lambda r,a=a:v(r,'+'.join(f'IF(OR(EXACT({x}{r},{a}{r}),EXACT({y}{r},{a}{r})),1,0)' for x,y,z,e in rounds)),'i') for label,a in zip('ABC','FGH')]
    def run():return simple('club-three-team-bye-round-partition-audit','Club Three Team Bye Round Partition Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional'])},{},['Exactly three distinct synthetic teams and three supplied rounds. Each round two distinct played aliases and one explicitly recorded bye with independent evidence; all three together must partition team set. Each unordered played pair occurs once, each team bye once.','Pair and bye frequency diagnostics computed even if known-alias partition fails; unknown aliases withheld. No scores, actual fixture scheduling, league advice, money or real events.'],extra)
    return derived(run,['Valid round partitions','Pairs once','Teams bye once'],[29,30,31])
def partners():
    f=['Record ID','Club example group','Revision','Partner rotation alias','Requirement','Player A alias','Player B alias','Player C alias','Player D alias','Complete inventory evidence']
    rounds=[tuple(col(10+5*j+k) for k in range(5)) for j in range(3)]
    for j in range(3):f += [f'Round {j+1} side 1 partner 1',f'Round {j+1} side 1 partner 2',f'Round {j+1} side 2 partner 1',f'Round {j+1} side 2 partner 2',f'Round {j+1} evidence']
    def row(i,g,p,rs,st,m=1,calc=('',)*15):
        vals=[]
        for j,x in enumerate(rs):vals += [*x,'E'+p+str(j)]
        return(i,g,'V1',p,'Required','A','B','C','D','INV'+p,*vals,st,m,*calc)
    good=[('A','B','C','D'),('A','C','B','D'),('A','D','B','C')]
    vals=(1,1,1,1,1,1,2,2,2,2,2,2,3,6,6)
    rows=[row('R1','Group A','S1',good,'Rotation matched',calc=vals),row('R2','Group A','S2',[('A','B','C','D'),('A','C','B','D'),('A','B','C','D')],'Held partner/opponent frequency',calc=(2,1,0,0,1,2,1,2,3,3,2,1,3,2,2)),row('R3','Group B','S3',[('D','C','B','A'),('B','D','C','A'),('C','B','D','A')],'Rotation matched',calc=vals),row('','Group B','S4',good,'Held missing record ID'),row('R5','Group C','S5',[('A','A','C','D'),('A','C','B','D'),('A','D','B','C')],'Held round partition',calc=('',)*12+(2,'','')),row('R6','Group C','S6',[('A','X','C','D'),('A','C','B','D'),('A','D','B','C')],'Held unknown player/evidence'),row('R7','Group C','S7',[('A','D','B','C'),('A','B','C','D'),('A','C','B','D')],'Rotation matched',calc=vals)]
    pairs=[(a,b) for i,a in enumerate('FGHI') for b in 'FGHI'[i+1:]]
    def pc(r,a,b):
        return '+'.join(f'IF({pair(f"{x}{r}",f"{y}{r}",f"{a}{r}",f"{b}{r}")},1,0)' for s in rounds for x,y in [s[:2],s[2:4]])
    def oc(r,a,b):
        return '+'.join(f'IF({pair(f"{x}{r}",f"{y}{r}",f"{a}{r}",f"{b}{r}")},1,0)' for s in rounds for x in s[:2] for y in s[2:4])
    def part(r):return '+'.join(f'IF({distinct([f"{x}{r}" for x in s[:4]])},1,0)' for s in rounds)
    def ck(r):
        pl=[f'{x}{r}' for x in 'FGHI']
        return [(anyx(missing(*pl,f'J{r}'),neg(distinct(pl))),'Held invalid player inventory'),(anyx(*(anyx(*(neg(anyx(*(exact(f'{c}{r}',t) for t in pl))) for c in s[:4]),blank(f'{s[4]}{r}')) for s in rounds)),'Held unknown player/evidence'),(anyx(*(refs_unique(f'{s[4]}{r}',[x[4] for x in rounds])+'>1' for s in rounds)),'Held repeated round evidence'),(part(r)+'<>3','Held round partition'),(anyx(*(pc(r,a,b)+'<>1' for a,b in pairs)),'Held partner/opponent frequency')]
    states=['Rotation matched','Held partner/opponent frequency','Held round partition'];v=lambda r,x:on(r,'Z',states[:2],x)
    vpart=lambda r,x:on(r,'Z',states,x)
    labels=['AB','AC','AD','BC','BD','CD']
    extra=[(f'Partner pair {label} count',lambda r,a=a,b=b:v(r,pc(r,a,b)),'i') for label,(a,b) in zip(labels,pairs)]+[(f'Opponent pair {label} count',lambda r,a=a,b=b:v(r,oc(r,a,b)),'i') for label,(a,b) in zip(labels,pairs)]+[('Valid full partitions',lambda r:vpart(r,part(r)),'i'),('Partnership pairs exactly once',lambda r:v(r,'+'.join(f'IF({pc(r,a,b)}=1,1,0)' for a,b in pairs)),'i'),('Opponent pairs exactly twice',lambda r:v(r,'+'.join(f'IF({oc(r,a,b)}=2,1,0)' for a,b in pairs)),'i')]
    def run():return simple('club-four-player-rotating-partner-audit','Club Four Player Rotating Partner Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional'])},{},['Exactly four distinct fictional players, exactly three rounds of two opposite partner pairs and distinct round evidence. Every round partitions four players. Count six unordered partnership pairs and separately six unordered opponent pairs across rounds. With valid full partitions, each pair is either partners or opponents each round: exactly one partnership implies exactly two opponent encounters. Opponent counts independently computed from cross-side pairs.','If partition invalid withhold pair frequency diagnostics (valid partition count remains). No real players, scheduling, ranking, scores, wagering or money.'],extra)
    return derived(run,['Partner pairs once','Opponent pairs twice'],[40,41])
FUNCS=[twoleg,trio,ranks,semifinals,bye,partners]
REFS=['https://syncrize.gumroad.com/l/tournament-day-kit','https://bracketforgehq.com/round-robin-bracket/','https://www.ixam.net/en/tools/round-robin-planner/?embed=1','https://payhip.com/b/2r5YP','https://elimly.com/create/round-robin-schedule','https://www.etsy.com/listing/4582915537/pickleball-round-robin-generator']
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
