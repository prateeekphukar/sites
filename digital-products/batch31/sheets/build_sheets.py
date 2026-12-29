#!/usr/bin/env python3
"""Six original counted embroidery planning arithmetic workbook templates by Peedeefff; requires XlsxWriter."""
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
            for word in (('Graph complete','Guide reachable','Edge valid') if slug=='digital-package-start-node-reachability-audit' else ('Fit arithmetic matched','Deficit arithmetic recorded','Bundle capacity recorded','Full union matched','Center matched','Capacity arithmetic matched','Input valid')):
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



def on(r,status,states,x):return f'IF({valid_choice(f"{status}{r}",states)},{x},"")'
def ceildiv(a,b):return f'QUOTIENT(({a})+({b})-1,{b})'
def fabric():
    f='Record ID|Scenario group|Revision|Fit alias|Requirement|Width stitches|Height stitches|Threads per inch|Over threads|Left margin mm|Right margin mm|Top margin mm|Bottom margin mm|Piece width mm|Piece height mm|Record evidence'.split('|')
    def row(i,g,p,w,h,c,o,l,rr,t,b,pw,ph,st,m=1,calc=('',)*8):
        return(i,g,'V1',p,'Required',w,h,c,o,l,rr,t,b,pw,ph,'E'+p,st,m,*calc,*([('YES' if calc[6]>=0 else 'NO'),('YES' if calc[7]>=0 else 'NO')] if calc[6]!='' else ['','']))
    rows=[row('R1','Group A','F1',100,60,28,2,20,30,10,30,232,149,'Fit arithmetic matched',calc=(182,109,232,149,232,149,0,0)),row('R2','Group A','F2',100,60,28,2,20,30,10,30,231,150,'Held axis deficit',calc=(182,109,232,149,231,150,-1,1)),row('R3','Group B','F3',10,10,10,1,0,0,0,0,26,26,'Fit arithmetic matched',calc=(26,26,26,26,26,26,0,0)),row('R4','Group B','F4',10,10,10,1,0,0,0,0,30,25,'Held axis deficit',calc=(26,26,26,26,30,25,4,-1)),row('','Group B','F5',100,60,28,2,20,30,10,30,232,149,'Held missing record ID'),row('R6','Group C','F6',100,60,0,2,20,30,10,30,232,149,'Held invalid dimensions'),row('R7','Group C','F7',100,60,28,3,20,30,10,30,232,149,'Held invalid dimensions'),row('R8','Group C','F8',1,1,100,1,0,0,0,0,1,1,'Fit arithmetic matched',calc=(1,1,1,1,1,1,0,0))]
    bw=lambda r:ceildiv(f'F{r}*I{r}*254',f'H{r}*10');bh=lambda r:ceildiv(f'G{r}*I{r}*254',f'H{r}*10')
    rw=lambda r:f'{bw(r)}+J{r}+K{r}';rh=lambda r:f'{bh(r)}+L{r}+M{r}'
    def ck(r):
        F,G,H,I,J,K,L,M,N,O,P=[f'{x}{r}' for x in 'FGHIJKLMNOP']
        return [(anyx(neg(positiveint(F,'1000')),neg(positiveint(G,'1000')),neg(positiveint(H,'100')),neg(positiveint(I,'2')),*(neg(nonnegative(x,'1000')) for x in [J,K,L,M]),neg(positiveint(N,'10000')),neg(positiveint(O,'10000')),blank(P)),'Held invalid dimensions'),(countid('P',P)+'>1','Held repeated evidence'),(anyx(N+'<'+rw(r),O+'<'+rh(r)),'Held axis deficit')]
    states=['Fit arithmetic matched','Held axis deficit'];v=lambda r,x:on(r,'Q',states,x)
    def run():return simple('stitch-fabric-count-asymmetric-margin-fit','Stitch Fabric Count Asymmetric Margin Fit',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:integer(1000),6:integer(1000),7:integer(100),8:integer(2),**{j:integer(1000) for j in range(9,13)},13:integer(10000),14:integer(10000)},{**{j:'i' for j in range(5,15)}},['Fictional arithmetic: integer stitch width/height, supplied threads per inch and over 1 or 2; ceil base mm using exact stitches × over × 254 / (count × 10), then add separately supplied left/right/top/bottom integer mm. Independently supplied piece W/H; compare each axis.','Negative slack on either axis held even if other surplus. No fabric cutting, material/fit advice, pattern or purchase.'],[('Ceil base width mm',lambda r:v(r,bw(r)),'i'),('Ceil base height mm',lambda r:v(r,bh(r)),'i'),('Required width mm',lambda r:v(r,rw(r)),'i'),('Required height mm',lambda r:v(r,rh(r)),'i'),('Comparable piece width mm',lambda r:v(r,f'N{r}'),'i'),('Comparable piece height mm',lambda r:v(r,f'O{r}'),'i'),('Signed width slack mm',lambda r:v(r,f'N{r}-({rw(r)})'),'a'),('Signed height slack mm',lambda r:v(r,f'O{r}-({rh(r)})'),'a'),('Width fits flag',lambda r:v(r,f'IF(N{r}>={rw(r)},"YES","NO")'),'t'),('Height fits flag',lambda r:v(r,f'IF(O{r}>={rh(r)},"YES","NO")'),'t')])
    return derived(run,['Required width mm','Piece width mm','Required height mm','Piece height mm'],[20,22,21,23])
def deficits():
    f='Record ID|Scenario group|Revision|Calculation alias|Requirement|Project 1 alias|Project 2 alias|Color 1 alias|Project 1 color 1 mm|Project 2 color 1 mm|Color 1 unreserved stock mm|Color 1 pack capacity mm|Color 2 alias|Project 1 color 2 mm|Project 2 color 2 mm|Color 2 unreserved stock mm|Color 2 pack capacity mm|Record evidence'.split('|')
    def row(i,g,p,a,b,s,c,d,e,t,k,st,m=1,proj2='Project B',color2='Color B',calc=('',)*8):
        return(i,g,'V1',p,'Required','Project A',proj2,'Color A',a,b,s,c,color2,d,e,t,k,'E'+p,st,m,*calc)
    rows=[row('R1','Group A','D1',60,60,100,100,70,30,80,100,'Deficit arithmetic recorded',calc=(120,100,20,20,1,1,2,1)),row('R2','Group A','D2',60,60,120,100,70,30,100,100,'Deficit arithmetic recorded',calc=(120,100,0,0,0,0,0,0)),row('R3','Group B','D3',80,80,10,100,10,0,20,50,'Deficit arithmetic recorded',calc=(160,10,150,0,2,0,2,'')),row('','Group B','D4',60,60,100,100,70,30,80,100,'Held missing record ID'),row('R5','Group B','D5',60,60,100,0,70,30,80,100,'Held invalid length/capacity'),row('R6','Group C','D6',60,60,100,100,70,30,80,100,'Held repeated project/color',color2='Color A'),row('R7','Group C','D7',60,60,'',100,70,30,80,100,'Held invalid length/capacity'),row('R8','Group C','D8',0,0,0,100,0,0,0,100,'Deficit arithmetic recorded',calc=(0,0,0,0,0,0,0,0))]
    d1=lambda r:f'MAX(0,I{r}+J{r}-K{r})';d2=lambda r:f'MAX(0,N{r}+O{r}-P{r})'
    def ck(r):
        F,G,H,I,J,K,L,M,N,O,P,Q,R=[f'{x}{r}' for x in 'FGHIJKLMNOPQR']
        return [(missing(F,G,H,M,R),'Held missing aliases/evidence'),(anyx(exact(F,G),exact(H,M)),'Held repeated project/color'),(anyx(*(neg(nonnegative(x,'1000000')) for x in [I,J,K,N,O,P]),neg(positiveint(L,'1000000')),neg(positiveint(Q,'1000000'))),'Held invalid length/capacity'),(countid('R',R)+'>1','Held repeated evidence')]
    v=lambda r,x:on(r,'S',['Deficit arithmetic recorded'],x)
    def run():return simple('stitch-two-project-color-deficit-rounding','Stitch Two Project Color Deficit Rounding',f,rows,'BCD','E',ck,['Deficit arithmetic recorded'],['Group A','Group B','Group C'],{4:options(['Required','Optional']),**{j:integer(1000000) for j in [8,9,10,11,13,14,15,16]}},{**{j:'i' for j in [8,9,10,11,13,14,15,16]}},['Exactly two distinct fictional projects and two distinct color aliases. Nonnegative integer requirements and one unreserved stock amount per color. Aggregate project requirements by color, subtract stock once and clamp deficit at zero, ceil deficit / positive capacity within each color, then sum.','Equal-cap pooled arithmetic only a diagnostic lower bound; unequal capacities blank, never interchangeable color or purchasing/cutting advice.'],[('Color 1 aggregate required mm',lambda r:v(r,f'I{r}+J{r}'),'i'),('Color 2 aggregate required mm',lambda r:v(r,f'N{r}+O{r}'),'i'),('Color 1 deficit mm',lambda r:v(r,d1(r)),'i'),('Color 2 deficit mm',lambda r:v(r,d2(r)),'i'),('Color 1 capacity units',lambda r:v(r,ceildiv(d1(r),f'L{r}')),'i'),('Color 2 capacity units',lambda r:v(r,ceildiv(d2(r),f'Q{r}')),'i'),('Total separate units',lambda r:v(r,f'Y{r}+Z{r}'),'i'),('Equal-cap pooled lower bound units',lambda r:v(r,f'IF(L{r}=Q{r},{ceildiv(d1(r)+"+"+d2(r),f"L{r}")},"")'),'i')])
    return derived(run,['Color 1 deficit mm','Color 2 deficit mm'],[22,23])
def remnants():
    f='Record ID|Scenario group|Revision|Compatible color/lot group alias|Requirement|Compatibility affirmation|Continuous strand length mm|Strands per bundle|Requested bundles|Remnant 1 alias|Remnant 1 length mm|Remnant 1 evidence|Remnant 2 alias|Remnant 2 length mm|Remnant 2 evidence|Remnant 3 alias|Remnant 3 length mm|Remnant 3 evidence'.split('|')
    def row(i,g,p,a,b,c,length,bundle,need,st,m=1,compat='YES',calc=('',)*10):
        return(i,g,'V1',p,'Required',compat,length,bundle,need,p+'A',a,'E'+p+'A',p+'B',b,'E'+p+'B',p+'C',c,'E'+p+'C',st,m,*calc)
    rows=[row('R1','Group A','S1',40,40,40,60,2,1,'Held bundle shortfall',calc=(0,0,0,0,0,1,40,40,40,1)),row('R2','Group A','S2',120,0,0,60,2,1,'Bundle capacity recorded',calc=(2,0,0,2,1,1,0,0,0,0)),row('R3','Group B','S3',61,61,61,60,2,2,'Held bundle shortfall',calc=(1,1,1,3,1,1,1,1,1,1)),row('','Group B','S4',120,0,0,60,2,1,'Held missing record ID'),row('R5','Group B','S5',40,40,40,0,2,1,'Held invalid lengths/request'),row('R6','Group C','S6',120,0,0,60,2,1,'Held incompatible inventory',compat='NO'),row('R7','Group C','S7','',0,0,60,2,1,'Held invalid lengths/request'),row('R8','Group C','S8',0,0,0,60,2,0,'Bundle capacity recorded',calc=(0,0,0,0,0,0,0,0,0,0))]
    def strands(r,c):return f'QUOTIENT({c}{r},G{r})'
    sumstr=lambda r:'+'.join(strands(r,c) for c in 'KNQ')
    capacity=lambda r:f'QUOTIENT(({sumstr(r)}),H{r})'
    def ck(r):
        F,G,H,I,J,K,L,M,N,O,P,Q,R=[f'{x}{r}' for x in 'FGHIJKLMNOPQR']
        return [(neg(exact(F,q('YES'))),'Held incompatible inventory'),(anyx(neg(positiveint(G,'1000000')),neg(positiveint(H,'6')),neg(nonnegative(I,'1000000')),*(neg(nonnegative(x,'1000000')) for x in [K,N,Q]),missing(J,L,M,O,P,R)),'Held invalid lengths/request'),(anyx(*(refs_unique(x,cols)+'>1' for x,cols in [(J,['J','M','P']),(M,['J','M','P']),(P,['J','M','P']),(L,['L','O','R']),(O,['L','O','R']),(R,['L','O','R'])])),'Held repeated remnant/evidence'),(capacity(r)+'<'+I,'Held bundle shortfall')]
    states=['Bundle capacity recorded','Held bundle shortfall'];v=lambda r,x:on(r,'S',states,x)
    def run():return simple('stitch-continuous-strand-remnant-bundle-capacity','Stitch Continuous Strand Remnant Bundle Capacity',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),5:options(['YES','NO','Unknown']),6:integer(1000000),7:integer(6),8:integer(1000000),10:integer(1000000),13:integer(1000000),16:integer(1000000)},{6:'i',7:'i',8:'i',10:'i',13:'i',16:'i'},['Exactly three distinct fictional compatible individual remnants, each integer length mm and distinct evidence. The declared synthetic color/lot group alias applies to all three; explicit compatibility YES. Floor each remnant / positive continuous strand length separately; sum continuous strands and floor by bundle size 1–6. Compare explicit request.','Pooled capacity ignores continuity and is diagnostic only. Residual length per remnant and bundle shortfall; no actual cutting, strand joining, materials or purchase advice.'],[(f'Remnant {j+1} whole strands',lambda r,c=c:v(r,strands(r,c)),'i') for j,c in enumerate('KNQ')]+[('Total whole strands',lambda r:v(r,sumstr(r)),'i'),('Continuous bundle capacity',lambda r:v(r,capacity(r)),'i'),('Pooled hypothetical bundle capacity',lambda r:v(r,f'QUOTIENT(K{r}+N{r}+Q{r},G{r}*H{r})'),'i')]+[(f'Remnant {j+1} residual mm',lambda r,c=c:v(r,f'MOD({c}{r},G{r})'),'i') for j,c in enumerate('KNQ')]+[('Requested bundle shortfall',lambda r:v(r,f'MAX(0,I{r}-({capacity(r)}))'),'i')])
    return derived(run,['Continuous bundle capacity','Pooled hypothetical bundles'],[24,25])

def rectangles():
    f='Record ID|Chart group|Revision|Layout alias|Requirement|Chart width cells|Chart height cells|Page 1 alias|Page 1 x start|Page 1 x end|Page 1 y start|Page 1 y end|Page 1 evidence|Page 2 alias|Page 2 x start|Page 2 x end|Page 2 y start|Page 2 y end|Page 2 evidence|Claimed union cells|Claim evidence'.split('|')
    def row(i,g,p,w,h,a,b,claim,st,m=1,calc=('',)*8):
        return(i,g,'V1',p,'Required',w,h,p+'A',*a,'EA'+p,p+'B',*b,'EB'+p,claim,'REP'+p,st,m,*calc)
    rows=[row('R1','Chart A','C1',10,4,(1,6,1,4),(5,10,1,4),40,'Full union matched',calc=(24,24,8,40,40,0,1,1)),row('R2','Chart A','C2',10,4,(1,6,1,4),(5,10,2,4),36,'Held uncovered cells',calc=(24,18,6,36,40,4,1,0)),row('R3','Chart B','C3',10,4,(1,6,1,4),(5,10,1,4),48,'Held claimed union mismatch',calc=(24,24,8,40,40,0,0,1)),row('R4','Chart B','C4',4,4,(1,2,1,4),(3,4,1,4),16,'Full union matched',calc=(8,8,0,16,16,0,1,1)),row('','Chart B','C5',10,4,(1,6,1,4),(5,10,1,4),40,'Held missing record ID'),row('R6','Chart C','C6',10,4,(1,6,1,4),(5,11,1,4),44,'Held invalid rectangle'),row('R7','Chart C','C7',10,4,(1,6,1,4),(5,10,2,4),40,'Held claimed union mismatch',calc=(24,18,6,36,40,4,0,0))]
    a1=lambda r:f'(J{r}-I{r}+1)*(L{r}-K{r}+1)'
    a2=lambda r:f'(P{r}-O{r}+1)*(R{r}-Q{r}+1)'
    ov=lambda r:f'MAX(0,MIN(J{r},P{r})-MAX(I{r},O{r})+1)*MAX(0,MIN(L{r},R{r})-MAX(K{r},Q{r})+1)'
    union=lambda r:f'{a1(r)}+{a2(r)}-({ov(r)})'
    area=lambda r:f'F{r}*G{r}'
    def ck(r):
        F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U=[f'{x}{r}' for x in 'FGHIJKLMNOPQRSTU']
        return [(anyx(neg(positiveint(F,'1000')),neg(positiveint(G,'1000')),missing(H,M,N,S,U),exact(H,N),neg(nonnegative(T,'1000000'))),'Held invalid chart/claim facts'),(anyx(*(neg(positiveint(c,'1000')) for c in [I,J,K,L,O,P,Q,R]),I+'>'+J,K+'>'+L,O+'>'+P,Q+'>'+R,J+'>'+F,P+'>'+F,L+'>'+G,R+'>'+G),'Held invalid rectangle'),(anyx(refs_unique(M,['M','S'])+'>1',refs_unique(S,['M','S'])+'>1',countid('U',U)+'>1'),'Held repeated evidence'),(union(r)+'<>'+T,'Held claimed union mismatch'),(union(r)+'<>'+area(r),'Held uncovered cells')]
    states=['Full union matched','Held claimed union mismatch','Held uncovered cells'];v=lambda r,x:on(r,'V',states,x)
    def run():return simple('stitch-chart-page-rectangular-overlap-union','Stitch Chart Page Rectangular Overlap Union',f,rows,'BCD','E',ck,states,['Chart A','Chart B','Chart C'],{4:options(['Required','Optional']),**{j:integer(1000) for j in [5,6,8,9,10,11,14,15,16,17]},19:integer(1000000)},{**{j:'i' for j in [5,6,8,9,10,11,14,15,16,17,19]}},['Two distinct fictional inclusive integer page rectangles entirely inside supplied chart width/height 1–1000 cells. Separate page evidence, claimed union and claim evidence. Areas, intersection and union = area1 + area2 − intersection; uncovered chart area distinct.','Claimed union match and complete chart coverage independently computed; correct claim may still leave uncovered cells. No actual chart pattern, slicing, printing or placement advice.'],[('Page 1 area cells',lambda r:v(r,a1(r)),'i'),('Page 2 area cells',lambda r:v(r,a2(r)),'i'),('Intersection cells',lambda r:v(r,ov(r)),'i'),('Exact union cells',lambda r:v(r,union(r)),'i'),('Full chart cells',lambda r:v(r,area(r)),'i'),('Uncovered cells',lambda r:v(r,f'{area(r)}-({union(r)})'),'i'),('Claim matches flag',lambda r:v(r,f'IF({union(r)}=T{r},1,0)'),'i'),('Full coverage flag',lambda r:v(r,f'IF({union(r)}={area(r)},1,0)'),'i')])
    return derived(run,['Exact union cells','Full chart cells','Intersection cells'],[26,27,25])
def center():
    f='Record ID|Chart group|Revision|Mark alias|Requirement|Width cells|Height cells|Supplied doubled x coordinate|Supplied doubled y coordinate|Record evidence'.split('|')
    def row(i,g,p,w,h,x,y,st,m=1,calc=('',)*8):
        return(i,g,'V1',p,'Required',w,h,x,y,'E'+p,st,m,*calc)
    rows=[row('R1','Chart A','C1',5,4,5,4,'Center matched',calc=(5,4,'Mid-cell','Boundary',0,0,0,0)),row('R2','Chart A','C2',5,4,4,4,'Held center offset',calc=(5,4,'Mid-cell','Boundary',-1,0,1,0)),row('R3','Chart B','C3',4,5,4,6,'Held center offset',calc=(4,5,'Boundary','Mid-cell',0,1,0,1)),row('R4','Chart B','C4',1,1,1,1,'Center matched',calc=(1,1,'Mid-cell','Mid-cell',0,0,0,0)),row('','Chart B','C5',5,4,5,4,'Held missing record ID'),row('R6','Chart C','C6',5,4,11,4,'Held invalid frame/mark'),row('R7','Chart C','C7',4,4,4,4,'Center matched',calc=(4,4,'Boundary','Boundary',0,0,0,0))]
    def ck(r):
        F,G,H,I,J=[f'{x}{r}' for x in 'FGHIJ']
        return [(anyx(neg(positiveint(F,'1000')),neg(positiveint(G,'1000')),neg(nonnegative(H,'2000')),neg(nonnegative(I,'2000')),H+'>2*'+F,I+'>2*'+G,blank(J)),'Held invalid frame/mark'),(countid('J',J)+'>1','Held repeated evidence'),(anyx(F+'<>'+H,G+'<>'+I),'Held center offset')]
    states=['Center matched','Held center offset'];v=lambda r,x:on(r,'K',states,x)
    def run():return simple('stitch-chart-center-half-cell-parity','Stitch Chart Center Half Cell Parity',f,rows,'BCD','E',ck,states,['Chart A','Chart B','Chart C'],{4:options(['Required','Optional']),5:integer(1000),6:integer(1000),7:integer(2000),8:integer(2000)},{5:'i',6:'i',7:'i',8:'i'},['Fictional chart frame boundary 0..W and 0..H. Supplied doubled x/y coordinate integer 0..2W/2H; exact geometric center in doubled half-cell units is W,H. Odd mid-cell, even boundary (per axis). Signed supplied minus expected doubled offsets; zero exact.','No actual stitches, patterns, material or placement instructions.'],[('Expected doubled x',lambda r:v(r,f'F{r}'),'i'),('Expected doubled y',lambda r:v(r,f'G{r}'),'i'),('Expected x parity',lambda r:v(r,f'IF(MOD(F{r},2)=1,"Mid-cell","Boundary")'),'t'),('Expected y parity',lambda r:v(r,f'IF(MOD(G{r},2)=1,"Mid-cell","Boundary")'),'t'),('Signed doubled x offset',lambda r:v(r,f'H{r}-F{r}'),'a'),('Signed doubled y offset',lambda r:v(r,f'I{r}-G{r}'),'a'),('Absolute doubled x offset',lambda r:v(r,f'ABS(H{r}-F{r})'),'i'),('Absolute doubled y offset',lambda r:v(r,f'ABS(I{r}-G{r})'),'i')])
    return derived(run,['Absolute doubled x offset','Absolute doubled y offset'],[18,19])
def lots():
    f='Record ID|Scenario group|Revision|Capacity alias|Requirement|Expected color alias|Expected unit|Need length mm|Single source required|Lot 1 alias|Lot 1 color|Lot 1 unit|Lot 1 length mm|Lot 1 evidence|Lot 2 alias|Lot 2 color|Lot 2 unit|Lot 2 length mm|Lot 2 evidence'.split('|')
    def row(i,g,p,a,b,need,single,st,m=1,obs='Color A',u='mm',id2=None,calc=('',)*6):
        return(i,g,'V1',p,'Required','Color A','mm',need,single,p+'L1','Color A','mm',a,'E'+p+'1',id2 or p+'L2',obs,u,b,'E'+p+'2',st,m,*calc)
    rows=[row('R1','Group A','L1',60,40,80,'YES','Held capacity shortfall',calc=(100,60,0,1,0,20)),row('R2','Group A','L2',60,40,80,'NO','Capacity arithmetic matched',calc=(100,60,0,1,1,0)),row('R3','Group B','L3',80,40,80,'YES','Capacity arithmetic matched',calc=(120,80,1,1,1,0)),row('R4','Group B','L4',30,30,80,'NO','Held capacity shortfall',calc=(60,30,0,0,0,20)),row('','Group B','L5',80,40,80,'YES','Held missing record ID'),row('R6','Group C','L6',80,40,80,'YES','Held color/unit mismatch',obs='Color B'),row('R7','Group C','L7',80,40,80,'YES','Held repeated lot/evidence',id2='L7L1'),row('R8','Group C','L8',0,0,1,'YES','Held capacity shortfall',calc=(0,0,0,0,0,1))]
    applicable=lambda r:f'IF(I{r}="YES",MAX(M{r},R{r}),M{r}+R{r})'
    def ck(r):
        F,G,H,I,J,K,L,M,N,O,P,Q,R,S=[f'{x}{r}' for x in 'FGHIJKLMNOPQRS']
        return [(anyx(missing(F,G,J,K,L,N,O,P,Q,S),neg(positiveint(H,'1000000')),neg(valid_choice(I,['YES','NO'])),neg(nonnegative(M,'1000000')),neg(nonnegative(R,'1000000'))),'Held invalid capacity facts'),(anyx(neg(exact(G,q('mm'))),neg(exact(F,K)),neg(exact(F,P)),neg(exact(G,L)),neg(exact(G,Q))),'Held color/unit mismatch'),(anyx(refs_unique(J,['J','O'])+'>1',refs_unique(O,['J','O'])+'>1',refs_unique(N,['N','S'])+'>1',refs_unique(S,['N','S'])+'>1'),'Held repeated lot/evidence'),(applicable(r)+'<'+H,'Held capacity shortfall')]
    states=['Capacity arithmetic matched','Held capacity shortfall'];v=lambda r,x:on(r,'T',states,x)
    def run():return simple('stitch-thread-lot-single-source-capacity','Stitch Thread Lot Single Source Capacity',f,rows,'BCD','E',ck,states,['Group A','Group B','Group C'],{4:options(['Required','Optional']),6:options(['mm']),7:integer(1000000),8:options(['YES','NO','Unknown']),11:options(['mm']),12:integer(1000000),16:options(['mm']),17:integer(1000000)},{7:'i',12:'i',17:'i'},['Two distinct synthetic lot aliases, independently recorded matching color/unit (mm) and nonnegative integer lengths, positive explicit need, YES single source vs NO pooled. YES requires max individual length≥need; NO tests combined. No selection; count individual candidates.','Combined diagnostic and policy-specific shortfall separate. No compatibility inference, actual dye lots, splicing, purchase, material or pattern advice.'],[('Combined length mm',lambda r:v(r,f'M{r}+R{r}'),'i'),('Largest individual length mm',lambda r:v(r,f'MAX(M{r},R{r})'),'i'),('Individual qualifying lot count',lambda r:v(r,f'IF(M{r}>=H{r},1,0)+IF(R{r}>=H{r},1,0)'),'i'),('Combined capacity passes flag',lambda r:v(r,f'IF(M{r}+R{r}>=H{r},1,0)'),'i'),('Supplied condition passes flag',lambda r:v(r,f'IF({applicable(r)}>=H{r},1,0)'),'i'),('Condition-specific deficit mm',lambda r:v(r,f'MAX(0,H{r}-({applicable(r)}))'),'i')])
    return derived(run,['Combined length mm','Largest lot mm','Condition deficit mm'],[21,22,26])
FUNCS=[fabric,deficits,remnants,rectangles,center,lots]
REFS=['https://stitchpatternmaker.com/cross-stitch-calculator/','https://www.etsy.com/listing/4527760523/cross-stitch-planner-spreadsheet-wip','https://crosspic.com/cross-stitch-floss-calculator','https://payhip.com/b/hvEMb','https://needlepad.com/cross-stitch-calculator','https://www.etsy.com/listing/4571947276/cross-stitch-floss-inventory-spreadsheet']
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
