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
        if len(headers)>70 and j>=len(headers)-50:continue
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




def minute(c):return nonnegative(c,'2880')
def nsum(*xs):return '+'.join(xs)
def clip(a,b,c,d):return f'MAX(0,MIN({b},{d})-MAX({a},{c}))'
def pause_split():
    f='Record ID|Project alias|Session scope|Session alias|Requirement|Start minute|End minute|Reporting boundary|Session evidence|Pause count|Pause affirmation|Pause 1 ID|Pause 1 start|Pause 1 end|Pause 1 evidence|Pause 2 ID|Pause 2 start|Pause 2 end|Pause 2 evidence|Observed project|Observed scope|Observed session|Reported before|Reported after|Report evidence'.split('|')
    def row(i,g,p,a,b,k,n,pa,pb,bef,aft,st,m=1,affirm=None,obs=None,calc=('','','','')):
        p1=pa if pa else ('','','','');p2=pb if pb else ('','','','')
        return(i,g,'Scope A',p,'Required',a,b,k,'SE'+p,n,affirm or ('Complete' if n else 'Complete no pauses'),*p1,*p2,g,'Scope A',obs or p,bef,aft,'REP'+p,st,m,*calc)
    rows=[row('R1','Project A','S1',1410,1470,1440,1,('P1',1430,1450,'E1'),None,20,20,'Split matched',calc=(20,20,40,20)),row('R2','Project A','S2',1410,1470,1440,2,('P2',1420,1440,'E2'),('P3',1430,1450,'E3'),20,10,'Held split mismatch',calc=(10,20,30,30)),row('R3','Project B','S3',0,60,30,0,None,None,30,30,'Split matched',calc=(30,30,60,0)),row('','Project B','S4',0,60,30,0,None,None,30,30,'Held missing record ID'),row('R5','Project B','S5',0,60,30,1,('P5',20,70,'E5'),None,30,30,'Held invalid pause'),row('R6','Project C','S6',0,60,30,0,None,None,'',30,'Held missing/invalid report'),row('R7','Project C','S7',0,60,30,0,None,None,30,30,'Held incomplete pause log',affirm='Unknown'),row('R8','Project C','S8',0,60,30,0,None,None,30,30,'Held observed key mismatch',obs='Other')]
    def union(r,start,end):
        x=clip(start,end,f'M{r}',f'N{r}');y=clip(start,end,f'Q{r}',f'R{r}');ov=f'MAX(0,MIN({end},N{r},R{r})-MAX({start},M{r},Q{r}))'
        return f'IF(J{r}=0,0,IF(J{r}=1,{x},{x}+{y}-{ov}))'
    def bcalc(r):return f'H{r}-F{r}-({union(r,f"F{r}",f"H{r}")})'
    def acalc(r):return f'G{r}-H{r}-({union(r,f"H{r}",f"G{r}")})'
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W,X,Y=[f'{x}{r}' for x in 'BCDEFGHIJKLMNOPQRSTUVWXY']
        def valid(a,b,c,d):return allx(neg(missing(a,d)),minute(b),minute(c),b+'>='+F,c+'<='+G,b+'<'+c)
        return [(anyx(*(neg(minute(c)) for c in [F,G,H]),F+'>='+H,H+'>='+G,blank(I)),'Held invalid session/boundary'),(neg(nonnegative(J,'2')),'Held invalid pause count'),(anyx(allx(J+'=0',neg(exact(K,q('Complete no pauses')))),allx(J+'>0',neg(exact(K,q('Complete'))))),'Held incomplete pause log'),(anyx(allx(J+'=0',f'COUNTA(L{r}:S{r})>0'),allx(J+'=1',f'COUNTA(P{r}:S{r})>0')),'Held unexpected pause fields'),(anyx(allx(J+'>0',neg(valid(L,M,N,O))),allx(J+'=2',neg(valid(P,Q,R,S)))),'Held invalid pause'),(anyx(allx(J+'>0',anyx(refs_unique(L,['L','P'])+'>1',refs_unique(O,['O','S'])+'>1')),allx(J+'=2',anyx(refs_unique(P,['L','P'])+'>1',refs_unique(S,['O','S'])+'>1'))),'Held repeated pause ID/evidence'),(missing(T,U,V,Y),'Held missing report evidence'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,D],[T,U,V]))),'Held observed key mismatch'),(anyx(neg(minute(W)),neg(minute(X))),'Held missing/invalid report'),(countid('Y',Y)+'>1','Held repeated report evidence'),(anyx(f'{bcalc(r)}<>{W}',f'{acalc(r)}<>{X}'),'Held split mismatch')]
    def eligible(r,x):return f'IF(OR(Z{r}="Split matched",Z{r}="Held split mismatch"),{x},"")'
    return simple('freelance-session-boundary-pause-net-split','Freelance Session Boundary Pause Net Split',f,rows,'BCD','E',ck,['Split matched','Held split mismatch'],['Project A','Project B','Project C'],{4:options(['Required','Optional']),5:integer(2880),6:integer(2880),7:integer(2880),9:integer(2),10:options(['Complete','Complete no pauses','Unknown']),12:integer(2880),13:integer(2880),16:integer(2880),17:integer(2880),22:integer(2880),23:integer(2880)},{5:'i',6:'i',7:'i',9:'i',12:'i',13:'i',16:'i',17:'i',22:'i',23:'i'},['One fictional project/scope/session with integer minute half-open endpoints 0–2880, interior reporting boundary. Max two explicitly evidenced nested pause intervals; overlaps allowed and union clipped on each side. Zero pauses requires explicit Complete no pauses and blank slots. Independent report same exact key, before/after evidence.','Compare each side, not just total. No actual work tracking, billing, policy or payroll.'],[('Calculated net before',lambda r:eligible(r,bcalc(r)),'i'),('Calculated net after',lambda r:eligible(r,acalc(r)),'i'),('Calculated total net',lambda r:f'IF(ISNUMBER(AB{r}),AB{r}+AC{r},"")','i'),('Union pause minutes',lambda r:eligible(r,union(r,f'F{r}',f'G{r}')),'i')])
def overlap():
    f='Record ID|Window scope|Work alias|Pair alias|Requirement|Window start|Window end|Complete pair affirmation|Session 1 ID|Project 1|Start 1|End 1|Evidence 1|Session 2 ID|Project 2|Start 2|End 2|Evidence 2'.split('|')
    def row(i,g,p,a,b,c,d,st,m=1,proj2='Project B',affirm='Complete pair',id2=None,calc=('','','','','')):
        return(i,g,'Work A',p,'Required',0,120,affirm,p+'A','Project A',a,b,'E'+p+'A',id2 or p+'B',proj2,c,d,'E'+p+'B',st,m,*calc)
    rows=[row('R1','Window A','Pair1',0,60,30,90,'Pair arithmetic recorded',calc=(30,30,30,90,120)),row('R2','Window A','Pair2',0,60,60,120,'Pair arithmetic recorded',calc=(0,60,60,120,120)),row('R3','Window B','Pair3',0,60,20,40,'Pair arithmetic recorded',calc=(20,40,0,60,80)),row('','Window B','Pair4',0,60,30,90,'Held missing record ID'),row('R5','Window B','Pair5',0,60,30,90,'Held same project',proj2='Project A'),row('R6','Window C','Pair6',0,60,30,130,'Held invalid/outside interval'),row('R7','Window C','Pair7',0,60,30,90,'Held incomplete pair',affirm='Unknown'),row('R8','Window C','Pair8',0,60,30,90,'Held duplicate session/evidence',id2='Pair8A')]
    def ints(r):return clip(f'K{r}',f'L{r}',f'P{r}',f'Q{r}')
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R=[f'{x}{r}' for x in 'BCDEFGHIJKLMNOPQR']
        return [(anyx(neg(minute(F)),neg(minute(G)),F+'>='+G),'Held invalid window'),(neg(exact(H,q('Complete pair'))),'Held incomplete pair'),(missing(I,J,M,N,O,R),'Held missing session/evidence'),(exact(J,O),'Held same project'),(anyx(*(neg(minute(c)) for c in [K,L,P,Q]),K+'<'+F,P+'<'+F,L+'>'+G,Q+'>'+G,K+'>='+L,P+'>='+Q),'Held invalid/outside interval'),(anyx(*(refs_unique(c,cols)+'>1' for c,cols in [(I,['I','N']),(N,['I','N']),(M,['M','R']),(R,['M','R'])])),'Held duplicate session/evidence')]
    elig=lambda r,x:f'IF(S{r}="Pair arithmetic recorded",{x},"")'
    return simple('freelance-overlap-exclusive-minute-allocation','Freelance Overlap Exclusive Minute Allocation',f,rows,'BCD','E',ck,['Pair arithmetic recorded'],['Window A','Window B','Window C'],{4:options(['Required','Optional']),5:integer(2880),6:integer(2880),7:options(['Complete pair','Unknown']),10:integer(2880),11:integer(2880),15:integer(2880),16:integer(2880)},{5:'i',6:'i',10:'i',11:'i',15:'i',16:'i'},['One explicit bounded window/work alias/pair; exactly two distinct independent project sessions with distinct evidence, complete pair. Integer minute half-open intervals within window. Intersection contested; subtract from each duration, count unique union once. Touching contested zero.','No ambiguous minutes attributed to either project, and no billable allocation or actual worker records.'],[('Contested minutes',lambda r:elig(r,ints(r)),'i'),('Project 1 exclusive',lambda r:elig(r,f'L{r}-K{r}-U{r}'),'i'),('Project 2 exclusive',lambda r:elig(r,f'Q{r}-P{r}-U{r}'),'i'),('Unique union minutes',lambda r:elig(r,f'U{r}+V{r}+W{r}'),'i'),('Raw summed durations',lambda r:elig(r,f'L{r}-K{r}+Q{r}-P{r}'),'i')])
def rounding():
    f='Record ID|Client alias|Day alias|Policy alias|Requirement|Increment minutes|Complete session count|List affirmation|Session 1 ID|Session 1 minutes|Session 1 evidence|Session 2 ID|Session 2 minutes|Session 2 evidence|Session 3 ID|Session 3 minutes|Session 3 evidence|Recorded approach|Recorded rounded minutes|Recorded evidence'.split('|')
    def row(i,g,p,n,a,b,c,st,m=1,inc=15,approach='Per-session',reported=30,ev=None,affirm='Complete'):
        vals=[]
        for j,v in enumerate([a,b,c],1):vals += [p+str(j),v,'E'+p+str(j)] if j<=n else ['','','']
        return(i,g,'Day A',p,'Required',inc,n,affirm,*vals,approach,reported,ev if ev is not None else ('REP'+p if approach!='Unrecorded' else ''),st,m,*((rounds([a,b,c][:n],inc)) if st in ['Rounding matched','Held recorded rounding mismatch','Unrecorded arithmetic'] else ('','','','')))
    def rounds(nums,k):
        x=sum(nums);y=sum(((v+k-1)//k)*k for v in nums);z=((x+k-1)//k)*k;return(x,y,z,y-z)
    rows=[row('R1','Client A','P1',2,7,7,None,'Rounding matched'),row('R2','Client A','P2',2,7,7,None,'Held recorded rounding mismatch',approach='Pooled',reported=30),row('R3','Client B','P3',2,0,0,None,'Rounding matched',reported=0),row('','Client B','P4',2,7,7,None,'Held missing record ID'),row('R5','Client B','P5',2,7,'',None,'Held invalid session record'),row('R6','Client C','P6',2,7,7,None,'Unrecorded arithmetic',approach='Unrecorded',reported=''),row('R7','Client C','P7',2,7,7,None,'Held invalid increment',inc=0),row('R8','Client C','P8',2,7,7,None,'Held incomplete session list',affirm='Unknown')]
    slots=[('I','J','K'),('L','M','N'),('O','P','Q')]
    def exact_total(r):return f'SUM(J{r},M{r},P{r})'
    def round1(x,k):return f'IF({x}=0,0,ROUNDUP({x}/{k},0)*{k})'
    def separate(r):return '+'.join(f'IF(G{r}>={j+1},{round1(f"{b}{r}",f"F{r}")},0)' for j,(a,b,c) in enumerate(slots))
    def pooled(r):return round1(exact_total(r),f'F{r}')
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T=[f'{x}{r}' for x in 'BCDEFGHIJKLMNOPQRST']
        return [(neg(positiveint(F,'60')),'Held invalid increment'),(neg(positiveint(G,'3')),'Held invalid session count'),(neg(exact(H,q('Complete'))),'Held incomplete session list'),(anyx(*(allx(G+f'<{j+1}',f'COUNTA({a}{r}:{c}{r})>0') for j,(a,b,c) in enumerate(slots))),'Held unexpected session fields'),(anyx(*(allx(G+f'>={j+1}',anyx(missing(f'{a}{r}',f'{c}{r}'),neg(minute(f'{b}{r}')))) for j,(a,b,c) in enumerate(slots))),'Held invalid session record'),(anyx(*(allx(G+f'>={j+1}',anyx(refs_unique(f'{a}{r}',[x[0] for x in slots])+'>1',refs_unique(f'{c}{r}',[x[2] for x in slots])+'>1')) for j,(a,b,c) in enumerate(slots))),'Held repeated session/evidence'),(neg(valid_choice(R,['Per-session','Pooled','Unrecorded'])),'Held unknown recorded approach'),(allx(exact(R,q('Unrecorded')),anyx(neg(blank(S)),neg(blank(T)))),'Held contradictory unrecorded'),(exact(R,q('Unrecorded')),'Unrecorded arithmetic'),(anyx(neg(nonnegative(S,'9000')),blank(T)),'Held invalid recorded rounding'),(countid('T',T)+'>1','Held repeated rounding evidence'),(f'IF({R}="Per-session",{separate(r)},{pooled(r)})<>{S}','Held recorded rounding mismatch')]
    elig=lambda r,x:f'IF(OR(U{r}="Rounding matched",U{r}="Held recorded rounding mismatch",U{r}="Unrecorded arithmetic"),{x},"")'
    return simple('freelance-rounding-level-minute-comparison','Freelance Rounding Level Minute Comparison',f,rows,'BCD','E',ck,['Rounding matched','Held recorded rounding mismatch','Unrecorded arithmetic'],['Client A','Client B','Client C'],{4:options(['Required','Optional']),5:integer(60),6:integer(3),7:options(['Complete','Unknown']),9:integer(2880),12:integer(2880),15:integer(2880),17:options(['Per-session','Pooled','Unrecorded','Unknown']),18:integer(9000)},{5:'i',6:'i',9:'i',12:'i',15:'i',18:'i'},['One explicit client/day/policy alias (fictional), increment 1–60, 1–3 distinct evidenced independent session duration records with complete affirmation. Zero duration valid. Arithmetic compares per-session upward rounding vs pooled upward rounding, not a choice.','Independent recorded approach/quantity/evidence may be explicitly Unrecorded with quantity/evidence blank. No policy advice, actual fees, financial charges or payroll.'],[('Exact minutes',lambda r:elig(r,exact_total(r)),'i'),('Per-session ceiling minutes',lambda r:elig(r,separate(r)),'i'),('Pooled ceiling minutes',lambda r:elig(r,pooled(r)),'i'),('Per-session minus pooled',lambda r:elig(r,f'X{r}-Y{r}'),'a')])

def rate_split():
    f='Record ID|Client alias|Project alias|Session alias|Requirement|Session start|Session end|Session evidence|Version 1 alias|Window 1 start|Window 1 end|Points per minute 1|Window 1 evidence|Version 2 alias|Window 2 start|Window 2 end|Points per minute 2|Window 2 evidence|Report state|Reported version 1 minutes|Reported version 2 minutes|Reported total points|Report evidence|Report client alias|Report project alias|Report session alias|Reported version 1 alias|Reported version 2 alias'.split('|')
    def row(i,g,p,a,b,c,d,st,m=1,report='Recorded',r1=30,r2=30,total=150,calc=('','','','','','','')):
        return(i,g,'Project A',p,'Required',0,60,'SE'+p,'V1',a,b,2,'EV'+p+'A','V2',c,d,3,'EV'+p+'B',report,r1,r2,total,'REP'+p if report=='Recorded' else '',*((g,'Project A',p,'V1','V2') if report=='Recorded' else ('',)*5),st,m,*calc)
    rows=[row('R1','Client A','S1',0,30,30,60,'Rate split matched',calc=(30,30,60,0,0,60,90,150)),row('R2','Client A','S2',0,40,30,60,'Held overlap or gap',r1=40,r2=30,total=170,calc=(40,30,60,0,10,'','','')),row('R3','Client B','S3',0,20,30,60,'Held overlap or gap',r1=20,r2=30,total=130,calc=(20,30,50,10,0,'','','')),row('R4','Client B','S4',0,30,30,60,'Held recorded split mismatch',total=180,calc=(30,30,60,0,0,60,90,150)),row('','Client B','S5',0,30,30,60,'Held missing record ID',calc=('','','','','','','','')),row('R6','Client C','S6',0,30,30,60,'Unrecorded arithmetic',report='Unrecorded',r1='',r2='',total='',calc=(30,30,60,0,0,60,90,150)),row('R7','Client C','S7',0,30,60,30,'Held invalid rate window',calc=('','','','','','','',''))]
    def m1(r):return clip(f'F{r}',f'G{r}',f'J{r}',f'K{r}')
    def m2(r):return clip(f'F{r}',f'G{r}',f'O{r}',f'P{r}')
    def inter(r):return f'MAX(0,MIN(G{r},K{r},P{r})-MAX(F{r},J{r},O{r}))'
    def union(r):return f'{m1(r)}+{m2(r)}-{inter(r)}'
    def gap(r):return f'G{r}-F{r}-({union(r)})'
    def total(r):return f'{m1(r)}*L{r}+{m2(r)}*Q{r}'
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W,X,Y,Z,AA,AB=[f'{x}{r}' for x in ['B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z','AA','AB']]
        return [(anyx(neg(minute(F)),neg(minute(G)),F+'>='+G,blank(H)),'Held invalid session'),(missing(I,M,N,R),'Held missing rate evidence'),(exact(I,N),'Held same rate version'),(anyx(*(neg(minute(c)) for c in [J,K,O,P]),J+'>='+K,O+'>='+P,neg(nonnegative(L,'1000000')),neg(nonnegative(Q,'1000000'))),'Held invalid rate window'),(anyx(refs_unique(M,['M','R'])+'>1',refs_unique(R,['M','R'])+'>1'),'Held repeated window evidence'),(anyx(gap(r)+'>0',inter(r)+'>0'),'Held overlap or gap'),(neg(valid_choice(S,['Recorded','Unrecorded'])),'Held unknown report state'),(allx(exact(S,q('Unrecorded')),anyx(neg(blank(T)),neg(blank(U)),neg(blank(V)),neg(blank(W)),f'COUNTA(X{r}:AB{r})>0')),'Held contradictory unrecorded'),(exact(S,q('Unrecorded')),'Unrecorded arithmetic'),(anyx(neg(minute(T)),neg(minute(U)),neg(nonnegative(V,'2880000000')),blank(W)),'Held invalid recorded split'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,D,I,N],[X,Y,Z,AA,AB]))),'Held report scope/version mismatch'),(countid('W',W)+'>1','Held repeated report evidence'),(anyx(m1(r)+'<>'+T,m2(r)+'<>'+U,total(r)+'<>'+V),'Held recorded split mismatch')]
    def eligible(r,x,partial=False):
        states=['Rate split matched','Held recorded split mismatch','Unrecorded arithmetic']+(['Held overlap or gap'] if partial else [])
        return f'IF({valid_choice(f"AC{r}",states)},{x},"")'
    return simple('freelance-rate-version-window-minute-split','Freelance Rate Version Window Minute Split',f,rows,'BCD','E',ck,['Rate split matched','Held recorded split mismatch','Unrecorded arithmetic'],['Client A','Client B','Client C'],{4:options(['Required','Optional']),5:integer(2880),6:integer(2880),9:integer(2880),10:integer(2880),11:integer(1000000),14:integer(2880),15:integer(2880),16:integer(1000000),18:options(['Recorded','Unrecorded','Unknown']),19:integer(2880),20:integer(2880),21:integer(2880000000)},{5:'i',6:'i',9:'i',10:'i',11:'i',14:'i',15:'i',16:'i',19:'i',20:'i',21:'i'},['One synthetic client/project/session, two distinct independently evidenced effective rate windows, integer half-open minutes 0–2880 and fictional nonnegative integer points/minute. Clip both windows to session; report individual clipped minutes, union, gap and overlap. Points withheld if any gap/overlap.','Independent recorded client/project/session and version aliases plus breakdown and total compared; Unrecorded requires blank reported fields. No currency, real rate, fee, billing or pricing recommendation.'],[('Clipped version 1 minutes',lambda r:eligible(r,m1(r),True),'i'),('Clipped version 2 minutes',lambda r:eligible(r,m2(r),True),'i'),('Unique covered minutes',lambda r:eligible(r,union(r),True),'i'),('Gap minutes',lambda r:eligible(r,gap(r),True),'i'),('Overlap minutes',lambda r:eligible(r,inter(r),True),'i'),('Version 1 points',lambda r:eligible(r,f'{m1(r)}*L{r}'),'i'),('Version 2 points',lambda r:eligible(r,f'{m2(r)}*Q{r}'),'i'),('Calculated total points',lambda r:eligible(r,total(r)),'i')])
def carry():
    f='Record ID|Scenario group|Period alias|Record alias|Requirement|Cutoff day|Eligible carry cap minutes|Fresh current minutes|Used minutes|Policy receipt|Usage evidence|Cohort 1 alias|Cohort 1 remaining minutes|Cohort 1 expiry day|Cohort 1 priority|Cohort 1 evidence|Cohort 2 alias|Cohort 2 remaining minutes|Cohort 2 expiry day|Cohort 2 priority|Cohort 2 evidence'.split('|')
    def row(i,g,p,exp1,exp2,pri1,pri2,cap,fresh,used,st,m=1,rem1=40,rem2=40,calc=()):
        return(i,g,'Period A',p,'Required',10,cap,fresh,used,'POL'+p,'USE'+p,p+'A',rem1,exp1,pri1,'EV'+p+'A',p+'B',rem2,exp2,pri2,'EV'+p+'B',st,m,*(calc if calc else ('',)*12))
    # output eligible1/2, expired total, accepted1/2, cap excluded, used1/2, fresh used, remaining carry, remaining fresh, overage.
    rows=[row('R1','Scenario A','C1',10,20,1,2,60,60,90,'Carry arithmetic recorded',calc=(0,40,40,0,40,0,0,40,50,0,10,0)),row('R2','Scenario A','C2',20,20,1,2,60,60,90,'Carry arithmetic recorded',calc=(40,40,0,40,20,20,40,20,30,0,30,0)),row('R3','Scenario B','C3',20,20,2,1,60,20,30,'Carry arithmetic recorded',calc=(40,40,0,20,40,20,0,30,0,30,20,0)),row('R4','Scenario B','C4',20,20,1,2,0,0,10,'Carry arithmetic recorded',calc=(40,40,0,0,0,80,0,0,0,0,0,10)),row('','Scenario B','C5',20,20,1,2,60,60,90,'Held missing record ID'),row('R6','Scenario C','C6',20,20,1,1,60,60,90,'Held duplicate priority'),row('R7','Scenario C','C7',20,20,1,2,60,60,'','Held invalid scenario count'),row('R8','Scenario C','C8',20,20,1,2,60,60,90,'Held invalid cohort',rem1='')]
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U=[f'{x}{r}' for x in 'BCDEFGHIJKLMNOPQRSTU']
        return [(anyx(neg(nonnegative(F,'3650')),*(neg(minute(c)) for c in [G,H,I]),missing(J,K)),'Held invalid scenario count'),(anyx(missing(L,P,Q,U),neg(minute(M)),neg(minute(R)),neg(nonnegative(N,'3650')),neg(nonnegative(S,'3650')),neg(positiveint(O,'50')),neg(positiveint(T,'50'))),'Held invalid cohort'),(exact(L,Q),'Held duplicate cohort'),(O+'='+T,'Held duplicate priority'),(anyx(refs_unique(L,['L','Q'])+'>1',refs_unique(Q,['L','Q'])+'>1',refs_unique(P,['P','U'])+'>1',refs_unique(U,['P','U'])+'>1',countid('J',J)+'>1',countid('K',K)+'>1'),'Held repeated evidence/cohort')]
    elig=lambda r,x:f'IF(V{r}="Carry arithmetic recorded",{x},"")'
    # X eligible1, Y eligible2, Z expired, AA accepted1, AB accepted2, AC excluded; AD used1 AE used2 AF fresh used AG remaining carry AH remaining fresh AI overage
    extra=[
     ('Eligible cohort 1 minutes',lambda r:elig(r,f'IF(N{r}>F{r},M{r},0)'),'i'),
     ('Eligible cohort 2 minutes',lambda r:elig(r,f'IF(S{r}>F{r},R{r},0)'),'i'),
     ('Expired carry minutes',lambda r:elig(r,f'M{r}+R{r}-X{r}-Y{r}'),'i'),
     ('Accepted cohort 1 minutes',lambda r:elig(r,f'MIN(X{r},IF(O{r}<T{r},G{r},MAX(0,G{r}-Y{r})))'),'i'),
     ('Accepted cohort 2 minutes',lambda r:elig(r,f'MIN(Y{r},IF(T{r}<O{r},G{r},MAX(0,G{r}-X{r})))'),'i'),
     ('Cap excluded minutes',lambda r:elig(r,f'X{r}+Y{r}-AA{r}-AB{r}'),'i'),
     ('Used cohort 1 minutes',lambda r:elig(r,f'MIN(AA{r},IF(O{r}<T{r},I{r},MAX(0,I{r}-AB{r})))'),'i'),
     ('Used cohort 2 minutes',lambda r:elig(r,f'MIN(AB{r},IF(T{r}<O{r},I{r},MAX(0,I{r}-AA{r})))'),'i'),
     ('Fresh minutes used',lambda r:elig(r,f'MIN(H{r},MAX(0,I{r}-AD{r}-AE{r}))'),'i'),
     ('Remaining carry minutes',lambda r:elig(r,f'AA{r}+AB{r}-AD{r}-AE{r}'),'i'),
     ('Remaining fresh minutes',lambda r:elig(r,f'H{r}-AF{r}'),'i'),
     ('Overage minutes',lambda r:elig(r,f'I{r}-AD{r}-AE{r}-AF{r}'),'i')]
    return simple('freelance-retainer-carry-cohort-expiry-cap','Freelance Retainer Carry Cohort Expiry Cap',f,rows,'BCD','E',ck,['Carry arithmetic recorded'],['Scenario A','Scenario B','Scenario C'],{4:options(['Required','Optional']),5:integer(3650),6:integer(2880),7:integer(2880),8:integer(2880),12:integer(2880),13:integer(3650),14:integer(50),17:integer(2880),18:integer(3650),19:integer(50)},{5:'i',6:'i',7:'i',8:'i',12:'i',13:'i',14:'i',17:'i',18:'i',19:'i'},['Exactly two explicitly supplied carry cohorts per fictional period and one usage record. Expiry <= cutoff excluded, unique positive priorities (lower first) define cap allocation and usage order. Explicit cap/fresh/usage and policy/usage evidence, zero valid. Accepted carry consumed before fresh.','Per-cohort eligibility, accepted and used; cap-excluded, expired, remaining and overage shown, no implicit FIFO or real contract/policy, billing or financial advice.'],extra)
def delta():
    f='Record ID|Project alias|Time record alias|Prior revision|Current revision|Requirement|Prior exported minutes|Prior export receipt|Replacement state|Segment count|Replacement affirmation|Segment 1 ID|Segment 1 minutes|Segment 1 evidence|Segment 2 ID|Segment 2 minutes|Segment 2 evidence|Void evidence|Observed project|Observed record|Observed prior revision|Observed current revision|Recorded signed adjustment|Adjustment evidence'.split('|')
    def row(i,g,p,old,n,a,b,adj,st,m=1,rev='V2',obsrev='V2',state='Replacement',affirm='Complete',void='',calc=('','')):
        vals=[]
        for j,v in enumerate([a,b],1):vals += [p+str(j),v,'E'+p+str(j)] if j<=n else ['','','']
        return(i,g,p,'V1',rev,'Required',old,'OLD'+p,state,n,affirm,*vals,void,g,p,'V1',obsrev,adj,'ADJ'+p,st,m,*calc)
    rows=[row('R1','Project A','R1',60,2,20,35,-5,'Adjustment matched',calc=(55,-5)),row('R2','Project A','R2',60,2,20,35,55,'Held adjustment mismatch',calc=(55,-5)),row('R3','Project A','R3',60,0,None,None,-60,'Adjustment matched',state='Void',affirm='Complete void',void='VOID3',calc=(0,-60)),row('R4','Project B','R4',0,1,0,None,0,'Adjustment matched',calc=(0,0)),row('','Project B','R5',60,1,60,None,0,'Held missing record ID'),row('R6','Project B','R6',60,1,60,None,0,'Held observed revision mismatch',obsrev='V0'),row('R7','Project C','R7',60,0,None,None,-60,'Held invalid replacement state'),row('R8','Project C','R8',60,1,'',None,0,'Held invalid segment evidence')]
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W,X=[f'{x}{r}' for x in 'BCDEFGHIJKLMNOPQRSTUVWX']
        return [(missing(D,E,H),'Held missing prior export facts'),(anyx(exact(D,E),neg(minute(G)),neg(nonnegative(J,'2'))),'Held invalid prior/current revision/count'),(group_count(keys(r,'BCD'))+'>1','Held conflicting replacement for prior revision'),(neg(valid_choice(I,['Replacement','Void'])),'Held invalid replacement state'),(anyx(allx(exact(I,q('Void')),anyx(J+'<>0',neg(exact(K,q('Complete void'))),blank(R),f'COUNTA(L{r}:Q{r})>0')),allx(exact(I,q('Replacement')),anyx(J+'=0',neg(exact(K,q('Complete'))),neg(blank(R))))),'Held invalid replacement state'),(allx(J+'=1',f'COUNTA(O{r}:Q{r})>0'),'Held unexpected segment fields'),(anyx(allx(J+'>0',anyx(missing(L,N),neg(minute(M)))),allx(J+'=2',anyx(missing(O,Q),neg(minute(P))))),'Held invalid segment evidence'),(anyx(allx(J+'>0',anyx(refs_unique(L,['L','O'])+'>1',refs_unique(N,['N','Q'])+'>1')),allx(J+'=2',anyx(refs_unique(O,['L','O'])+'>1',refs_unique(Q,['N','Q'])+'>1'))),'Held repeated segment/evidence'),(missing(S,T,U,V,X),'Held missing adjustment evidence'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,D,E],[S,T,U,V]))),'Held observed revision mismatch'),(neg(valid_num(W,'-2880','5760',True)),'Held invalid recorded adjustment'),(anyx(countid('H',H)+'>1',countid('X',X)+'>1',allx(exact(I,q('Void')),countid('R',R)+'>1')),'Held repeated export/adjustment evidence'),(f'SUM(M{r},P{r})-{G}<>{W}','Held adjustment mismatch')]
    elig=lambda r,x:f'IF(OR(Y{r}="Adjustment matched",Y{r}="Held adjustment mismatch"),{x},"")'
    return simple('freelance-time-export-revision-delta-reconcile','Freelance Time Export Revision Delta Reconcile',f,rows,'BCDE','F',ck,['Adjustment matched','Held adjustment mismatch'],['Project A','Project B','Project C'],{5:options(['Required','Optional']),6:integer(2880),8:options(['Replacement','Void','Unknown']),9:integer(2),10:options(['Complete','Complete void','Unknown']),12:integer(2880),15:integer(2880),22:{'validate':'integer','criteria':'between','minimum':-2880,'maximum':5760}},{6:'i',9:'i',12:'i',15:'i',22:'a'},['One stable project/time-record/prior/current revision tuple. Prior/export receipt and distinct replacement revision, 1–2 distinct evidenced nonnegative segments; zero segments only explicit Void with complete void evidence. Independent exact adjustment key and signed minutes/evidence.','Replacement total is never added to prior. Signed new minus old, including explicit zero. No actual export, invoice adjustment, payment or payroll.'],[('Current replacement total minutes',lambda r:elig(r,f'SUM(M{r},P{r})'),'i'),('Expected signed delta minutes',lambda r:elig(r,f'SUM(M{r},P{r})-G{r}'),'a')])
FUNCS=[pause_split,overlap,rounding,rate_split,carry,delta]
REFS=['https://hourbloom.app/freelance-timesheet-template/','https://www.etsy.com/market/freelancer_hours_tracker','https://rowsandcells.com/templates/billable-hours-tracker-google-sheets','https://www.clicktime.com/resources/billing-rate-template','https://tracknesty.com/blog/agency-retainer-hours-tracking','https://www.notion.com/templates/freelance-time-log-invoice-prep-tracker']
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
