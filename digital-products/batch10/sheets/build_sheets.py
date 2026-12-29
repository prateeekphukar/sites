#!/usr/bin/env python3
"""Six original reporting, document and membership spreadsheet templates by Peedeefff; requires XlsxWriter."""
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

def make(title,slug,description,headers,rows,formulas,validation,types,metrics,groups,series,gs,gv,instructions,asof=None,chart_title="At a glance",chart_pct=False,period=None):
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
            for word in ('Fresh recorded','Covered recorded','Acknowledged recorded','Retrieval recorded','Exact allocation','Exempt recorded','Status matched'):
                tracker.conditional_format(START-1,j,END-1,j,{'type':'text','criteria':'containing','value':word,'format':good,'stop_if_true':True})
            for word in ('Held','Stale','Missing','Unexpected','Mismatch','Partial','Overallocated','Unmatched'):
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
            dash.write_formula(i,c+2,gs(i+1,c),styles['p' if chart_pct else 'n','calc'],gv(g,c))
    chart=wb.add_chart({'type':'column'})
    for j in range(len(series)):
        chart.add_series({'name':['Dashboard',gr-1,j+2],'categories':['Dashboard',gr,1,gr+len(groups)-1,1],
            'values':['Dashboard',gr,j+2,gr+len(groups)-1,j+2],'fill':{'color':[teal,'#F3AC58','#617E93'][j]},'border':{'none':True}})
    chart.set_title({'name':chart_title,'name_font':{'color':navy,'size':13}});
    chart.set_x_axis({'label_position':'low','num_font':{'color':ink}});chart.set_y_axis({'num_format':'0%' if chart_pct else '0.##','major_gridlines':{'visible':True,'line':{'color':'#D6E9E5'}},'num_font':{'color':ink}});chart.set_legend({'position':'bottom'} if len(series)>1 else {'none':True})
    chart.set_chartarea({'border':{'none':True},'fill':{'color':'#FFFFFF'}})
    chart.set_plotarea({'border':{'none':True},'fill':{'color':'#F3FAF8'}})
    chart.set_size({'width':640,'height':340});dash.insert_chart('F5',chart)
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
def freshness():
    # Each required source row includes the most recent evidenced successful refresh,
    # plus latest attempt state/time. A newer failure is held, not treated as current.
    rows=[
    ('CRM','Required','Sales',24,T(2027,1,14,12),'Success',T(2027,1,14,12),'E1',24,'Fresh recorded'),
    ('Visits','Required','Sales',24,T(2027,1,14,11,59),'Success',T(2027,1,14,11,59),'E2',24+1/60,'Stale recorded'),
    ('Web','Required','Marketing',24,T(2027,1,15,9),'Failed',T(2027,1,15,11),'E3','','Held latest attempt state'),
    ('Ads','Required','Marketing',12,T(2027,1,15,13),'Success',T(2027,1,15,13),'E4','','Held future or inconsistent refresh'),
    ('Notes','Optional','Other',48,T(2027,1,15,8),'Success',T(2027,1,15,8),'E5',4,'Fresh recorded'),
    ('Paid','Required','Finance',24,T(2027,1,15,9),'Success',T(2027,1,15,9),'','','Held missing evidence'),
    ('Dup','Required','Other',24,T(2027,1,15,10),'Success',T(2027,1,15,10),'E7','','Held duplicate source'),
    ('dup','Required','Other',24,T(2027,1,15,10),'Success',T(2027,1,15,10),'E8','','Held duplicate source'),
    ('Zero','Required','Finance',0,CUT,'Success',CUT,'E9',0,'Fresh recorded'),
    ('Other','Required','Other',24,None,'Unknown',None,'','','Held missing evidence')]
    groups=['Sales','Marketing','Finance','Other'];good='Fresh recorded'
    def expr(r):
      A,B,C,F,E,L,G,H=[f'{c}{r}' for c in 'ABCDEFGH']  # D age, E success, F state, G attempt
      Dd=f'D{r}';F=f'F{r}'
      E=f'E{r}';G=f'G{r}';H=f'H{r}'
      return ladder([(countid('A',A)+'>1','Held duplicate source'),(neg(valid_choice(B,['Required','Optional'])),'Held scope'),(missing(E,G,H),'Held missing evidence'),
        (neg(exact(F,q('Success'))),'Held latest attempt state'),(anyx(neg(tsvalid(E)),neg(tsvalid(G)),neg(tsvalid('Dashboard!$C$3')),neg(valid_num(Dd,'0','8760'))),'Held invalid time or threshold'),
        (anyx(E+'>Dashboard!$C$3',G+'>Dashboard!$C$3',E+'<>'+G),'Held future or inconsistent refresh'),
        (countid('H',H)+'>1','Held duplicate evidence'),
        (f'ROUND((Dashboard!$C$3-{E})*24,8)>ROUND({Dd},8)','Stale recorded')],good)
    count_req=f'COUNTIFS({rng("B")},"Required",{rng("J")},"?*")'
    fresh_req=f'COUNTIFS({rng("B")},"Required",{rng("J")},"{good}")'
    k=[metric('Required source rows reviewed','='+count_req,9,'i'),metric('Fresh required source rows','='+fresh_req,2,'i'),metric('Required stale / held','='+count_req+'-'+fresh_req,7,'i'),metric('Required fresh fraction',f'=IF({count_req}=0,"",{fresh_req}/{count_req})',2/9,'p'),metric('Optional source rows',f'=COUNTIFS({rng("B")},"Optional",{rng("J")},"?*")',1,'i')]
    gs,gv=grouped(rows,2,9,groups,[good,'Stale recorded','Held*'],'C','J')
    return make('Report Source Freshness Cutoff Gate','report-source-freshness-cutoff-gate','Recheck each manually recorded source refresh at the report cutoff. Freshness never proves data completeness or correctness.', ['Source alias','Scope','Source group','Max age hours','Latest successful refresh UTC','Latest attempt state','Latest attempt UTC','Run evidence alias','Recorded age hours','Review outcome'],rows,{8:(guard(lambda r:f'IF(OR(J{r}="{good}",J{r}="Stale recorded"),ROUND((Dashboard!$C$3-E{r})*24,8),"")'),cached(8)),9:(review_guard(expr,'H'),cached(9))},{1:options(['Required','Optional']),2:options(groups),3:positive(8760),4:tsopt(),5:options(['Success','Failed','Unknown']),6:tsopt()},{3:'n',4:'ts',6:'ts',8:'n'},k,groups,['Fresh','Stale','Held'],gs,gv,['Use one row per source, not one row per run. All UTC date-times, latest known successful refresh and latest attempt should match when the latest attempt succeeded. A failed newer attempt is held even when a previous success is within age. Enter timestamps with minutes; threshold may be fractional hours.','Optional sources are separate from required coverage; duplicate IDs, ambiguous dates, future refreshes and unknown evidence hold. This is a manually supplied snapshot, not a live monitoring connection.'],asof=CUT,chart_title='Recorded Freshness by Source Group')
def partitions():
    # One row per expected partition or unexpected receipt. Source+partition+period
    # forms a composite key. An expected inventory cannot be silently invented.
    p1,p2=D(2027,1,1),D(2027,1,8)
    rows=[
    ('P1','Sales','day1',p1,p2,'Required','Received','Sales','day1',p1,p2,'R1','sha-demo-1','Covered recorded'),
    ('P2','Sales','day2',p1,p2,'Required','Missing','','',None,None,'','','Missing recorded'),
    ('P3','Web','day1',p1,p2,'Required','Received','Web','day1',p1,p2,'R3','sha-demo-3','Held duplicate partition'),
    ('P4','Web','day1',p1,p2,'Required','Received','Web','day1',p1,p2,'R4','sha-demo-4','Held duplicate partition'),
    ('P5','Web','day2',p1,p2,'Required','Received','Web','day2',p2,D(2027,1,15),'R5','sha-demo-5','Held received period/key mismatch'),
    ('P6','Other','day3',p1,p2,'Unexpected','Received','Other','day3',p1,p2,'R6','sha-demo-6','Unexpected receipt'),
    ('P7','Sales','day3',p1,p2,'Required','Received','Sales','day3',p1,p2,'R7','','Held missing receipt evidence'),
    ('P8','Finance','day1',p1,p2,'Required','Received','Finance','day1',p1,p2,'R8','sha-demo-8','Covered recorded'),
    ('P9','Finance','day2',p1,p2,'Optional','Received','Finance','day2',p1,p2,'R9','sha-demo-9','Covered recorded'),
    ('P10','Other','day4',p1,p2,'Required','Received','Other','day4',p1,p2,'R8','sha-demo-10','Held repeated receipt reference'),
    ('P11','Other','bad-date',p2,p1,'Required','Missing','','',None,None,'','','Held invalid inventory period')]
    # R8 appears twice; both must hold.
    rows[7]=rows[7][:-1]+('Held repeated receipt reference',)
    groups=['Sales','Web','Finance','Other'];good='Covered recorded'
    def keydup(r):return group_count([('B',crit(f'B{r}')),('C',crit(f'C{r}')),('D',f'D{r}'),('E',f'E{r}')])
    def expr(r):
      A,B,C,Ds,E,F,G,H,I,J,K,L,M=[f'{c}{r}' for c in 'ABCDEFGHIJKLM']
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C),'Held missing source/partition'),(anyx(neg(valid_date(Ds)),neg(valid_date(E)),Ds+'>='+E),'Held invalid inventory period'),(keydup(r)+'>1','Held duplicate partition'),(neg(valid_choice(F,['Required','Optional','Unexpected'])),'Held inventory type'),(neg(valid_choice(G,['Received','Missing'])),'Held receipt state'),(allx(exact(G,q('Missing')),f'COUNTA(H{r}:M{r})>0'),'Held contradictory receipt evidence'),(exact(G,q('Missing')),'Missing recorded'),(missing(H,I,J,K,L,M),'Held missing receipt evidence'),(countid('L',L)+'>1','Held repeated receipt reference'),(anyx(neg(exact(B,H)),neg(exact(C,I)),Ds+'<>'+J,E+'<>'+K),'Held received period/key mismatch'),(exact(F,q('Unexpected')),'Unexpected receipt')],good)
    # Use unique groups: count distinct required partition keys (first physical row
    # and count duplicate occurrences as one held group). Only first row emits 1.
    def unique(r):
      c=group_count([('B',crit(f'B{r}')),('C',crit(f'C{r}'))])
      # expanding-range COUNTIFS compares literal escaped keys
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$C$6:C{r},{crit(f"C{r}")},$D$6:D{r},D{r},$E$6:E{r},E{r},$F$6:F{r},"Required")'
      return f'IF(F{r}<>"Required","",IF(OR(LEN(TRIM(B{r}&""))=0,LEN(TRIM(C{r}&""))=0,NOT({valid_date(f"D{r}")}),NOT({valid_date(f"E{r}")}),D{r}>=E{r}),"",IF({z}=1,1,0)))'
    # explicit expected marker for denominator (required valid distinct keys)
    marks=[1,1,1,0,1,'',1,1,'',1,'']
    rows=[row+(mark,) for row,mark in zip(rows,marks)]
    n='SUM('+rng('O')+')';cov=f'COUNTIFS({rng("F")},"Required",{rng("N")},"{good}",{rng("O")},1)'
    k=[metric('Distinct required partition keys','='+n,7,'i'),metric('Covered required keys','='+cov,1,'i'),metric('Required keys not covered','='+n+'-'+cov,6,'i'),metric('Required key coverage',f'=IF({n}=0,"",{cov}/{n})',1/7,'p'),metric('Unexpected receipt rows','='+row_count('N','Unexpected receipt'),1,'i'),metric('Invalid required key rows',f'=COUNTIFS({rng("F")},"Required",{rng("N")},"Held invalid inventory period")+COUNTIFS({rng("F")},"Required",{rng("N")},"Held missing source/partition")',1,'i')]
    gs,gv=grouped(rows,1,13,groups,[good,'Missing recorded','Held*'],'B','N')
    return make('Report Required Partition Coverage','report-required-partition-coverage','Compare explicit expected source partition keys against supplied receipt metadata. This flags evidence gaps, not underlying export integrity.', ['Row ID','Expected source','Partition key','Period start UTC','Period end UTC','Inventory type','Receipt state','Received source','Received partition','Received start UTC','Received end UTC','Receipt alias','Checksum / evidence alias','Review outcome','Unique required key marker'],rows,{13:(review_guard(expr,'M'),cached(13)),14:(checked_guard(unique,"N"),cached(14))},{1:options(groups),3:dateval(),4:dateval(),5:options(['Required','Optional','Unexpected']),6:options(['Received','Missing']),9:dateval(),10:dateval()},{3:'d',4:'d',9:'d',10:'d',14:'i'},k,groups,['Covered rows','Missing rows','Held rows'],gs,gv,['Use one row per expected source/key/half-open date period and recorded receipt. Record unexpected receipts as separate rows with inventory type Unexpected and corresponding facts. Duplicate/mismatched keys are held; required denominator uses distinct valid entered keys, not raw rows. Unknown/malformed key rows must be corrected before coverage is relied on.','Checksum field is only a manually supplied evidence reference, not an independently computed or verified hash. Missing receipt is not proof of non-delivery. Chart reports rows; KPI counts distinct required keys; optional and unexpected not included in required coverage.'],chart_title='Partition Evidence Review Rows by Source')
def acknowledgements():
    issue=T(2027,1,1,9);receipt=T(2027,1,1,10);ack=T(2027,1,1,11)
    groups=['Operations','Support','Finance','Other']
    good='Acknowledged recorded'
    rows=[
    ('A1','DOC1','Operations','R-2','RoleA',issue,'R-2',receipt,ack,'ISS1','ACK1',good),
    ('A2','DOC1','Support','R-2','RoleB',issue,'R-1',receipt,ack,'ISS1','ACK2','Held acknowledged revision mismatch'),
    ('A3','DOC2','Finance','R-1','RoleA',issue,'R-1',receipt,None,'ISS2','','Held missing acknowledgement evidence'),
    ('A4','DOC3','Operations','R-3','RoleA',issue,'R-3',receipt,T(2027,1,1,8),'ISS3','ACK4','Held chronology'),
    ('A5','DOC4','Other','R-2','RoleX',issue,'R-2',receipt,ack,'ISS4','ACK5','Held duplicate recipient assignment'),
    ('A6','DOC4','Other','R-2','RoleX',issue,'R-2',receipt,ack,'ISS4','ACK6','Held duplicate recipient assignment'),
    ('A7','DOC5','Operations','R-2','RoleX',issue,'R-2',receipt,ack,'ISS5','ACK7','Held conflicting authoritative issue'),
    ('A8','DOC5','Finance','R-3','RoleY',issue,'R-3',receipt,ack,'ISS6','ACK8','Held conflicting authoritative issue'),
    ('A9','DOC6','Support','R-1','RoleA',issue,'R-1',receipt,ack,'ISS7','ACK9',good)]
    def expr(r):
      A,B,C,Dd,E,F,G,H,I,J,K=[f'{c}{r}' for c in 'ABCDEFGHIJK']
      dup=group_count([('B',crit(B)),('E',crit(E))])
      docn=countid('B',B)
      same=group_count([('B',crit(B)),('D',crit(Dd)),('F',F),('J',crit(J))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,Dd,E,F,J),'Held missing issue evidence'),(anyx(neg(tsvalid(F)),F+'>Dashboard!$C$3',neg(tsvalid('Dashboard!$C$3'))),'Held invalid issue date'),(dup+'>1','Held duplicate recipient assignment'),(docn+'<>'+same,'Held conflicting authoritative issue'),(missing(G,H,I,K),'Held missing acknowledgement evidence'),(countid('K',K)+'>1','Held duplicate acknowledgement evidence'),(neg(exact(Dd,G)),'Held acknowledged revision mismatch'),(anyx(neg(tsvalid(H)),neg(tsvalid(I)),F+'>'+H,H+'>'+I,I+'>Dashboard!$C$3'),'Held chronology')],good)
    k=kpis('L',rows,11,good);k.append(metric('Acknowledged row fraction',f'=IF({all_assessed("L")}=0,"",{row_count("L",good)}/{all_assessed("L")})',2/9,'p'))
    gs,gv=grouped(rows,2,11,groups,[good,'Held*'],'C','L')
    return make('Controlled Document Distribution Acknowledgement','controlled-document-distribution-acknowledgement','Review whether each recorded assigned recipient acknowledged the exact currently issued revision in chronological order.', ['Assignment row ID','Document alias','Team','Current issued revision','Recipient alias','Issue UTC','Acknowledged revision','Receipt UTC','Acknowledgement UTC','Issue evidence alias','Acknowledgement evidence alias','Review outcome'],rows,{11:(review_guard(expr,'K'),cached(11))},{2:options(groups),5:tsopt(),7:tsopt(),8:tsopt()},{5:'ts',7:'ts',8:'ts'},k,groups,['Exact revision rows','Held rows'],gs,gv,['Enter one row per current document and recipient. Repeat identical current issued revision, issue timestamp and issue alias across recipients; contradictory authoritative issue details hold the entire document. Recipient aliases are fictional, not email addresses.','Acknowledgement alias is event-specific and must be distinct; all timestamps UTC no later than cutoff and issue ≤ receipt ≤ acknowledgement. Acknowledgement indicates a recorded event only, not that a person understood, read or approved the document.'],asof=CUT,chart_title='Document Acknowledgement Evidence by Team')
def retrieval():
    issue=T(2027,1,1,9);done=T(2027,1,2,10)
    groups=['Desk','Shared drive','Archive','Other'];good='Retrieval recorded'
    rows=[
    ('C1','DOC1','Desk','R1','R2',issue,'Withdrawn','',done,'EV1',good),
    ('C2','DOC1','Shared drive','R1','R2',issue,'Replaced','R2',done,'EV2',good),
    ('C3','DOC2','Desk','R1','R2',issue,'Replaced','R1',done,'EV3','Held replacement revision mismatch'),
    ('C4','DOC2','Archive','R1','R2',issue,'Unknown','',None,'','Held unresolved retrieval'),
    ('C5','DOC3','Other','R3','R3',issue,'Withdrawn','',done,'EV5','Held old/current revision identical'),
    ('C6','DOC4','Shared drive','R1','R2',issue,'Withdrawn','',T(2026,12,31,10),'EV6','Held chronology'),
    ('C7','DOC5','Desk','R2','R3',issue,'Withdrawn','',done,'EV7','Held duplicate copy ID'),
    ('c7','DOC5','Archive','R2','R3',issue,'Withdrawn','',done,'EV8','Held duplicate copy ID'),
    ('C9','DOC6','Desk','R1','R2',issue,'Withdrawn','',done,'EV9','Held repeated withdrawal evidence'),
    ('C10','DOC6','Archive','R1','R2',issue,'Withdrawn','',done,'EV9','Held repeated withdrawal evidence')]
    def expr(r):
      A,B,C,Dd,E,F,G,H,I,J=[f'{c}{r}' for c in 'ABCDEFGHIJ']
      same=group_count([('B',crit(B)),('E',crit(E)),('F',F)])
      return ladder([(countid('A',A)+'>1','Held duplicate copy ID'),(missing(B,C,Dd,E,F),'Held incomplete copy register'),(exact(Dd,E),'Held old/current revision identical'),(countid('B',B)+'<>'+same,'Held conflicting current issue'),(anyx(neg(tsvalid(F)),F+'>Dashboard!$C$3',neg(tsvalid('Dashboard!$C$3'))),'Held invalid issue timestamp'),(neg(valid_choice(G,['Withdrawn','Replaced'])),'Held unresolved retrieval'),(missing(I,J),'Held missing withdrawal evidence'),(countid('J',J)+'>1','Held repeated withdrawal evidence'),(anyx(neg(tsvalid(I)),I+'<'+F,I+'>Dashboard!$C$3'),'Held chronology'),(allx(exact(G,q('Replaced')),neg(exact(H,E))),'Held replacement revision mismatch'),(allx(exact(G,q('Withdrawn')),neg(blank(H))),'Held contradictory replacement evidence')],good)
    k=kpis('K',rows,10,good);k.append(metric('Recorded closure row fraction',f'=IF({all_assessed("K")}=0,"",{row_count("K",good)}/{all_assessed("K")})',2/10,'p'))
    gs,gv=grouped(rows,2,10,groups,[good,'Held*'],'C','K')
    return make('Superseded Document Copy Retrieval Audit','superseded-document-copy-retrieval-audit','Reconcile known old copy IDs to manually recorded withdrawal or replacement after an authoritative new issue; no file action.', ['Copy ID alias','Document alias','Location class','Old revision','Current issued revision','Current issue UTC','Disposition','Replacement revision','Recorded action UTC','Disposition evidence alias','Review outcome'],rows,{10:(review_guard(expr,'J'),cached(10))},{2:options(groups),5:tsopt(),6:options(['Withdrawn','Replaced','Unknown']),8:tsopt()},{5:'ts',8:'ts'},k,groups,['Closure recorded','Held rows'],gs,gv,['One row for each known old copy; repeat consistent document/current revision and issue time. Use a distinct copy alias, disposition evidence alias and UTC timestamps. Withdrawn must not claim a replacement; replaced must match current issued revision. Unknown action or duplicate records hold.','The dashboard only assesses entered copy-register rows, not all physical or digital copies in the world. It does not delete, revoke access, certify compliance or assert evidence truth.'],asof=CUT,chart_title='Recorded Copy Disposition by Location')
def dues():
    # One row per obligation with up to two explicit allocations; receipt IDs
    # may not be reused anywhere. Distinct receipts are allocation evidence, not cash.
    p=D(2027,1,1);p2=D(2027,2,1);groups=['INR','USD','EUR','GBP'];good='Exact allocation'
    # ID, member, period, currency, due state, due, proof, receipt1, member1, period1,currency1,amount1,status1, receipt2,.., total,outcome
    def row(i,m,c,state,amount,proof,r1=None,r2=None,result=None,total=''):
        return (i,m,p,c,state,amount,proof,*((r1 or ('','','','',None,''))),*((r2 or ('','','','',None,''))),total,result)
    def rec(id,m,c,a,period=p,state='Confirmed'):return (id,m,period,c,a,state)
    rows=[
      row('O1','MEM1','INR','Due',1000,'D1',rec('R1','MEM1','INR',400),rec('R2','MEM1','INR',600),good,1000),
      row('O2','MEM2','USD','Due',20,'D2',rec('R3','MEM2','USD',10),None,'Partial allocation',10),
      row('O3','MEM3','USD','Due',20,'D3',rec('R4','MEM3','USD',25),None,'Overallocated',25),
      row('O4','MEM4','INR','Waived',0,'D4',None,None,'Exempt recorded',''),
      row('O5','MEM5','EUR','Due',100,'D5',rec('R5','MEM5','USD',100),None,'Held allocation member/period/currency',''),
      row('O6','MEM6','EUR','Due',100,'D6',rec('R6','MEM6','EUR',100,p2),None,'Held allocation member/period/currency',''),
      row('O7','MEM7','INR','Due',100,'D7',rec('R7','MEM7','INR',100,state='Pending'),None,'Held unconfirmed receipt',''),
      row('O8','MEM8','INR','Due',100,'D8',rec('R8','MEM8','INR',100),None,'Held duplicate receipt alias',''),
      row('O9','MEM9','INR','Due',100,'D9',rec('R8','MEM9','INR',100),None,'Held duplicate receipt alias',''),
      row('O10','MEM10','USD','Due',20,'D10',None,None,'Partial allocation',0),
      row('O11','MEM11','USD','Exempt',0,'D11',rec('R11','MEM11','USD',5),None,'Held allocation against exempt',''),
      row('O12','MEM12','EUR','Unknown',None,'',None,None,'Held obligation evidence','')]
    def expr(r):
      A,B,C,Dd,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOPQRS']
      dup=group_count([('B',crit(B)),('C',C)])
      x=[]
      for ref,m,period,currency,amt,status in [(H,I,J,K,L,M),(N,O,P,Q,R,S)]:
        any_present=f'COUNTA({ref}:{status})>0'
        x += [(allx(any_present,missing(ref,m,period,currency,amt,status)),'Held incomplete allocation'),(allx(any_present,neg(exact(status,q('Confirmed')))),'Held unconfirmed receipt'),(allx(any_present,anyx(neg(exact(m,B)),period+'<>'+C,neg(exact(currency,Dd)))),'Held allocation member/period/currency'),(allx(any_present,neg(valid_num(amt))),'Held invalid allocation amount'),(allx(neg(blank(ref)),refs_unique(ref,['H','N'])+'>1'),'Held duplicate receipt alias')]
      return ladder([(countid('A',A)+'>1','Held duplicate obligation ID'),(missing(B,C,Dd,G),'Held obligation evidence'),(anyx(neg(valid_date(C)),neg(valid_choice(Dd,groups)),neg(valid_choice(E,['Due','Waived','Exempt'])),neg(valid_num(F))),'Held obligation evidence'),(dup+'>1','Held duplicate member-period obligation'),
       (allx(neg(exact(E,q('Due'))),anyx(F+'<>0',f'COUNTA(H{r}:S{r})>0')),'Held allocation against exempt'),(neg(exact(E,q('Due'))),'Exempt recorded')]+x+[(f'ROUND(SUM(L{r},R{r}),2)<ROUND(F{r},2)','Partial allocation'),(f'ROUND(SUM(L{r},R{r}),2)>ROUND(F{r},2)','Overallocated')],good)
    # no amounts aggregated across currencies. Dashboard counts reviewed cases.
    k=[metric('Obligation rows reviewed','='+all_assessed('U'),12,'i'),metric('Exact allocations','='+row_count('U',good),1,'i'),metric('Partial / overallocated',f'={row_count("U","Partial allocation")}+{row_count("U","Overallocated")}',3,'i'),metric('Exempt/waived evidence','='+row_count('U','Exempt recorded'),1,'i'),metric('Held rows','='+row_count('U','Held*'),7,'i')]
    gs=lambda r,j: ('='+group_count([('D',f'B{r}'),('U',q(good))]) if j==0 else ('='+group_count([('D',f'B{r}'),('U',q('Partial allocation'))])+'+'+group_count([('D',f'B{r}'),('U',q('Overallocated'))]) if j==1 else '='+group_count([('D',f'B{r}'),('U',q('Held*'))])))
    gv=lambda g,j:sum(x[3]==g and (x[20]==good if j==0 else x[20] in ('Partial allocation','Overallocated') if j==1 else x[20].startswith('Held')) for x in rows)
    return make('Membership Dues Evidence Allocation','membership-dues-evidence-allocation','Compare an explicit obligation record against up to two independent receipt allocation records. Each receipt alias may be allocated only once in this small-scope tracker.', ['Obligation alias','Member alias','Period start UTC','Currency','Obligation state','Recorded amount due','Obligation evidence alias','Receipt 1 alias','Receipt 1 member','Receipt 1 period','Receipt 1 currency','Receipt 1 amount','Receipt 1 state','Receipt 2 alias','Receipt 2 member','Receipt 2 period','Receipt 2 currency','Receipt 2 amount','Receipt 2 state','Recorded allocated amount','Review outcome'],rows,{19:(guard(lambda r:f'IF(OR(U{r}="{good}",U{r}="Partial allocation",U{r}="Overallocated"),ROUND(SUM(L{r},R{r}),2),"")'),cached(19)),20:(review_guard(expr,'S'),cached(20))},{2:dateval(),3:options(groups),4:options(['Due','Waived','Exempt','Unknown']),5:positive(1e8),9:dateval(),10:options(groups),11:positive(1e8),12:options(['Confirmed','Pending','Unknown']),15:dateval(),16:options(groups),17:positive(1e8),18:options(['Confirmed','Pending','Unknown'])},{2:'d',5:'a',9:'d',11:'a',15:'d',17:'a',19:'a'},k,groups,['Exact allocations','Partial / over','Held rows'],gs,gv,['Scope: one member and period-start key per obligation, max TWO distinct receipt allocations; a receipt alias may not be split across obligations and any reused alias holds both rows. For split receipts/more allocations, use a separate suitable ledger and reconcile manually, do not omit them. Both receipt member, period, currency, amount and Confirmed evidence must match. Compare amounts rounded to two decimal places; currencies must be explicit; customize the list and chart together if another currency is needed.','Waived/exempt requires 0 due, its own evidence and no receipt allocations. Blank receipts are treated as zero recorded allocations, not proof of nonpayment. No cross-currency amount totals, payments, collections, charging, enforcement, advice or accounting claim. Chart counts records, not money (exempt/waived cases shown separately in KPI).'],chart_title='Recorded Allocation Review Rows by Currency')
def roster():
    groups=['Club A','Club B','Club C','Other'];good='Status matched'
    t1=T(2027,1,1,9);t2=T(2027,1,10,9);t3=T(2027,1,12,9);future=T(2027,1,20,9)
    def row(m,g,snapshot,evidence,e1,e2=None,e3=None,expected='',futurecount='',outcome=''):
      return (m,g,snapshot,evidence,*e1,*(e2 or (None,'','')),*(e3 or (None,'','')),expected,futurecount,outcome)
    rows=[
      row('M1','Club A','Active','S1',(t1,'Join','E1'),expected='Active',futurecount=0,outcome=good),
      row('M2','Club A','Active','S2',(t1,'Join','E2'),(t2,'Pause','E3'),expected='Paused',futurecount=0,outcome='Status mismatch'),
      row('M3','Club B','Active','S3',(t1,'Join','E4'),(t2,'Pause','E5'),(t3,'Resume','E6'),expected='Active',futurecount=0,outcome=good),
      row('M4','Club B','Active','S4',(t1,'Join','E7'),(future,'Leave','E8'),expected='Active',futurecount=1,outcome=good),
      row('M5','Club A','Left','S5',(t1,'Join','E9'),(t2,'Leave','E10'),expected='Left',futurecount=0,outcome=good),
      row('M6','Club C','Active','S6',(t1,'Join','E11'),(t2,'Resume','E12'),outcome='Held unsupported transition'),
      row('M7','Club C','Active','S7',(t1,'Join','E13'),(t1,'Pause','E14'),outcome='Held event chronology'),
      row('M8','Other','Active','S8',(future,'Join','E15'),expected='Not yet joined',futurecount=1,outcome='Status mismatch'),
      row('M9','Other','Paused','S9',(t1,'Join','E16'),(t2,'Pause',''),outcome='Held incomplete event'),
      row('M10','Club C','Active','S10',(t1,'Join','E17'),outcome='Held duplicate member alias'),
      row('m10','Club C','Active','S11',(t1,'Join','E18'),outcome='Held duplicate member alias'),
      row('M11','Club B','Unknown','S12',(t1,'Join','E19'),outcome='Held snapshot evidence')]
    def event_state(c):return f'IF(OR({c}="Join",{c}="Resume"),"Active",IF({c}="Pause","Paused","Left"))'
    def gates(r):
      A,B,C,Dd,E,F,G,H,I,J,K,L,M=[f'{c}{r}' for c in 'ABCDEFGHIJKLM']
      p2=f'COUNTA(H{r}:J{r})>0';p3=f'COUNTA(K{r}:M{r})>0'
      validstep=lambda prior,new: anyx(allx(exact(prior,q('Join')),valid_choice(new,['Pause','Leave'])),allx(exact(prior,q('Resume')),valid_choice(new,['Pause','Leave'])),allx(exact(prior,q('Pause')),valid_choice(new,['Resume','Leave'])))
      pairs=[(countid('A',A)+'>1','Held duplicate member alias'),(anyx(missing(Dd),neg(valid_choice(C,['Active','Paused','Left','Not yet joined']))),'Held snapshot evidence'),(missing(E,F,G),'Held incomplete event'),
        (neg(exact(F,q('Join'))),'Held unsupported first event'),(allx(p2,missing(H,I,J)),'Held incomplete event'),(allx(p3,anyx(missing(K,L,M),neg(p2))),'Held incomplete event'),(anyx(neg(tsvalid(E)),neg(tsvalid('Dashboard!$C$3')),allx(p2,neg(tsvalid(H))),allx(p3,neg(tsvalid(K)))),'Held event timestamp'),
        (anyx(allx(p2,H+'<='+E),allx(p3,K+'<='+H)),'Held event chronology'),
        (anyx(allx(p2,neg(validstep(F,I))),allx(p3,neg(validstep(I,L)))),'Held unsupported transition')]
      pairs += [(anyx(refs_unique(G,['G','J','M'])+'>1',allx(p2,refs_unique(J,['G','J','M'])+'>1'),allx(p3,refs_unique(M,['G','J','M'])+'>1')),'Held repeated event evidence')]
      return pairs
    def expected(r):
      base=f'IF(E{r}>Dashboard!$C$3,"Not yet joined",IF(AND(ISNUMBER(K{r}),K{r}<=Dashboard!$C$3),{event_state("L"+str(r))},IF(AND(ISNUMBER(H{r}),H{r}<=Dashboard!$C$3),{event_state("I"+str(r))},"Active")))'
      s=base
      for test,_ in reversed(gates(r)):s=xif(test,'""',s)
      return s
    def outcome(r):return ladder(gates(r)+[(f'NOT(EXACT(C{r},N{r}))','Status mismatch')],good)
    k=[metric('Snapshot rows reviewed','='+all_assessed('P'),12,'i'),metric('Matching statuses','='+row_count('P',good),4,'i'),metric('Status mismatches','='+row_count('P','Status mismatch'),2,'i'),metric('Held rows','='+row_count('P','Held*'),6,'i'),metric('Future events (assessable rows)',f'=SUM({rng("O")})',2,'i')]
    gs,gv=grouped(rows,1,15,groups,[good,'Status mismatch','Held*'],'B','P')
    return make('Membership Roster Effective Status Reconcile','membership-roster-effective-status-reconcile','Compare snapshot roster status to an explicitly recorded chronological join/pause/resume/leave history as of the UTC cutoff.', ['Member alias','Group','Recorded snapshot status','Snapshot evidence alias','Event 1 UTC','Event 1 type','Event 1 alias','Event 2 UTC','Event 2 type','Event 2 alias','Event 3 UTC','Event 3 type','Event 3 alias','Expected status','Future events','Review outcome'],rows,{13:(guard(expected),cached(13)),14:(guard(lambda r:f'IF(N{r}="","",--(E{r}>Dashboard!$C$3)+IF(ISNUMBER(H{r}),--(H{r}>Dashboard!$C$3),0)+IF(ISNUMBER(K{r}),--(K{r}>Dashboard!$C$3),0))'),cached(14)),15:(review_guard(outcome,'M'),cached(15))},{1:options(groups),2:options(['Active','Paused','Left','Not yet joined','Unknown']),4:tsopt(),5:options(['Join','Pause','Resume','Leave']),7:tsopt(),8:options(['Pause','Resume','Leave']),10:tsopt(),11:options(['Pause','Resume','Leave'])},{4:'ts',7:'ts',10:'ts',14:'i'},k,groups,['Matched','Mismatch','Held'],gs,gv,['One row per member alias and snapshot as of Dashboard cutoff. This lightweight kit accepts only 1–3 explicitly recorded events, beginning with Join. Join/Resume → Pause/Leave; Pause → Resume/Leave; Leave terminates this history. Rejoin, complex longer histories or missing baseline must be reviewed separately rather than truncating events.','Enter UTC timestamps strictly increasing; same-time/conflicting/duplicate evidence is held. Valid future events are counted but excluded from effective status. No use of payment/attendance as a proxy, no live membership access actions or personal data.'],asof=CUT,chart_title='Recorded Roster Status Review by Group')
if __name__=='__main__':
    refs=['https://n8n.io/workflows/6190-postgres-data-freshness-monitoring-with-email-alerts/','https://n8n.io/workflows/22420-monitor-workflow-health-with-n8n-executions-data-tables-and-slack-alerts/','https://www.etsy.com/listing/4586222495/document-control-register-template-for','https://www.smartsheet.com/content/document-control-templates','https://www.etsy.com/listing/4531696138/membership-tracker-google-sheets','https://payhip.com/b/5GDO9']
    results=[]
    for fn,ref in zip((freshness,partitions,acknowledgements,retrieval,dues,roster),refs):
      entry=fn();entry.update(workflow_family=entry['slug'],demand_reference=ref,dedup_note='Matching workflows in other formats are format variants, not additional unique families.')
      results.append(entry)
    (OUT/'manifest.json').write_text(json.dumps(results,indent=2)+'\n')
