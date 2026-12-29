#!/usr/bin/env python3
"""Six original miniature puzzle QA workbook templates by Peedeefff; requires XlsxWriter."""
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
        elif any(z in headers[j].lower() for z in ('mismatch count','excess overlap','mismatched letter')):
            tracker.conditional_format(START-1,j,END-1,j,{'type':'cell','criteria':'>','value':0,'format':attention})
        if types.get(j)=='p':
            tracker.conditional_format(START-1,j,END-1,j,{'type':'data_bar','bar_color':'#29B5AA'})
        elif types.get(j,'t')=='t':
            for word in (('Graph complete','Guide reachable','Edge valid') if slug=='digital-package-start-node-reachability-audit' else ('Numbering matched','Intersection matched','Occurrence matched','Scramble matched','Overlap within cap','Key consistent','Input valid')):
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


def asciiword(c,lo,hi,alphabet='ABCDEFGHIJKLMNOPQRSTUVWXYZ'):
    return allx(f'ISTEXT({c})',f'LEN({c})>={lo}',f'LEN({c})<={hi}',*(f'OR(LEN({c})<{j},ISNUMBER(FIND(MID({c},{j},1),"{alphabet}")))' for j in range(1,hi+1)))
def starts():
    f=['Record ID','Puzzle alias','Revision','Case alias','Requirement','Complete inventory evidence']
    slots=[tuple(col(6+5*j+k) for k in range(5)) for j in range(3)]
    for j in range(3):f += [f'Entry {j+1} row',f'Entry {j+1} column',f'Entry {j+1} direction',f'Entry {j+1} claimed number',f'Entry {j+1} evidence']
    def row(i,g,p,ent,st,m=1,calc=('',)*5):
        vals=[]
        for j,x in enumerate(ent):vals += [*x,'E'+p+str(j)]
        return(i,g,'V1',p,'Required','INV'+p,*vals,st,m,*calc)
    rows=[row('R1','Puzzle A','C1',[(1,1,'A',1),(1,1,'D',1),(2,1,'A',2)],'Numbering matched',calc=(1,1,2,2,3)),row('R2','Puzzle A','C2',[(1,1,'A',1),(1,1,'D',2),(2,1,'A',3)],'Held numbering mismatch',calc=(1,1,2,2,1)),row('R3','Puzzle B','C3',[(3,2,'A',3),(1,5,'D',1),(2,1,'A',2)],'Numbering matched',calc=(3,1,2,3,3)),row('','Puzzle B','C4',[(1,1,'A',1),(1,1,'D',1),(2,1,'A',2)],'Held missing record ID'),row('R5','Puzzle C','C5',[(1,1,'A',1),(1,1,'A',1),(2,1,'D',2)],'Held duplicate start/direction'),row('R6','Puzzle C','C6',[(0,1,'A',1),(1,1,'D',1),(2,1,'A',2)],'Held invalid entry'),row('R7','Puzzle C','C7',[(1,1,'D',1),(2,1,'A',2),(2,1,'D',2)],'Numbering matched',calc=(1,2,2,2,3))]
    def key(r,j):return f'({slots[j][0]}{r}*10+{slots[j][1]}{r})'
    def rank(r,j):
        parts=[]
        for k in range(3):
            prior=[key(r,k)+'<'+key(r,j)]+[key(r,k)+'<>'+key(r,i) for i in range(k)]
            parts.append('IF('+allx(*prior)+',1,0)')
        return '1+'+'+'.join(parts)
    def ck(r):
        def bad(s):
            a,b,c,d,e=[f'{x}{r}' for x in s];return anyx(neg(positiveint(a,'10')),neg(positiveint(b,'10')),neg(valid_choice(c,['A','D'])),neg(positiveint(d,'3')),blank(e))
        dup=anyx(*(allx(key(r,j)+'='+key(r,k),exact(f'{slots[j][2]}{r}',f'{slots[k][2]}{r}')) for j in range(3) for k in range(j+1,3)))
        return [(blank(f'F{r}'),'Held missing inventory evidence'),(anyx(*(bad(s) for s in slots)),'Held invalid entry'),(anyx(*(refs_unique(f'{s[4]}{r}',[x[4] for x in slots])+'>1' for s in slots)),'Held repeated entry evidence'),(dup,'Held duplicate start/direction'),(anyx(*(rank(r,j)+f'<>{slots[j][3]}{r}' for j in range(3))),'Held numbering mismatch')]
    states=['Numbering matched','Held numbering mismatch'];on=lambda r,x:f'IF({valid_choice(f"V{r}",states)},{x},"")'
    def run():return simple('puzzle-crossword-shared-start-number-audit','Crossword Shared Start Number Audit',f,rows,'BCD','E',ck,states,['Puzzle A','Puzzle B','Puzzle C'],{4:options(['Required','Optional']),**{6+5*j+k:integer(10 if k<2 else 3) for j in range(3) for k in [0,1,3]},**{8+5*j:options(['A','D']) for j in range(3)}},{**{6+5*j+k:'i' for j in range(3) for k in [0,1,3]}},['Exactly three entries per fictional 10×10 puzzle case, row/column integer 1–10, direction A or D, claimed positive number 1–3 and distinct evidence. Rank distinct start coordinates row-major; same cell A/D shares rank; duplicate start with same direction held.','Local numbering check only, not a complete crossword or solution.'],[(f'Calculated entry {j+1} number',lambda r,j=j:on(r,rank(r,j)),'i') for j in range(3)]+[('Distinct starts',lambda r:on(r,f'MAX(X{r}:Z{r})'),'i'),('Matched claimed entries',lambda r:on(r,'+'.join(f'IF({col(23+j)}{r}={slots[j][3]}{r},1,0)' for j in range(3))),'i')])
    oldmake=globals()['make']
    def wrap(*args,**kwargs):
        a=list(args);rows=a[4];groups=a[9]
        def groupval(r,j):
            if j==0:return f'=3*(COUNTIFS({rng("B")},B{r},{rng("V")},"Numbering matched")+COUNTIFS({rng("B")},B{r},{rng("V")},"Held numbering mismatch"))'
            return f'=SUMIFS({rng("AB")},{rng("B")},B{r})'
        def cachedval(g,j):
            eligible=[x for x in rows if x[1]==g and x[21] in states]
            return 3*len(eligible) if j==0 else sum(x[27] for x in eligible)
        a[10]=['Expected entry numbers','Matched entry numbers'];a[11]=groupval;a[12]=cachedval
        kwargs['chart_title']='Expected vs matched entry numbers'
        return oldmake(*a,**kwargs)
    globals()['make']=wrap
    try:return run()
    finally:globals()['make']=oldmake
def crossing():
    f='Record ID|Puzzle alias|Revision|Case alias|Requirement|Across text|Across row|Across column|Across evidence|Down text|Down row|Down column|Down evidence'.split('|')
    def row(i,g,p,a,ar,ac,d,dr,dc,st,m=1,calc=('',)*6):
        return(i,g,'V1',p,'Required',a,ar,ac,'EA'+p,d,dr,dc,'ED'+p,st,m,*calc)
    rows=[row('R1','Puzzle A','C1','CAT',2,1,'ART',1,2,'Held letter mismatch',calc=(1,1,2,2,'A','R')),row('R2','Puzzle A','C2','CAT',2,1,'BAT',1,2,'Intersection matched',calc=(1,1,2,2,'A','A')),row('R3','Puzzle B','C3','DOG',1,1,'GO',3,3,'Held no intersection',calc=(0,1,'','','','')),row('','Puzzle B','C4','CAT',2,1,'BAT',1,2,'Held missing record ID'),row('R5','Puzzle C','C5','Cat',2,1,'BAT',1,2,'Held invalid word/origin'),row('R6','Puzzle C','C6','CAT',2,9,'BAT',1,10,'Held outside grid'),row('R7','Puzzle C','C7','DOG',2,1,'GO',1,3,'Held letter mismatch',calc=(1,1,3,2,'G','O'))]
    def yes(r):return allx(f'L{r}>=H{r}',f'L{r}<H{r}+LEN(F{r})',f'G{r}>=K{r}',f'G{r}<K{r}+LEN(J{r})')
    def aoff(r):return f'L{r}-H{r}+1'
    def doff(r):return f'G{r}-K{r}+1'
    def ck(r):
        F,G,H,I,J,K,L,M=[f'{x}{r}' for x in 'FGHIJKLM']
        return [(anyx(neg(asciiword(F,2,8)),neg(asciiword(J,2,8)),*(neg(positiveint(c,'10')) for c in [G,H,K,L]),missing(I,M)),'Held invalid word/origin'),(anyx(H+'+LEN('+F+')-1>10',K+'+LEN('+J+')-1>10'),'Held outside grid'),(anyx(refs_unique(I,['I','M'])+'>1',refs_unique(M,['I','M'])+'>1'),'Held repeated evidence'),(neg(yes(r)),'Held no intersection'),(neg(exact(f'MID({F},{aoff(r)},1)',f'MID({J},{doff(r)},1)')),'Held letter mismatch')]
    states=['Intersection matched','Held letter mismatch','Held no intersection'];on=lambda r,x:f'IF({valid_choice(f"N{r}",states)},{x},"")'
    hit=lambda r,x:on(r,f'IF({yes(r)},{x},"")')
    def run():return simple('puzzle-crossword-intersection-letter-audit','Crossword Intersection Letter Audit',f,rows,'BCD','E',ck,states,['Puzzle A','Puzzle B','Puzzle C'],{4:options(['Required','Optional']),5:{'validate':'length','criteria':'between','minimum':2,'maximum':8},9:{'validate':'length','criteria':'between','minimum':2,'maximum':8},6:integer(10),7:integer(10),10:integer(10),11:integer(10)},{6:'i',7:'i',10:'i',11:'i'},['Independent across/down uppercase A–Z text 2–8 characters, origin row/column 1–10; across advances columns and down advances rows. Both endpoints must be inside fictional 10×10 grid. Require true crossing and compare exact characters at offsets.','Offsets are 1-based; noncrossing has no letters/offsets. No clue generation, full puzzle validation or solution.'],[('Actual crossing count',lambda r:on(r,f'IF({yes(r)},1,0)'),'i'),('Comparable expected crossing count',lambda r:on(r,'1'),'i'),('Across offset',lambda r:hit(r,aoff(r)),'i'),('Down offset',lambda r:hit(r,doff(r)),'i'),('Across crossing letter',lambda r:hit(r,f'MID(F{r},{aoff(r)},1)'),'t'),('Down crossing letter',lambda r:hit(r,f'MID(J{r},{doff(r)},1)'),'t')])
    return derived(run,['Actual crossings','Expected crossing'],[15,16])

def wordsearch():
    f='Record ID|Puzzle alias|Revision|Case alias|Requirement|Grid row 1|Grid row 2|Grid row 3|Grid row 4|Target word|Claim start row|Claim start column|Claim direction|Grid evidence|Claim evidence|Input review|Known required marker'.split('|')
    dirs={'N':(-1,0),'NE':(-1,1),'E':(0,1),'SE':(1,1),'S':(1,0),'SW':(1,-1),'W':(0,-1),'NW':(-1,-1)}
    paths=[(r,c,d,dr,dc) for r in range(1,5) for c in range(1,5) for d,(dr,dc) in dirs.items() if 1<=r+2*dr<=4 and 1<=c+2*dc<=4]
    assert len(paths)==48
    f += [f'Path {r},{c} {d}' for r,c,d,_,_ in paths]+['Actual exact occurrence count','Claimed path match count','Expected unique count','Final review']
    def row(i,g,p,grid,word,r,c,d,gate='Input valid',mark=1):
        flags=[int(''.join(grid[a-1+k*dr][b-1+k*dc] for k in range(3))==word) for a,b,di,dr,dc in paths] if gate=='Input valid' else ['']*48
        n=sum(flags) if gate=='Input valid' else '';claim=sum(v for v,(a,b,di,_,_) in zip(flags,paths) if (a,b,di)==(r,c,d)) if gate=='Input valid' else ''
        status=('Occurrence matched' if n==1 and claim==1 else 'Held occurrence count/key') if gate=='Input valid' else gate
        return(i,g,'V1',p,'Required',*grid,word,r,c,d,'G'+p,'C'+p,gate,mark,*flags,n,claim,1 if gate=='Input valid' else '',status)
    rows=[row('R1','Puzzle A','C1',['CATX','XXXX','XXXX','XXXX'],'CAT',1,1,'E'),row('R2','Puzzle A','C2',['CATX','XXXX','CATX','XXXX'],'CAT',1,1,'E'),row('R3','Puzzle B','C3',['CATX','XXXX','XXXX','XXXX'],'CAT',1,1,'S'),row('R4','Puzzle B','C4',['XXXX']*4,'CAT',1,1,'E'),row('','Puzzle B','C5',['CATX','XXXX','XXXX','XXXX'],'CAT',1,1,'E','Held missing record ID'),row('R6','Puzzle C','C6',['CaTX','XXXX','XXXX','XXXX'],'CAT',1,1,'E','Held invalid grid/target'),row('R7','Puzzle C','C7',['TXXX','AXXX','CXXX','XXXX'],'CAT',3,1,'N'),row('R8','Puzzle C','C8',['AAAA']*4,'AAA',1,1,'E','Held invalid grid/target')]
    def gate(r):
        A,B,C,D,E,F,G,H,I,J,K,L,M,N,O=[f'{x}{r}' for x in 'ABCDEFGHIJKLMNO']
        return ladder([(countid('A',A)+'>1','Held duplicate record ID'),(missing(B,C,D,N,O),'Held missing scope/evidence'),(neg(valid_choice(E,['Required','Optional'])),'Held unclassified role'),(group_count(keys(r,'BCD'))+'>1','Held duplicate puzzle key'),(anyx(*(neg(asciiword(x,4,4)) for x in [F,G,H,I]),neg(asciiword(J,3,3)),exact(f'LEFT({J},1)',f'RIGHT({J},1)')),'Held invalid grid/target'),(anyx(neg(positiveint(K,'4')),neg(positiveint(L,'4')),neg(valid_choice(M,list(dirs)))),'Held invalid claim'),(anyx(refs_unique(N,['N','O'])+'>1',refs_unique(O,['N','O'])+'>1'),'Held repeated evidence')],'Input valid')
    def flag(r,path):
        a,b,d,dr,dc=path
        word='&'.join(f'MID({col(5+a-1+k*dr)}{r},{b+k*dc},1)' for k in range(3))
        return f'IF(P{r}="Input valid",IF(EXACT({word},J{r}),1,0),"")'
    fs={15:(review_guard(gate,'O'),cached(15)),16:(checked_guard(lambda r:marker(r,'BCD','E'),'P'),cached(16))}
    for j,path in enumerate(paths):fs[17+j]=(checked_guard(lambda r,p=path:flag(r,p),'P'),cached(17+j))
    fs[65]=(checked_guard(lambda r:f'IF(P{r}="Input valid",SUM(R{r}:BM{r}),"")','P'),cached(65))
    fs[66]=(checked_guard(lambda r:f'IF(P{r}="Input valid",'+ '+'.join(f'IF(AND(K{r}={a},L{r}={b},M{r}="{d}"),{col(17+j)}{r},0)' for j,(a,b,d,_,_) in enumerate(paths))+',"")','P'),cached(66))
    fs[67]=(checked_guard(lambda r:f'IF(P{r}="Input valid",1,"")','P'),cached(67))
    fs[68]=(checked_guard(lambda r:f'IF(P{r}<>"Input valid",P{r},IF(AND(BN{r}=1,BO{r}=1),"Occurrence matched","Held occurrence count/key"))','P'),cached(68))
    groups=['Puzzle A','Puzzle B','Puzzle C']
    k=[metric('Known required grid cases',f'=SUM({rng("Q")})',8,'i'),metric('Matched unique occurrence cases','='+row_count('BQ','Occurrence matched'),2,'i'),metric('Held cases','='+held_count('BQ'),6,'i'),metric('Exact path occurrences',f'=SUM({rng("BN")})',5,'i'),metric('Claimed path matching count',f'=SUM({rng("BO")})',3,'i')]
    def gs(r,j):return f'=IF(COUNTIFS({rng("B")},B{r},{rng("P")},"Input valid")=0,"",SUMIFS({rng(["BN","BP"][j])},{rng("B")},B{r}))'
    def gv(g,j):return sum(x[[65,67][j]] for x in rows if x[1]==g and x[15]=='Input valid')
    return make('Word Search Exact Occurrence Audit','puzzle-wordsearch-exact-occurrence-audit','Bounded 4×4 exact uppercase grid, enumerate all directed 3-cell paths.',f,rows,fs,{4:options(['Required','Optional']),**{j:{'validate':'length','criteria':'==','value':4} for j in range(5,9)},9:{'validate':'length','criteria':'==','value':3},10:integer(4),11:integer(4),12:options(list(dirs))},{10:'i',11:'i',16:'i',**{j:'i' for j in range(17,68)}},k,groups,['Exact occurrences','Expected unique occurrences'],gs,gv,['Exactly four uppercase A–Z row strings of length four; target three uppercase letters first != last. Claimed 1-based start and compass direction. Independent grid and claim evidence aliases.','All 48 in-bounds three-cell directed paths calculated individually (horizontal/vertical/diagonals). Compare exact text; hold unless exactly one match and claimed path matches. No actual published puzzle or solution generation.'],chart_title='Actual exact paths vs expected unique count')
def scramble():
    f='Record ID|Puzzle alias|Revision|Case alias|Requirement|Source uppercase text|Candidate uppercase text|Source evidence|Candidate evidence|Input review|Known required marker'.split('|')+[f'Candidate minus source {c}' for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ']+['Mismatched letter types','Source letters','Candidate letters','Shared letter multiplicity','Final review']
    letters='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    def row(i,g,p,a,b,gate='Input valid',mark=1):
        dif=[b.count(c)-a.count(c) for c in letters] if gate=='Input valid' else ['']*26
        mismatch=sum(x!=0 for x in dif) if gate=='Input valid' else ''
        common=sum(min(a.count(c),b.count(c)) for c in letters) if gate=='Input valid' else ''
        status=('Scramble matched' if mismatch==0 and a!=b else 'Held same order' if mismatch==0 else 'Held multiplicity mismatch') if gate=='Input valid' else gate
        return(i,g,'V1',p,'Required',a,b,'S'+p,'C'+p,gate,mark,*dif,*([mismatch,len(a),len(b),common] if gate=='Input valid' else ['']*4),status)
    rows=[row('R1','Puzzle A','C1','AABC','ABBC'),row('R2','Puzzle A','C2','AABC','BACA'),row('R3','Puzzle B','C3','CAT','CAT'),row('R4','Puzzle B','C4','LETTER','TRELTE'),row('','Puzzle B','C5','AABC','BACA','Held missing record ID'),row('R6','Puzzle C','C6','AbC','BCA','Held invalid uppercase text'),row('R7','Puzzle C','C7','CAT','CATS'),row('R8','Puzzle C','C8','ABC','CBA')]
    def gate(r):
        A,B,C,D,E,F,G,H,I=[f'{x}{r}' for x in 'ABCDEFGHI']
        return ladder([(countid('A',A)+'>1','Held duplicate record ID'),(missing(B,C,D,H,I),'Held missing key/evidence'),(neg(valid_choice(E,['Required','Optional'])),'Held unclassified role'),(group_count(keys(r,'BCD'))+'>1','Held duplicate puzzle key'),(anyx(neg(asciiword(F,3,8)),neg(asciiword(G,3,8))),'Held invalid uppercase text'),(anyx(refs_unique(H,['H','I'])+'>1',refs_unique(I,['H','I'])+'>1'),'Held repeated evidence')],'Input valid')
    count=lambda x,c:f'LEN({x})-LEN(SUBSTITUTE({x},"{c}",""))'
    def on(r,x):return f'IF(J{r}="Input valid",{x},"")'
    fs={9:(review_guard(gate,'I'),cached(9)),10:(checked_guard(lambda r:marker(r,'BCD','E'),'J'),cached(10))}
    for j,c in enumerate(letters):fs[11+j]=(checked_guard(lambda r,c=c:on(r,f'({count(f"G{r}",c)})-({count(f"F{r}",c)})'),'J'),cached(11+j))
    fs[37]=(checked_guard(lambda r:on(r,f'COUNTIF(L{r}:AK{r},">0")+COUNTIF(L{r}:AK{r},"<0")'),'J'),cached(37))
    fs[38]=(checked_guard(lambda r:on(r,f'LEN(F{r})'),'J'),cached(38));fs[39]=(checked_guard(lambda r:on(r,f'LEN(G{r})'),'J'),cached(39))
    fs[40]=(checked_guard(lambda r:on(r,'+'.join(f'MIN({count(f"F{r}",c)},{count(f"G{r}",c)})' for c in letters)),'J'),cached(40))
    fs[41]=(checked_guard(lambda r:f'IF(J{r}<>"Input valid",J{r},IF(AL{r}>0,"Held multiplicity mismatch",IF(EXACT(F{r},G{r}),"Held same order","Scramble matched")))','J'),cached(41))
    groups=['Puzzle A','Puzzle B','Puzzle C']
    k=[metric('Known required scramble cases',f'=SUM({rng("K")})',8,'i'),metric('Matched scrambles','='+row_count('AP','Scramble matched'),3,'i'),metric('Held cases','='+held_count('AP'),5,'i'),metric('Mismatched letter types',f'=SUM({rng("AL")})',3,'i')]
    def gs(r,j):return f'=SUMIFS({rng(["AM","AN","AO"][j])},{rng("B")},B{r})'
    return make('Scramble Letter Multiplicity Audit','puzzle-scramble-letter-multiplicity-audit','Compare exact A–Z letter multiplicity, not merely unique letter sets.',f,rows,fs,{4:options(['Required','Optional']),5:{'validate':'length','criteria':'between','minimum':3,'maximum':8},6:{'validate':'length','criteria':'between','minimum':3,'maximum':8}},{10:'i',**{j:'i' for j in range(11,41)}},k,groups,['Source letters','Candidate letters','Shared multiplicity'],gs,lambda g,j:sum(x[38+j] or 0 for x in rows if x[1]==g),['Two supplied uppercase A–Z strings, each 3–8 characters. Exact histogram difference candidate minus source for all 26 letters, shared multiplicity, mismatch types. Candidate must differ in order; same multiset required.','No external dictionaries, protected puzzle content, generation or solving.'],chart_title='Letter quantities and shared multiplicity')

def bingo():
    f=['Record ID','Puzzle alias','Revision','Pair alias','Requirement','Overlap cap','Card A evidence','Card B evidence']+[f'Card A token {j}' for j in range(1,9)]+[f'Card B token {j}' for j in range(1,9)]
    def row(i,g,p,cap,a,b,st,m=1,calc=('',)*4):return(i,g,'V1',p,'Required',cap,'A'+p,'B'+p,*a,*b,st,m,*calc)
    a=list('ABCDEFGH');b=list('ABCDEFIJ')
    rows=[row('R1','Puzzle A','C1',5,a,b,'Held overlap exceeds cap',calc=(6,5,1,2)),row('R2','Puzzle A','C2',6,a,b,'Overlap within cap',calc=(6,6,0,2)),row('R3','Puzzle B','C3',0,a,list('IJKLMNOP'),'Overlap within cap',calc=(0,0,0,8)),row('','Puzzle B','C4',6,a,b,'Held missing record ID'),row('R5','Puzzle C','C5',6,a,['A','A','C','D','E','F','I','J'],'Held duplicate card token'),row('R6','Puzzle C','C6',6,a,['FREE','B','C','D','E','F','I','J'],'Held invalid token'),row('R7','Puzzle C','C7',8,a,a,'Overlap within cap',calc=(8,8,0,0))]
    A=[col(j) for j in range(8,16)];B=[col(j) for j in range(16,24)]
    def overlap(r):return '+'.join(f'COUNTIF(Q{r}:X{r},{x}{r})' for x in A)
    def ck(r):
        combined='&'.join(f'{x}{r}' for x in A+B)
        clean='('+combined+')'
        for letter in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
            clean=f'SUBSTITUTE({clean},"{letter}","")'
        invalid=anyx(f'LEN({clean})>0',*(anyx(neg(f'ISTEXT({x}{r})'),f'LEN({x}{r})<1',f'LEN({x}{r})>8',exact(f'{x}{r}',q('FREE'))) for x in A+B))
        duplicate=anyx(*(f'COUNTIF({seq[0]}{r}:{seq[-1]}{r},{x}{r})>1' for seq in [A,B] for x in seq))
        return [(anyx(neg(nonnegative(f'F{r}','8')),missing(f'G{r}',f'H{r}')),'Held invalid cap/evidence'),(anyx(refs_unique(f'G{r}',['G','H'])+'>1',refs_unique(f'H{r}',['G','H'])+'>1'),'Held repeated evidence'),(invalid,'Held invalid token'),(duplicate,'Held duplicate card token'),(overlap(r)+f'>F{r}','Held overlap exceeds cap')]
    states=['Overlap within cap','Held overlap exceeds cap'];on=lambda r,x:f'IF({valid_choice(f"Y{r}",states)},{x},"")'
    def run():return simple('puzzle-bingo-pair-overlap-budget','Bingo Pair Overlap Budget',f,rows,'BCD','E',ck,states,['Puzzle A','Puzzle B','Puzzle C'],{4:options(['Required','Optional']),5:integer(8),**{j:{'validate':'length','criteria':'between','minimum':1,'maximum':8} for j in range(8,24)}},{5:'i'},['Two fictional 3×3 educational card records with eight distinct supplied uppercase A–Z token aliases each (1–8 letters); implicit free center excluded, literal FREE token forbidden. Explicit overlap cap 0–8. Distinct evidence per card.','Compare shared token count with explicit cap; no wagers, gambling devices, prize, real card system or recommendation.'],[('Shared tokens',lambda r:on(r,overlap(r)),'i'),('Allowed overlap cap',lambda r:on(r,f'F{r}'),'i'),('Excess overlap',lambda r:on(r,f'MAX(0,({overlap(r)})-F{r})'),'i'),('Unique tokens per card',lambda r:on(r,f'8-({overlap(r)})'),'i')])
    return derived(run,['Actual overlap','Declared cap'],[26,27])
def sudoku():
    f='Record ID|Puzzle alias|Revision|Case alias|Requirement|Clue row 1|Clue row 2|Clue row 3|Clue row 4|Key row 1|Key row 2|Key row 3|Key row 4|Clue evidence|Key evidence'.split('|')
    def row(i,g,p,clues,sol,st,m=1,calc=('',)*6):
        return(i,g,'V1',p,'Required',*clues,*sol,'C'+p,'K'+p,st,m,*calc)
    good=['1234','3412','2143','4321'];latin=['1234','2341','3412','4123'];cl=['1004','0400','2000','0001'];lc=['1004','0001','3000','0003']
    rows=[row('R1','Puzzle A','C1',lc,latin,'Held key structure mismatch',calc=(4,4,0,5,0,5)),row('R2','Puzzle A','C2',cl,good,'Key consistent',calc=(4,4,4,5,0,5)),row('R3','Puzzle B','C3',['2004','0400','2000','0001'],good,'Held clue mismatch',calc=(4,4,4,5,1,4)),row('','Puzzle B','C4',cl,good,'Held missing record ID'),row('R5','Puzzle C','C5',['1005','0400','2000','0001'],good,'Held invalid clue/key text'),row('R6','Puzzle C','C6',['0000']*4,['1234','3412','2143','4312'],'Held key structure mismatch',calc=(4,2,4,0,0,0)),row('R7','Puzzle C','C7',['0000']*4,good,'Key consistent',calc=(4,4,4,0,0,0))]
    def good4(x):return allx(*(f'ISNUMBER(FIND("{v}",{x}))' for v in '1234'))
    def rowsgood(r):return '+'.join(f'IF({good4(f"{c}{r}")},1,0)' for c in 'JKLM')
    def colgood(r):return '+'.join(f'IF({good4("("+ "&".join(f"MID({c}{r},{j},1)" for c in "JKLM")+")")},1,0)' for j in range(1,5))
    def boxgood(r):return '+'.join(f'IF({good4("("+ "&".join(f"MID({c}{r},{j},2)" for c in pair)+")")},1,0)' for pair in ['JK','LM'] for j in [1,3])
    def clues_count(r):return '+'.join(f'4-(LEN({c}{r})-LEN(SUBSTITUTE({c}{r},"0","")))' for c in 'FGHI')
    def mismatch(r):return '+'.join(f'IF(AND(MID({c}{r},{j},1)<>"0",NOT(EXACT(MID({c}{r},{j},1),MID({d}{r},{j},1)))),1,0)' for c,d in zip('FGHI','JKLM') for j in range(1,5))
    def ck(r):
        return [(anyx(missing(f'N{r}',f'O{r}'),*(neg(asciiword(f'{c}{r}',4,4,'01234')) for c in 'FGHI'),*(neg(asciiword(f'{c}{r}',4,4,'1234')) for c in 'JKLM')),'Held invalid clue/key text'),(anyx(refs_unique(f'N{r}',['N','O'])+'>1',refs_unique(f'O{r}',['N','O'])+'>1'),'Held repeated evidence'),(anyx(rowsgood(r)+'<>4',colgood(r)+'<>4',boxgood(r)+'<>4'),'Held key structure mismatch'),(mismatch(r)+'>0','Held clue mismatch')]
    states=['Key consistent','Held key structure mismatch','Held clue mismatch'];on=lambda r,x:f'IF({valid_choice(f"P{r}",states)},{x},"")'
    def run():return simple('puzzle-mini-sudoku-key-consistency-audit','Mini Sudoku Key Consistency Audit',f,rows,'BCD','E',ck,states,['Puzzle A','Puzzle B','Puzzle C'],{4:options(['Required','Optional'])},{},['Four clue row strings of exact four characters from 0–4 (0 blank), four supplied key row strings from 1–4. Keep text input. Distinct clue/key evidence. Test each row, column and 2×2 box has exactly one of each digit 1–4; nonzero clues must match key.','Report number of structurally passing rows/columns/boxes and clue agreement. No solving, uniqueness proof, difficulty claim or external puzzle content.'],[('Passing rows',lambda r:on(r,rowsgood(r)),'i'),('Passing columns',lambda r:on(r,colgood(r)),'i'),('Passing 2×2 boxes',lambda r:on(r,boxgood(r)),'i'),('Nonzero clue count',lambda r:on(r,clues_count(r)),'i'),('Clue mismatch count',lambda r:on(r,mismatch(r)),'i'),('Matching clues',lambda r:on(r,f'U{r}-V{r}'),'i')])
    return derived(run,['Passing rows','Passing columns','Passing boxes'],[17,18,19])
FUNCS=[starts,crossing,wordsearch,scramble,bingo,sudoku]
REFS=['https://crosswordlabs.com/about','https://frontporchpuzzlepress.com/puzzle-studio/','https://wordmint.com/word-search-maker','https://puzzlemaker.discoveryeducation.com/','https://www.teacherspayteachers.com/Product/Crossword-Creator-8187008','https://puzzel.org/en/crossword/build']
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
