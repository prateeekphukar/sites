#!/usr/bin/env python3
"""Six original decorative finish, craft market and lending library evidence records spreadsheet templates by Peedeefff; requires XlsxWriter."""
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

def finish():
    f='Record ID|Project alias|Room alias|Selection revision|Finish sample key|Requirement|Expected finish label|Declared unit|Ordered quantity|Inventory evidence|Observed project|Observed room|Observed revision|Observed sample|Observed label|Observed unit|Order state|Observed ordered quantity|Order evidence'.split('|')
    def row(i,g,p,o,st,m=1,obsq=2,rev='V1',role='Required',n=2,lab='Color A'):
        return(i,g,'Room A','V1',p,role,'Color A','count',n,'I'+p,g,'Room A',rev,p,lab,'count',o,obsq,'E'+p,st,m)
    rows=[row('R1','Project A','P1','Confirmed','Confirmed match'),row('R2','Project A','P2','Confirmed','Held quantity mismatch',obsq=1),row('R3','Project A','P3','Not ordered','Not ordered recorded',obsq=''),row('R4','Project B','P4','Canceled','Canceled recorded',obsq=''),row('R5','Project B','P5','Confirmed','Held observed key mismatch',rev='V0'),row('','Project B','P6','Confirmed','Held missing record ID'),row('R7','Project C','P7','Confirmed','Held missing or invalid quantity',obsq=''),row('R8','Project C','P8','Confirmed','Held duplicate logical key'),row('R9','Project C','P8','Confirmed','Held duplicate logical key',0),row('R10','Project C','P9','Confirmed','Confirmed match',n=0,obsq=0),row('R11','Project C','P10','Confirmed','Confirmed match','',role='Optional')]
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S=[f'{x}{r}' for x in 'BCDEFGHIJKLMNOPQRS']
        return [(missing(G,J),'Held missing inventory facts'),(anyx(neg(exact(H,q('count'))),neg(nonnegative(I))),'Held invalid expected quantity/unit'),(neg(valid_choice(Q,['Confirmed','Not ordered','Canceled'])),'Held unknown order state'),(missing(K,L,M,N,O,P,S),'Held missing order evidence'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,D,E,G,H],[K,L,M,N,O,P]))),'Held observed key mismatch'),(countid('S',S)+'>1','Held duplicate evidence'),(allx(neg(exact(Q,q('Confirmed'))),neg(blank(R))),'Held contradictory observed quantity'),(exact(Q,q('Not ordered')),'Not ordered recorded'),(exact(Q,q('Canceled')),'Canceled recorded'),(neg(nonnegative(R)),'Held missing or invalid quantity'),(I+'<>'+R,'Held quantity mismatch')]
    # Chart four outcome states + held => five series, exceeds shared four colors; count mismatch in held group.
    return simple('renovation-room-finish-selection-order-reconcile','Renovation Room Finish Selection Order Reconcile',f,rows,'BCDE','F',ck,['Confirmed match','Not ordered recorded','Canceled recorded'],['Project A','Project B','Project C'],{5:options(['Required','Optional']),7:options(['count']),8:integer(100000000),15:options(['count']),16:options(['Confirmed','Not ordered','Canceled','Unknown']),17:integer(100000000)},{8:'i',17:'i'},['Unique expected nonstructural decorative finish sample per project/room/revision; abstract label and integer count only; independently observed exact key and label/unit plus explicit state and evidence. Confirmed needs nonnegative count (zero valid); not ordered/canceled leave observed count blank. Mismatch not counted as match.','No actual ordering, products, materials advice, dimensions, construction or risk/safety advice.'])
def allowance():
    f='Record ID|Project alias|Room alias|Selection revision|Allowance line|Requirement|Required line count|Currency alias|Allowance cents|Inventory evidence|Observed project|Observed room|Observed revision|Observed line|Observed currency|Chosen cents|Choice evidence'.split('|')
    def row(i,g,p,a,b,st,m=1,rev='V1',cur='CUR A',obs='CUR A',role='Required',n=2,delta='',tot='',base='',gap=''):
        return(i,g,'Room A','V1',p,role,n,cur,a,'I'+p,g,'Room A',rev,p,obs,b,'E'+p,st,m,delta,tot,base,gap)
    rows=[row('R1','Project A','P1',1000,1200,'Comparable choice',delta=200,tot=1200,base=1000,gap=200),row('R2','Project A','P2',0,0,'Comparable choice',delta=0),row('R3','Project B','P3',1000,900,'Comparable choice',delta=-100),row('','Project B','P4',500,500,'Held missing record ID'),row('R5','Project C','P5',1000,1000,'Held observed key/currency mismatch',obs='CUR B'),row('R6','Project C','P6',0,'','Held missing or invalid chosen cents'),row('R7','Project D','P7',100,100,'Held duplicate logical key'),row('R8','Project D','P7',100,100,'Held duplicate logical key',0),row('R9','Project D','P8',100,100,'Held observed key/currency mismatch',rev='V0'),row('R10','Project E','P9',500,400,'Comparable choice',cur='CUR B',obs='CUR B',n=1,delta=-100,tot=400,base=500,gap=-100),row('R11','Project E','P10',100,100,'Comparable choice','',cur='CUR B',obs='CUR B',role='Optional',n=1,delta=0)]
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q=[f'{x}{r}' for x in 'BCDEFGHIJKLMNOPQ']
        return [(anyx(neg(positiveint(G,'200')),missing(H,J),neg(nonnegative(I,'100000000000'))),'Held invalid allowance facts'),(missing(K,L,M,N,O,Q),'Held missing choice evidence'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,D,E,H],[K,L,M,N,O]))),'Held observed key/currency mismatch'),(neg(nonnegative(P,'100000000000')),'Held missing or invalid chosen cents'),(countid('Q',Q)+'>1','Held duplicate evidence')]
    def ready(r):
        key=keys(r,'BCD');n=group_count(key+[('F',q('Required'))]);v=group_count(key+[('F',q('Required')),('R',q('Comparable choice')),('G',crit(f'G{r}')),('H',crit(f'H{r}'))])
        unknown=group_count(key)+'-'+group_count(key+[('F',q('Required'))])+'-'+group_count(key+[('F',q('Optional'))])
        d=chr(36);first='COUNTIFS('+','.join(f'{d}{c}{d}6:{c}{r},{crit(f"{c}{r}")}' for c in 'BCD')+f',{d}F{d}6:F{r},"Required")'
        return allx(f'F{r}="Required"',f'S{r}=1',first+'=1',n+f'=G{r}',v+f'=G{r}',f'({unknown})=0')
    def summ(r,c):return 'SUMIFS('+rng(c)+','+','.join(rng(k)+','+v for k,v in keys(r,'BCD')+[('F',q('Required'))])+')'
    return simple('renovation-room-finish-allowance-reconcile','Renovation Room Finish Allowance Reconcile',f,rows,'BCDE','F',ck,['Comparable choice'],['Project A','Project B','Project C','Project D','Project E'],{5:options(['Required','Optional']),6:integer(200),8:integer(100000000000),15:integer(100000000000)},{6:'i',8:'i',15:'i'},['Explicit full required inventory count repeated on each required line, same currency alias, nonnegative integer cents (e.g. 1234 is 12.34), same exact observed key/currency and distinct evidence. Per-line gap only comparable. Group totals only on first required key when all required comparable, count coherent and same currency, no unknown linked role.','Optional excluded from totals. No actual prices/financial, tax/accounting, purchasing or construction advice.'],[('Chosen minus allowance cents',lambda r:f'IF(R{r}="Comparable choice",P{r}-I{r},"")','a'),('Complete chosen cents',lambda r:f'IF({ready(r)},{summ(r,"P")},"")','i'),('Complete allowance cents',lambda r:f'IF(ISNUMBER(U{r}),{summ(r,"I")},"")','i'),('Complete signed gap cents',lambda r:f'IF(ISNUMBER(U{r}),U{r}-V{r},"")','a')])
def booth():
    f='Record ID|Event alias|Layout revision|Session alias|Booth slot|Requirement|Capacity|Expected vendor alias|Inventory evidence|Observed event|Observed revision|Observed session|Observed slot|Assignment state|Observed vendor|Assignment evidence'.split('|')
    def row(i,g,p,ven,o,st,m=1,sess='Session A',obs=None,rev='V1',role='Required'):
        return(i,g,'V1',sess,p,role,1,ven,'I'+g+sess+p,g,rev,sess,p,o,ven if obs is None else obs,'E'+g+sess+p,st,m)
    rows=[row('R1','Event A','S1','Vendor A','Assigned','Assignment matched'),row('R2','Event A','S2','Vendor B','Unassigned','Unassigned recorded',obs=''),row('R3','Event A','S3','Vendor C','Withdrawn','Withdrawn recorded'),row('R4','Event B','S4','Vendor D','Assigned','Held observed key mismatch',rev='V0'),row('','Event B','S5','Vendor E','Assigned','Held missing record ID'),row('R6','Event B','S6','Vendor F','Assigned','Held observed vendor mismatch',obs='Vendor Z'),row('R7','Event C','S7','Vendor G','Assigned','Held duplicate logical key'),row('R8','Event C','S7','Vendor H','Assigned','Held duplicate logical key',0),row('R9','Event C','S8','Vendor I','Assigned','Held repeated expected vendor'),row('R10','Event C','S9','Vendor I','Assigned','Held repeated expected vendor'),row('R11','Event C','S8','Vendor I','Assigned','Assignment matched',sess='Session B')]
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P=[f'{x}{r}' for x in 'BCDEFGHIJKLMNOP']
        key=keys(r,'BCD')
        return [(anyx(neg(positiveint(G,'1')),missing(H,I)),'Held invalid capacity/inventory'),(group_count(key+[('H',crit(H))])+'>1','Held repeated expected vendor'),(neg(valid_choice(N,['Assigned','Unassigned','Withdrawn'])),'Held unknown assignment'),(missing(J,K,L,M,P),'Held missing assignment evidence'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,D,E],[J,K,L,M]))),'Held observed key mismatch'),(countid('P',P)+'>1','Held duplicate evidence'),(allx(exact(N,q('Unassigned')),neg(blank(O))),'Held contradictory unassigned'),(exact(N,q('Unassigned')),'Unassigned recorded'),(neg(exact(H,O)),'Held observed vendor mismatch'),(allx(exact(N,q('Assigned')),group_count(key+[('N',q('Assigned')),('O',crit(O))])+'>1'),'Held repeated assigned vendor'),(exact(N,q('Withdrawn')),'Withdrawn recorded')]
    return simple('craft-market-booth-session-assignment-audit','Craft Market Booth Session Assignment Audit',f,rows,'BCDE','F',ck,['Assignment matched','Unassigned recorded','Withdrawn recorded'],['Event A','Event B','Event C'],{5:options(['Required','Optional']),6:integer(1),13:options(['Assigned','Unassigned','Withdrawn','Unknown'])},{6:'i'},['One booth slot per event/layout/session; capacity exactly one and expected vendor distinct within session. Independently observed exact key and explicit state/evidence; Assigned/Withdrawn exact vendor, Unassigned blank. Reusing vendor in different session valid.','No physical site layout, crowd safety, actual assignment, vendor contact or transaction.'])

def stock():
    f='Record ID|Event alias|Revision|SKU alias|Requirement|Opening brought count|Restock count|Observed carryback count|Inventory evidence|Observed event|Observed revision|Observed SKU|Carryback evidence|Disposition event count|Log affirmation|Event 1 alias|Event 1 disposition|Event 1 units|Event 2 alias|Event 2 disposition|Event 2 units'.split('|')
    def row(i,g,p,a,b,c,n,affirm,e1,k1,u1,e2,k2,u2,st,m=1,rev='V1',calc='',gap=''):
        return(i,g,'V1',p,'Required',a,b,c,'I'+p,g,rev,p,'CB'+p,n,affirm,e1,k1,u1,e2,k2,u2,st,m,calc,gap)
    rows=[row('R1','Market A','P1',10,2,7,2,'Complete','E1','Sold',3,'E2','Donated',2,'Carryback matched',calc=7,gap=0),row('R2','Market A','P2',0,0,0,0,'Complete no dispositions','','','','','','','Carryback matched',calc=0,gap=0),row('R3','Market A','P3',10,0,6,1,'Complete','E3','Damaged',2,'','','','Carryback mismatch',calc=8,gap=2),row('R4','Market B','P4',10,0,10,0,'Unknown','','','','','','','Held incomplete log'),row('','Market B','P5',10,0,10,0,'Complete no dispositions','','','','','','','Held missing record ID'),row('R6','Market B','P6',10,0,0,1,'Complete','E6','Sold',11,'','','','Held excess disposition'),row('R7','Market C','P7',10,0,10,0,'Complete no dispositions','','','','','','','Held observed key mismatch',rev='V0'),row('R8','Market C','P8',10,0,9,1,'Complete','ED','Sold',1,'','','','Held repeated disposition evidence'),row('R9','Market C','P9',10,0,9,1,'Complete','ED','Other',1,'','','','Held repeated disposition evidence'),row('R10','Market C','P10',10,'',10,0,'Complete no dispositions','','','','','','','Held invalid inventory count')]
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U=[f'{x}{r}' for x in 'BCDEFGHIJKLMNOPQRSTU']
        def evt(a,b,c):return allx(neg(blank(a)),valid_choice(b,['Sold','Donated','Damaged','Other']),nonnegative(c))
        return [(anyx(*(neg(nonnegative(x)) for x in [F,G,H]),neg(nonnegative(N,'2')),missing(I,M)),'Held invalid inventory count'),(missing(J,K,L),'Held missing observed key'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,D],[J,K,L]))),'Held observed key mismatch'),(countid('M',M)+'>1','Held duplicate carryback evidence'),(anyx(allx(N+'=0',neg(exact(O,q('Complete no dispositions')))),allx(N+'>0',neg(exact(O,q('Complete'))))),'Held incomplete log'),(anyx(allx(N+'=0',f'COUNTA(P{r}:U{r})>0'),allx(N+'=1',f'COUNTA(S{r}:U{r})>0')),'Held unexpected event fields'),(anyx(allx(N+'>0',neg(evt(P,Q,R))),allx(N+'=2',neg(evt(S,T,U)))),'Held invalid disposition evidence'),(anyx(allx(N+'>0',refs_unique(P,['P','S'])+'>1'),allx(N+'=2',refs_unique(S,['P','S'])+'>1')),'Held repeated disposition evidence'),(f'SUM(R{r},U{r})>{F}+{G}','Held excess disposition'),(f'{F}+{G}-SUM(R{r},U{r})<>{H}','Carryback mismatch')]
    return simple('craft-market-stock-carryback-reconcile','Craft Market Stock Carryback Reconcile',f,rows,'BCD','E',ck,['Carryback matched','Carryback mismatch'],['Market A','Market B','Market C'],{4:options(['Required','Optional']),5:integer(100000000),6:integer(100000000),7:integer(100000000),13:integer(2),14:options(['Complete','Complete no dispositions','Unknown']),16:options(['Sold','Donated','Damaged','Other']),17:integer(100000000),19:options(['Sold','Donated','Damaged','Other']),20:integer(100000000)},{5:'i',6:'i',7:'i',13:'i',17:'i',20:'i'},['One expected event/revision/SKU line, nonnegative integer opening, restock, independent observed carryback count. At most two unique disposition events with explicit count/state. Zero events requires Complete no dispositions and empty event slots. Compare opening + restock minus explicit disposition total; hold excess.','Records supplied quantities only, no sales, payment, tax, forecasting or actual inventory movement.'],[('Calculated carryback count',lambda r:f'IF(OR(V{r}="Carryback matched",V{r}="Carryback mismatch"),F{r}+G{r}-SUM(R{r},U{r}),"")','i'),('Calculated minus observed',lambda r:f'IF(ISNUMBER(X{r}),X{r}-H{r},"")','a')])
def loan():
    f='Record ID|Library alias|Physical copy alias|Revision|Loan ID|Requirement|Checkout local date|Recorded state|Actual return local date|Loan evidence'.split('|')
    d=lambda n:D(2027,1,n)
    def row(i,g,c,p,a,b,o,st,m=1,v='V1'):
        return(i,g,c,v,p,'Required',d(a),o,d(b) if b else None,'E'+p,st,m)
    rows=[row('R1','Library A','COPY1','L1',1,5,'Returned','Returned recorded'),row('R2','Library A','COPY1','L2',5,None,'Active','Active recorded'),row('R3','Library A','COPY2','L3',4,8,'Returned','Held overlapping custody'),row('R4','Library A','COPY2','L4',6,None,'Active','Held overlapping custody'),row('R5','Library B','COPY3','L5',6,None,'Returned','Held invalid return date'),row('','Library B','COPY4','L6',6,7,'Returned','Held missing record ID'),row('R7','Library B','COPY5','L7',8,7,'Returned','Held invalid return date'),row('R8','Library C','COPY6','L8',16,None,'Active','Held invalid checkout date'),row('R9','Library C','COPY7','L9',6,7,'Unknown','Held unknown state'),row('R10','Library C','COPY8','L10',6,7,'Returned','Held duplicate logical key'),row('R11','Library C','COPY8','L10',6,7,'Returned','Held duplicate logical key',0)]
    # The cutoff input is a local-calendar date (not UTC instant). Wrapping make adds cutoff cell and explicit label.
    def ck(r):
        B,C,D,E,F,G,H,I,J=[f'{x}{r}' for x in 'BCDEFGHIJ'];cut='Dashboard!$C$3'
        end=f'IF(H{r}="Returned",I{r},{cut}+1)'
        # Conservative compare raw competing rows in any revision of the same physical copy; valid positive returned spans only for overlap; zero-day confirmed return does not occupy a date,
        # unknown or invalid competing rows remain held independently.
        returned=f'SUMPRODUCT(--({rng("B")}={B}),--({rng("C")}={C}),--({rng("H")}="Returned"),--ISNUMBER({rng("G")}),--ISNUMBER({rng("I")}),--({rng("G")}<{rng("I")}),--({rng("G")}<{end}),--({rng("I")}>{G}))'
        active=group_count(keys(r,'BC')+[('H',q('Active')),('G','"<"&'+end),('G','"<="&'+cut)])
        return [(anyx(neg(valid_date(cut)),neg(valid_date(G)),G+'>'+cut),'Held invalid checkout date'),(neg(valid_choice(H,['Returned','Active'])),'Held unknown state'),(blank(J),'Held missing loan evidence'),(allx(exact(H,q('Returned')),anyx(neg(valid_date(I)),I+'<'+G,I+'>'+cut)),'Held invalid return date'),(allx(exact(H,q('Active')),neg(blank(I))),'Held contradictory active return'),(group_count(keys(r,'BCE'))+'>1','Held repeated loan alias across revisions'),(countid('J',J)+'>1','Held duplicate evidence'),(allx(neg(allx(exact(H,q('Returned')),I+'='+G)),returned+'+'+active+'>1'),'Held overlapping custody'),(exact(H,q('Active')),'Active recorded')]
    old=globals()['make']
    def wrapper(*a,**k):return old(*a,**k,asof=D(2027,1,15))
    globals()['make']=wrapper
    try:return simple('library-physical-copy-loan-interval-audit','Library Physical Copy Loan Interval Audit',f,rows,'BCDE','F',ck,['Returned recorded','Active recorded'],['Library A','Library B','Library C'],{5:options(['Required','Optional']),6:dateval(),7:options(['Returned','Active','Unknown']),8:dateval()},{6:'d',8:'d'},['Dashboard C3 is cutoff local calendar DATE; checkout and actual return local dates. Returned intervals [checkout,return), explicit same-day return is a zero-day span; active [checkout,cutoff+1) with explicit Active state and blank return. Adjacent allowed. Compare competing records across revisions of same copy; malformed competitors may conservatively hold another record.','Known distinct loan key, no real patron, books, fines, external access or checkout/return actions.'])
    finally:globals()['make']=old
def renewal():
    f='Record ID|Library alias|Copy alias|Loan alias|Revision|Requirement|Opening due local date|Reported final due date|Chain inventory evidence|Attempt count|Chain affirmation|Observed library|Observed copy|Observed loan|Observed revision|Attempt 1 ID|Attempt 1 outcome|Attempt 1 prior due|Attempt 1 new due|Attempt 1 evidence|Attempt 2 ID|Attempt 2 outcome|Attempt 2 prior due|Attempt 2 new due|Attempt 2 evidence'.split('|')
    d=lambda n:D(2027,1,n) if n else None
    def row(i,g,p,a,b,n,affirm,e1,o1,pr1,ne1,e2,o2,pr2,ne2,st,m=1,rev='V1',calc=''):
        return(i,g,'COPY'+p,p,'V1','Required',d(a),d(b),'INV'+p,n,affirm,g,'COPY'+p,p,rev,e1,o1,d(pr1),d(ne1),'EV'+e1 if e1 else '',e2,o2,d(pr2),d(ne2),'EV'+e2 if e2 else '',st,m,calc)
    # date formulas expected stored as Excel serial (openpyxl data_only will convert dates; extras use integer serial numeric format).
    serial=lambda n:(D(2027,1,n)-D(1899,12,30)).days
    rows=[row('R1','Lib A','L1',5,12,2,'Complete','A1','Approved',5,12,'A2','Denied',12,None,'Chain matched',calc=serial(12)),row('R2','Lib A','L2',5,5,0,'Complete no renewals','','',None,None,'','',None,None,'Chain matched',calc=serial(5)),row('R3','Lib A','L3',5,13,1,'Complete','A3','Approved',5,12,'','',None,None,'Final due mismatch',calc=serial(12)),row('R4','Lib B','L4',5,5,0,'Unknown','','',None,None,'','',None,None,'Held incomplete chain'),row('','Lib B','L5',5,5,0,'Complete no renewals','','',None,None,'','',None,None,'Held missing record ID'),row('R6','Lib B','L6',5,10,1,'Complete','A6','Approved',6,10,'','',None,None,'Held invalid attempt 1'),row('R7','Lib C','L7',5,5,0,'Complete no renewals','','',None,None,'','',None,None,'Held observed key mismatch',rev='V0'),row('R8','Lib C','L8',5,5,1,'Complete','A8','Denied',5,6,'','',None,None,'Held invalid attempt 1'),row('R9','Lib C','L9',5,8,2,'Complete','A9','Approved',5,8,'A9','Pending',8,None,'Held repeated attempt/evidence'),row('R10','Lib C','L10',5,8,2,'Complete','A10','Approved',5,8,'A11','Pending',5,None,'Held invalid attempt 2')]
    def effective1(r):return f'IF(AND(J{r}>0,Q{r}="Approved"),S{r},G{r})'
    def effective2(r):return f'IF(AND(J{r}=2,V{r}="Approved"),X{r},{effective1(r)})'
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W,X,Y=[f'{x}{r}' for x in 'BCDEFGHIJKLMNOPQRSTUVWXY']
        def valid(a,b,c,d,e,prior):return allx(neg(missing(a,e)),valid_choice(b,['Approved','Denied','Pending']),valid_date(c),c+'='+prior,xif(exact(b,q('Approved')),allx(valid_date(d),d+'>'+c),blank(d)))
        return [(anyx(neg(valid_date(G)),neg(valid_date(H)),blank(I),neg(nonnegative(J,'2'))),'Held invalid declared chain'),(missing(L,M,N,O),'Held missing observed key'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,D,E],[L,M,N,O]))),'Held observed key mismatch'),(anyx(allx(J+'=0',neg(exact(K,q('Complete no renewals')))),allx(J+'>0',neg(exact(K,q('Complete'))))),'Held incomplete chain'),(anyx(allx(J+'=0',f'COUNTA(P{r}:Y{r})>0'),allx(J+'=1',f'COUNTA(U{r}:Y{r})>0')),'Held unexpected attempt fields'),(allx(J+'>0',neg(valid(P,Q,R,S,T,G))),'Held invalid attempt 1'),(allx(J+'=2',neg(valid(U,V,W,X,Y,effective1(r)))),'Held invalid attempt 2'),(anyx(allx(J+'>0',anyx(refs_unique(P,['P','U'])+'>1',refs_unique(T,['T','Y'])+'>1')),allx(J+'=2',anyx(refs_unique(U,['P','U'])+'>1',refs_unique(Y,['T','Y'])+'>1'))),'Held repeated attempt/evidence'),(effective2(r)+'<>'+H,'Final due mismatch')]
    return simple('library-renewal-due-date-chain-audit','Library Renewal Due Date Chain Audit',f,rows,'BCDE','F',ck,['Chain matched','Final due mismatch'],['Lib A','Lib B','Lib C'],{5:options(['Required','Optional']),6:dateval(),7:dateval(),9:integer(2),10:options(['Complete','Complete no renewals','Unknown']),16:options(['Approved','Denied','Pending']),17:dateval(),18:dateval(),21:options(['Approved','Denied','Pending']),22:dateval(),23:dateval()},{6:'d',7:'d',9:'i',17:'d',18:'d',22:'d',23:'d'},['Local calendar dates, one exact library/copy/loan/revision chain, explicit opening and reported final due, complete chain affirmation. v1 maximum two ordered attempt slots with unique IDs/evidence, supplied prior/new due. Approved must advance due; denied/pending must leave new due blank. No attempts requires explicit complete no renewals and empty slots.','Calculated final is a spreadsheet date serial number (format date if desired). No actual renewal, lending policy, fines, recommendations or reminders.'],[('Calculated final due (date serial)',lambda r:f'IF(OR(Z{r}="Chain matched",Z{r}="Final due mismatch"),{effective2(r)},"")','i')])

FUNCS=[finish,allowance,booth,stock,loan,renewal]
REFS=['https://www.notion.com/en-US/templates/home-renovation-planner-complete-system','https://www.etsy.com/listing/4576208009/home-renovation-budget-spreadsheet','https://www.etsy.com/listing/4593927397/holiday-market-organizer-spreadsheet','https://marjanarbab.gumroad.com/l/craft-fair-market-vendor-tracker','https://www.zoho.com/sheet/free-spreadsheet-templates/library-management.html','https://payhip.com/b/Oo4km']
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
