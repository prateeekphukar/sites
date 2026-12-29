#!/usr/bin/env python3
"""Six original fictional label layout record arithmetic workbook templates by Peedeefff; requires XlsxWriter."""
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
            for word in (('Graph complete','Guide reachable','Edge valid') if slug=='digital-package-start-node-reachability-audit' else ('Strip claims matched','Clearance count matched','Scale claims matched','Area claims matched','Translation claims matched','Turn claims matched','Input valid')):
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
    X,Y,Z,U,E=[f'{col(start+k)}{r}' for k in range(5)]
    return [(missing(X,Y,Z,U,E),'Held missing observation evidence'),(anyx(neg(exact(f'F{r}',q('mm'))),neg(exact(f'B{r}',X)),neg(exact(f'C{r}',Y)),neg(exact(f'D{r}',Z)),neg(exact(f'F{r}',U))),'Held observed scope/version/unit mismatch'),(countid(col(start+4),E)+'>1','Held repeated observation evidence')]
def iv(js,hi=10000):return {j:integer(hi) for j in js}
def strips():
    f='Record ID|Scenario group|Revision|Strip layout alias|Requirement|Unit alias|Frame width|Frame height|Item axis a|Item axis b|Gap|Claim normal-only yield|Claim rotated-only yield|Claim mixed normal rows|Claim mixed rotated rows|Claim mixed total|Observed group|Observed revision|Observed layout alias|Observed unit|Observation evidence|Input review|Known required marker|Normal columns|Rotated columns|Normal-only yield|Rotated-only yield'.split('|')
    f += [f'Rotated rows candidate i={j}' for j in range(7)]+[f'Mixed lex score i={j}' for j in range(7)]+['Best normal rows i','Best rotated rows j','Best mixed total','Final review']
    def row(i,g,p,W,H,a,b,gap,claims,gate='Input valid',m=1,rev='V1'):
        if gate=='Input valid':
            cn=(W+gap)//(a+gap);cr=(W+gap)//(b+gap);nc=min(6,(H+gap)//(b+gap));rc=min(6,(H+gap)//(a+gap));yn=cn*nc;yr=cr*rc
            js=[];scores=[]
            for k in range(7):
                j=max(0,min(6,(H+gap-k*(b+gap))//(a+gap))) if cr else 0
                js.append(j);scores.append((k*cn+j*cr)*10+6-k if k<=nc and (cn>0 or k==0) else '')
            ii=max(range(7),key=lambda k:scores[k] if isinstance(scores[k],int) else -1);jj=js[ii];tot=ii*cn+jj*cr
            st='Strip claims matched' if tuple(claims)==(yn,yr,ii,jj,tot) else 'Held strip claim mismatch'
            tail=[cn,cr,yn,yr,*js,*scores,ii,jj,tot,st]
        else:tail=['']*21+[gate]
        return(i,g,'V1',p,'Required','mm',W,H,a,b,gap,*claims,g,rev,p,'mm','E'+p,gate,m,*tail)
    rows=[row('R1','Group A','L1',100,100,60,35,0,(2,2,1,1,3)),row('R2','Group A','L2',100,100,60,35,0,(2,2,0,1,2)),row('R3','Group B','L3',100,100,50,50,0,(4,4,0,2,4)),row('R4','Group B','L4',10,10,20,30,0,(0,0,0,0,0)),row('','Group B','L5',100,100,60,35,0,(2,2,1,1,3),'Held missing record ID'),row('R6','Group C','L6',100,100,0,35,0,(0,0,0,0,0),'Held invalid geometry/claims'),row('R7','Group C','L7',100,100,60,35,0,(2,2,1,1,3),'Held observed scope/version/unit mismatch',rev='V0')]
    # 21 inputs A:U, V gate 21, W marker22, X:Y cols23..24, Z:AA pure yields25..26, AB:AH j, AI:AO score, AP:AR best, AS final
    cn=lambda r:f'QUOTIENT(G{r}+K{r},I{r}+K{r})';cr=lambda r:f'QUOTIENT(G{r}+K{r},J{r}+K{r})'
    nc=lambda r:f'MIN(6,QUOTIENT(H{r}+K{r},J{r}+K{r}))';rc=lambda r:f'MIN(6,QUOTIENT(H{r}+K{r},I{r}+K{r}))'
    def gate(r):
        A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P=[f'{x}{r}' for x in 'ABCDEFGHIJKLMNOP']
        return ladder([(countid('A',A)+'>1','Held duplicate record ID'),(missing(B,C,D),'Held missing grid key'),(neg(valid_choice(E,['Required','Optional'])),'Held unclassified role'),(group_count(keys(r,'BCD'))+'>1','Held duplicate grid key'),(anyx(*(neg(pp(c)) for c in [G,H,I,J]),neg(nn(K,'1000')),neg(nn(L,'60000')),neg(nn(M,'60000')),neg(nn(N,'6')),neg(nn(O,'6')),neg(nn(P,'120000'))),'Held invalid geometry/claims')]+obs(r,16),'Input valid')
    def jcalc(r,i):return f'IF(Y{r}=0,0,MIN(6,QUOTIENT(MAX(0,H{r}+K{r}-{i}*(J{r}+K{r})),I{r}+K{r})))'
    def score(r,i):return f'IF(AND({i}<={nc(r)},OR(X{r}>0,{i}=0)),({i}*X{r}+{col(27+i)}{r}*Y{r})*10+6-{i},"")'
    onr=lambda r,z:f'IF(V{r}="Input valid",{z},"")'
    fs={21:(review_guard(gate,'U'),cached(21)),22:(checked_guard(lambda r:marker(r,'BCD','E'),'V'),cached(22))}
    for j,fn in enumerate([cn,cr,lambda r:f'X{r}*{nc(r)}',lambda r:f'Y{r}*{rc(r)}']):fs[23+j]=(checked_guard(lambda r,fn=fn:onr(r,fn(r)),'V'),cached(23+j))
    for j in range(7):
        fs[27+j]=(checked_guard(lambda r,k=j:onr(r,jcalc(r,k)),'V'),cached(27+j));fs[34+j]=(checked_guard(lambda r,k=j:onr(r,score(r,k)),'V'),cached(34+j))
    fs[41]=(checked_guard(lambda r:onr(r,f'6-MOD(MAX(AI{r}:AO{r}),10)'),'V'),cached(41))
    fs[42]=(checked_guard(lambda r:onr(r,jcalc(r,f'AP{r}')),'V'),cached(42))
    fs[43]=(checked_guard(lambda r:onr(r,f'AP{r}*X{r}+AQ{r}*Y{r}'),'V'),cached(43))
    fs[44]=(checked_guard(lambda r:f'IF(V{r}<>"Input valid",V{r},IF(AND(Z{r}=L{r},AA{r}=M{r},AP{r}=N{r},AQ{r}=O{r},AR{r}=P{r}),"Strip claims matched","Held strip claim mismatch"))','V'),cached(44))
    groups=['Group A','Group B','Group C'];k=[metric('Known required layout keys',f'=SUM({rng("W")})',7,'i'),metric('Matched layouts','='+row_count('AS','Strip claims matched'),3,'i'),metric('Held layouts','='+held_count('AS'),4,'i')]
    def gs(r,j):
        return f'=IF(COUNTIFS({rng("B")},B{r},{rng("V")},"Input valid")=0,"",SUMIFS({rng(["Z","AA","AR"][j])},{rng("B")},B{r}))'
    def gv(g,j):
        vals=[x[[25,26,43][j]] for x in rows if x[1]==g and x[21]=='Input valid'];return sum(vals) if vals else ''
    return make('Label Mixed Orientation Row Strip Bound Audit','label-mixed-orientation-row-strip-bound-audit','Fictional bounded row strip arithmetic, not general rectangle packing.',f,rows,fs,{4:options(['Required','Optional']),5:options(['mm']),**iv([6,7,8,9]),10:integer(1000),**iv([11,12],60000),**iv([13,14],6),15:integer(120000),19:options(['mm'])},{**{j:'i' for j in list(range(6,16))+list(range(22,44))}},k,groups,['Normal-only count','Rotated-only count','Best mixed count'],gs,gv,['Fictional positive integer frame and item axes ≤10000 mm; gap0..1000. Normal columns floor((W+g)/(a+g)); rotated columns swap a/b; each strip type bounded six rows. For i=0..6 normal rows, j=min(6,floor(max(0,H+g−i(b+g))/(a+g))) if rotated columns positive, zero otherwise; invalid i excluded. Maximize i×normal columns+j×rotated columns; lowest i tie (encoded total×10+6−i).','Checks limited row-strip convention and five independent claims, not a packing optimum, actual printing, cutting, settings, artwork, procurement or price.'],chart_title='Single-orientation and mixed row-strip counts')
def circles():
    f='Record ID|Scenario group|Revision|Circle layout alias|Requirement|Unit alias|Frame width|Frame height|Diameter|Clearance gap|Horizontal pitch|Vertical pitch|Odd-row offset|Claim even-row count|Claim odd-row count|Claim row count|Claim total count|Observed group|Observed revision|Observed layout alias|Observed unit|Observation evidence'.split('|')
    def row(i,g,p,W,H,d,gap,pitch,v,o,claims,st,m=1,rev='V1',calc=('',)*5):return(i,g,'V1',p,'Required','mm',W,H,d,gap,pitch,v,o,*claims,g,rev,p,'mm','E'+p,st,m,*calc)
    rows=[row('R1','Group A','C1',100,100,20,0,20,18,10,(5,4,5,23),'Clearance count matched',calc=(5,4,5,23,424)),row('R2','Group A','C2',100,100,20,0,20,18,10,(5,5,5,25),'Held circle count mismatch',calc=(5,4,5,23,424)),row('R3','Group B','C3',10,10,20,0,20,18,10,(0,0,0,0),'Clearance count matched',calc=(0,0,0,0,424)),row('R4','Group B','C4',100,20,20,0,20,20,0,(5,5,1,5),'Clearance count matched',calc=(5,5,1,5,400)),row('','Group B','C5',100,100,20,0,20,18,10,(5,4,5,23),'Held missing record ID'),row('R6','Group C','C6',100,100,20,0,20,9,10,(5,4,9,41),'Held invalid pitch clearance'),row('R7','Group C','C7',100,100,20,0,20,18,20,(5,4,5,23),'Held invalid geometry/claims'),row('R8','Group C','C8',100,100,20,0,20,18,10,(5,4,5,23),'Held observed scope/version/unit mismatch',rev='V0')]
    A=lambda r:f'IF(G{r}<I{r},0,QUOTIENT(G{r}-I{r},K{r})+1)'
    B=lambda r:f'IF(G{r}<I{r}+M{r},0,QUOTIENT(G{r}-I{r}-M{r},K{r})+1)'
    R=lambda r:f'IF(H{r}<I{r},0,QUOTIENT(H{r}-I{r},L{r})+1)'
    total=lambda r:f'({A(r)})*QUOTIENT(({R(r)})+1,2)+({B(r)})*QUOTIENT({R(r)},2)'
    sq=lambda r:f'MIN(M{r},K{r}-M{r})^2+L{r}^2'
    def ck(r):
        G,H,I,J,K,L,M,N,O,P,Q=[f'{x}{r}' for x in 'GHIJKLMNOPQ']
        return [(anyx(*(neg(pp(c)) for c in [G,H,I,K,L]),neg(nn(J,'1000')),neg(nn(M)),M+'>='+K,*(neg(nn(c,'100000000')) for c in [N,O,P,Q])),'Held invalid geometry/claims')]+obs(r,17)+[(anyx(K+'<'+I+'+'+J,sq(r)+f'<({I}+{J})^2',f'2*{L}<{I}+{J}'),'Held invalid pitch clearance'),(anyx(A(r)+'<>'+N,B(r)+'<>'+O,R(r)+'<>'+P,total(r)+'<>'+Q),'Held circle count mismatch')]
    states=['Clearance count matched','Held circle count mismatch'];v=lambda r,z:on(r,'W',states,z)
    def run():return simple('label-staggered-circle-pitch-clearance-count-audit','Label Staggered Circle Pitch Clearance Count Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['mm']),**iv([6,7,8,10,11,12]),9:integer(1000),**iv([13,14,15,16],100000000),20:options(['mm'])},{**{j:'i' for j in range(6,17)}},['Fictional positive W,H,d, horizontal pitch p and vertical pitch v, gap≥0 and 0≤offset<p. Explicit clearance: p≥d+g, min(o,p−o)²+v²≥(d+g)², 2v≥d+g. If target frame too small counts zero. Even row A, shifted odd row B, row count R; total A×ceil(R/2)+B×floor(R/2).','Independent four claims and scope/unit evidence. This fixed layout test is not actual label packing, print, cutting, calibration, artwork or pricing.'],[('Calculated even row count',lambda r:v(r,A(r)),'i'),('Calculated odd row count',lambda r:v(r,B(r)),'i'),('Calculated row count',lambda r:v(r,R(r)),'i'),('Calculated total circle count',lambda r:v(r,total(r)),'i'),('Nearest diagonal squared clearance',lambda r:v(r,sq(r)),'i')])
    return derived(run,['Even-row circle count','Odd-row circle count'],[24,25])
def scale():
    f='Record ID|Scenario group|Revision|Scale alias|Requirement|Unit alias|Horizontal reference alias|Horizontal target mm|Horizontal observed mm|Horizontal evidence|Vertical reference alias|Vertical target mm|Vertical observed mm|Vertical evidence|Tolerance bps|Claim x factor bps|Claim y factor bps|Claim cross difference|Claim denominator|Claim within tolerance|Observed group|Observed revision|Observed scale alias|Observed unit|Observation evidence'.split('|')
    def row(i,g,p,tx,ty,mx,my,t,claims,st,m=1,id2=None,rev='V1',calc=('',)*5):return(i,g,'V1',p,'Required','mm',p+'X',tx,mx,'EX'+p,id2 or p+'Y',ty,my,'EY'+p,t,*claims,g,rev,p,'mm','E'+p,st,m,*calc)
    rows=[row('R1','Group A','S1',100,100,99,101,200,(9900,10100,200,10000,'YES'),'Scale claims matched',calc=(9900,10100,200,10000,1)),row('R2','Group A','S2',100,100,99,101,199,(9900,10100,200,10000,'NO'),'Held tolerance exceedance',calc=(9900,10100,200,10000,0)),row('R3','Group B','S3',100,100,99,101,200,(9900,10100,199,10000,'YES'),'Held scale claim mismatch',calc=(9900,10100,200,10000,1)),row('R4','Group B','S4',3,6,1,2,0,(3333,3333,0,18,'YES'),'Scale claims matched',calc=(3333,3333,0,18,1)),row('','Group B','S5',100,100,99,101,200,(9900,10100,200,10000,'YES'),'Held missing record ID'),row('R6','Group C','S6',0,100,99,101,200,(0,10100,200,0,'YES'),'Held invalid scale facts'),row('R7','Group C','S7',100,100,99,101,200,(9900,10100,200,10000,'YES'),'Held duplicate reference alias',id2='S7X'),row('R8','Group C','S8',100,100,99,101,200,(9900,10100,200,10000,'YES'),'Held observed scope/version/unit mismatch',rev='V0')]
    xb=lambda r:f'QUOTIENT(10000*I{r},H{r})';yb=lambda r:f'QUOTIENT(10000*M{r},L{r})';cross=lambda r:f'ABS(I{r}*L{r}-M{r}*H{r})';den=lambda r:f'H{r}*L{r}';fits=lambda r:f'{cross(r)}*10000<=O{r}*({den(r)})'
    def ck(r):
        G,H,I,J,K,L,M,N,O,P,Q,R,S,T=[f'{x}{r}' for x in 'GHIJKLMNOPQRST']
        return [(anyx(missing(G,J,K,N),*(neg(pp(c)) for c in [H,I,L,M]),neg(nn(O)),*(neg(nn(c,'100000000')) for c in [P,Q,R,S]),neg(valid_choice(T,['YES','NO']))),'Held invalid scale facts'),(exact(G,K),'Held duplicate reference alias'),(anyx(refs_unique(J,['J','N','Y'])+'>1',refs_unique(N,['J','N','Y'])+'>1'),'Held repeated reference evidence')]+obs(r,20)+[(anyx(xb(r)+'<>'+P,yb(r)+'<>'+Q,cross(r)+'<>'+R,den(r)+'<>'+S,neg(exact(f'IF({fits(r)},"YES","NO")',T))),'Held scale claim mismatch'),(neg(fits(r)),'Held tolerance exceedance')]
    states=['Scale claims matched','Held scale claim mismatch','Held tolerance exceedance'];v=lambda r,z:on(r,'Z',states,z)
    def run():return simple('label-two-axis-reference-scale-anisotropy-audit','Label Two Axis Reference Scale Anisotropy Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['mm']),**iv([7,8,11,12,14]),**iv([15,16,17,18],100000000),19:options(['YES','NO']),23:options(['mm'])},{**{j:'i' for j in [7,8,11,12,14,15,16,17,18]}},['Two distinct fictional reference aliases/evidence, positive target and observed lengths per axis in mm; integer tolerance bps 0..10000. Display floor factor bps separately. Exact anisotropy test cross=abs(mx×ty−my×tx), denom=tx×ty; cross×10000≤t×denom. Compare five independent claims.','Truthful exceedance held. No real calibration, printer settings, print/cut, artwork or manufacturing advice.'],[('X factor floor bps',lambda r:v(r,xb(r)),'i'),('Y factor floor bps',lambda r:v(r,yb(r)),'i'),('Exact cross difference',lambda r:v(r,cross(r)),'i'),('Exact denominator',lambda r:v(r,den(r)),'i'),('Within tolerance flag',lambda r:v(r,f'IF({fits(r)},1,0)'),'i')])
    # Use reference-length sums rather than aggregating bps across unrelated cases.
    old=globals()['make']
    def wrap(*args,**kw):
        a=list(args);rows=a[4];a[10]=['X target mm','X observed mm','Y target mm','Y observed mm'];cs=['H','I','L','M']
        def gs(r,j):
            c=cs[j];n='+'.join(f'COUNTIFS({rng("B")},B{r},{rng("Z")},{q(st)})' for st in states)
            sums='+'.join(f'SUMIFS({rng(c)},{rng("B")},B{r},{rng("Z")},{q(st)})' for st in states)
            return f'=IF({n}=0,"",{sums})'
        def gv(g,j):
            vals=[x[[7,8,11,12][j]] for x in rows if x[1]==g and x[25] in states];return sum(vals) if vals else ''
        a[11]=gs;a[12]=gv;kw['chart_title']='Comparable reference lengths in mm';return old(*a,**kw)
    globals()['make']=wrap
    try:return run()
    finally:globals()['make']=old

def rectangles():
    f='Record ID|Scenario group|Revision|Layout alias|Requirement|Unit alias|Frame width|Frame height|Rectangle A alias|A x0|A y0|A x1|A y1|A evidence|Rectangle B alias|B x0|B y0|B x1|B y1|B evidence|Claim intersection width|Claim intersection height|Claim overlap area|Claim union area|Claim uncovered area|Observed group|Observed revision|Observed layout alias|Observed unit|Observation evidence'.split('|')
    def row(i,g,p,W,H,a,b,claims,st,m=1,id2=None,rev='V1',calc=('',)*7):return(i,g,'V1',p,'Required','mm',W,H,p+'A',*a,'EA'+p,id2 or p+'B',*b,'EB'+p,*claims,g,rev,p,'mm','E'+p,st,m,*calc)
    a=(10,20,50,60);b=(30,40,70,80)
    rows=[row('R1','Group A','R1',100,100,a,b,(20,20,400,2800,7200),'Area claims matched',calc=(20,20,400,2800,7200,1600,1600)),row('R2','Group A','R2',100,100,a,b,(20,20,400,3200,6800),'Held area claim mismatch',calc=(20,20,400,2800,7200,1600,1600)),row('R3','Group B','R3',100,100,(0,0,50,100),(50,0,100,100),(0,100,0,10000,0),'Area claims matched',calc=(0,100,0,10000,0,5000,5000)),row('R4','Group B','R4',100,100,(0,0,20,20),(40,40,60,60),(0,0,0,800,9200),'Area claims matched',calc=(0,0,0,800,9200,400,400)),row('','Group B','R5',100,100,a,b,(20,20,400,2800,7200),'Held missing record ID'),row('R6','Group C','R6',100,100,a,(30,40,110,80),(20,20,400,2800,7200),'Held invalid rectangles/claims'),row('R7','Group C','R7',100,100,a,b,(20,20,400,2800,7200),'Held duplicate rectangle alias',id2='R7A'),row('R8','Group C','R8',100,100,a,b,(20,20,400,2800,7200),'Held observed scope/version/unit mismatch',rev='V0')]
    iw=lambda r:f'MAX(0,MIN(L{r},R{r})-MAX(J{r},P{r}))'
    ih=lambda r:f'MAX(0,MIN(M{r},S{r})-MAX(K{r},Q{r}))'
    aa=lambda r:f'(L{r}-J{r})*(M{r}-K{r})';bb=lambda r:f'(R{r}-P{r})*(S{r}-Q{r})'
    overlap=lambda r:f'({iw(r)})*({ih(r)})';union=lambda r:f'{aa(r)}+{bb(r)}-({overlap(r)})';unc=lambda r:f'G{r}*H{r}-({union(r)})'
    def ck(r):
        G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W,X,Y=[f'{x}{r}' for x in 'GHIJKLMNOPQRSTUVWXY']
        return [(anyx(neg(pp(G)),neg(pp(H)),missing(I,N,O,T),*(neg(nn(c)) for c in [J,K,L,M,P,Q,R,S,U,V]),*(neg(nn(c,'100000000')) for c in [W,X,Y]),J+'>='+L,K+'>='+M,P+'>='+R,Q+'>='+S,L+'>'+G,R+'>'+G,M+'>'+H,S+'>'+H),'Held invalid rectangles/claims'),(exact(I,O),'Held duplicate rectangle alias'),(anyx(refs_unique(N,['N','T','AD'])+'>1',refs_unique(T,['N','T','AD'])+'>1'),'Held repeated rectangle evidence')]+obs(r,25)+[(anyx(*(fn(r)+'<>'+c for fn,c in zip([iw,ih,overlap,union,unc],[U,V,W,X,Y]))),'Held area claim mismatch')]
    states=['Area claims matched','Held area claim mismatch'];v=lambda r,z:on(r,'AE',states,z)
    def run():return simple('label-two-rectangle-overlap-union-area-audit','Label Two Rectangle Overlap Union Area Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['mm']),**iv([6,7,9,10,11,12,15,16,17,18,20,21]),**iv([22,23,24],100000000),28:options(['mm'])},{**{j:'i' for j in [6,7,9,10,11,12,15,16,17,18,20,21,22,23,24]}},['Fictional positive W/H, two distinct nonempty axis-aligned half-open rectangles wholly contained, integer boundary coordinates in mm. Intersection width/height=max(0,min upper−max lower); intersection area, union subtract overlap, uncovered frame area distinct. Independent five claims and exact scope/revision/unit.','Touching gives area zero even if one intersection dimension positive. No actual label design, print/cut, settings, artwork or procurement.'],[(label,lambda r,fn=fn:v(r,fn(r)),'i') for label,fn in [('Intersection width mm',iw),('Intersection height mm',ih),('Overlap area mm²',overlap),('Union area mm²',union),('Uncovered area mm²',unc),('Rectangle A area mm²',aa),('Rectangle B area mm²',bb)]])
    return derived(run,['Overlap area mm²','Union area mm²','Uncovered area mm²'],[34,35,36])
def anchors():
    f='Record ID|Scenario group|Revision|Translation alias|Requirement|Unit alias|Frame width|Frame height|Anchor A alias|A source x|A source y|A observed x|A observed y|A evidence|Anchor B alias|B source x|B source y|B observed x|B observed y|B evidence|Tolerance mm|Claim dx A|Claim dy A|Claim dx B|Claim dy B|Claim maximum difference|Claim within tolerance|Observed group|Observed revision|Observed translation alias|Observed unit|Observation evidence'.split('|')
    def row(i,g,p,W,H,a,b,t,claims,st,m=1,id2=None,rev='V1',calc=('',)*6):return(i,g,'V1',p,'Required','mm',W,H,p+'A',*a,'EA'+p,id2 or p+'B',*b,'EB'+p,t,*claims,g,rev,p,'mm','E'+p,st,m,*calc)
    a=(10,10,15,13);b=(80,50,84,54)
    rows=[row('R1','Group A','A1',100,100,a,b,1,(5,3,4,4,1,'YES'),'Translation claims matched',calc=(5,3,4,4,1,1)),row('R2','Group A','A2',100,100,a,b,0,(5,3,4,4,1,'NO'),'Held translation tolerance',calc=(5,3,4,4,1,0)),row('R3','Group B','A3',100,100,a,b,1,(5,3,5,3,0,'YES'),'Held translation claim mismatch',calc=(5,3,4,4,1,1)),row('R4','Group B','A4',100,100,(10,10,0,0),(100,100,90,90),0,(-10,-10,-10,-10,0,'YES'),'Translation claims matched',calc=(-10,-10,-10,-10,0,1)),row('','Group B','A5',100,100,a,b,1,(5,3,4,4,1,'YES'),'Held missing record ID'),row('R6','Group C','A6',100,100,a,(10,10,84,54),1,(5,3,4,4,1,'YES'),'Held duplicate point'),row('R7','Group C','A7',100,100,a,b,1,(5,3,4,4,1,'YES'),'Held duplicate anchor alias',id2='A7A'),row('R8','Group C','A8',100,100,a,b,1,(5,3,4,4,1,'YES'),'Held observed scope/version/unit mismatch',rev='V0')]
    dx1=lambda r:f'L{r}-J{r}';dy1=lambda r:f'M{r}-K{r}';dx2=lambda r:f'R{r}-P{r}';dy2=lambda r:f'S{r}-Q{r}'
    md=lambda r:f'MAX(ABS(({dx1(r)})-({dx2(r)})),ABS(({dy1(r)})-({dy2(r)})))'
    def ck(r):
        G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W,X,Y,Z,AA=[f'{x}{r}' for x in ['G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z','AA']]
        return [(anyx(neg(pp(G)),neg(pp(H)),missing(I,N,O,T),*(neg(nn(c)) for c in [J,K,L,M,P,Q,R,S,U,Z]),*(f'{c}>{G}' for c in [J,L,P,R]),*(f'{c}>{H}' for c in [K,M,Q,S]),*(neg(valid_num(c,'-10000','10000',True)) for c in [V,W,X,Y]),neg(valid_choice(AA,['YES','NO']))),'Held invalid anchor/claims'),(exact(I,O),'Held duplicate anchor alias'),(anyx(allx(J+'='+P,K+'='+Q),allx(L+'='+R,M+'='+S)),'Held duplicate point'),(anyx(refs_unique(N,['N','T','AF'])+'>1',refs_unique(T,['N','T','AF'])+'>1'),'Held repeated anchor evidence')]+obs(r,27)+[(anyx(*(fn(r)+'<>'+c for fn,c in zip([dx1,dy1,dx2,dy2,md],[V,W,X,Y,Z])),neg(exact(f'IF({md(r)}<={U},"YES","NO")',AA))),'Held translation claim mismatch'),(md(r)+'>'+U,'Held translation tolerance')]
    states=['Translation claims matched','Held translation claim mismatch','Held translation tolerance'];v=lambda r,z:on(r,'AG',states,z)
    def run():return simple('label-two-anchor-translation-consistency-audit','Label Two Anchor Translation Consistency Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['mm']),**iv([6,7,9,10,11,12,15,16,17,18,20,25]),**{j:{'validate':'integer','criteria':'between','minimum':-10000,'maximum':10000} for j in [21,22,23,24]},26:options(['YES','NO']),30:options(['mm'])},{**{j:'i' for j in [6,7,9,10,11,12,15,16,17,18,20,25]},**{j:'a' for j in [21,22,23,24]}},['Two distinct fictional anchor aliases and independent evidence. Source and observed points within inclusive 0..W/H frame, source points distinct and observed points distinct. Signed dx/dy per anchor, maximum difference=max(abs(dxA−dxB),abs(dyA−dyB)); explicit tolerance 0..10000, exact six claims.','Truthful exceedance held. No actual calibration or settings, print/cut, artwork or alignment instructions.'],[(label,lambda r,fn=fn:v(r,fn(r)),kind) for label,fn,kind in [('A signed dx mm',dx1,'a'),('A signed dy mm',dy1,'a'),('B signed dx mm',dx2,'a'),('B signed dy mm',dy2,'a'),('Maximum difference mm',md,'i')]]+[('Within tolerance flag',lambda r:v(r,f'IF({md(r)}<=U{r},1,0)'),'i')])
    # chart both quantities from same comparable rows only
    old=globals()['make']
    def wrap(*args,**kw):
        a=list(args);rows=a[4];a[10]=['Maximum difference mm','Tolerance mm']
        def gs(r,j):
            c='AM' if j==0 else 'U';n='+'.join(f'COUNTIFS({rng("B")},B{r},{rng("AG")},{q(st)})' for st in states)
            sums='+'.join(f'SUMIFS({rng(c)},{rng("B")},B{r},{rng("AG")},{q(st)})' for st in states)
            return f'=IF({n}=0,"",{sums})'
        def gv(g,j):
            vals=[x[[38,20][j]] for x in rows if x[1]==g and x[32] in states];return sum(vals) if vals else ''
        a[11]=gs;a[12]=gv;kw['chart_title']='Maximum translation difference vs tolerance';return old(*a,**kw)
    globals()['make']=wrap
    try:return run()
    finally:globals()['make']=old
def rotate():
    f='Record ID|Scenario group|Revision|Quarter-turn alias|Requirement|Unit alias|Source rectangle alias|Source evidence|Frame width|Frame height|Rectangle x|Rectangle y|Rectangle width|Rectangle height|Observed rectangle alias|Observed rectangle evidence|Claim turned frame width|Claim turned frame height|Claim turned x|Claim turned y|Claim turned rectangle width|Claim turned rectangle height|Observed group|Observed revision|Observed turn alias|Observed unit|Observation evidence'.split('|')
    def row(i,g,p,W,H,x,y,w,h,claim,st,m=1,id2=None,rev='V1',calc=('',)*6):return(i,g,'V1',p,'Required','mm',p+'SRC','ES'+p,W,H,x,y,w,h,id2 or p+'OBS','EO'+p,*claim,g,rev,p,'mm','E'+p,st,m,*calc)
    rows=[row('R1','Group A','R1',100,80,10,20,30,15,(80,100,45,10,15,30),'Turn claims matched',calc=(80,100,45,10,15,30)),row('R2','Group A','R2',100,80,10,20,30,15,(80,100,60,10,15,30),'Held turn claim mismatch',calc=(80,100,45,10,15,30)),row('R3','Group B','R3',100,80,70,65,30,15,(80,100,0,70,15,30),'Turn claims matched',calc=(80,100,0,70,15,30)),row('R4','Group B','R4',1,1,0,0,1,1,(1,1,0,0,1,1),'Turn claims matched',calc=(1,1,0,0,1,1)),row('','Group B','R5',100,80,10,20,30,15,(80,100,45,10,15,30),'Held missing record ID'),row('R6','Group C','R6',100,80,80,65,30,15,(80,100,0,80,15,30),'Held invalid geometry/claims'),row('R7','Group C','R7',100,80,10,20,30,15,(80,100,45,10,15,30),'Held duplicate rectangle alias',id2='R7SRC'),row('R8','Group C','R8',100,80,10,20,30,15,(80,100,45,10,15,30),'Held observed scope/version/unit mismatch',rev='V0')]
    nw=lambda r:f'J{r}';nh=lambda r:f'I{r}';rx=lambda r:f'J{r}-(L{r}+N{r})';ry=lambda r:f'K{r}';rw=lambda r:f'N{r}';rh=lambda r:f'M{r}'
    def ck(r):
        G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V=[f'{x}{r}' for x in 'GHIJKLMNOPQRSTUV']
        return [(anyx(missing(G,H,O,P),*(neg(pp(c)) for c in [I,J,M,N,Q,R,U,V]),*(neg(nn(c)) for c in [K,L,S,T]),K+'+'+M+'>'+I,L+'+'+N+'>'+J),'Held invalid geometry/claims'),(exact(G,O),'Held duplicate rectangle alias'),(anyx(refs_unique(H,['H','P','AA'])+'>1',refs_unique(P,['H','P','AA'])+'>1'),'Held repeated rectangle evidence')]+obs(r,22)+[(anyx(*(fn(r)+'<>'+c for fn,c in zip([nw,nh,rx,ry,rw,rh],[Q,R,S,T,U,V]))),'Held turn claim mismatch')]
    states=['Turn claims matched','Held turn claim mismatch'];v=lambda r,z:on(r,'AB',states,z)
    def run():return simple('label-clockwise-quarter-turn-rectangle-coordinate-audit','Label Clockwise Quarter Turn Rectangle Coordinate Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['mm']),**iv([8,9,10,11,12,13,16,17,18,19,20,21]),25:options(['mm'])},{**{j:'i' for j in [8,9,10,11,12,13,16,17,18,19,20,21]}},['Synthetic rectangle top-left x-right/y-down within positive source frame W,H; x,y nonnegative, w,h positive, fully contained. Distinct source and observed aliases/evidence. Exact clockwise quarter-turn of half-open rectangle: new W=H, H=W, rx=H−(y+h), ry=x, rw=h,rh=w. Compare six independent claims.','Metadata arithmetic only, no actual artwork, rotation/render, print/cut, calibration or settings.'],[(label,lambda r,fn=fn:v(r,fn(r)),'i') for label,fn in [('Turned frame width mm',nw),('Turned frame height mm',nh),('Turned x mm',rx),('Turned y mm',ry),('Turned rectangle width mm',rw),('Turned rectangle height mm',rh)]])
    return derived(run,['Turned frame width mm','Turned frame height mm','Turned rectangle width mm','Turned rectangle height mm'],[29,30,33,34])
FUNCS=[strips,circles,scale,rectangles,anchors,rotate]
REFS=['https://www.signs101.com/threads/free-visual-nesting-imposition-calculator-calculate-sheet-or-roll-yield.182601/','https://labelsize.com/sticker-sheet-calculator/','https://www.reddit.com/r/cricut/comments/1du363q','https://sticker-fit.com/','https://www.reddit.com/r/cricut/comments/1ldy9ce','https://stickerworkbench.com/en/label-layout']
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
