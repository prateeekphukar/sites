#!/usr/bin/env python3
"""Six original trip records, book identity and scan inventory reconciliation spreadsheet templates by Peedeefff; requires XlsxWriter."""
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
            for word in ('Shares matched','Transfer recorded','Opening valid','Identity matched','Volume covered','Page matched','Field matched'):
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
            dash.write_formula(i,c+2,gs(i+1,c),styles['p' if chart_pct else 'n','calc'],gv(g,c))
    chart=wb.add_chart({'type':'column'})
    for j in range(len(series)):
        opts={'name':['Dashboard',gr-1,j+2],'categories':['Dashboard',gr,1,gr+len(groups)-1,1],
            'values':['Dashboard',gr,j+2,gr+len(groups)-1,j+2],'fill':{'color':[teal,'#F3AC58','#617E93'][j]},'border':{'none':True}}
        opts['values_data']=[None if gv(g,j)=='' else gv(g,j) for g in groups]
        chart.show_blanks_as('gap')
        chart.add_series(opts)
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
def counts(rows,groupidx,stateidx,groups,groupcol,statuscol,good):
    return status_chart(groupcol,statuscol,good),status_cache(rows,groupidx,stateidx,good)
def positive_int(c):return valid_num(c,'1','100000000',True)
def nonnegative_int(c):return valid_num(c,'0','100000000',True)
def signed_int(c):return valid_num(c,'-100000000','100000000',True)
def shares():
    groups=['USD','EUR','INR']; good='Shares matched'
    # Fixed three participants per expense; payer must be one of them.
    rows=[
     ('R1','E1','V1','P1','USD',1000,'P1',400,'P2',600,'P3',0,'EV1',good),
     ('R2','E2','V1','P2','INR',500,'P1',200,'P2',300,'','', 'EV2',good),
     ('R3','E3','V1','P1','USD',1000,'P1',100,'P2',200,'','', 'EV3','Held share total mismatch'),
     ('R4','E4','V1','P1','USD',1000,'P1',500,'P1',500,'','', 'EV4','Held duplicate participant'),
     ('R5','E5','V2','P1','EUR',10,'P1',10,'','', '','', 'EV5','Held duplicate expense'),
     ('R6','E5','V2','P1','EUR',10,'P1',10,'','', '','', 'EV6','Held duplicate expense'),
     ('R7','E6','V1','P2','INR',100,'P1',100,'','', '','', 'EV7','Held payer not in shares'),
     ('R8','E7','V1','P1','USD',100,'P1','', 'P2',100,'','', 'EV8','Held invalid share'),
     ('R9','E8','V1','P1','EUR',0,'P1',0,'','', '','', 'EV9','Held invalid paid amount'),
     ('','E9','V1','P1','USD',100,'P1',100,'','', '','', 'EV10','Held missing record ID'),
     ('R11','E10','V1','P1','USD',100,'P1',100,'','', '','', '','Held incomplete expense')]
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M=[f'{c}{r}' for c in 'ABCDEFGHIJKLM']
      dup=countid('B',B)
      p2=neg(blank(I));p3=neg(blank(K))
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,M),'Held incomplete expense'),(dup+'>1','Held duplicate expense'),(countid('M',M)+'>1','Held repeated evidence'),(neg(valid_choice(E,groups)),'Held currency'),(neg(positive_int(F)),'Held invalid paid amount'),(anyx(blank(G),neg(nonnegative_int(H)),allx(p2,neg(nonnegative_int(J))),allx(p3,neg(nonnegative_int(L))),allx(blank(I),neg(blank(J))),allx(blank(K),neg(blank(L)))),'Held invalid share'),(anyx(allx(p2,exact(G,I)),allx(p3,exact(G,K)),allx(p2,p3,exact(I,K))),'Held duplicate participant'),(neg(anyx(exact(D,G),allx(p2,exact(D,I)),allx(p3,exact(D,K)))),'Held payer not in shares'),(f'SUM(H{r},J{r},L{r})<>F{r}','Held share total mismatch')],good)
    rows=[x+((600,-600,0) if x[0]=='R1' else (-200,200,'') if x[0]=='R2' else ('','','')) for x in rows]
    k=kpis('N',rows,13,good);gs,gv=counts(rows,4,13,groups,'E','N',good)
    return make('Trip Expense Explicit Share Reconcile','trip-expense-explicit-share-reconcile','Reconcile one versioned paid expense to explicitly recorded shares in the same declared currency and minor units.', ['Row ID','Expense ID','Version','Payer alias','Currency','Paid minor units','Participant 1','Share 1 minor units','Participant 2','Share 2 minor units','Participant 3','Share 3 minor units','Evidence alias','Review outcome','Participant 1 net','Participant 2 net','Participant 3 net'],rows,{13:(review_guard(expr,'M'),cached(13)),14:(guard(lambda r:f'IF(N{r}="{good}",IF(EXACT(D{r},G{r}),F{r},0)-H{r},"")'),cached(14)),15:(guard(lambda r:f'IF(AND(N{r}="{good}",LEN(TRIM(I{r}&""))>0),IF(EXACT(D{r},I{r}),F{r},0)-J{r},"")'),cached(15)),16:(guard(lambda r:f'IF(AND(N{r}="{good}",LEN(TRIM(K{r}&""))>0),IF(EXACT(D{r},K{r}),F{r},0)-L{r},"")'),cached(16))},{4:options(groups),5:integer(100000000),7:integer(100000000),9:integer(100000000),11:integer(100000000)},{5:'i',7:'i',9:'i',11:'i',14:'i',15:'i',16:'i'},k,groups,['Matched expense rows','Held expense rows'],gs,gv,['One row per expense ID and its authoritative current revision, one explicit payer and one shared declared currency. One to three unique participant aliases; payer must be included; all amounts are integer minor units of that currency. Explicit zero share accepted; enter no value for unused participant/amount pairs. More than three participants require another complete ledger, never truncate.','Participant net = amount paid by that participant minus its explicit share, in the same row currency/minor units; nets sum zero. No implied or calculated fair split, rounding, currency conversion, transfer, payment or actual receipt validation. Duplicate expense IDs (including differing revisions) held as ambiguous. Chart counts rows by currency, not sums of unlike money.'],chart_title='Recorded Expense Review Rows by Currency')
def settlement():
    groups=['P1','P2','P3','P4'];good='Transfer recorded'; opening='Opening valid'
    t=T(2027,1,10,12)
    rows=[
     ('O1','Opening','USD','P1',-600,'','','',None,'OP1',opening,'Opening accepted'),
     ('O2','Opening','USD','P2',400,'','','',None,'OP2',opening,'Opening accepted'),
     ('O3','Opening','USD','P3',200,'','','',None,'OP3',opening,'Opening accepted'),
     ('T1','Transfer','USD','','','P1','P2',200,t,'EV1','Transfer valid',good),
     ('T2','Transfer','USD','','','P1','P3',100,t,'EV2','Transfer valid',good),
     ('T3','Transfer','USD','','','P1','P1',20,t,'EV3','Held self transfer','Held transfer or roster'),
     ('T4','Transfer','EUR','','','P1','P2',100,t,'EV4','Held currency mismatch','Held transfer or roster'),
     ('T5','Transfer','USD','','','P1','P4',100,t,'EV5','Transfer valid','Held transfer or roster'),
     ('T6','Transfer','USD','','','P1','P2',100,T(2027,1,20,12),'EV6','Held timestamp','Held transfer or roster'),
     ('T7','Transfer','USD','','','P1','P2',100,t,'EV7','Held repeated evidence','Held transfer or roster'),
     ('T8','Transfer','USD','','','P2','P3',50,t,'EV7','Held repeated evidence','Held transfer or roster'),
     ('','Transfer','USD','','','P2','P1',50,t,'EV9','Held missing record ID','Held transfer or roster')]
    def expr(r):
      A,B,C,D,E,F,G,H,I,J=[f'{c}{r}' for c in 'ABCDEFGHIJ']
      od=group_count([('B',q('Opening')),('D',crit(D))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(neg(valid_choice(B,['Opening','Transfer'])),'Held record type'),(anyx(blank(J),blank(C)),'Held missing evidence'),(neg(exact(C,'$C$6')),'Held currency mismatch'),(neg(valid_choice(C,['USD','INR','EUR'])),'Held invalid currency'),(countid('J',J)+'>1','Held repeated evidence'),(allx(exact(B,q('Opening')),anyx(blank(D),neg(signed_int(E)),f'COUNTA(F{r}:I{r})>0',od+'>1')),'Held invalid opening'),(exact(B,q('Opening')),opening),(anyx(f'COUNTA(D{r}:E{r})>0',missing(F,G),neg(positive_int(H))),'Held invalid transfer'),(exact(F,G),'Held self transfer'),(anyx(neg(tsvalid(I)),neg(tsvalid('Dashboard!$C$3')),I+'>Dashboard!$C$3'),'Held timestamp')],'Transfer valid')
    validroster=f'AND(COUNTIF({rng("B")},"Opening")>0,COUNTIF({rng("B")},"Opening")=COUNTIF({rng("K")},"{opening}"),SUMIF({rng("B")},"Opening",{rng("E")})=0)'
    def final(r):
      P=group_count([('B',q('Opening')),('D',crit(f'F{r}')),('K',q(opening))])
      Q=group_count([('B',q('Opening')),('D',crit(f'G{r}')),('K',q(opening))])
      return f'IF(B{r}="Opening",IF({validroster},"Opening accepted","Held opening roster"),IF(AND(K{r}="Transfer valid",{validroster},{P}=1,{Q}=1),"{good}","Held transfer or roster"))'
    k=[metric('Record rows reviewed','='+all_assessed('L'),12,'i'),metric('Accepted opening rows','='+row_count('L','Opening accepted'),3,'i'),metric('Transfers recorded','='+row_count('L',good),2,'i'),metric('Held records','='+row_count('L','Held*'),7,'i'),metric('Net total (valid roster only)',f'=IF({validroster},SUMIF({rng("L")},"Opening accepted",{rng("E")})+SUMIF({rng("L")},"{good}",{rng("H")})-SUMIF({rng("L")},"{good}",{rng("H")}),"")',0,'i')]
    def gs(r,j):
      count=f'COUNTIFS({rng("D")},B{r},{rng("L")},"Opening accepted")'; op=f'SUMIFS({rng("E")},{rng("D")},B{r},{rng("L")},"Opening accepted")'
      inc=f'SUMIFS({rng("H")},{rng("F")},B{r},{rng("L")},"{good}")'; dec=f'SUMIFS({rng("H")},{rng("G")},B{r},{rng("L")},"{good}")'
      return f'=IF({count}=0,"",{op if j==0 else op+"+"+inc+"-"+dec})'
    gv=lambda g,j:([[-600,400,200,''],[-300,200,100,'']][j])[groups.index(g)]
    return make('Trip Settlement Record Balance Reconcile','trip-settlement-record-balance-reconcile','Reconcile an explicitly recorded opening net roster and later distinct transfers at a cutoff; never suggest or perform payments.', ['Record ID','Record type','Currency','Opening participant','Opening net minor units','Transfer payer','Transfer payee','Transfer minor units','Transfer UTC','Evidence alias','Input review','Record outcome'],rows,{10:(review_guard(expr,'J'),cached(10)),11:(checked_guard(final,'K'),cached(11))},{1:options(['Opening','Transfer']),2:options(['USD','INR','EUR']),4:{'validate':'integer','criteria':'between','minimum':-100000000,'maximum':100000000},7:integer(100000000),8:tsopt()},{4:'i',7:'i',8:'ts'},k,groups,['Approved opening net','Net after accepted records'],gs,gv,['Enter all approved opening roster rows FIRST, beginning at row 6 (C6 declares the currency), one participant and signed integer net each with evidence; leave transfer fields blank. Opening net total must equal exactly zero. Transfer rows enter distinct payer/payee from approved roster, positive integer minor units and evidence, timestamp at/before cutoff; opening fields blank. All records single currency and one approved opening snapshot/version per workbook (evidence alias identifies that snapshot); invalid roster blocks transfers. User must not mix revisions or different opening dates. Only later recorded transfers should be entered, with cutoff applied.','Sign convention is user-supplied opening net (negative owes; positive is owed). Recorded transfer adds amount to payer net and subtracts from payee. No suggestions or execution, no actual bank data or FX. Chart shows four editable participant labels in Dashboard; replace labels to display other valid roster participants. Unknown/non-roster label yields blank.'],asof=CUT,chart_title='Recorded Net in Declared Minor Units (blank = no roster entry)')
def books():
    groups=['Hardback','Paperback','Digital','Other'];good='Identity matched'
    rows=[
     ('R1','W1','E1','C1','Hardback','EN','978-1234567890','Owned','EV1','9781234567890',good),
     ('R2','W1','E1','C2','Hardback','EN','9781234567890','Owned','EV2','9781234567890',good),
     ('R3','W2','E2','','Paperback','EN','','Wishlist','EV3','','Wishlist recorded'),
     ('R4','W3','E3','C3','Paperback','EN','','Owned','EV4','','Held duplicate copy'),
     ('R5','W3','E3','C3','Paperback','EN','','Owned','EV5','','Held duplicate copy'),
     ('R6','W4','E4','C4','Digital','EN','','Owned','EV6','','Held conflicting edition'),
     ('R7','W4','E4','C5','Digital','FR','','Owned','EV7','','Held conflicting edition'),
     ('R8','W5','E5','C6','Hardback','EN','bad-id','Owned','EV8','','Held invalid ISBN format'),
     ('R9','W6','E6','','Other','EN','','Unknown','EV9','','Held unknown ownership'),
     ('','W7','E7','C7','Paperback','EN','','Owned','EV10','','Held missing record ID'),
     ('R11','W8','E8','','Paperback','EN','','Owned','EV11','','Held missing copy'),
     ('R12','W9','E9','C9','Hardback','EN','9781111111111','Owned','EV12','9781111111111','Held conflicting edition'),
     ('','W10','E10','C10','Hardback','EN','978-1111111111','Owned','EV13','9781111111111','Held missing record ID'),
     ('R14','W11','E11','C11','Digital','EN','','Owned','EV14','','Held repeated evidence'),
     ('R15','W12','E12','C12','Digital','EN','','Owned','EV14','','Held repeated evidence')]
    def norm(r):return f'UPPER(SUBSTITUTE(SUBSTITUTE(G{r}&"","-","")," ",""))'
    def isbn_ok(r):
      s=norm(r);return f'IF({blank(f"G{r}")},TRUE,IF(LEN({s})=13,IFERROR(TEXT(VALUE({s}),"0000000000000")={s},FALSE),IF(LEN({s})=10,AND(IFERROR(TEXT(VALUE(LEFT({s},9)),"000000000")=LEFT({s},9),FALSE),OR(RIGHT({s},1)="X",IFERROR(TEXT(VALUE(RIGHT({s},1)),"0")=RIGHT({s},1),FALSE))),FALSE)))'
    # ISBN normalization formula only for valid syntax; metadata comparison allows absent ISBN.
    def expr(r):
      A,B,C,D,E,F,G,H,I,J=[f'{c}{r}' for c in 'ABCDEFGHIJ']
      same=group_count([('C',crit(C)),('B',crit(B)),('E',crit(E)),('F',crit(F))])
      isbn_same=group_count([('C',crit(C)),('J',crit(J))])
      isbn_pop=group_count([('C',crit(C)),('J','"?*"')])
      isbn_all=countid('J',J); isbn_edition=group_count([('J',crit(J)),('C',crit(C)),('B',crit(B)),('E',crit(E)),('F',crit(F))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,E,F,I),'Held incomplete identity'),(neg(valid_choice(E,groups)),'Held binding'),(neg(isbn_ok(r)),'Held invalid ISBN format'),(anyx(countid('C',C)+'<>'+same,allx(neg(blank(J)),isbn_same+'<>'+isbn_pop),allx(neg(blank(J)),isbn_all+'<>'+isbn_edition)),'Held conflicting edition'),(countid('I',I)+'>1','Held repeated evidence'),(neg(valid_choice(H,['Owned','Wishlist','Unknown'])),'Held ownership state'),(exact(H,q('Unknown')),'Held unknown ownership'),(allx(exact(H,q('Wishlist')),neg(blank(D))),'Held wishlist copy conflict'),(exact(H,q('Wishlist')),'Wishlist recorded'),(blank(D),'Held missing copy'),(countid('D',D)+'>1','Held duplicate copy')],good)
    k=[metric('Record rows reviewed','='+all_assessed('K'),15,'i'),metric('Matching owned copy rows','='+row_count('K',good),2,'i'),metric('Wishlist rows','='+row_count('K','Wishlist recorded'),1,'i'),metric('Held rows','='+row_count('K','Held*'),12,'i')]
    gs,gv=grouped(rows,4,10,groups,[good,'Wishlist recorded','Held*'],'E','K')
    return make('Book Edition Copy Identity Reconcile','book-edition-copy-identity-reconcile','Keep distinct owned copy IDs separate from edition/work metadata, wishlist and unknown states. Optional ISBN format normalization only.', ['Record ID','Work alias','Edition alias','Copy alias','Binding','Language alias','Optional ISBN text','Ownership state','Evidence alias','Normalized ISBN text','Review outcome'],rows,{9:((lambda r:f'=IF(AND({neg(blank(f"G{r}"))},{isbn_ok(r)}),{norm(r)},"")'),cached(9)),10:(review_guard(expr,'I'),cached(10))},{4:options(groups),7:options(['Owned','Wishlist','Unknown'])},{},k,groups,['Owned copy matched','Wishlist','Held'],gs,gv,['One row per known copy or desired edition record. Owned requires distinct copy ID, wishlist must leave copy ID blank. Edition aliases must consistently describe one work, binding and language. Enter ISBN as text; spaces/hyphens removed, optional 10-character (last digit or X) or 13-digit format only. Nonblank conflicting ISBNs for same edition or the same normalized ISBN assigned inconsistent edition/work/binding/language hold; missing optional ISBN does not establish identity. No checksum/external lookup.','Distinct copy IDs of same consistent edition are legitimate. Duplicate copy IDs held even if metadata matches. Unknown and missing evidence are not owned. Chart counts rows (not unique works). No actual book text, artwork, ISBN verification, valuation, price, purchase or library access.'],chart_title='Recorded Copy Identity Review by Binding')
def volume():
    groups=['Series A','Series B','Series C','Series D'];good='Volume covered'
    rows=[
     ('R1','Series A','V1','1','ED1','Required','Owned','1','ED1','C1','EV1',good,1,'Covered key'),
     ('R2','Series A','V1','1','ED1','Required','Owned','1','ED1','C2','EV2',good,0,'Covered key'),
     ('R3','Series A','V1','2','ED2','Required','Borrowed','2','ED2','C3','EV3','Not owned recorded',1,'Uncovered key'),
     ('R4','Series A','V1','3','ED3','Required','Wishlist','3','ED3','','EV4','Not owned recorded',1,'Uncovered key'),
     ('R5','Series B','V1','1','ED1','Required','Owned','1','ED2','C4','EV5','Held edition/volume mismatch',1,'Uncovered key'),
     ('R6','Series B','V1','2','ED2','Required','Owned','2','ED2','C5','EV6','Held reused copy',1,'Uncovered key'),
     ('R7','Series B','V1','3','ED3','Required','Owned','3','ED3','C5','EV7','Held reused copy',1,'Uncovered key'),
     ('R8','Series C','V1','1','ED1','Optional','Owned','1','ED1','C6','EV8',good,'',''),
     ('R9','Series C','V1','2','ED2','Required','Unknown','','','','','Held unknown ownership',1,'Uncovered key'),
     ('','Series A','V1','4','ED4','Required','Owned','4','ED4','C7','EV9','Held missing record ID',1,'Uncovered key'),
     ('R11','Series C','V1','','ED2','Required','Owned','','ED2','C8','EV10','Held missing inventory key','','')]
    def keyfields(r):return [('B',crit(f'B{r}')),('C',crit(f'C{r}')),('D',crit(f'D{r}')),('E',crit(f'E{r}'))]
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K=[f'{c}{r}' for c in 'ABCDEFGHIJK']
      same=group_count(keyfields(r)); role=group_count(keyfields(r)+[('F',crit(F))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,E),'Held missing inventory key'),(neg(valid_choice(F,['Required','Optional'])),'Held inventory role'),(same+'<>'+role,'Held conflicting inventory role'),(neg(valid_choice(G,['Owned','Borrowed','Wishlist'])),'Held unknown ownership'),(missing(H,I,K),'Held missing observation evidence'),(anyx(neg(exact(D,H)),neg(exact(E,I))),'Held edition/volume mismatch'),(allx(exact(G,q('Owned')),blank(J)),'Held missing copy'),(allx(neg(blank(J)),countid('J',J)+'>1'),'Held reused copy'),(exact(G,q('Owned')),good)],'Not owned recorded')
    def mark(r):
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$C$6:C{r},{crit(f"C{r}")},$D$6:D{r},{crit(f"D{r}")},$E$6:E{r},{crit(f"E{r}")},$F$6:F{r},"Required")'
      return f'IF(OR(F{r}<>"Required",{missing(f"B{r}",f"C{r}",f"D{r}",f"E{r}")}),"",IF({z}=1,1,0))'
    def status(r):
      covered=group_count(keyfields(r)+[('L',q(good))]); held=group_count(keyfields(r)+[('L',q('Held*'))])
      return f'IF(ISNUMBER(M{r}),IF(AND({covered}>0,{held}=0),"Covered key","Uncovered key"),"")'
    n=f'SUM({rng("M")})';cov=f'COUNTIFS({rng("M")},1,{rng("N")},"Covered key")'
    k=[metric('Distinct required volume keys','='+n,8,'i'),metric('Covered required keys','='+cov,1,'i'),metric('Uncovered required keys','='+n+'-'+cov,7,'i'),metric('Required coverage',f'=IF({n}=0,"",{cov}/{n})',1/8,'p'),metric('Held review rows','='+row_count('L','Held*'),6,'i')]
    def gs(r,j):
      den=f'SUMIF({rng("B")},B{r},{rng("M")})';num=f'COUNTIFS({rng("B")},B{r},{rng("M")},1,{rng("N")},"Covered key")'
      return f'=IF({den}=0,"",{num}/{den})'
    gv=lambda g,j:[.25,0,0,''][groups.index(g)]
    return make('Book Series Volume Ownership Coverage','book-series-volume-ownership-coverage','Check versioned required series/volume/edition keys against explicitly recorded matching owned copy evidence.', ['Record ID','Series alias','Inventory version','Volume alias','Required edition','Inventory role','Observed ownership','Observed volume','Observed edition','Copy alias','Observation evidence','Review outcome','Required key marker','Key coverage outcome'],rows,{11:(review_guard(expr,'K'),cached(11)),12:(checked_guard(mark,'L'),cached(12)),13:(checked_guard(status,'L'),cached(13))},{1:options(groups),5:options(['Required','Optional']),6:options(['Owned','Borrowed','Wishlist','Unknown'])},{12:'i'},k,groups,['Owned required key fraction'],gs,gv,['Inventory keys are explicit series/version/volume/required edition aliases; only observations from that same inventory version may be entered, not separately established by workbook; include EVERY required key even if observation unknown. One row per observed distinct copy, or one row for unknown inventory key. Several distinct owned copies of same volume count as one key. Duplicate copy aliases anywhere hold affected keys; mixed role holds. Optional keys excluded from denominator.','Known required key survives missing administrative row ID, but stays held; any held row for a key prevents coverage. Borrowed/wishlist are not owned. Zero required keys means blank, not 0%. No book text, art, lookup, purchases, physical ownership or completion assurance. Chart group labels editable.'],chart_title='Recorded Owned Required-Key Coverage (blank = no keys)',chart_pct=True)
def pages():
    groups=['Doc A','Doc B','Doc C','Doc D','Doc E','Doc F','Doc G']; good='Page matched'; swapped='Order mismatch'
    rows=[
     ('R1','Doc A','V1',2,1,'V1',1,1,'EV1',good,'Document order matched',1),
     ('R2','Doc A','V1',2,2,'V1',2,2,'EV2',good,'Document order matched',0),
     ('R3','Doc B','V1',2,1,'V1',1,2,'EV3',swapped,'Order mismatch document',1),
     ('R4','Doc B','V1',2,2,'V1',2,1,'EV4',swapped,'Order mismatch document',0),
     ('R5','Doc C','V1',2,1,'V1',1,1,'EV5',good,'Held document coverage',1),
     ('R6','Doc D','V1',1,1,'V1',1,1,'EV6','Held duplicate source/position','Held document coverage',1),
     ('R7','Doc D','V1',1,1,'V1',1,1,'EV7','Held duplicate source/position','Held document coverage',0),
     ('R8','Doc E','V1',1,1,'V0',1,1,'EV8','Held wrong revision','Held document coverage',1),
     ('R9','Doc F','V1',0,1,'V1',1,1,'EV9','Held invalid expected count','Held document coverage',1),
     ('','Doc G','V1',1,1,'V1',1,1,'EV10','Held missing record ID','Held document coverage',1)]
    def expr(r):
      A,B,C,D,E,F,G,H,I=[f'{c}{r}' for c in 'ABCDEFGHI']
      cnt=countid('B',B);same=group_count([('B',crit(B)),('C',crit(C)),('D',D)])
      dupE=group_count([('B',crit(B)),('E',E)]);dupG=group_count([('B',crit(B)),('G',G)]);dupH=group_count([('B',crit(B)),('H',H)])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C),'Held missing inventory'),(neg(valid_num(D,'1','200',True)),'Held invalid expected count'),(cnt+'<>'+same,'Held conflicting document inventory'),(anyx(neg(valid_num(E,'1',D,True)),neg(valid_num(G,'1',D,True)),neg(valid_num(H,'1',D,True))),'Held ordinal out of bounds'),(missing(F,I),'Held incomplete observation'),(neg(exact(C,F)),'Held wrong revision'),(anyx(dupE+'>1',dupG+'>1',dupH+'>1'),'Held duplicate source/position'),(E+'<>'+G,'Held source ordinal mismatch'),(H+'<>'+E,swapped)],good)
    def doc(r):
      n=countid('B',f'B{r}');m=group_count([('B',crit(f'B{r}')),('J',q(good))]);s=group_count([('B',crit(f'B{r}')),('J',q(swapped))])
      return f'IF(OR({blank(f"B{r}")},NOT({valid_num(f"D{r}","1","200",True)}),{n}<>D{r},{n}<>({m}+{s})),"Held document coverage",IF({s}>0,"Order mismatch document","Document order matched"))'
    def mark(r):return f'IF({blank(f"B{r}")},"",IF(COUNTIF($B$6:B{r},{crit(f"B{r}")})=1,1,0))'
    n=f'SUM({rng("L")})'
    k=[metric('Known document IDs','='+n,7,'i'),metric('Documents complete and ordered',f'=COUNTIFS({rng("L")},1,{rng("K")},"Document order matched")',1,'i'),metric('Documents complete but reordered',f'=COUNTIFS({rng("L")},1,{rng("K")},"Order mismatch document")',1,'i'),metric('Held document IDs',f'=COUNTIFS({rng("L")},1,{rng("K")},"Held document coverage")',5,'i'),metric('Held page review rows','='+row_count('J','Held*'),5,'i')]
    gs,gv=grouped(rows,1,9,groups,[good,swapped,'Held*'],'B','J')
    return make('Scan Page Order Completeness Reconcile','scan-page-order-completeness-reconcile','Compare required source ordinals with explicitly recorded exported positions against the declared versioned document count.', ['Row ID','Document alias','Expected revision','Expected page count','Expected source ordinal','Observed revision','Observed source ordinal','Exported position','Evidence alias','Page review','Document review','Known document marker'],rows,{9:(review_guard(expr,'I'),cached(9)),10:(checked_guard(doc,'J'),cached(10)),11:(checked_guard(mark,'J'),cached(11))},{3:integer(200),4:integer(200),6:integer(200),7:integer(200)},{3:'i',4:'i',6:'i',7:'i',11:'i'},k,groups,['Page matched','Order mismatch','Held page rows'],gs,gv,['Use one row per expected source ordinal 1..N, repeated consistent expected page count/revision across document ID. Only one authoritative revision per document; include every expected ordinal and any extra observations (hold out-of-bounds). Record observed revision, source ordinal and export position separately. N=1..200, limited by tracker capacity. A document can be complete but reordered when recorded positions are a permutation of 1..N. Any invalid/duplicate/extra/missing ordinal or evidence holds whole document.','A missing row cannot be discovered beyond N supplied; missing count/zero not a valid empty scan. Known document IDs retain denominator on missing administrative row ID. User supplies metadata only; no file reading, OCR, image generation, page-order transformation, scan verification or physical guarantee. Chart shows editable document aliases; KPIs cover all entered rows.'],chart_title='Recorded Page Review Rows by Document')
def index():
    groups=['Doc A','Doc B','Doc C','Doc D'];good='Field matched'
    rows=[
     ('R1','Doc A','V1','Title','Required','Value','A','V1','Value','A','EV1',good,1),
     ('R2','Doc A','V1','Code','Required','Explicit empty','','V1','Explicit empty','','EV2',good,1),
     ('R3','Doc A','V1','Date','Required','Value','Z','V1','Value','z','EV3','Field mismatch',1),
     ('R4','Doc A','V1','Label','Optional','Value','K','V1','Value','K','EV4',good,''),
     ('R5','Doc B','V1','Title','Required','Value','B','V0','Value','B','EV5','Held wrong revision',1),
     ('R6','Doc B','V1','Code','Required','Value','C','V1','Unknown','','','Held unknown capture state',1),
     ('R7','Doc B','V1','Ref','Required','Value','F','V1','Value','F','EV7','Held duplicate field key',1),
     ('R8','Doc B','V1','Ref','Required','Value','F','V1','Value','F','EV8','Held duplicate field key',0),
     ('R9','Doc C','V1','Note','Required','Explicit empty','','V1','Value','X','EV9','Field mismatch',1),
     ('R10','Doc C','V1','Tag','Optional','Explicit empty','X','V1','Explicit empty','','EV10','Held invalid baseline state',''),
     ('','Doc A','V1','Other','Required','Value','X','V1','Value','X','EV11','Held missing record ID',1),
     ('R12','Doc C','V1','','Required','Value','X','V1','Value','X','EV12','Held missing baseline key','')]
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K=[f'{c}{r}' for c in 'ABCDEFGHIJK']
      dup=group_count([('B',crit(B)),('C',crit(C)),('D',crit(D))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D),'Held missing baseline key'),(dup+'>1','Held duplicate field key'),(neg(valid_choice(E,['Required','Optional'])),'Held field role'),(anyx(neg(valid_choice(F,['Value','Explicit empty'])),allx(exact(F,q('Value')),blank(G)),allx(exact(F,q('Explicit empty')),neg(blank(G)))),'Held invalid baseline state'),(neg(valid_choice(I,['Value','Explicit empty'])),'Held unknown capture state'),(missing(H,K),'Held missing evidence'),(neg(exact(C,H)),'Held wrong revision'),(anyx(allx(exact(I,q('Value')),blank(J)),allx(exact(I,q('Explicit empty')),neg(blank(J)))),'Held invalid capture state'),(anyx(neg(exact(F,I)),neg(exact(G,J))),'Field mismatch')],good)
    def mark(r):
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$C$6:C{r},{crit(f"C{r}")},$D$6:D{r},{crit(f"D{r}")},$E$6:E{r},"Required")'
      return f'IF(OR(E{r}<>"Required",{missing(f"B{r}",f"C{r}",f"D{r}")}),"",IF({z}=1,1,0))'
    n=f'SUM({rng("M")})';cov=f'COUNTIFS({rng("M")},1,{rng("L")},"{good}")'
    k=[metric('Distinct required field keys','='+n,8,'i'),metric('Matched required keys','='+cov,2,'i'),metric('Required keys not matched','='+n+'-'+cov,6,'i'),metric('Exact required key coverage',f'=IF({n}=0,"",{cov}/{n})',.25,'p'),metric('Held review rows','='+row_count('L','Held*'),7,'i')]
    def gs(r,j):
      den=f'SUMIF({rng("B")},B{r},{rng("M")})';num=f'COUNTIFS({rng("B")},B{r},{rng("M")},1,{rng("L")},"{good}")'
      return f'=IF({den}=0,"",{num}/{den})'
    gv=lambda g,j:[.5,0,0,''][groups.index(g)]
    return make('Scan Index Field Evidence Comparison','scan-index-field-evidence-comparison','Compare explicit expected index fields and recorded captured values for the same document revision, using exact text comparison.', ['Record ID','Document alias','Expected revision','Field key','Inventory role','Baseline state','Expected text alias','Captured revision','Captured state','Captured text alias','Capture evidence alias','Review outcome','Required key marker'],rows,{11:(review_guard(expr,'K'),cached(11)),12:(checked_guard(mark,'L'),cached(12))},{4:options(['Required','Optional']),5:options(['Value','Explicit empty']),8:options(['Value','Explicit empty','Unknown'])},{12:'i'},k,groups,['Exact required key fraction'],gs,gv,['One row per explicit document/version/field key. Include every required baseline field; optional excluded. Enter text values as synthetic aliases, case-sensitive EXACT with no trimming normalization. Value must be nonblank; Explicit empty must be blank (whitespace-only treated as blank for state checks), Unknown held. Use explicit captured revision and evidence. Duplicate field key holds all occurrences.','Known required key remains in denominator despite missing administrative ID, but cannot match. Zero required key denominator yields blank. No actual document contents, PII, OCR, file access, indexing changes or correctness certification. Chart document labels editable.'],chart_title='Recorded Exact Field Coverage (blank = no required keys)',chart_pct=True)
if __name__=='__main__':
    fs=[shares,settlement,books,volume,pages,index]; results=[]
    refs=['https://www.etsy.com/listing/1709494686/travel-expense-splitter-google-sheets', 'https://shopmommoneymap.gumroad.com/l/trip-expense-calculator-google-sheets-spreadsheet?layout=profile', 'https://www.etsy.com/listing/1328869894/book-tracker-book-inventory-spreadsheet', 'https://payhip.com/b/CnRwd', 'https://recordsmanagement.uoregon.edu/scanning', 'https://docscan.cloud/batch-document-scanning-quality-control-process']
    for f,ref in zip(fs,refs):
      e=f();e.update(workflow_family=e['slug'],demand_reference=ref,dedup_note='Other format variants of the same workflow do not add independent workflow families.');results.append(e)
    (OUT/'manifest.json').write_text(json.dumps(results,indent=2)+'\n')
