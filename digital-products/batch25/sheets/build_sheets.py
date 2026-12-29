#!/usr/bin/env python3
"""Six original manuscript, conference and fictional tasting records evidence records spreadsheet templates by Peedeefff; requires XlsxWriter."""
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
            for word in ('Comparable words','Resolved match','Accepted recorded','Assignment matched','Reveal matched','Score recorded'):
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


def group_complete(r,seq,role,count,status,good,markercol):
    key=keys(r,seq);n=group_count(key+[(role,q('Required'))]);v=group_count(key+[(role,q('Required')),(status,q(good)),(count,crit(f'{count}{r}'))])
    unknown=group_count(key)+'-'+group_count(key+[(role,q('Required'))])+'-'+group_count(key+[(role,q('Optional'))])
    d=chr(36);first='COUNTIFS('+','.join(f'{d}{c}{d}6:{c}{r},{crit(f"{c}{r}")}' for c in seq)+f',{d}{role}{d}6:{role}{r},"Required")'
    return allx(f'{role}{r}="Required"',f'{markercol}{r}=1',first+'=1',n+f'={count}{r}',v+f'={count}{r}',f'({unknown})=0')
def group_sum(r,seq,role,c):return 'SUMIFS('+rng(c)+','+','.join(rng(k)+','+v for k,v in keys(r,seq)+[(role,q('Required'))])+')'
def chapters():
    f='Record ID|Project alias|Draft revision|Chapter alias|Sequence index|Requirement|Complete required count|Planned words|Inventory evidence|Observed project|Observed revision|Observed chapter|Observed sequence|Actual words|Observation evidence'.split('|')
    def row(i,g,p,seq,n,a,o,st,m=1,rev='V1',role='Required',gap='',tot='',plan='',diff=''):
        return(i,g,'V1',p,seq,role,n,a,'I'+p,g,rev,p,seq,o,'E'+p,st,m,gap,tot,plan,diff)
    rows=[row('R1','Project A','C1',1,2,100,110,'Comparable words',gap=10,tot=110,plan=100,diff=10),row('R2','Project A','C2',2,2,0,0,'Comparable words',gap=0),row('R3','Project B','C3',1,2,100,80,'Comparable words',gap=-20),row('','Project B','C4',2,2,100,100,'Held missing record ID'),row('R5','Project C','C5',1,2,100,100,'Held observed key mismatch',rev='V0'),row('R6','Project C','C6',2,2,0,'','Held missing or invalid actual words'),row('R7','Project D','C7',1,3,50,50,'Held duplicate logical key'),row('R8','Project D','C7',1,3,50,50,'Held duplicate logical key',0),row('R9','Project D','C8',2,3,50,50,'Held duplicate sequence'),row('R10','Project D','C9',2,3,50,50,'Held duplicate sequence'),row('R11','Project A','C10',3,2,10,10,'Comparable words','',role='Optional',gap=0)]
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O=[f'{x}{r}' for x in 'BCDEFGHIJKLMNO']
        return [(anyx(neg(positiveint(E,'200')),neg(positiveint(G,'200')),neg(nonnegative(H,'1000000000')),blank(I)),'Held invalid planned facts'),(group_count(keys(r,'BC')+[('E',crit(E))])+'>1','Held duplicate sequence'),(missing(J,K,L,M,O),'Held missing observation evidence'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,D],[J,K,L])),neg(positiveint(M,'200')),E+'<>'+M),'Held observed key mismatch'),(neg(nonnegative(N,'1000000000')),'Held missing or invalid actual words'),(countid('O',O)+'>1','Held duplicate evidence')]
    ready=lambda r:group_complete(r,'BC','F','G','P','Comparable words','Q')
    return simple('manuscript-chapter-revision-word-count-reconcile','Manuscript Chapter Revision Word Count Reconcile',f,rows,'BCD','F',ck,['Comparable words'],['Project A','Project B','Project C','Project D'],{4:integer(200),5:options(['Required','Optional']),6:integer(200),7:integer(1000000000),12:integer(200),13:integer(1000000000)},{4:'i',6:'i',7:'i',12:'i',13:'i'},['One required chapter per project/draft revision with unique positive sequence; repeat declared complete required chapter count. Independently recorded actual words and exact observed key/sequence plus unique evidence. Both planned and actual nonnegative whole counts; explicit zero valid.','Per-chapter signed gap, totals only on first required row when all required records comparable, counts coherent and no unknown linked role. Optional excluded. No manuscript text, word counting or target advice.'],[('Actual minus plan',lambda r:f'IF(P{r}="Comparable words",N{r}-H{r},"")','a'),('Complete actual words',lambda r:f'IF({ready(r)},{group_sum(r,"BC","F","N")},"")','i'),('Complete planned words',lambda r:f'IF(ISNUMBER(S{r}),{group_sum(r,"BC","F","H")},"")','i'),('Complete signed gap',lambda r:f'IF(ISNUMBER(S{r}),S{r}-T{r},"")','a')])
def abstract():
    f='Record ID|Event alias|Track alias|Abstract ID|Current revision|Requirement|Inventory evidence|Observed event|Observed track|Observed abstract|Observed revision|Decision state|Final receipt alias|Observation evidence'.split('|')
    def row(i,g,p,o,st,m=1,rev='V1',receipt=None,role='Required',track='Track A'):
        return(i,g,'Track A',p,'V1',role,'I'+p,g,track,p,rev,o,receipt if receipt is not None else ('RC'+p if o in ('Accepted','Declined') else ''),'E'+p,st,m)
    rows=[row('R1','Event A','A1','Accepted','Accepted recorded'),row('R2','Event A','A2','Declined','Declined recorded'),row('R3','Event A','A3','Pending','Pending recorded'),row('R4','Event B','A4','Accepted','Held observed key mismatch',rev='V0'),row('R5','Event B','A5','Accepted','Held missing final receipt',receipt=''),row('','Event B','A6','Accepted','Held missing record ID'),row('R7','Event C','A7','Unknown','Held unknown decision'),row('R8','Event C','A8','Accepted','Held duplicate logical key'),row('R9','Event C','A8','Declined','Held duplicate logical key',0),row('R10','Event C','A9','Pending','Held contradictory pending receipt',receipt='RC9'),row('R11','Event C','A10','Accepted','Accepted recorded','',role='Optional')]
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N=[f'{x}{r}' for x in 'BCDEFGHIJKLMN']
        return [(missing(E,G),'Held missing current revision'),(neg(valid_choice(L,['Accepted','Declined','Pending'])),'Held unknown decision'),(missing(H,I,J,K,N),'Held missing observation evidence'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,D,E],[H,I,J,K]))),'Held observed key mismatch'),(countid('N',N)+'>1','Held duplicate evidence'),(allx(exact(L,q('Pending')),neg(blank(M))),'Held contradictory pending receipt'),(exact(L,q('Pending')),'Pending recorded'),(blank(M),'Held missing final receipt'),(countid('M',M)+'>1','Held repeated final receipt'),(exact(L,q('Declined')),'Declined recorded')]
    return simple('conference-abstract-version-decision-evidence-reconcile','Conference Abstract Version Decision Evidence Reconcile',f,rows,'BCD','F',ck,['Accepted recorded','Declined recorded','Pending recorded'],['Event A','Event B','Event C'],{5:options(['Required','Optional']),11:options(['Accepted','Declined','Pending','Unknown'])},{},['One abstract key per event/track and declared current revision. Independent observed exact key/revision, decision and distinct evidence. Pending requires blank final receipt; accepted/declined require unique receipt. Unknown held.','No abstracts, personal identities, submission or judging actions or advice.'])

def poster():
    f='Record ID|Event alias|Layout revision|Session alias|Board slot|Requirement|Capacity|Expected poster alias|Inventory evidence|Observed event|Observed revision|Observed session|Observed board|Assignment state|Observed poster|Assignment evidence|Expected abstract alias|Current accepted abstract revision|Expected final asset revision|Decision event alias|Decision abstract alias|Decision abstract revision|Decision state|Decision receipt|Asset event alias|Asset poster alias|Asset revision|Asset linked abstract|Asset linked abstract revision|Asset evidence'.split('|')
    def row(i,g,p,a,o,st,m=1,sess='Session A',obs=None,rev='V1',decisionrev='A2',assetrev='P2',decision='Accepted',receipt=None,assetlinkrev='A2',assetref=None,decisionevent=None,assetevent=None):
        abstract='Abstract '+a
        rc=receipt if receipt is not None else 'Receipt '+g+abstract
        ar=assetref if assetref is not None else 'Asset '+g+a
        return(i,g,'V1',sess,p,'Required',1,a,'I'+g+sess+p,g,rev,sess,p,o,a if obs is None else obs,'E'+g+sess+p,abstract,'A2','P2',decisionevent if decisionevent is not None else g,abstract,decisionrev,decision,rc,assetevent if assetevent is not None else g,a,assetrev,abstract,assetlinkrev,ar,st,m)
    rows=[
      row('R1','Event A','B1','Poster A','Assigned','Assignment matched'),
      row('R2','Event A','B2','Poster B','Unassigned','Unassigned recorded',obs=''),
      row('R3','Event A','B3','Poster C','Withdrawn','Withdrawn recorded'),
      row('R4','Event B','B4','Poster D','Assigned','Held accepted abstract revision mismatch',decisionrev='A1'),
      row('','Event B','B5','Poster E','Assigned','Held missing record ID'),
      row('R6','Event B','B6','Poster F','Assigned','Held final asset revision mismatch',assetrev='P1'),
      row('R7','Event C','B7','Poster G','Assigned','Held duplicate logical key'),
      row('R8','Event C','B7','Poster H','Assigned','Held duplicate logical key',0),
      row('R9','Event C','B8','Poster I','Assigned','Held repeated expected poster'),
      row('R10','Event C','B9','Poster I','Assigned','Held repeated expected poster'),
      row('R11','Event C','B8','Poster I','Assigned','Assignment matched',sess='Session B'),
      row('R12','Event D','B12','Poster J','Assigned','Held missing decision receipt',receipt=''),
      row('R13','Event D','B13','Poster K','Assigned','Held decision not accepted',decision='Pending',receipt=''),
      row('R14','Event D','B14','Poster L','Assigned','Held asset linked abstract mismatch',assetlinkrev='A1'),
      row('R15','Event D','B15','Poster M','Assigned','Held observed key mismatch',rev='V0'),
      row('R16','Event D','B16','Poster N','Assigned','Held observed poster mismatch',obs='Poster Z'),
      row('R17','Event D','B17','Poster O','Assigned','Held missing asset evidence',assetref='')]
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W,X,Y,Z,AA,AB,AC,AD=[f'{x}{r}' for x in ['B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z','AA','AB','AC','AD']]
        key=keys(r,'BCD')
        # Same receipt/asset evidence can legitimately be cited in a different session of the same event;
        # repeated evidence with contradictory independent identity/version/state is held.
        receipt_tuple=group_count([(c,crit(f'{c}{r}')) for c in ['X','T','U','V','W']])
        asset_tuple=group_count([(c,crit(f'{c}{r}')) for c in ['AD','Y','Z','AA','AB','AC']])
        return [(anyx(neg(positiveint(G,'1')),missing(H,I,Q,R,S)),'Held invalid capacity/inventory'),(group_count(key+[('H',crit(H))])+'>1','Held repeated expected poster'),(neg(valid_choice(N,['Assigned','Unassigned','Withdrawn'])),'Held unknown assignment'),(missing(J,K,L,M,P),'Held missing assignment evidence'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,D,E],[J,K,L,M]))),'Held observed key mismatch'),(countid('P',P)+'>1','Held duplicate assignment evidence'),(allx(exact(N,q('Unassigned')),neg(blank(O))),'Held contradictory unassigned'),(allx(neg(exact(N,q('Unassigned'))),neg(exact(H,O))),'Held observed poster mismatch'),(allx(exact(N,q('Assigned')),group_count(key+[('N',q('Assigned')),('O',crit(O))])+'>1'),'Held repeated assigned poster'),(missing(T,U,V,W),'Held missing decision facts'),(neg(exact(W,q('Accepted'))),'Held decision not accepted'),(blank(X),'Held missing decision receipt'),(anyx(neg(exact(B,T)),neg(exact(Q,U)),neg(exact(R,V))),'Held accepted abstract revision mismatch'),(countid('X',X)+'<>'+receipt_tuple,'Held conflicting decision receipt'),(missing(Y,Z,AA,AB,AC,AD),'Held missing asset evidence'),(anyx(neg(exact(B,Y)),neg(exact(H,Z)),neg(exact(S,AA))),'Held final asset revision mismatch'),(anyx(neg(exact(Q,AB)),neg(exact(R,AC))),'Held asset linked abstract mismatch'),(countid('AD',AD)+'<>'+asset_tuple,'Held conflicting asset evidence'),(exact(N,q('Unassigned')),'Unassigned recorded'),(exact(N,q('Withdrawn')),'Withdrawn recorded')]
    return simple('conference-poster-board-session-assignment-audit','Conference Poster Board Session Assignment Audit',f,rows,'BCDE','F',ck,['Assignment matched','Unassigned recorded','Withdrawn recorded'],['Event A','Event B','Event C','Event D'],{5:options(['Required','Optional']),6:integer(1),13:options(['Assigned','Unassigned','Withdrawn','Unknown']),22:options(['Accepted','Declined','Pending','Unknown'])},{6:'i'},['One board slot per event/layout/session, capacity exactly one, unique expected poster within session. Independently supplied board assignment state and evidence, expected abstract/current accepted revision/final asset revision, separately recorded accepted decision event/abstract/revision/receipt and final asset event/poster/version/linked abstract/version/evidence. Same receipt/asset evidence may be reused with identical metadata across sessions; conflicting reuse held.','Unassigned leaves observed poster blank; withdrawn exact identity. Both are not confirmations. Even exact board/poster match is held if accepted abstract or final asset is stale, missing, declined/pending, wrong scope or linked abstract mismatch. No placement, crowd/site guidance, actual decisions, submission, communication or real assets.'])
def blind():
    f='Record ID|Tasting session|Key version|Round alias|Blind code|Requirement|Expected sample alias|Key evidence|Observed session|Observed version|Observed round|Observed code|Reveal state|Observed sample alias|Reveal or state evidence|Seal evidence|Seal UTC|Blind entry UTC|Blind entry evidence|Round close UTC|Reveal UTC'.split('|')
    base=T(2027,1,10)
    def dt(h):return base.replace(hour=h) if h is not None else None
    def row(i,g,p,a,o,st,m=1,round='Round A',obs=None,rev='V1',se=8,entry=9,close=10,reveal=11,sealref=None,entryref=None):
        return(i,g,'V1',round,p,'Required',a,'I'+g+p+round,g,rev,round,p,o,a if obs is None else obs,'E'+g+p+round,sealref if sealref is not None else 'Seal '+g+round,dt(se),dt(entry),entryref if entryref is not None else 'Entry '+g+p+round,dt(close),dt(reveal),st,m)
    rows=[
      row('R1','Session A','P1','Sample A','Revealed','Reveal matched'),
      row('R2','Session A','P2','Sample B','Unrevealed','Unrevealed recorded',obs='',reveal=None),
      row('R3','Session A','P3','Sample C','Revealed','Held reveal outside sequence',reveal=9),
      row('R4','Session B','P4','Sample D','Revealed','Held seal/entry/close sequence',se=10,entry=9,sealref='Seal late'),
      row('','Session B','P5','Sample E','Revealed','Held missing record ID'),
      row('R6','Session B','P6','Sample F','Unknown','Held unknown reveal'),
      row('R7','Session C','P7','Sample G','Revealed','Held duplicate logical key'),
      row('R8','Session C','P7','Sample H','Revealed','Held duplicate logical key',0),
      row('R9','Session C','P8','Sample I','Revealed','Held repeated expected alias'),
      row('R10','Session C','P9','Sample I','Revealed','Held repeated expected alias'),
      row('R11','Session C','P8','Sample I','Revealed','Reveal matched',round='Round B'),
      row('R12','Session D','P12','Sample J','Revealed','Held missing seal/entry evidence',sealref=''),
      row('R13','Session D','P13','Sample K','Revealed','Held missing seal/entry evidence',entryref=''),
      row('R14','Session D','P14','Sample L','Revealed','Held reveal outside sequence',reveal=13),
      row('R15','Session D','P15','Sample M','Revealed','Held observed key mismatch',rev='V0'),
      row('R16','Session D','P16','Sample N','Revealed','Held sample mismatch',obs='Sample Z'),
      row('R17','Session E','P17','Sample O','Revealed','Reveal matched',se=10,entry=10,close=10,reveal=10)]
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,Tt,U=[f'{x}{r}' for x in 'BCDEFGHIJKLMNOPQRSTU'];key=keys(r,'BCD');cut='Dashboard!$C$3'
        seal_tuple=group_count([(c,crit(f'{c}{r}')) for c in ['P','B','C','D','Q']])
        # Numeric timestamps are Excel UTC serials, supported 2000-2100 inclusive. No rounding.
        return [(missing(G,H),'Held missing key evidence'),(group_count(key+[('G',crit(G))])+'>1','Held repeated expected alias'),(neg(valid_choice(M,['Revealed','Unrevealed'])),'Held unknown reveal'),(missing(I,J,K,L,O),'Held missing reveal evidence'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,D,E],[I,J,K,L]))),'Held observed key mismatch'),(countid('O',O)+'>1','Held duplicate reveal/state evidence'),(missing(P,S),'Held missing seal/entry evidence'),(anyx(*(neg(tsvalid(c)) for c in [Q,R,Tt,cut])),'Held invalid seal/entry/close/cutoff timestamp'),(anyx(Q+'>'+R,R+'>'+Tt,Tt+'>'+cut),'Held seal/entry/close sequence'),(countid('P',P)+'<>'+seal_tuple,'Held conflicting seal evidence'),(countid('S',S)+'>1','Held repeated blind entry evidence'),(group_count(key+[('T',crit(Tt))])+'<>'+group_count(key),'Held conflicting round close'),(allx(exact(M,q('Unrevealed')),anyx(neg(blank(N)),neg(blank(U)))),'Held contradictory unrevealed'),(exact(M,q('Unrevealed')),'Unrevealed recorded'),(anyx(neg(tsvalid(U)),U+'<'+Tt,U+'>'+cut),'Held reveal outside sequence'),(neg(exact(G,N)),'Held sample mismatch'),(group_count(key+[('M',q('Revealed')),('N',crit(N))])+'>1','Held repeated observed alias')]
    old=globals()['make']
    def wrap(*a,**k):return old(*a,**k,asof=base.replace(hour=12))
    globals()['make']=wrap
    try:
        return simple('coffee-blind-sample-code-reveal-reconcile','Coffee Blind Sample Code Reveal Reconcile',f,rows,'BCDE','F',ck,['Reveal matched','Unrevealed recorded'],['Session A','Session B','Session C','Session D','Session E'],{5:options(['Required','Optional']),12:options(['Revealed','Unrevealed','Unknown']),16:tsopt(),17:tsopt(),19:tsopt(),20:tsopt()},{16:'ts',17:'ts',19:'ts',20:'ts'},['One blind code/sample alias per session/key version/round. Independently supplied expected key, seal evidence and UTC seal time, blind entry UTC/evidence, round close UTC, explicit reveal state and independently observed matching scope/state evidence/time. UTC numeric timestamps only (2000–2100), Dashboard C3 cutoff UTC. Require seal <= entry <= close <= reveal <= cutoff; equal instants allowed.','Unrevealed requires blank reveal alias and time, explicit state evidence, valid seal/entry/closed round by cutoff. Consistent round close and reused seal tuple; distinct entry and reveal/state evidence. Exact early reveal or late seal held. Different-round sample reuse valid. No actual reveal, coffee preparation, ratings, quality, health/safety or real samples.'])
    finally:globals()['make']=old

def replicate():
    f='Record ID|Session alias|Rubric version|Sample alias|Replicate alias|Requirement|Complete required count|Inventory evidence|Observed session|Observed version|Observed sample|Observed replicate|Recorded score 0–10|Observation evidence'.split('|')
    def row(i,g,p,n,score,st,m=1,rev='V1',role='Required',count='',mean=''):
        return(i,g,'V1','Sample A',p,role,n,'I'+p,g,rev,'Sample A',p,score,'E'+p,st,m,count,mean)
    rows=[row('R1','Session A','R1',2,0,'Score recorded',count=2,mean=4),row('R2','Session A','R2',2,8,'Score recorded'),row('R3','Session B','R3',2,4,'Score recorded'),row('','Session B','R4',2,6,'Held missing record ID'),row('R5','Session C','R5',2,'','Held missing or invalid score'),row('R6','Session C','R6',2,11,'Held missing or invalid score'),row('R7','Session D','R7',2,4,'Held duplicate logical key'),row('R8','Session D','R7',2,4,'Held duplicate logical key',0),row('R9','Session D','R8',2,5,'Held observed key mismatch',rev='V0'),row('R10','Session E','R9',1,0,'Score recorded',count=1,mean=0),row('R11','Session E','R10',1,9,'Score recorded','',role='Optional')]
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N=[f'{x}{r}' for x in 'BCDEFGHIJKLMN']
        return [(anyx(neg(positiveint(G,'200')),blank(H)),'Held invalid inventory count'),(missing(I,J,K,L,N),'Held missing observation evidence'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,D,E],[I,J,K,L]))),'Held observed key mismatch'),(neg(nonnegative(M,'10')),'Held missing or invalid score'),(countid('N',N)+'>1','Held duplicate evidence')]
    ready=lambda r:group_complete(r,'BCD','F','G','O','Score recorded','P')
    return simple('coffee-replicate-score-record-coverage-audit','Coffee Replicate Score Record Coverage Audit',f,rows,'BCDE','F',ck,['Score recorded'],['Session A','Session B','Session C','Session D','Session E'],{5:options(['Required','Optional']),6:integer(200),12:integer(10)},{6:'i',12:'i'},['One required replicate alias per session/rubric/sample, declared complete count repeated on each required row; exact independently observed key, evidence and ordinal integer 0–10 (user-defined fictional scale). Zero valid; blank unknown.','Count and arithmetic mean only first required key, when complete valid required set/count and roles coherent. Optional excluded. No quality assessment, ranking, brewing, standard or health/safety advice.'],[('Complete required recorded count',lambda r:f'IF({ready(r)},G{r},"")','i'),('Complete arithmetic mean',lambda r:f'IF(ISNUMBER(Q{r}),{group_sum(r,"BCD","F","M")}/Q{r},"")','n')])

def crossref():
    f='Record ID|Project alias|Revision|Record type|Declared target ID|Declared target type|Occurrence alias|Requirement|Inventory evidence|Observed project|Observed revision|Observed occurrence|Observed target ID|Observed target type|Resolution evidence|Input review|Final review|Known required occurrence marker'.split('|')
    def target(i,g,t,typ,gate='Target valid'):
        return(i,g,'V1','Target',t,typ,'','','INV'+t,'','','','','','',gate,'Target inventoried' if gate=='Target valid' else 'Held target inventory','')
    def occ(i,g,t,typ,p,st,m=1,ov='V1',ot=None,role='Required',gate='Occurrence valid'):
        return(i,g,'V1','Occurrence',t,typ,p,role,'I'+p,g,ov,p,t if ot is None else ot,typ,'EV'+p,gate,st,m)
    rows=[target('T1','Project A','T1','Figure'),occ('O1','Project A','T1','Figure','O1','Resolved match'),occ('O2','Project A','T1','Figure','O2','Resolved match'),occ('O3','Project A','T2','Table','O3','Held target missing or ambiguous'),target('T2','Project B','T3','Section'),occ('O4','Project B','T3','Section','O4','Held observed resolution mismatch',ov='V0',gate='Held observed resolution mismatch'),occ('','Project B','T3','Section','O5','Held missing record ID',gate='Held missing record ID'),occ('O6','Project B','T3','Section','O6','Held observed resolution mismatch',ot='T4',gate='Held observed resolution mismatch'),target('T3','Project C','T4','Figure','Held duplicate target ID'),target('T4','Project C','T4','Table','Held duplicate target ID'),occ('O7','Project C','T4','Figure','O7','Held target missing or ambiguous'),occ('O8','Project C','T4','Figure','O8','Held duplicate occurrence',gate='Held duplicate occurrence'),occ('O9','Project C','T4','Figure','O8','Held duplicate occurrence',0,gate='Held duplicate occurrence'),occ('O10','Project A','T1','Figure','O9','Resolved match','',role='Optional'),('U1','Project C','V1','Unknown','T5','Figure','','','','','','','','','','Held unclassified record type','Held unclassified record type','')]
    def gate(r):
        A,B,C,D,E,F,G,H,I,J,K,L,M,N,O=[f'{x}{r}' for x in 'ABCDEFGHIJKLMNO'];targetkey=keys(r,'BCE')+[('D',q('Target'))];occkey=keys(r,'BCG')+[('D',q('Occurrence'))]
        return ladder([(countid('A',A)+'>1','Held duplicate record ID'),(neg(valid_choice(D,['Target','Occurrence'])),'Held unclassified record type'),(missing(B,C,E,F,I),'Held missing key or inventory evidence'),(neg(valid_choice(F,['Figure','Table','Section'])),'Held invalid target type'),(allx(exact(D,q('Target')),group_count(targetkey)+'>1'),'Held duplicate target ID'),(allx(exact(D,q('Target')),anyx(f'COUNTA(G{r}:H{r})>0',f'COUNTA(J{r}:O{r})>0')),'Held unexpected target fields'),(exact(D,q('Target')),'Target valid'),(blank(G),'Held missing occurrence key'),(neg(valid_choice(H,['Required','Optional'])),'Held unclassified role'),(group_count(occkey)+'>1','Held duplicate occurrence'),(missing(J,K,L,M,N,O),'Held missing resolution evidence'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,G,E,F],[J,K,L,M,N]))),'Held observed resolution mismatch'),(countid('O',O)+'>1','Held duplicate resolution evidence')],'Occurrence valid')
    def final(r):
        found=group_count(keys(r,'BCEF')+[('D',q('Target')),('P',q('Target valid'))])
        return f'IF(D{r}="Target",IF(P{r}="Target valid","Target inventoried","Held target inventory"),IF(P{r}<>"Occurrence valid",P{r},IF({found}=1,"Resolved match","Held target missing or ambiguous")))'
    def mark(r):return f'IF(D{r}<>"Occurrence","",{marker(r,"BCG","H")})'
    den=f'SUM({rng("R")})';matched=f'COUNTIFS({rng("R")},1,{rng("Q")},"Resolved match")'
    k=[metric('Known distinct required occurrences','='+den,8,'i'),metric('Resolved match keys','='+matched,2,'i'),metric('Held known required keys','='+den+'-'+matched,6,'i'),metric('Held target inventory rows','='+row_count('Q','Held target inventory'),2,'i'),metric('Held input rows','='+held_count('Q'),10,'i'),metric('Held unclassified record rows','='+row_count('Q','Held unclassified record type'),1,'i')]
    groups=['Project A','Project B','Project C']
    def gs(r,j):
        c=f'COUNTIFS({rng("B")},B{r},{rng("R")},1,{rng("Q")},"Resolved match")'
        return '='+ (c if j==0 else f'COUNTIFS({rng("B")},B{r},{rng("R")},1)-'+c)
    return make('Manuscript Cross Reference Target Coverage Audit','manuscript-cross-reference-target-coverage-audit','Inventory declared target metadata separately from required reference occurrences, compare recorded resolution.',f,rows,{15:(review_guard(gate,'O'),cached(15)),16:(checked_guard(final,'P'),cached(16)),17:(checked_guard(mark,'P'),cached(17))},{3:options(['Target','Occurrence']),5:options(['Figure','Table','Section']),7:options(['Required','Optional']),13:options(['Figure','Table','Section'])},{17:'i'},k,groups,['Resolved keys','Held required keys'],gs,lambda g,j:[[2,1],[0,3],[0,2]][groups.index(g)][j],['For each project/revision enter one Target row per target ID/type, distinct inventory evidence; no occurrence/observed fields on target rows. Enter Occurrence records with distinct occurrence alias and expected target/type, required/optional and independent resolution metadata/evidence. Many occurrences may reference same uniquely inventoried target. Duplicate target IDs across types within project/revision held.','Unknown type and incomplete/stale/orphan/duplicate held. Required occurrence denominator retains known key when admin ID absent. No actual text, numbering inference or bibliographic advice.'],chart_title='Known required reference occurrence counts')
FUNCS=[chapters,crossref,abstract,poster,blind,replicate]
REFS=['https://www.notion.com/templates/novel-writing-dashboard','https://payhip.com/b/PK78F','https://www.jotform.com/board-templates/academic-conference-presentation-tracker-template','https://brandcenter.phhp.ufl.edu/event-services/plan-your-event/poster-sessions/','https://www.etsy.com/market/coffee_tasting_sheet','https://allianceforcoffeeexcellence.org/wp-content/uploads/2017/11/cupping_form_new-3.pdf']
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
