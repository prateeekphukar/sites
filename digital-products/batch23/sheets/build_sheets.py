#!/usr/bin/env python3
"""Six original video, fictional collection and practice configuration evidence records spreadsheet templates by Peedeefff; requires XlsxWriter."""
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
    for j in formulas:
        if types.get(j)=='p':
            tracker.conditional_format(START-1,j,END-1,j,{'type':'data_bar','bar_color':'#29B5AA'})
        elif types.get(j,'t')=='t':
            for word in ('Matched','Accepted recorded','Collected recorded','Succeeded recorded','Retrieved match','Usage balance matched'):
                tracker.conditional_format(START-1,j,END-1,j,{'type':'text','criteria':'containing','value':word,'format':good,'stop_if_true':True})
            for word in ('Held','Missing','Mismatch','Overlap','Orphan','Below threshold','Deficit','Unexpected'):
                tracker.conditional_format(START-1,j,END-1,j,{'type':'text','criteria':'containing','value':word,'format':attention})
    dash=wb.add_worksheet('Dashboard');dash.hide_gridlines(2);dash.set_tab_color('#F3AC58')
    dash.set_column('A:A',4);dash.set_column('B:B',42);dash.set_column('C:E',19);dash.set_column('F:L',13);dash.set_row(1,44)
    dash.merge_range('B2:L2',title+'  |  Dashboard',title_style)
    if asof:
        dash.write('B3','Cutoff (UTC)',hint);dash.write_datetime('C3',asof if isinstance(asof,datetime) else datetime.combine(asof,datetime.min.time()),styles['ts' if isinstance(asof,datetime) else 'd','input']);dash.set_column('C:C',23)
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
def ingest():
    f='Record ID|Shoot alias|Revision|Media card|Clip alias|Requirement|Inventory evidence|Observed shoot|Observed revision|Observed card|Observed clip|Ingest outcome|Capture ID|Outcome evidence'.split('|')
    def row(i,g,p,o,st,m=1,v='V1',card='Card A',ev=None,role='Required'):
        return(i,g,'V1','Card A',p,role,'I'+p,g,v,card,p,o,'CAP'+p,ev if ev is not None else 'E'+p,st,m)
    rows=[row('R1','Shoot A','P1','Copied','Copied recorded'),row('R2','Shoot A','P2','Not copied','Not copied recorded'),row('R3','Shoot A','P3','Failed','Failed recorded'),row('R4','Shoot B','P4','Copied','Held observed key mismatch',v='V0'),row('R5','Shoot B','P5','Copied','Held observed key mismatch',card='Card B'),row('','Shoot B','P6','Copied','Held missing record ID'),row('R7','Shoot C','P7','Unknown','Held unknown outcome'),row('R8','Shoot C','P8','Copied','Held duplicate logical key'),row('R9','Shoot C','P8','Copied','Held duplicate logical key',0),row('R10','Shoot C','P9','Copied','Held missing evidence',ev=''),row('R11','Shoot C','P10','Copied','Copied recorded','',role='Optional')]
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N=[f'{c}{r}' for c in 'BCDEFGHIJKLMN']
        return [(blank(G),'Held missing inventory evidence'),(neg(valid_choice(L,['Copied','Not copied','Failed'])),'Held unknown outcome'),(missing(H,I,J,K,M,N),'Held missing evidence'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,D,E],[H,I,J,K]))),'Held observed key mismatch'),(anyx(countid('M',M)+'>1',countid('N',N)+'>1'),'Held duplicate evidence'),(exact(L,q('Not copied')),'Not copied recorded'),(exact(L,q('Failed')),'Failed recorded')]
    return simple('video-ingest-media-card-clip-coverage','Video Ingest Media Card Clip Coverage',f,rows,'BCDE','F',ck,['Copied recorded','Not copied recorded','Failed recorded'],['Shoot A','Shoot B','Shoot C'],{5:options(['Required','Optional']),11:options(['Copied','Not copied','Failed','Unknown'])},{},['One expected clip per shoot/revision/card key, independent observed keys, explicit outcome and distinct capture/evidence aliases; optional excluded. Unknown held, not failure.','No actual media, drives, files, data recovery or completeness assurance.'])
def source_range():
    f='Record ID|Edit alias|Source clip|Source revision|Segment ID|Requirement|Source duration ms|Inventory ref|Observed edit|Observed clip|Observed revision|Observed segment|In ms|Out ms|Reported duration ms|Evidence'.split('|')
    def row(i,g,p,a,b,c,st,m=1,v='V1',role='Required',calc='',diff=''):
        return(i,g,'Clip A','V1',p,role,1000,'I'+p,g,'Clip A',v,p,a,b,c,'E'+p,st,m,calc,diff)
    rows=[row('R1','Edit A','S1',0,500,500,'Duration matched',calc=500,diff=0),row('R2','Edit A','S2',500,1000,480,'Duration mismatch',calc=500,diff=20),row('R3','Edit A','S3',0,0,0,'Held invalid range'),row('R4','Edit B','S4',0,1001,1001,'Held invalid range'),row('R5','Edit B','S5',0,500,500,'Held observed key mismatch',v='V0'),row('','Edit B','S6',0,500,500,'Held missing record ID'),row('R7','Edit C','S7',0,500,'','Held missing or invalid reported duration'),row('R8','Edit C','S8',0,500,500,'Held duplicate logical key'),row('R9','Edit C','S8',0,500,500,'Held duplicate logical key',0),row('R10','Edit C','S9',500,400,100,'Held invalid range'),row('R11','Edit C','S10',0,500,500,'Duration matched','',role='Optional',calc=500,diff=0)]
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P=[f'{x}{r}' for x in 'BCDEFGHIJKLMNOP']
        return [(anyx(neg(positiveint(G,'1000000000')),blank(H)),'Held invalid source duration'),(group_count(keys(r,'CD')+[('G',crit(G))])+'<>'+group_count(keys(r,'CD')),'Held inconsistent source duration'),(missing(I,J,K,L,P),'Held missing evidence'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,D,E],[I,J,K,L]))),'Held observed key mismatch'),(anyx(neg(nonnegative(M,'1000000000')),neg(nonnegative(N,'1000000000')),M+'>='+N,N+'>'+G),'Held invalid range'),(neg(nonnegative(O,'1000000000')),'Held missing or invalid reported duration'),(countid('P',P)+'>1','Held duplicate evidence'),(f'{N}-{M}<>{O}','Duration mismatch')]
    return simple('video-edit-source-range-duration-reconcile','Video Edit Source Range Duration Reconcile',f,rows,'BCDE','F',ck,['Duration matched','Duration mismatch'],['Edit A','Edit B','Edit C'],{5:options(['Required','Optional']),6:integer(1000000000),12:integer(1000000000),13:integer(1000000000),14:integer(1000000000)},{6:'i',12:'i',13:'i',14:'i'},['Exact edit/clip/revision/segment, consistent explicit source duration for the same clip/revision and integer half-open in/out. Zero in valid; positive length required. Out minus in compared to independently recorded duration. Segment reuse allowed, no overlap check.','No actual editing, media, frame conversion, protected timing or rendering.'],[('Calculated duration ms',lambda r:f'IF(OR(Q{r}="Duration matched",Q{r}="Duration mismatch"),N{r}-M{r},"")','i'),('Calculated minus reported ms',lambda r:f'IF(ISNUMBER(S{r}),S{r}-O{r},"")','a')])
def pocket():
    f='Record ID|Collection alias|Binder alias|Layout revision|Expected page|Expected pocket|Page count|Pockets per page|Expected copy alias|Requirement|Inventory evidence|Observed collection|Observed binder|Observed revision|Observed page|Observed pocket|Occupancy|Observed copy|Evidence'.split('|')
    def row(i,g,p,slot,copy,o,st,m=1,op=None,oc=None,v='L1'):
        return(i,g,'Binder A','L1',p,slot,3,4,copy,'Required','I'+str(p)+str(slot),g,'Binder A',v,p,slot if op is None else op,o,copy if oc is None else oc,'E'+g+str(p)+str(slot),st,m)
    rows=[row('R1','Collection A',1,1,'COPY1','Occupied','Occupied match'),row('R2','Collection A',1,2,'COPY2','Empty','Empty recorded',oc=''),row('R3','Collection A',1,3,'COPY3','Occupied','Copy mismatch',oc='OTHER'),row('R4','Collection B',1,1,'COPY4','Occupied','Held observed pocket mismatch',op=2),row('R5','Collection B',1,2,'COPY5','Occupied','Held observed pocket mismatch',v='L0'),row('','Collection B',1,3,'COPY6','Occupied','Held missing record ID'),row('R7','Collection C',4,1,'COPY7','Occupied','Held invalid bounds'),row('R8','Collection C',1,1,'COPY8','Occupied','Held duplicate logical key'),row('R9','Collection C',1,1,'COPY9','Occupied','Held duplicate logical key',0),row('R10','Collection C',2,1,'COPY10','Occupied','Held repeated assigned copy'),row('R11','Collection C',2,2,'COPY10','Occupied','Held repeated assigned copy')]
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S=[f'{x}{r}' for x in 'BCDEFGHIJKLMNOPQRS']
        return [(missing(I,K),'Held missing inventory evidence'),(anyx(*(neg(positiveint(x,'200')) for x in [E,F,G,H]),E+'>'+G,F+'>'+H),'Held invalid bounds'),(group_count(keys(r,'BCD')+[('G',crit(G)),('H',crit(H))])+'<>'+group_count(keys(r,'BCD')),'Held inconsistent layout bounds'),(countid('I',I)+'>1','Held repeated assigned copy'),(neg(valid_choice(Q,['Occupied','Empty'])),'Held unknown occupancy'),(missing(L,M,N,O,P,S),'Held missing evidence'),(anyx(neg(exact(B,L)),neg(exact(C,M)),neg(exact(D,N)),neg(positiveint(O,'200')),neg(positiveint(P,'200')),E+'<>'+O,F+'<>'+P),'Held observed pocket mismatch'),(countid('S',S)+'>1','Held duplicate evidence'),(allx(exact(Q,q('Empty')),neg(blank(R))),'Held contradictory empty'),(exact(Q,q('Empty')),'Empty recorded'),(blank(R),'Held missing observed copy'),(countid('R',R)+'>1','Held repeated observed copy'),(neg(exact(I,R)),'Copy mismatch')]
    return simple('collectible-card-binder-pocket-occupancy-audit','Collectible Card Binder Pocket Occupancy Audit',f,rows,'BCDEF','J',ck,['Occupied match','Empty recorded','Copy mismatch'],['Collection A','Collection B','Collection C'],{4:integer(200),5:integer(200),6:integer(200),7:integer(200),9:options(['Required','Optional']),14:integer(200),15:integer(200),16:options(['Occupied','Empty','Unknown'])},{4:'i',5:'i',6:'i',7:'i',14:'i',15:'i'},['Exact collection/binder/layout and expected pocket, consistent page and pocket counts, unique assigned copy. Independent observed coordinates and state/evidence. Empty requires blank copy; repeated copies held. Optional excluded.','No real cards, names, art, valuation, trading or physical inventory assurance.'])

def variant():
    f='Record ID|Set alias|Revision|Base card ID|Variant key|Requirement|Target copies|Inventory ref|Observed set|Observed revision|Observed base|Observed variant|Copy count|Inventory affirmation|Copy 1 alias|Copy 1 state|Copy 1 evidence|Copy 2 alias|Copy 2 state|Copy 2 evidence'.split('|')
    def row(i,g,p,v,n,k,a,c1,o1,e1,c2,o2,e2,st,m=1,rev='V1',role='Required',owned='',gap=''):
        return(i,g,'V1',p,v,role,n,'I'+p+v,g,rev,p,v,k,a,c1,o1,e1,c2,o2,e2,st,m,owned,gap)
    rows=[row('R1','Set A','P1','Plain',2,2,'Complete','C1','Owned','E1','C2','Owned','E2','Target met',owned=2,gap=0),row('R2','Set A','P2','Variant A',1,0,'Complete no copies','','','','','','','Target shortfall',owned=0,gap=-1),row('R3','Set A','P3','Plain',1,1,'Complete','C3','Wishlist','E3','','','','Target shortfall',owned=0,gap=-1),row('R4','Set B','P4','Variant B',1,1,'Complete','C4','Owned','E4','','','','Held observed key mismatch',rev='V0'),row('R5','Set B','P5','Plain',1,1,'Unknown','C5','Owned','E5','','','','Held unknown completeness'),row('','Set B','P6','Plain',1,0,'Complete no copies','','','','','','','Held missing record ID'),row('R7','Set C','P7','Plain',1,1,'Complete','C7','Owned','E7','','','','Held repeated copy/evidence'),row('R8','Set C','P8','Variant A',1,1,'Complete','C7','Owned','E8','','','','Held repeated copy/evidence'),row('R9','Set C','P9','Plain',1,2,'Complete','C9','Owned','E9','C10','Owned','E10','Target surplus',owned=2,gap=1),row('R10','Set C','P10','Unknown',1,0,'Complete no copies','','','','','','','Held unclassified variant'),row('R11','Set C','P11','Plain',1,0,'Complete no copies','','','','','','','Target shortfall','',role='Optional',owned=0,gap=-1)]
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T=[f'{x}{r}' for x in 'BCDEFGHIJKLMNOPQRST']
        def valid(a,b,c):return allx(neg(missing(a,c)),valid_choice(b,['Owned','Wishlist','Borrowed']))
        def dup(a,b):return anyx(refs_unique(a,['O','R'])+'>1',refs_unique(b,['Q','T'])+'>1')
        count=f'COUNTIF(P{r},"Owned")+COUNTIF(S{r},"Owned")'
        return [(neg(valid_choice(E,['Plain','Variant A','Variant B'])),'Held unclassified variant'),(anyx(neg(positiveint(G,'2')),blank(H),neg(nonnegative(M,'2'))),'Held invalid target or count'),(missing(I,J,K,L),'Held missing observed key'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,D,E],[I,J,K,L]))),'Held observed key mismatch'),(anyx(allx(M+'=0',neg(exact(N,q('Complete no copies')))),allx(M+'>0',neg(exact(N,q('Complete'))))),'Held unknown completeness'),(anyx(allx(M+'=0',f'COUNTA(O{r}:T{r})>0'),allx(M+'=1',f'COUNTA(R{r}:T{r})>0')),'Held unexpected copy fields'),(anyx(allx(M+'>0',neg(valid(O,P,Q))),allx(M+'=2',neg(valid(R,S,T)))),'Held invalid copy evidence'),(anyx(allx(M+'>0',dup(O,Q)),allx(M+'=2',dup(R,T))),'Held repeated copy/evidence'),(count+'<'+G,'Target shortfall'),(count+'>'+G,'Target surplus')]
    return simple('collectible-card-set-variant-copy-coverage','Collectible Card Set Variant Copy Coverage',f,rows,'BCDE','F',ck,['Target met','Target shortfall','Target surplus'],['Set A','Set B','Set C'],{4:options(['Plain','Variant A','Variant B']),5:options(['Required','Optional']),6:integer(2),12:integer(2),13:options(['Complete','Complete no copies','Unknown']),15:options(['Owned','Wishlist','Borrowed']),18:options(['Owned','Wishlist','Borrowed'])},{6:'i',12:'i'},['One required/optional set/revision/base/variant pair, target 1–2, at most two explicit distinct copy records with exact observed key and unique evidence. Complete no copies only for explicit zero; blank unknown. Owned only, wishlist/borrowed not owned.','No real catalog, authentication, conditions, trading or valuation.'],[('Known evidenced owned copies',lambda r:f'IF(OR(U{r}="Target met",U{r}="Target shortfall",U{r}="Target surplus"),COUNTIF(P{r},"Owned")+COUNTIF(S{r},"Owned"),"")','i'),('Owned minus target',lambda r:f'IF(ISNUMBER(W{r}),W{r}-G{r},"")','a')])
def config(isweight):
    # One required criterion/category per version, explicit complete inventory count repeated.
    # For rubric allow only recorded/not scored (no exemptions).
    title='Gradebook Category Weight Allocation Audit' if isweight else 'Assessment Rubric Criterion Record Coverage'
    slug='gradebook-category-weight-allocation-audit' if isweight else 'assessment-rubric-criterion-record-coverage'
    f=['Record ID','Configuration alias','Revision','Expected key','Requirement','Declared required count','Expected weight %' if isweight else 'Maximum points','Inventory evidence','Observed config','Observed revision','Observed key','Observation state','Observed weight %' if isweight else 'Recorded score','Observation evidence']
    good='Weight matched' if isweight else 'Score recorded'
    other='Held weight mismatch' if isweight else 'Not scored recorded'
    # sample A complete; B missing ID, mismatch/unknown; C duplicate, unclassified role and optional
    def row(i,g,p,n,m,o,st,mark=1,rev='V1',role='Required',count=2,tot='',den='',gap=''):
        return(i,g,'V1',p,role,count,n,'I'+p,g,rev,p,o,m,'E'+p,st,mark,tot,den,gap)
    numA=(60,40) if isweight else (10,10); obsA=(60,40) if isweight else (0,7)
    rows=[row('R1','Config A','K1',numA[0],obsA[0],'Recorded',good,tot=100 if isweight else 7,den=100 if isweight else 20,gap=0 if isweight else -13),row('R2','Config A','K2',numA[1],obsA[1],'Recorded',good),row('R3','Config B','K3',0 if isweight else 10,0 if isweight else 0,'Recorded',good),row('','Config B','K4',100 if isweight else 10,100 if isweight else 9,'Recorded','Held missing record ID'),row('R5','Config C','K5',50 if isweight else 10,40 if isweight else '','Recorded' if isweight else 'Not scored',other),row('R6','Config C','K6',50 if isweight else 10,50 if isweight else 8,'Recorded','Held observed key mismatch',rev='V0'),row('R7','Config D','K7',50 if isweight else 10,50 if isweight else 5,'Recorded','Held duplicate logical key'),row('R8','Config D','K7',50 if isweight else 10,50 if isweight else 5,'Recorded','Held duplicate logical key',0),row('R9','Config D','K8',50 if isweight else 10,50 if isweight else 5,'Recorded','Held unclassified role','',role='Unknown'),row('R10','Config D','K9',50 if isweight else 10,50 if isweight else 5,'Recorded',good,'',role='Optional')]
    # Additional exact coherent configuration with nonzero weight gap or all-zero scores.
    rows += [row('R11','Config E','K10',30 if isweight else 5,30 if isweight else 0,'Recorded',good,tot=60 if isweight else 0,den=100 if isweight else 10,gap=-40 if isweight else -10),row('R12','Config E','K11',30 if isweight else 5,30 if isweight else 0,'Recorded',good)]
    def decimal(c,limit): return f'IF(ISNUMBER({c}),AND({c}>=0,{c}<={limit},ROUND({c},2)={c}),FALSE)'
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N=[f'{x}{r}' for x in 'BCDEFGHIJKLMN']
        validexp=decimal(G,100) if isweight else positiveint(G,'10000')
        validobs=decimal(M,100) if isweight else nonnegative(M,'10000')
        out=[(anyx(neg(positiveint(F,'200')),neg(validexp),blank(H)),'Held invalid expected facts'),(neg(valid_choice(L,['Recorded'] if isweight else ['Recorded','Not scored'])),'Held unknown outcome'),(missing(I,J,K,N),'Held missing evidence'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,D],[I,J,K]))),'Held observed key mismatch'),(countid('N',N)+'>1','Held duplicate evidence')]
        if isweight:out += [(neg(validobs),'Held invalid recorded weight'),(f'ROUND({G}*100,0)<>ROUND({M}*100,0)',other)]
        else:out += [(allx(exact(L,q('Not scored')),neg(blank(M))),'Held contradictory not scored'),(exact(L,q('Not scored')),other),(anyx(neg(validobs),M+'>'+G),'Held missing or out-of-range score')]
        return out
    def ready(r):
        key=keys(r,'BC');n=group_count(key+[('E',q('Required'))]);v=group_count(key+[('E',q('Required')),('O',q(good)),('F',crit(f'F{r}'))])
        bad=group_count(key)+'-'+group_count(key+[('E',q('Required'))])+'-'+group_count(key+[('E',q('Optional'))])
        first='COUNTIFS('+','.join(f'{chr(36)}{c}{chr(36)}6:{c}{r},{crit(f"{c}{r}")}' for c in 'BC')+f',{chr(36)}E{chr(36)}6:E{r},"Required")'
        return allx(f'E{r}="Required"',f'P{r}=1',first+'=1',n+f'=F{r}',v+f'=F{r}',f'({bad})=0')
    def summ(r,c):
        return 'SUMIFS('+rng(c)+','+','.join(rng(k)+','+v for k,v in keys(r,'BC')+[('E',q('Required'))])+')'
    def actual(r):return f'IF({ready(r)},ROUND({summ(r,"M")}*100,0)/100,"")' if isweight else f'IF({ready(r)},{summ(r,"M")},"")'
    def denom(r):return f'IF(ISNUMBER(Q{r}),'+('100' if isweight else summ(r,'G'))+',"")'
    def gap(r):return f'IF(ISNUMBER(Q{r}),ROUND((Q{r}-R{r})*100,0)/100,"")' if isweight else f'IF(ISNUMBER(Q{r}),Q{r}-R{r},"")'
    return simple(slug,title,f,rows,'BCD','E',ck,[good,other],['Config A','Config B','Config C','Config D','Config E'],{4:options(['Required','Optional']),5:integer(200),6:positive(100) if isweight else integer(10000),11:options(['Recorded','Unknown'] if isweight else ['Recorded','Not scored','Unknown']),12:positive(100) if isweight else integer(10000)},{5:'i',6:'n' if isweight else 'i',12:'n' if isweight else 'i'},['One criterion/category per fictional configuration/revision. Repeat explicit required-count on each required row (affirm complete inventory), supply exact observed key and evidence. Optional excluded. Totals shown only on first required row when all required rows valid, counts agree, no unclassified linked rows. '+('Weight inputs are percentage points 0–100, up to two decimals; exact integer basis-point comparison, sum rounded to basis points, signed gap from 100.00.' if isweight else 'Positive integer maximum and nonnegative integer independently recorded score; Not scored requires blank score; no exemptions. Total only when every required criterion has valid recorded score.'),'No real student records, decisions, grading policy, recommendations or rank.'],[('Complete recorded total',actual,'n'),('Complete target or maximum',denom,'n'),('Signed difference',gap,'a')])
def rubric():return config(False)
def weights():return config(True)
FUNCS=[ingest,source_range,pocket,variant,rubric,weights]
REFS=['https://www.notion.com/templates/shoot-handoff','https://gokhe1.gumroad.com/l/frameplan-video-planner','https://sagepennystudio.com/products/trading-card-tracker','https://getcollectorapps.com/card','https://www.teacherspayteachers.com/Product/Google-Sheets-Gradebook-An-Editable-Digital-Gradebook-Template-5676496','https://www.vertex42.com/ExcelTemplates/gradebook.html']
# Capture authored sample rows/expectations as a separate JSON file before serializing.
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
