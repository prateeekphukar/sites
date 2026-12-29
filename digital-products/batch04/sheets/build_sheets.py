#!/usr/bin/env python3
"""Seven original spreadsheet templates by Peedeefff; requires XlsxWriter."""
from pathlib import Path
from datetime import date, datetime
import json
import xlsxwriter
OUT=Path(__file__).resolve().parent
START, END=6,205
def rng(c):return "Tracker!$"+c+"$6:$"+c+"$205"
D=date
def safe(a,b):return a/b if b else ''
def dateval():return {"validate":"date","criteria":"between","minimum":datetime(2000,1,1),"maximum":datetime(2100,12,31)}
def positive(n=1e12):return {"validate":"decimal","criteria":"between","minimum":0,"maximum":n}
def integer(n):return {"validate":"integer","criteria":"between","minimum":0,"maximum":n}
def options(values):return {"validate":"list","source":list(values)}
def guard(expr):
    return lambda r:f'=IF(A{r}="","",{expr(r)})'
def total(rows,c):return sum(x[c] for x in rows)
def cnt():return f'=COUNTA({rng("A")})'
def metric(label,formula,value,kind="n"):return label,formula,value,kind

def make(title,slug,description,headers,rows,formulas,validation,types,metrics,groups,series,gs,gv,instructions,asof=None,chart_title="At a glance",chart_pct=False):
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
    kpi_fmt={k:wb.add_format({'font_name':'Aptos','font_size':16,'bold':True,'font_color':teal,'bg_color':'#E6F5F2','num_format':n,'valign':'vcenter','bottom':1,'bottom_color':'#D0E6E2'}) for k,n in {'t':'@','n':'0.00','i':'0','a':'#,##0.00;[Red]-#,##0.00','p':'0.0%','d':'yyyy-mm-dd'}.items()}
    text_style=wb.add_format({'font_size':12,'font_color':ink,'text_wrap':True,'valign':'vcenter'})
    styles={}
    for k,numfmt in {'t':'@','n':'0.00','i':'0','a':'#,##0.00;[Red]-#,##0.00','p':'0%','d':'yyyy-mm-dd'}.items():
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
    intro.merge_range(i+2,1,i+3,6,'General-purpose organizer only. Fictional examples. Not accounting, tax, financial, health or legal advice. Use one currency consistently in monetary templates.',hint)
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
            for word in ('Review','Held','Unlinked','Breach','Open','Overdue','Short'):
                tracker.conditional_format(START-1,j,END-1,j,{'type':'text','criteria':'containing','value':word,'format':attention})
            for word in ('OK','Met','Verified closed','Published'):
                tracker.conditional_format(START-1,j,END-1,j,{'type':'text','criteria':'containing','value':word,'format':good})
    if slug=='event-expense-forecast-variance':
        tracker.conditional_format('G6:G205',{'type':'formula','criteria':'=AND(ISNUMBER(G6),G6<0)','format':attention})
        tracker.conditional_format('G6:G205',{'type':'formula','criteria':'=AND(ISNUMBER(G6),G6>=0)','format':good})
    if slug=='equipment-downtime-impact-estimator':
        tracker.conditional_format('H6:H205',{'type':'data_bar','bar_color':'#F3AC58'})
    if slug=='accessibility-qa-severity-closure-metrics':
        tracker.conditional_format('B6:B205',{'type':'formula','criteria':'=OR(B6="Critical",B6="High")','format':attention})
    dash=wb.add_worksheet('Dashboard');dash.hide_gridlines(2);dash.set_tab_color('#F3AC58')
    dash.set_column('A:A',4);dash.set_column('B:B',37);dash.set_column('C:E',19);dash.set_column('F:L',13);dash.set_row(1,44)
    dash.merge_range('B2:L2',title+'  |  Dashboard',title_style)
    if asof:
        dash.write('B3','Reporting as of',hint);dash.write_datetime('C3',datetime.combine(asof,datetime.min.time()),styles['d','input'])
    else:dash.merge_range('B3:L3','Assessed records only; review held and unlinked rows separately',hint)
    dash.write_row('B5',['KEY METRIC','VALUE'],heading)
    for i,(label,formula,value,kind) in enumerate(metrics,5):
        dash.write(i,1,label,card);dash.write_formula(i,2,formula,kpi_fmt[kind],value);dash.set_row(i,36)
    gr=11;dash.write_row(gr-1,1,['BREAKDOWN',*series],heading)
    for i,g in enumerate(groups,gr):
        dash.write(i,1,g,styles['t','input'])
        for c in range(len(series)):
            dash.write_formula(i,c+2,gs(i+1,c),styles['p' if chart_pct else 'n','calc'],gv(g,c))
    chart=wb.add_chart({'type':'column'})
    for j in range(len(series)):
        chart.add_series({'name':['Dashboard',gr-1,j+2],'categories':['Dashboard',gr,1,gr+len(groups)-1,1],
            'values':['Dashboard',gr,j+2,gr+len(groups)-1,j+2],'fill':{'color':[teal,'#F3AC58','#617E93'][j]},'border':{'none':True}})
    chart.set_title({'name':chart_title,'name_font':{'color':navy,'size':13}});
    chart.set_y_axis({'num_format':'0%' if chart_pct else '0.##','major_gridlines':{'visible':True,'line':{'color':'#D6E9E5'}},'num_font':{'color':ink}});chart.set_legend({'position':'bottom'} if len(series)>1 else {'none':True})
    chart.set_chartarea({'border':{'none':True},'fill':{'color':'#FFFFFF'}})
    chart.set_plotarea({'border':{'none':True},'fill':{'color':'#F3FAF8'}})
    chart.set_size({'width':610,'height':345});dash.insert_chart('F5',chart)
    dash.freeze_panes(4,2);wb.close()
    return {'slug':slug,'title':title,'file':slug+'.xlsx','sample_rows':len(rows),'ready_rows':200,'formula_columns':len(formulas),'has_chart':True,'native_google_sheets':False,'review_scope':'assessed-only; held and unlinked populated rows separate','repair_version':'legacy-b04-v2','metrics':{x[0]:x[2] for x in metrics}}
def breakdown(rows, groupcol, valuecol, group, j=0):
    return sum(x[valuecol+j] for x in rows if x[groupcol]==group)
def avg_rate(rows,groupcol,group,fn):
    match=[fn(x) for x in rows if x[groupcol]==group]
    return safe(sum(match),len(match))
from datetime import timedelta
# Nonblank raw row cannot disappear. Each status checks logical identity first.
def rowstate(r,last,invalid,success='"OK"',keycols=('A',)):
    missing='OR('+','.join(f'LEN(TRIM({c}{r}&""))=0' for c in keycols)+')' if len(keycols)>1 else f'LEN(TRIM({keycols[0]}{r}&""))=0'
    dup='SUMPRODUCT('+ '*'.join(f'(--(${c}$6:${c}$205={c}{r}))' for c in keycols)+')>1'
    return f'=IF(COUNTA(A{r}:{last}{r})=0,"",IFERROR(IF({missing},"Unlinked",IF(OR({dup},{invalid}),"Held",{success})),"Held"))'
def category(r,values,c='B'):
    return 'NOT(OR('+','.join(f'{c}{r}="{v}"' for v in values)+'))'
def numbers(r,cols,limit=1e12,integer=False,positive=False):
    vals=[f'{c}{r}' for c in cols]
    terms=[f'COUNT({",".join(vals)})<>{len(vals)}']
    for v in vals:
        terms += [f'{v}{"<=" if positive else "<"}0',f'{v}>{limit}']
        if integer:terms += [f'MOD({v},1)<>0']
    return ','.join(terms)
def baddate(v):
    return f'OR(NOT(ISNUMBER({v})),{v}<DATE(2000,1,1),{v}>DATE(2100,12,31),MOD({v},1)<>0)'
def calc(r,status,expr,ok='OK'):
    return f'=IF({status}{r}="{ok}",{expr},"")'
def reviewmetrics(c):
    return [metric('Held identified rows',f'=COUNTIF({rng(c)},"Held")',0,'i'),metric('Unlinked populated rows',f'=COUNTIF({rng(c)},"Unlinked")',0,'i')]
def amt(c,status,ok='OK'):
    return f'=IF(COUNTIF({rng(status)},"{ok}")=0,"",SUMIF({rng(status)},"{ok}",{rng(c)}))'
def groupamt(r,c,status,ok='OK'):
    return f'=IF(COUNTIFS({rng("B")},B{r},{rng(status)},"{ok}")=0,"",SUMIFS({rng(c)},{rng("B")},B{r},{rng(status)},"{ok}"))'
def ratio(n,d):
    return f'=IFERROR(IF(({d})=0,"",({n})/({d})),"")'
def sumok(c,st):
    return f'SUMIF({rng(st)},"OK",{rng(c)})'
def funnel():
    rows=[('Jan web','Web',100,40,20,5,None,None),('Jan referral','Referral',20,15,10,6,None,None),('Jan marketplace','Marketplace',80,20,10,1,None,None),('Jan direct','Direct',10,7,5,2,None,None)]
    groups=['Web','Referral','Marketplace','Direct','Other']
    return make('Lead-to-Sale Funnel Conversion','lead-to-sale-funnel-conversion','Compare consistently defined acquisition funnel stages; incomplete and invalid cohorts excluded.',
      ['Period/cohort label','Channel','Raw leads','Qualified','Proposals','Won','Lead-to-win rate','Data check'],rows,
      {6:(lambda r:f'=IF(AND(H{r}="OK",C{r}>0),F{r}/C{r},"")',lambda x:x[5]/x[2]),
       7:(lambda r:rowstate(r,'F',category(r,groups)+','+numbers(r,'CDEF',100000000,True)+f',C{r}<D{r},D{r}<E{r},E{r}<F{r}',keycols=('A','B')),lambda x:'OK')},
      {1:options(groups),2:integer(100000000),3:integer(100000000),4:integer(100000000),5:integer(100000000)},{2:'i',3:'i',4:'i',5:'i',6:'p'},
      [metric('Assessed leads',amt('C','H'),210,'i'),metric('Assessed wins',amt('F','H'),14,'i'),metric('Weighted lead-to-win conversion',ratio(sumok('F','H'),sumok('C','H')),14/210,'p')]+reviewmetrics('H'),
      groups,['Qualified','Proposals','Won'],lambda r,j:groupamt(r,'DEF'[j],'H'),lambda g,j:breakdown(rows,1,3,g,j) if any(x[1]==g for x in rows) else '',
      ['One channel/cohort key per row, with consistent stage definitions. Missing cohort or channel is Unlinked; duplicate cohort/channel, unknown channel, missing/negative/fractional/increasing counts are Held. Excluded from all KPIs and chart.','Zero leads and zero wins is a valid count but undefined rate. Positive leads and zero wins yields real 0%. Blank amounts indicate no assessed rows. Aggregate counts only; no customer identifiers, outreach or sales guarantees.'],chart_title='Assessed Qualified → Proposal → Won by Channel')
def expense_variance():
    rows=[('Demo hall','Venue',500,400,120,None,None,None),('Demo meal','Catering',300,180,80,None,None,None),('Demo stage','Production',250,200,100,None,None,None),('Demo admin','Operations',100,60,10,None,None,None)]
    groups=['Venue','Catering','Production','Operations','Other']
    forecast=lambda x:x[3]+x[4];variance=lambda x:x[2]-forecast(x)
    return make('Event Expense Forecast & Variance','event-expense-forecast-variance','Compare approved budgets and forecast final costs only for assessed expense lines; review held and unlinked inputs.',
      ['Expense line','Category','Approved budget','Actual cost','Estimated remaining cost','Forecast final cost','Budget minus forecast','Data check'],rows,
      {5:(lambda r:calc(r,'H',f'D{r}+E{r}'),forecast),6:(lambda r:calc(r,'H',f'C{r}-F{r}'),variance),
       7:(lambda r:rowstate(r,'E',category(r,groups)+','+numbers(r,'CDE')),lambda x:'OK')},
      {1:options(groups),2:positive(),3:positive(),4:positive()},{2:'a',3:'a',4:'a',5:'a',6:'a'},
      [metric('Assessed approved budget',amt('C','H'),1150,'a'),metric('Assessed forecast final cost',amt('F','H'),1150,'a'),metric('Assessed overages (sum excess)',f'=IF(COUNTIF({rng("H")},"OK")=0,"",-SUMIF({rng("G")},"<0",{rng("G")}))',70,'a')]+reviewmetrics('H'),
      groups,['Assessed budget','Assessed forecast'],lambda r,j:groupamt(r,'CF'[j],'H'),lambda g,j:sum((x[2] if j==0 else forecast(x)) for x in rows if x[1]==g) if any(x[1]==g for x in rows) else '',
      ['Use unique expense-line aliases for one event in one currency. Enter remaining costs exclusive of actuals; explicit zero is valid. Missing alias is Unlinked. Duplicate alias, unknown category, missing/invalid amounts are Held. Both are excluded from every amount and chart; their raw inputs remain visible in Tracker.','Negative variance = projected overrun. No assessed rows means blank amounts; zero is a measured zero. Sum of individual overages differs from net variance. Not an accounting ledger or formal financial statement.'],chart_title='Assessed Forecast vs Approved Budget')
def retention():
    rows=[(D(2027,1,1),'Direct',100,80,70,60,None,None,None,None),(D(2027,2,1),'Referral',60,50,45,42,None,None,None,None),(D(2027,3,1),'Marketplace',40,30,25,20,None,None,None,None),(D(2027,4,1),'Direct',25,20,16,15,None,None,None,None)]
    groups=['Direct','Referral','Marketplace','Other']
    def rform(col):
        return lambda r:f'=IF(AND(J{r}="OK",C{r}>0),{col}{r}/C{r},"")'
    return make('Subscription Cohort Retention','subscription-cohort-retention','Compare strict 30/60/90-day retention across complete, assessed cohorts.',
      ['Cohort start month','Acquisition source','Starting subscribers','Retained M1','Retained M2','Retained M3','Month 1 retention','Month 2 retention','Month 3 retention','Cohort check'],rows,
      {6:(rform('D'),lambda x:x[3]/x[2]),7:(rform('E'),lambda x:x[4]/x[2]),8:(rform('F'),lambda x:x[5]/x[2]),
       9:(lambda r:rowstate(r,'F',category(r,groups)+','+baddate(f'A{r}')+f',DAY(A{r})<>1,'+numbers(r,'CDEF',100000000,True)+f',C{r}<D{r},D{r}<E{r},E{r}<F{r}',keycols=('A','B')),lambda x:'OK')},
      {0:dateval(),1:options(groups),2:integer(100000000),3:integer(100000000),4:integer(100000000),5:integer(100000000)},{0:'d',2:'i',3:'i',4:'i',5:'i',6:'p',7:'p',8:'p'},
      [metric('Assessed starting cohort size',amt('C','J'),225,'i'),metric('Weighted M1 retention',ratio(sumok('D','J'),sumok('C','J')),.8,'p'),metric('Weighted M3 retention',ratio(sumok('F','J'),sumok('C','J')),137/225,'p')]+reviewmetrics('J'),
      groups,['Month 1','Month 2','Month 3'],lambda r,j:ratio(f'SUMIFS({rng("DEF"[j])},{rng("B")},B{r},{rng("J")},"OK")',f'SUMIFS({rng("C")},{rng("B")},B{r},{rng("J")},"OK")'),lambda g,j:safe(sum(x[3+j] for x in rows if x[1]==g),sum(x[2] for x in rows if x[1]==g)),
      ['Use a first-of-month date and one acquisition source per cohort key. Only completed three-period cohorts; enter explicit zeros if measured. Counts must be nonnegative whole and nonincreasing. Missing key = Unlinked; invalid/duplicate key or incomplete counts = Held.','No reactivation or new signups in retained counts. All rates use assessed starting subscribers; zero denominator is blank, not zero retention. This is not billing automation.'],chart_title='Assessed M1 → M2 → M3 Weighted Retention by Source',chart_pct=True)
def sla():
    rows=[('SLA-demo-1','Support',D(2027,1,4),60,45,None,None),('SLA-demo-2','Operations',D(2027,1,5),30,45,None,None),('SLA-demo-3','Support',D(2027,1,6),120,100,None,None),('SLA-demo-4','Technical',D(2027,1,10),60,65,None,None),('SLA-demo-5','Operations',D(2027,1,12),15,15,None,None)]
    groups=['Support','Operations','Technical','Other']
    check=lambda x:'Met' if x[4]<=x[3] else 'Breached'
    over=lambda x:max(0,x[4]-x[3])
    assessed=f'COUNTIF({rng("F")},"Met")+COUNTIF({rng("F")},"Breached")'
    return make('Recurring Service SLA Performance','recurring-service-sla-performance','Measure completed assessed service cases against their entered targets.',
      ['Case alias','Service queue','Cycle date','Target minutes','Measured minutes','SLA result','Breach minutes'],rows,
      {5:(lambda r:rowstate(r,'E',category(r,groups)+','+baddate(f'C{r}')+','+numbers(r,'DE',1000000),f'IF(E{r}<=D{r},"Met","Breached")'),check),
       6:(lambda r:f'=IF(OR(F{r}="Met",F{r}="Breached"),MAX(0,E{r}-D{r}),"")',over)},
      {1:options(groups),2:dateval(),3:positive(1000000),4:positive(1000000)},{2:'d',3:'n',4:'n',6:'n'},
      [metric('Assessed measured cases','='+assessed,5,'i'),metric('Assessed SLA met rate',ratio(f'COUNTIF({rng("F")},"Met")',assessed),.6,'p'),metric('Assessed breach minutes',f'=IF(({assessed})=0,"",SUM({rng("G")}))',20,'n')]+reviewmetrics('F'),
      groups,['Met','Breached'],lambda r,j:f'=COUNTIFS({rng("B")},B{r},{rng("F")},"{"Met" if j==0 else "Breached"}")',lambda g,j:sum(check(x)==('Met' if j==0 else 'Breached') for x in rows if x[1]==g),
      ['Use one unique completed case alias and one measurement type (response or resolution). Unknown alias is Unlinked; invalid/duplicate alias, category, date or missing/negative minutes is Held. Explicit zero minutes is valid.','Only assessed cases enter KPIs and chart; undefined met rate stays blank. No service monitoring, penalties or credits. Targets fictional and not contractual terms.'],chart_title='Assessed SLA Cases: Met vs Breached')
def downtime():
    rows=[('Demo machine A','Production',D(2027,1,3),2,100,30,None,None,None),('Demo server','IT',D(2027,1,5),1.5,80,0,None,None,None),('Demo lift','Facilities',D(2027,1,8),4,50,100,None,None,None),('Demo scanner','IT',D(2027,1,10),.5,80,20,None,None,None)]
    groups=['Production','IT','Facilities','Other'];loss=lambda x:x[3]*x[4];impact=lambda x:loss(x)+x[5]
    return make('Equipment Downtime Impact Estimator','equipment-downtime-impact-estimator','Estimate downtime impact for complete incident records; raw inputs for held records remain separate.',
      ['Incident alias (unique)','Asset category','Incident date','Downtime hours','Assumed lost contribution/hr','Recovery expense','Estimated time-loss impact','Estimated total impact','Data check'],rows,
      {6:(lambda r:calc(r,'I',f'D{r}*E{r}'),loss),7:(lambda r:calc(r,'I',f'F{r}+G{r}'),impact),
       8:(lambda r:rowstate(r,'F',category(r,groups)+','+baddate(f'C{r}')+','+numbers(r,'D',10000)+','+numbers(r,'EF')),lambda x:'OK')},
      {1:options(groups),2:dateval(),3:positive(10000),4:positive(),5:positive()},{2:'d',3:'n',4:'a',5:'a',6:'a',7:'a'},
      [metric('Assessed incident records',f'=COUNTIF({rng("I")},"OK")',4,'i'),metric('Assessed downtime hours',amt('D','I'),8,'n'),metric('Assessed total impact',amt('H','I'),710,'a')]+reviewmetrics('I'),
      groups,['Assumed time loss','Recovery expense'],lambda r,j:groupamt(r,'GF'[j],'I'),lambda g,j:sum((loss(x) if j==0 else x[5]) for x in rows if x[1]==g) if any(x[1]==g for x in rows) else '',
      ['Use a unique incident alias, not a repeated asset alias. Enter non-overlapping incident periods, dates and justified hourly assumption; recovery expense must be incremental. Explicit zero is valid. Missing alias is Unlinked; duplicate alias, missing/invalid category, date or amount is Held.','Only assessed rows contribute to all three KPIs and both chart series. Raw entries remain visible; blank total means no assessed row. Not an actual accounting loss, insurance claim, SLA penalty or safety determination.'],chart_title='Assessed Impact Components by Asset Category')
def access_qa():
    asof=D(2027,1,31)
    rows=[('QA-demo-1','Critical','Keyboard focus',D(2027,1,5),'Open',None,None,None),('QA-demo-2','High','Form labels',D(2027,1,10),'Verified closed',D(2027,1,13),None,None),('QA-demo-3','Medium','Contrast review',D(2027,1,20),'In progress',None,None,None),('QA-demo-4','High','Link names',D(2027,1,15),'Verified closed',D(2027,1,25),None,None),('QA-demo-5','Low','Heading notes',D(2027,1,22),'Verified closed',D(2027,1,25),None,None)]
    groups=['Critical','High','Medium','Low'];states=['Open','In progress','Fixed awaiting retest','Verified closed']
    elapsed=lambda x:((x[5] or asof)-x[3]).days
    state=lambda x:'Verified closed' if x[4]=='Verified closed' and x[5] else 'Open'
    def reporting(r):
        cutoff='Dashboard!$C$3'
        invalid=','.join([category(r,groups),category(r,states,'E'),f'LEN(TRIM(C{r}&""))=0',baddate(f'D{r}'),baddate(cutoff),f'D{r}>{cutoff}',f'AND(E{r}="Verified closed",OR({baddate(f"F{r}")},F{r}<D{r},F{r}>{cutoff}))',f'AND(E{r}<>"Verified closed",F{r}<>"")'])
        return rowstate(r,'F',invalid,f'IF(E{r}="Verified closed","Verified closed","Open")')
    assessed=f'COUNTIF({rng("H")},"Open")+COUNTIF({rng("H")},"Verified closed")'
    return make('Accessibility QA Severity & Closure Metrics','accessibility-qa-severity-closure-metrics','Track manually reviewed findings by explicit severity, reporting date and retest evidence date; unknowns held.',
      ['Issue alias','Severity','Test finding','Opened date','Workflow status','Verified date','Age / closure days','Reporting status'],rows,
      {6:(lambda r:f'=IF(OR(H{r}="Open",H{r}="Verified closed"),IF(H{r}="Verified closed",F{r}-D{r},Dashboard!$C$3-D{r}),"")',elapsed),7:(reporting,state)},
      {1:options(groups),3:dateval(),4:options(states),5:dateval()},{3:'d',5:'d',6:'i'},
      [metric('Assessed QA findings','='+assessed,5,'i'),metric('Assessed verified closure fraction',ratio(f'COUNTIF({rng("H")},"Verified closed")',assessed),.6,'p'),metric('Assessed open critical/high',f'=IF(({assessed})=0,"",COUNTIFS({rng("B")},"Critical",{rng("H")},"Open")+COUNTIFS({rng("B")},"High",{rng("H")},"Open"))',1,'i')]+reviewmetrics('H'),
      groups,['Open','Verified closed'],lambda r,j:f'=COUNTIFS({rng("B")},B{r},{rng("H")},"{"Open" if j==0 else "Verified closed"}")',lambda g,j:sum(x[1]==g and state(x)==('Open' if j==0 else 'Verified closed') for x in rows),
      ['Use unique issue aliases, explicit allowed severity and status, a finding description and a valid fixed review date in Dashboard C3. Enter verified date only after manual retest. Missing alias is Unlinked; duplicate alias, unknown severity/status, invalid date/cutoff or missing finding is Held.','Only assessed rows enter all KPIs and chart; open critical/high is not total unresolved high-risk findings. Held count signals unknown severity/status. Undefined closure fraction stays blank; no assessed records is not zero real findings. No accessibility, WCAG or legal compliance claim.'],asof,chart_title='Assessed Open vs Verified-closed Findings by Severity')
def cycle_time():
    rows=[('Demo article','Blog',D(2027,1,1),D(2027,1,3),D(2027,1,5),None,None,None,None),('Demo video','Video',D(2027,1,2),D(2027,1,5),D(2027,1,6),None,None,None,None),('Demo newsletter','Email',D(2027,1,10),D(2027,1,12),D(2027,1,15),None,None,None,None),('Demo article 2','Blog',D(2027,1,20),D(2027,1,25),D(2027,1,29),None,None,None,None),('Demo queue','Blog',D(2027,1,25),D(2027,1,30),None,None,None,None,None)]
    groups=['Blog','Video','Email','Social','Other']
    state=lambda x:'Published' if x[4] else 'Queued'
    production=lambda x:(x[3]-x[2]).days if x[4] else ''
    wait=lambda x:(x[4]-x[3]).days if x[4] else ''
    cycle=lambda x:(x[4]-x[2]).days if x[4] else ''
    finished=[x for x in rows if state(x)=='Published']
    def reporting(r):
        invalid=','.join([category(r,groups),baddate(f'C{r}'),f'AND(D{r}<>"",OR({baddate(f"D{r}")},D{r}<C{r}))',f'AND(E{r}<>"",OR({baddate(f"E{r}")},D{r}="",E{r}<D{r}))'])
        return rowstate(r,'E',invalid,f'IF(E{r}<>"","Published",IF(D{r}<>"","Queued","In production"))')
    return make('Content Publication Cycle-Time Analysis','content-publication-cycle-time-analysis','Separate production and post-ready waiting time for assessed completed publications.',
      ['Content alias','Channel','Work started','Ready date','Published date','Production days','Ready-to-live days','Total cycle days','Delivery state'],rows,
      {5:(lambda r:calc(r,'I',f'D{r}-C{r}','Published'),production),6:(lambda r:calc(r,'I',f'E{r}-D{r}','Published'),wait),7:(lambda r:calc(r,'I',f'E{r}-C{r}','Published'),cycle),8:(reporting,state)},
      {1:options(groups),2:dateval(),3:dateval(),4:dateval()},{2:'d',3:'d',4:'d',5:'i',6:'i',7:'i'},
      [metric('Assessed published items',f'=COUNTIF({rng("I")},"Published")',4,'i'),metric('Average start-to-live days',f'=IFERROR(AVERAGE({rng("H")}),"")',5.5,'n'),metric('Average ready-to-live days',f'=IFERROR(AVERAGE({rng("G")}),"")',2.5,'n')]+reviewmetrics('I'),
      groups,['Avg production days','Avg ready-to-live days'],lambda r,j:f'=IFERROR(AVERAGEIFS({rng("F" if j==0 else "G")},{rng("B")},B{r},{rng("I")},"Published"),"")',lambda g,j:avg_rate(finished,1,g,production if j==0 else wait),
      ['One unique content alias; date-only chronology. Leave ready/published dates blank when not reached. Missing alias = Unlinked; duplicate alias, unknown channel, invalid/missing start date or invalid chronology = Held.','Valid queued/in-production rows are intentionally excluded from completed-cycle metrics; held/unlinked are counted separately. Empty averages stay blank; same-day zero is valid. Does not publish content or measure engagement.'],chart_title='Assessed Production vs Post-ready Waiting Days by Channel')
if __name__=='__main__':
    records=[fn() for fn in (funnel,expense_variance,retention,sla,downtime,access_qa,cycle_time)]
    families=['lead-to-sale-funnel','event-expense-variance','subscription-cohort-retention','service-sla-performance','downtime-impact','accessibility-qa-closure','publication-cycle-time']
    for m,f in zip(records,families):m['workflow_family']=f
    (OUT/'manifest.json').write_text(json.dumps(records,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('Generated',len(records),'formula-bearing workbooks')
