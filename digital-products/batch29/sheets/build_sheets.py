#!/usr/bin/env python3
"""Six original fictional archive and genealogy records evidence records spreadsheet templates by Peedeefff; requires XlsxWriter."""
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
        if headers[j].startswith(('Ordinal offset ','Parent ordinal ')):continue
        if types.get(j)=='p':
            tracker.conditional_format(START-1,j,END-1,j,{'type':'data_bar','bar_color':'#29B5AA'})
        elif types.get(j,'t')=='t':
            for word in (('Graph complete','Guide reachable','Edge valid') if slug=='digital-package-start-node-reachability-audit' else ('Comparable words','Resolved match','Accepted recorded','Assignment matched','Reveal matched','Score recorded')):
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

def pos(c,hi='100000'):return positiveint(c,hi)
def nat(c,hi='100000'):return nonnegative(c,hi)
def eligible(r,status,states,expr):return f'IF({valid_choice(f"{status}{r}",states)},{expr},"")'
def slotrepeat(r,c,cols):return refs_unique(f'{c}{r}',cols)+'>1'
def drop():
    f=['Record ID','Group alias','Rule revision','Scenario alias','Requirement','Rule alias','Record count','Complete affirmation','Policy evidence','Observed group','Observed revision','Observed scenario','Reported exclusion ID','Report evidence']
    slots=[tuple(col(14+6*j+k) for k in range(6)) for j in range(3)]
    for j in range(3):f += [f'Record {j+1} ID',f'Record {j+1} earned',f'Record {j+1} maximum',f'Record {j+1} protected',f'Record {j+1} priority',f'Record {j+1} evidence']
    def row(i,g,p,items,reported,st,m=1,rev='V1',rule='DROP_ONE_LOWEST_NORMALIZED',affirm='Complete',calc=('',)*7):
        vals=[]
        for j,(a,b,pr,priority) in enumerate(items):vals += [p+str(j+1),a,b,pr,priority,'E'+p+str(j+1)]
        vals+=['']*(18-len(vals))
        return(i,g,'V1',p,'Required',rule,len(items),affirm,'POL'+p,g,rev,p,reported,'REP'+p,*vals,st,m,*calc)
    rows=[row('R1','Group A','S1',[(3,5,'No',1),(40,100,'No',2)],'S12','Exclusion matched',calc=('S12',43,105,3,5,43/105,3/5)),row('R2','Group A','S2',[(3,5,'No',1),(40,100,'No',2)],'S21','Held recorded exclusion mismatch',calc=('S22',43,105,3,5,43/105,3/5)),row('R3','Group B','S3',[(0,10,'Yes',1),(5,10,'No',2),(7,10,'No',3)],'S32','Exclusion matched',calc=('S32',12,30,7,20,12/30,7/20)),row('R4','Group B','S4',[(1,2,'No',2),(2,4,'No',1)],'S42','Exclusion matched',calc=('S42',3,6,1,2,.5,.5)),row('','Group B','S5',[(3,5,'No',1),(40,100,'No',2)],'S52','Held missing record ID'),row('R6','Group C','S6',[(0,10,'Yes',1),(5,10,'Yes',2)],'S62','Held no droppable record'),row('R7','Group C','S7',[(1,2,'No',1),(2,4,'No',1)],'S72','Held duplicate priority'),row('R8','Group C','S8',[(0,10,'No',1),('',10,'No',2)],'S81','Held invalid assessment')]
    def cand(r,j):
        a,b,c,d,e,v=[f'{x}{r}' for x in slots[j]]
        parts=[f'G{r}>={j+1}',d+'="No"']
        for k,s in enumerate(slots):
            if j==k:continue
            _,bb,cc,dd,ee,_=[f'{x}{r}' for x in s]
            parts.append(anyx(f'G{r}<{k+1}',dd+'="Yes"',b+'*'+cc+'<'+bb+'*'+c,allx(b+'*'+cc+'='+bb+'*'+c,e+'<'+ee)))
        return allx(*parts)
    def choose(r,colidx):
        z='""'
        for j in reversed(range(3)):z=f'IF({cand(r,j)},{slots[j][colidx]}{r},{z})'
        return z
    def summ(r,j):return 'SUM('+','.join(f'{a[j]}{r}' for a in slots)+')'
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N=[f'{x}{r}' for x in 'BCDEFGHIJKLMN']
        return [(anyx(neg(exact(F,q('DROP_ONE_LOWEST_NORMALIZED'))),neg(valid_num(G,'2','3',True)),neg(exact(H,q('Complete'))),blank(I)),'Held invalid rule/count'),(anyx(*(allx(G+f'<{j+1}',f'COUNTA({s[0]}{r}:{s[-1]}{r})>0') for j,s in enumerate(slots))),'Held unexpected assessment fields'),(anyx(*(allx(G+f'>={j+1}',anyx(missing(f'{a}{r}',f'{v}{r}'),neg(nat(f'{b}{r}')),neg(pos(f'{c}{r}')),f'{b}{r}>{c}{r}',neg(valid_choice(f'{d}{r}',['Yes','No'])),neg(pos(f'{e}{r}','50')))) for j,(a,b,c,d,e,v) in enumerate(slots))),'Held invalid assessment'),(anyx(*(allx(G+f'>={j+1}',anyx(slotrepeat(r,a,[x[0] for x in slots]),slotrepeat(r,v,[x[5] for x in slots]))) for j,(a,b,c,d,e,v) in enumerate(slots))),'Held repeated assessment/evidence'),(anyx(*(allx(G+f'>={j+1}',G+f'>={k+1}',f'{slots[j][4]}{r}={slots[k][4]}{r}') for j in range(3) for k in range(j+1,3))),'Held duplicate priority'),(neg(anyx(*(allx(G+f'>={j+1}',f'{s[3]}{r}="No"') for j,s in enumerate(slots)))),'Held no droppable record'),(missing(J,K,L,M,N),'Held missing exclusion evidence'),(anyx(neg(exact(B,J)),neg(exact(C,K)),neg(exact(D,L))),'Held observed key mismatch'),(countid('N',N)+'>1','Held repeated exclusion evidence'),(neg(exact(choose(r,0),M)),'Held recorded exclusion mismatch')]
    states=['Exclusion matched','Held recorded exclusion mismatch'];on=lambda r,x:eligible(r,'AG',states,x)
    def run():return simple('academic-drop-normalized-score-exclusion-audit','Academic Drop Normalized Score Exclusion Audit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['DROP_ONE_LOWEST_NORMALIZED']),6:integer(3),7:options(['Complete','Unknown']),**{14+6*j+1:integer(100000) for j in range(3)},**{14+6*j+2:integer(100000) for j in range(3)},**{14+6*j+3:options(['Yes','No']) for j in range(3)},**{14+6*j+4:integer(50) for j in range(3)}},{6:'i',**{14+6*j+k:'i' for j in range(3) for k in [1,2,4]}},['Fictional group/version/scenario, 2–3 distinct evidenced assessments, integer earned ≤ positive max, protected Yes/No and distinct positive tie priority. Choose lowest unprotected normalized ratio by exact integer cross-products; lower priority breaks ties. At least one droppable and retained. Independent recorded exclusion ID and evidence compared.','Report complete before/retained numerator and denominator, fractions only display rounding. No real student records, grades, policy recommendation or LMS action.'],[('Calculated dropped alias',lambda r:on(r,choose(r,0)),'t'),('Before earned points',lambda r:on(r,summ(r,1)),'i'),('Before possible points',lambda r:on(r,summ(r,2)),'i'),('Retained earned points',lambda r:on(r,f'{summ(r,1)}-({choose(r,1)})'),'i'),('Retained possible points',lambda r:on(r,f'{summ(r,2)}-({choose(r,2)})'),'i'),('Before fraction',lambda r:on(r,f'AJ{r}/AK{r}'),'p'),('Retained fraction',lambda r:on(r,f'AL{r}/AM{r}'),'p')])
    return derived(run,['Retained earned','Retained possible'],[37,38])
def target():
    f='Record ID|Scenario group|Revision|Scenario alias|Requirement|Current earned|Current possible|Remaining maximum|Target basis points|Complete affirmation|Policy evidence|Observed group|Observed revision|Observed scenario|Independent scope evidence'.split('|')
    def row(i,g,p,e,mx,rem,bps,st,m=1,rev='V1',affirm='Complete',calc=('',)*7):
        return(i,g,'V1',p,'Required',e,mx,rem,bps,affirm,'POL'+p,g,rev,p,'EV'+p,st,m,*calc)
    rows=[row('R1','Group A','S1',73,100,20,8000,'Impossible',calc=(120,96,23,73,93,73/120,93/120)),row('R2','Group A','S2',73,100,20,7750,'Feasible',calc=(120,93,20,73,93,73/120,93/120)),row('R3','Group B','S3',80,100,0,8000,'Already safe',calc=(100,80,0,80,80,.8,.8)),row('R4','Group B','S4',79,100,0,8000,'Impossible no remaining',calc=(100,80,1,79,79,.79,.79)),row('','Group B','S5',73,100,20,8000,'Held missing record ID'),row('R6','Group C','S6',0,0,0,0,'Held undefined final denominator'),row('R7','Group C','S7',0,0,10,0,'Already safe',calc=(10,0,0,0,10,0,1)),row('R8','Group C','S8',73,100,20,8000,'Held observed key mismatch',rev='V0')]
    den=lambda r:f'G{r}+H{r}';threshold=lambda r:f'QUOTIENT(I{r}*({den(r)})+9999,10000)';need=lambda r:f'MAX(0,{threshold(r)}-F{r})'
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O=[f'{x}{r}' for x in 'BCDEFGHIJKLMNO']
        return [(anyx(*(neg(nat(c)) for c in [F,G,H]),F+'>'+G,neg(nat(I,'10000'))),'Held invalid point facts'),(neg(exact(J,q('Complete'))),'Held incomplete scenario'),(missing(K,L,M,N,O),'Held missing scope evidence'),(anyx(neg(exact(B,L)),neg(exact(C,M)),neg(exact(D,N))),'Held observed key mismatch'),(anyx(countid('K',K)+'>1',countid('O',O)+'>1'),'Held repeated evidence'),(den(r)+'=0','Held undefined final denominator'),(need(r)+'=0','Already safe'),(H+'=0','Impossible no remaining'),(need(r)+'>'+H,'Impossible')]
    states=['Feasible','Already safe','Impossible','Impossible no remaining'];valid=states;on=lambda r,x:eligible(r,'P',valid,x)
    def run():return simple('academic-remaining-point-target-feasibility','Academic Remaining Point Target Feasibility',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:integer(100000),6:integer(100000),7:integer(100000),8:integer(10000),9:options(['Complete','Unknown'])},{5:'i',6:'i',7:'i',8:'i'},['Explicit complete fictional current earned/possible and remaining maximum whole points, target basis points 0–10000, independent exact scope and policy evidence. Final denominator positive. Exact minimum threshold ceil(target × final denominator/10000) using integer arithmetic; required future points clamp at zero.','Already safe, feasible, impossible and impossible with no remaining distinct; min/max attainable fractions arithmetic only, no grade prediction, academic advice or real records.'],[('Final denominator',lambda r:on(r,den(r)),'i'),('Target threshold earned points',lambda r:on(r,threshold(r)),'i'),('Minimum required future points',lambda r:on(r,need(r)),'i'),('Minimum attainable numerator',lambda r:on(r,f'F{r}'),'i'),('Maximum attainable numerator',lambda r:on(r,f'F{r}+H{r}'),'i'),('Minimum attainable fraction',lambda r:on(r,f'F{r}/R{r}'),'p'),('Maximum attainable fraction',lambda r:on(r,f'(F{r}+H{r})/R{r}'),'p')])
    return derived(run,['Minimum numerator','Maximum numerator'],[20,21])

def attempts():
    f=['Record ID','Assessment group','Revision','Scenario alias','Requirement','Selection rule','Cap basis points','Attempt count','Complete affirmation','Policy evidence','Observed group','Observed revision','Observed scenario','Reported attempt alias','Reported capped bps','Report evidence']
    slots=[tuple(col(16+6*j+k) for k in range(6)) for j in range(3)]
    for j in range(3):f += [f'Attempt {j+1} ID',f'Attempt {j+1} sequence',f'Attempt {j+1} state',f'Attempt {j+1} earned',f'Attempt {j+1} max',f'Attempt {j+1} evidence']
    def row(i,g,p,items,rule,cap,rep,bps,st,m=1,calc=('',)*5):
        vals=[]
        for j,(seq,state,e,mx) in enumerate(items):vals += [p+str(j+1),seq,state,e,mx,'E'+p+str(j+1)]
        vals+=['']*(18-len(vals))
        return(i,g,'V1',p,'Required',rule,cap,len(items),'Complete','POL'+p,g,'V1',p,rep,bps,'REP'+p,*vals,st,m,*calc)
    sample=[(1,'GRADED',80,100),(2,'GRADED',7,10),(3,'PENDING','','')]
    rows=[row('R1','Group A','S1',sample,'HIGHEST_NORMALIZED',7500,'S11',7500,'Selection matched',calc=('S11',80,100,8000,7500)),row('R2','Group A','S2',sample,'LATEST_GRADED',7500,'S22',7000,'Selection matched',calc=('S22',7,10,7000,7000)),row('R3','Group B','S3',sample,'HIGHEST_NORMALIZED',6000,'S32',6000,'Held recorded selection mismatch',calc=('S31',80,100,8000,6000)),row('R4','Group B','S4',[(1,'GRADED',1,2),(2,'GRADED',2,4)],'HIGHEST_NORMALIZED',10000,'S42',5000,'Selection matched',calc=('S42',2,4,5000,5000)),row('','Group B','S5',sample,'HIGHEST_NORMALIZED',7500,'S51',7500,'Held missing record ID'),row('R6','Group C','S6',[(1,'PENDING','',''),(2,'PENDING','','')],'LATEST_GRADED',10000,'S61',0,'Held no graded attempt'),row('R7','Group C','S7',[(1,'GRADED',0,10),(2,'PENDING',0,10)],'LATEST_GRADED',10000,'S71',0,'Held invalid attempt state/score'),row('R8','Group C','S8',[(1,'GRADED',1,3),(2,'GRADED',0,3)],'HIGHEST_NORMALIZED',10000,'S81',3333,'Selection matched',calc=('S81',1,3,3333,3333))]
    def cand(r,j):
        a,b,c,d,e,v=[f'{x}{r}' for x in slots[j]];parts=[f'H{r}>={j+1}',c+'="GRADED"']
        for k,s in enumerate(slots):
            if j==k:continue
            aa,bb,cc,dd,ee,vv=[f'{x}{r}' for x in s]
            comp=anyx(d+'*'+ee+'>'+dd+'*'+e,allx(d+'*'+ee+'='+dd+'*'+e,b+'>'+bb))
            parts.append(anyx(f'H{r}<{k+1}',cc+'="PENDING"',xif(f'F{r}="LATEST_GRADED"',b+'>'+bb,comp)))
        return allx(*parts)
    def choose(r,k):
        z='""'
        for j in reversed(range(3)):z=f'IF({cand(r,j)},{slots[j][k]}{r},{z})'
        return z
    raw=lambda r:f'QUOTIENT(({choose(r,3)})*10000,{choose(r,4)})'
    capped=lambda r:f'MIN(G{r},{raw(r)})'
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P=[f'{x}{r}' for x in 'BCDEFGHIJKLMNOP']
        def bad(s):
            a,b,c,d,e,v=[f'{x}{r}' for x in s]
            return anyx(missing(a,c,v),neg(pos(b,'50')),neg(valid_choice(c,['GRADED','PENDING'])),allx(exact(c,q('GRADED')),anyx(neg(nat(d)),neg(pos(e)),d+'>'+e)),allx(exact(c,q('PENDING')),anyx(neg(blank(d)),neg(blank(e)))))
        return [(anyx(neg(valid_choice(F,['LATEST_GRADED','HIGHEST_NORMALIZED'])),neg(nat(G,'10000')),neg(valid_num(H,'2','3',True)),neg(exact(I,q('Complete'))),blank(J)),'Held invalid attempt rule/count'),(anyx(*(allx(H+f'<{j+1}',f'COUNTA({s[0]}{r}:{s[-1]}{r})>0') for j,s in enumerate(slots))),'Held unexpected attempt fields'),(anyx(*(allx(H+f'>={j+1}',bad(s)) for j,s in enumerate(slots))),'Held invalid attempt state/score'),(anyx(*(allx(H+f'>={j+1}',anyx(slotrepeat(r,s[0],[x[0] for x in slots]),slotrepeat(r,s[5],[x[5] for x in slots]))) for j,s in enumerate(slots))),'Held repeated attempt/evidence'),(anyx(*(allx(H+f'>={j+1}',H+f'>={k+1}',f'{slots[j][1]}{r}={slots[k][1]}{r}') for j in range(3) for k in range(j+1,3))),'Held duplicate sequence'),(neg(anyx(*(allx(H+f'>={j+1}',f'{s[2]}{r}="GRADED"') for j,s in enumerate(slots)))),'Held no graded attempt'),(anyx(missing(K,L,M,N,P),neg(nat(O,'10000'))),'Held invalid report evidence'),(anyx(neg(exact(B,K)),neg(exact(C,L)),neg(exact(D,M))),'Held observed key mismatch'),(countid('P',P)+'>1','Held repeated report evidence'),(anyx(neg(exact(choose(r,0),N)),capped(r)+'<>'+O),'Held recorded selection mismatch')]
    states=['Selection matched','Held recorded selection mismatch'];on=lambda r,x:eligible(r,'AI',states,x)
    def run():return simple('academic-attempt-selection-cap-reconcile','Academic Attempt Selection Cap Reconcile',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['LATEST_GRADED','HIGHEST_NORMALIZED']),6:integer(10000),7:integer(3),8:options(['Complete','Unknown']),14:integer(10000),**{16+6*j+1:integer(50) for j in range(3)},**{16+6*j+2:options(['GRADED','PENDING']) for j in range(3)},**{16+6*j+k:integer(100000) for j in range(3) for k in [3,4]}},{6:'i',7:'i',14:'i',**{16+6*j+k:'i' for j in range(3) for k in [1,3,4]}},['Fictional 2–3 unique attempts with distinct positive sequence/evidence, GRADED earned/max and PENDING explicitly blank. Select latest graded or highest exact normalized ratio by cross multiplication, highest tie latest sequence. Select before flooring fraction to whole bps and applying supplied cap.','Independent recorded selection alias and capped bps/evidence required; identical cap does not excuse wrong selected alias. No actual grading, LMS or academic rule.'],[('Selected attempt alias',lambda r:on(r,choose(r,0)),'t'),('Selected raw earned',lambda r:on(r,choose(r,3)),'i'),('Selected raw maximum',lambda r:on(r,choose(r,4)),'i'),('Normalized floor basis points',lambda r:on(r,raw(r)),'i'),('Capped whole basis points',lambda r:on(r,capped(r)),'i')])
    return derived(run,['Selected earned points','Selected max points'],[37,38])
def population():
    f=['Record ID','Assessment group','Revision','Scenario alias','Requirement','Assessment count','Complete affirmation','Inventory evidence','Observed group','Observed revision','Observed scenario','Observed inventory evidence']
    slots=[tuple(col(12+5*j+k) for k in range(5)) for j in range(3)]
    for j in range(3):f += [f'Assessment {j+1} ID',f'Assessment {j+1} state',f'Assessment {j+1} maximum',f'Assessment {j+1} earned',f'Assessment {j+1} receipt']
    def row(i,g,p,items,st,m=1,calc=('',)*9):
        vals=[]
        for j,(state,mx,earned) in enumerate(items):vals += [p+str(j+1),state,mx,earned,'E'+p+str(j+1)]
        vals+=['']*(15-len(vals))
        return(i,g,'V1',p,'Required',len(items),'Complete','I'+p,g,'V1',p,'O'+p,*vals,st,m,*calc)
    rows=[row('R1','Group A','S1',[('GRADED',10,8),('MISSING_ZERO',10,0),('NOT_GRADED',10,'')],'Population calculated',calc=(8,20,10,30,8,18,.4,8/30,18/30)),row('R2','Group A','S2',[('GRADED',10,8),('EXCUSED',10,''),('NOT_GRADED',10,'')],'Population calculated',calc=(8,10,10,20,8,18,.8,.4,.9)),row('R3','Group B','S3',[('NOT_GRADED',10,''),('EXCUSED',10,'')],'Population calculated',calc=(0,0,10,10,0,10,'',0,1)),row('R4','Group B','S4',[('GRADED',10,0),('EXCUSED',10,'')],'Population calculated',calc=(0,10,0,10,0,0,0,0,0)),row('','Group B','S5',[('GRADED',10,8),('NOT_GRADED',10,'')],'Held missing record ID'),row('R6','Group C','S6',[('MISSING_ZERO',10,''),('NOT_GRADED',10,'')],'Held invalid status/score'),row('R7','Group C','S7',[('UNKNOWN',10,''),('GRADED',10,8)],'Held invalid status/score'),row('R8','Group C','S8',[('EXCUSED',10,''),('EXCUSED',10,'')],'Population calculated',calc=(0,0,0,0,0,0,'','',''))]
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L=[f'{x}{r}' for x in 'BCDEFGHIJKL']
        def invalid(s):
            a,b,c,d,e=[f'{x}{r}' for x in s]
            return anyx(missing(a,b,e),neg(pos(c)),neg(valid_choice(b,['GRADED','MISSING_ZERO','EXCUSED','NOT_GRADED'])),allx(exact(b,q('GRADED')),anyx(neg(nat(d)),d+'>'+c)),allx(exact(b,q('MISSING_ZERO')),neg(allx(nat(d),d+'=0'))),allx(valid_choice(b,['EXCUSED','NOT_GRADED']),neg(blank(d))))
        return [(anyx(neg(valid_num(F,'1','3',True)),neg(exact(G,q('Complete'))),missing(H,L)),'Held incomplete population'),(anyx(neg(exact(B,I)),neg(exact(C,J)),neg(exact(D,K))),'Held observed key mismatch'),(countid('L',L)+'>1','Held repeated inventory evidence'),(anyx(*(allx(F+f'<{j+1}',f'COUNTA({x[0]}{r}:{x[-1]}{r})>0') for j,x in enumerate(slots))),'Held unexpected assessment fields'),(anyx(*(allx(F+f'>={j+1}',invalid(x)) for j,x in enumerate(slots))),'Held invalid status/score'),(anyx(*(allx(F+f'>={j+1}',anyx(slotrepeat(r,x[0],[z[0] for z in slots]),slotrepeat(r,x[4],[z[4] for z in slots]))) for j,x in enumerate(slots))),'Held repeated assessment/evidence')]
    current=lambda r,idx:'+'.join(f'IF(AND(F{r}>={j+1},OR({s[1]}{r}="GRADED",{s[1]}{r}="MISSING_ZERO")),{s[idx]}{r},0)' for j,s in enumerate(slots))
    pending=lambda r:'+'.join(f'IF(AND(F{r}>={j+1},{s[1]}{r}="NOT_GRADED"),{s[2]}{r},0)' for j,s in enumerate(slots))
    on=lambda r,x:eligible(r,'AB',['Population calculated'],x)
    def run():return simple('academic-status-conditioned-point-population','Academic Status Conditioned Point Population',f,rows,'BCD','E',ck,['Population calculated'],['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:integer(3),6:options(['Complete','Unknown']),**{12+5*j+1:options(['GRADED','MISSING_ZERO','EXCUSED','NOT_GRADED','UNKNOWN']) for j in range(3)},**{12+5*j+k:integer(100000) for j in range(3) for k in [2,3]}},{5:'i',**{12+5*j+k:'i' for j in range(3) for k in [2,3]}},['One complete fictional population of 1–3 assessed records with unique ID/receipt and positive max. GRADED integer score, MISSING_ZERO explicit numeric zero, EXCUSED and NOT_GRADED explicit blank. Other/unknown held. EXCUSED removes max; NOT_GRADED adds only supplied pending maximum.','Current fraction only positive current denominator; hypothetical min/max final fraction only positive final denominator. No real grades, assessment decisions or recommendations.'],[('Current earned',lambda r:on(r,current(r,3)),'i'),('Current possible',lambda r:on(r,current(r,2)),'i'),('Pending maximum',lambda r:on(r,pending(r)),'i'),('Final denominator',lambda r:on(r,f'AE{r}+AF{r}'),'i'),('Min attainable numerator',lambda r:on(r,f'AD{r}'),'i'),('Max attainable numerator',lambda r:on(r,f'AD{r}+AF{r}'),'i'),('Current fraction',lambda r:on(r,f'IF(AE{r}>0,AD{r}/AE{r},"")'),'p'),('Final minimum fraction',lambda r:on(r,f'IF(AG{r}>0,AH{r}/AG{r},"")'),'p'),('Final maximum fraction',lambda r:on(r,f'IF(AG{r}>0,AI{r}/AG{r},"")'),'p')])
    return derived(run,['Current possible points','Pending maximum points'],[30,31])

def late():
    f='Record ID|Scenario group|Revision|Assessment alias|Requirement|Due minute|Submitted minute|Grace minutes|Step minutes|Deduction points per step|Original earned|Maximum points|Protective floor points|Policy evidence|Grade record evidence|Observed group|Observed revision|Observed assessment|Reported adjusted points|Report evidence'.split('|')
    def row(i,g,p,due,sub,gr,step,ded,orig,mx,floor,reported,st,m=1,rev='V1',calc=('',)*5):
        return(i,g,'V1',p,'Required',due,sub,gr,step,ded,orig,mx,floor,'POL'+p,'GR'+p,g,rev,p,reported,'REP'+p,st,m,*calc)
    rows=[row('R1','Group A','S1',100,111,10,60,2,8,10,0,6,'Deduction matched',calc=(1,1,2,6,2)),row('R2','Group A','S2',100,110,10,60,2,8,10,0,8,'Deduction matched',calc=(0,0,0,8,0)),row('R3','Group B','S3',100,111,10,60,2,3,10,5,3,'Deduction matched',calc=(1,1,2,3,0)),row('R4','Group B','S4',100,171,10,60,2,8,10,5,4,'Held adjusted mismatch',calc=(61,2,4,5,3)),row('','Group B','S5',100,111,10,60,2,8,10,0,6,'Held missing record ID'),row('R6','Group C','S6',100,111,10,0,2,8,10,0,6,'Held invalid supplied policy/points'),row('R7','Group C','S7',100,111,10,60,2,8,10,0,'','Held invalid report evidence'),row('R8','Group C','S8',100,90,10,60,2,8,10,0,8,'Deduction matched',calc=(0,0,0,8,0))]
    delay=lambda r:f'MAX(0,G{r}-F{r}-H{r})'
    steps=lambda r:f'QUOTIENT(({delay(r)})+I{r}-1,I{r})'
    nominal=lambda r:f'({steps(r)})*J{r}'
    adj=lambda r:f'MIN(K{r},MAX(M{r},K{r}-({nominal(r)})))'
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T=[f'{x}{r}' for x in 'BCDEFGHIJKLMNOPQRST']
        return [(anyx(*(neg(nat(c)) for c in [F,G,H,J,K,M]),neg(pos(I)),neg(pos(L)),K+'>'+L,M+'>'+L,missing(N,O)),'Held invalid supplied policy/points'),(anyx(missing(P,Q,R,T),neg(nat(S))),'Held invalid report evidence'),(anyx(neg(exact(B,P)),neg(exact(C,Q)),neg(exact(D,R))),'Held observed key mismatch'),(anyx(countid('N',N)+'>1',countid('O',O)+'>1',countid('T',T)+'>1'),'Held repeated evidence'),(adj(r)+'<>'+S,'Held adjusted mismatch')]
    states=['Deduction matched','Held adjusted mismatch'];on=lambda r,x:eligible(r,'U',states,x)
    def run():return simple('academic-explicit-late-step-deduction-reconcile','Academic Explicit Late Step Deduction Reconcile',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),**{j:integer(100000) for j in [5,6,7,8,9,10,11,12,18]}},{**{j:'i' for j in [5,6,7,8,9,10,11,12,18]}},['Fictional due/submitted integer minute offsets, grace, positive step length, deduction/step, original/max/floor and explicit policy/record evidence. Positive delay after grace, ceil step count, nominal deduction, adjusted max(floor, original−nominal) capped above at original (never increases score).','Independent recorded adjusted points and exact observed key/evidence. Arithmetic only, not actual deadlines, grading, deductions or policy recommendations.'],[('Post-grace delay minutes',lambda r:on(r,delay(r)),'i'),('Deduction steps',lambda r:on(r,steps(r)),'i'),('Nominal deduction points',lambda r:on(r,nominal(r)),'i'),('Calculated adjusted points',lambda r:on(r,adj(r)),'i'),('Actual deduction points',lambda r:on(r,f'K{r}-{adj(r)}'),'i')])
    return derived(run,['Adjusted points','Actual deduction points'],[25,26])
def repeat():
    f=['Record ID','Group alias','Revision','Repeat scenario alias','Requirement','Unique-group earned credit cap','Attempt count','Complete affirmation','Policy evidence','Observed group','Observed revision','Observed scenario','Scope evidence']
    slots=[tuple(col(13+9*j+k) for k in range(9)) for j in range(2)]
    for j in range(2):f += [f'Attempt {j+1} alias',f'Attempt {j+1} course alias',f'Attempt {j+1} state',f'Attempt {j+1} credits',f'Attempt {j+1} include quality',f'Attempt {j+1} quality points per credit',f'Attempt {j+1} quality receipt',f'Attempt {j+1} earned credit',f'Attempt {j+1} earned receipt']
    def row(i,g,p,cap,items,st,m=1,calc=('',)*8,rev='V1'):
        vals=[]
        for j,(state,credits,iq,points,ec) in enumerate(items):vals += [p+'A'+str(j),p+'COURSE'+str(j),state,credits,iq,points,'QR'+p+str(j),ec,'ER'+p+str(j)]
        return(i,g,'V1',p,'Required',cap,2,'Complete','POL'+p,g,rev,p,'EV'+p,*vals,st,m,*calc[:-1])
    rows=[row('R1','Group A','S1',3,[('COMPLETED',3,'YES',2,'YES'),('COMPLETED',3,'YES',4,'YES')],'Held earned cap exceeded',calc=(6,18,6,6,3,'',3,3)),row('R2','Group A','S2',3,[('COMPLETED',3,'YES',2,'NO'),('COMPLETED',3,'YES',4,'YES')],'Repeat reconciled',calc=(6,18,6,3,0,3,3,0)),row('R3','Group B','S3',3,[('COMPLETED',3,'NO','','YES'),('WITHDRAWN',3,'NO','','NO')],'Repeat reconciled',calc=(6,0,0,3,0,3,'',0)),row('R4','Group B','S4',0,[('COMPLETED',0,'YES',0,'YES'),('COMPLETED',0,'YES',0,'NO')],'Repeat reconciled',calc=(0,0,0,0,0,0,'',0)),row('','Group B','S5',3,[('COMPLETED',3,'YES',2,'NO'),('COMPLETED',3,'YES',4,'YES')],'Held missing record ID'),row('R6','Group C','S6',3,[('WITHDRAWN',3,'NO','','YES'),('COMPLETED',3,'YES',4,'NO')],'Held invalid attempt/credit decision'),row('R7','Group C','S7',3,[('COMPLETED',3,'YES','','NO'),('COMPLETED',3,'YES',4,'YES')],'Held invalid attempt/credit decision'),row('R8','Group C','S8',3,[('COMPLETED',3,'YES',2,'NO'),('COMPLETED',3,'YES',4,'YES')],'Held observed key mismatch',rev='V0')]
    def claimed(r):return '+'.join(f'IF({s[7]}{r}="YES",{s[3]}{r},0)' for s in slots)
    def qual(r,n):return '+'.join(f'IF({s[4]}{r}="YES",{s[3]}{r}'+(f'*{s[5]}{r}' if n else '')+',0)' for s in slots)
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M=[f'{x}{r}' for x in 'BCDEFGHIJKLM']
        def bad(s):
            a,b,c,d,e,p,q1,h,q2=[f'{x}{r}' for x in s]
            return anyx(missing(a,b,c,e,q1,h,q2),neg(valid_choice(c,['COMPLETED','WITHDRAWN'])),neg(nat(d,'100')),neg(valid_choice(e,['YES','NO'])),neg(valid_choice(h,['YES','NO'])),allx(exact(c,q('WITHDRAWN')),anyx(neg(exact(e,q('NO'))),neg(exact(h,q('NO'))),neg(blank(p)))),allx(exact(c,q('COMPLETED')),exact(e,q('YES')),neg(nat(p,'10000'))),allx(exact(c,q('COMPLETED')),exact(e,q('NO')),neg(blank(p)),neg(nat(p,'10000'))))
        return [(anyx(neg(nat(F,'100')),neg(pos(G,'2')),G+'<>2',neg(exact(H,q('Complete'))),missing(I,M)),'Held invalid repeat scope/count'),(anyx(neg(exact(B,J)),neg(exact(C,K)),neg(exact(D,L))),'Held observed key mismatch'),(anyx(countid('I',I)+'>1',countid('M',M)+'>1'),'Held repeated scope evidence'),(anyx(*(bad(s) for s in slots)),'Held invalid attempt/credit decision'),(anyx(*(slotrepeat(r,s[k],[x[k] for x in slots]) for s in slots for k in [0,1]),*(slotrepeat(r,s[k],[x[z] for x in slots for z in [6,8]]) for s in slots for k in [6,8])),'Held repeated attempt/course/receipt'),(claimed(r)+'>'+F,'Held earned cap exceeded')]
    states=['Repeat reconciled','Held earned cap exceeded'];on=lambda r,x:eligible(r,'AF',states,x)
    def run():return simple('academic-repeat-credit-quality-point-reconcile','Academic Repeat Credit Quality Point Reconcile',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:integer(100),6:integer(2),7:options(['Complete','Unknown']),**{13+9*j+2:options(['COMPLETED','WITHDRAWN']) for j in range(2)},**{13+9*j+3:integer(100) for j in range(2)},**{13+9*j+4:options(['YES','NO']) for j in range(2)},**{13+9*j+5:integer(10000) for j in range(2)},**{13+9*j+7:options(['YES','NO']) for j in range(2)}},{5:'i',6:'i',**{13+9*j+k:'i' for j in range(2) for k in [3,5]}},['Exactly two distinct fictional attempted course aliases and attempt IDs, completed/withdrawn state, integer credits and separate explicit include-quality and earned-credit YES/NO receipts. Explicit authorized group cap. Included quality points per credit 0–10000 fictional integer units. Withdrawn blank points, both flags NO.','Raw attempted credits, quality numerator/denominator, claimed earned and cap excess separate. Verified earned withheld when cap exceeded, never silently clipped. Ratio arithmetic only, not GPA, real credit or grading/degree policy.'],[('Raw attempted credits',lambda r:on(r,'+'.join(f'{s[3]}{r}' for s in slots)),'i'),('Included quality numerator',lambda r:on(r,qual(r,True)),'i'),('Included quality denominator credits',lambda r:on(r,qual(r,False)),'i'),('Claimed earned credits',lambda r:on(r,claimed(r)),'i'),('Earned credits above cap',lambda r:on(r,f'MAX(0,({claimed(r)})-F{r})'),'i'),('Verified earned credits',lambda r:f'IF(AF{r}="Repeat reconciled",AK{r},"")','i'),('Quality units per included credit',lambda r:on(r,f'IF(AJ{r}>0,AI{r}/AJ{r},"")'),'n')])
    return derived(run,['Attempted credits','Quality-denominator credits','Claimed earned credits'],[33,35,36])
FUNCS=[drop,target,attempts,population,late,repeat]
REFS=['https://community.instructure.com/en/en/kb/articles/660670-how-do-i-create-rules-for-an-assignment-group','https://payhip.com/b/evEHw','https://help.anthology.com/Blackboard/Instructor/en/grading/grading-assessments/grade-multiple-attempts.html','https://rowsandcells.com/templates/gradebook-template-google-sheets','https://community.instructure.com/en/en/kb/articles/660858','https://www.du.edu/registrar/transcripts-grades-records/grading/grade-replacement']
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
