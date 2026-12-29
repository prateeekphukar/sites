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
            for word in ('Review','Breach','Open','Overdue','Short'):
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
    else:dash.merge_range('B3:L3','Live snapshot based on all rows in Tracker',hint)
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
    return {'slug':slug,'title':title,'file':slug+'.xlsx','sample_rows':len(rows),'ready_rows':200,'formula_columns':len(formulas),'has_chart':True,'native_google_sheets':False,'metrics':{x[0]:x[2] for x in metrics}}
def breakdown(rows, groupcol, valuecol, group, j=0):
    return sum(x[valuecol+j] for x in rows if x[groupcol]==group)
def avg_rate(rows,groupcol,group,fn):
    match=[fn(x) for x in rows if x[groupcol]==group]
    return safe(sum(match),len(match))
from datetime import timedelta
def funnel():
    rows=[('Jan web','Web',100,40,20,5,None,None),('Jan referral','Referral',20,15,10,6,None,None),('Jan marketplace','Marketplace',80,20,10,1,None,None),('Jan direct','Direct',10,7,5,2,None,None)]
    groups=['Web','Referral','Marketplace','Direct','Other']
    state=lambda x:'OK' if x[2]>=x[3]>=x[4]>=x[5] else 'Review counts'
    rate=lambda x:safe(x[5],x[2])
    return make('Lead-to-Sale Funnel Conversion','lead-to-sale-funnel-conversion','Compare the stages of a consistently defined sales funnel by acquisition channel and review leakage from lead to win.',
      ['Period/cohort label','Channel','Raw leads','Qualified','Proposals','Won','Lead-to-win rate','Data check'],rows,
      {6:(guard(lambda r:f'IF(OR(COUNT(C{r}:F{r})<4,C{r}<=0,C{r}<D{r},D{r}<E{r},E{r}<F{r}),"",F{r}/C{r})'),rate),
       7:(guard(lambda r:f'IF(COUNT(C{r}:F{r})<4,"",IF(OR(C{r}<D{r},D{r}<E{r},E{r}<F{r}),"Review counts","OK"))'),state)},
      {1:options(groups),2:integer(100000000),3:integer(100000000),4:integer(100000000),5:integer(100000000)},{2:'i',3:'i',4:'i',5:'i',6:'p'},
      [metric('Leads (consistent rows)',f'=SUMIF({rng("H")},"OK",{rng("C")})',total(rows,2),'i'),metric('Wins (consistent rows)',f'=SUMIF({rng("H")},"OK",{rng("F")})',total(rows,5),'i'),metric('Weighted lead-to-win conversion',f'=IFERROR(SUMIF({rng("H")},"OK",{rng("F")})/SUMIF({rng("H")},"OK",{rng("C")}),0)',safe(total(rows,5),total(rows,2)),'p')],
      groups,['Qualified','Proposals','Won'],lambda r,j:f'=SUMIFS({rng("DEF"[j])},{rng("B")},B{r},{rng("H")},"OK")',lambda g,j:breakdown(rows,1,3,g,j),
      ['Record one channel/cohort only once, using consistent counting definitions and the same group of leads at each stage. Review rows with increasing stage counts; these are excluded from dashboard metrics.','Use aggregate counts without names, email addresses or customer identifiers. This does not send outreach or guarantee conversions.'],chart_title='Qualified → Proposal → Won by Channel')
def expense_variance():
    rows=[('Demo hall','Venue',500,400,120,None,None),('Demo meal','Catering',300,180,80,None,None),('Demo stage','Production',250,200,100,None,None),('Demo admin','Operations',100,60,10,None,None)]
    groups=['Venue','Catering','Production','Operations','Other']
    forecast=lambda x:x[3]+x[4];variance=lambda x:x[2]-forecast(x)
    return make('Event Expense Forecast & Variance','event-expense-forecast-variance','Compare approved line-item budgets with actual costs plus estimated remaining spend; identify predicted overruns before the event closes.',
      ['Expense line','Category','Approved budget','Actual cost','Estimated remaining cost','Forecast final cost','Budget minus forecast'],rows,
      {5:(guard(lambda r:f'IF(COUNT(D{r}:E{r})<2,"",D{r}+E{r})'),forecast),
       6:(guard(lambda r:f'IF(COUNT(C{r},F{r})<2,"",C{r}-F{r})'),variance)},
      {1:options(groups),2:positive(),3:positive(),4:positive()},{2:'a',3:'a',4:'a',5:'a',6:'a'},
      [metric('Approved total budget',f'=SUM({rng("C")})',total(rows,2),'a'),metric('Forecast final cost',f'=SUM({rng("F")})',sum(map(forecast,rows)),'a'),metric('Over-budget lines (sum excess)',f'=-SUMIF({rng("G")},"<0",{rng("G")})',sum(max(0,-variance(x)) for x in rows),'a')],
      groups,['Approved budget','Forecast final cost'],lambda r,j:f'=SUMIF({rng("B")},B{r},{rng("C" if j==0 else "F")})',lambda g,j:sum((x[2] if j==0 else forecast(x)) for x in rows if x[1]==g),
      ['One expense line per row in a single event project. Enter estimated *remaining* costs exclusive of actual costs already paid/incurred. Fill zero if nothing else is expected.','Negative budget-minus-forecast means projected overrun. Aggregate net forecasts can mask individual overruns; the dashboard sums those overages separately. Estimates are not a cash ledger or formal financial statements.'],chart_title='Forecast Final Cost vs Approved Budget')
def retention():
    rows=[(D(2027,1,1),'Direct',100,80,70,60,None,None,None,None),(D(2027,2,1),'Referral',60,50,45,42,None,None,None,None),(D(2027,3,1),'Marketplace',40,30,25,20,None,None,None,None),(D(2027,4,1),'Direct',25,20,16,15,None,None,None,None)]
    groups=['Direct','Referral','Marketplace','Other']
    # Strict retained members at each month, no reactivations, all three months complete.
    def rform(col):
        return guard(lambda r:f'IF(J{r}="OK",{col}{r}/C{r},"")')
    state=lambda x:'OK' if x[2]>0 and x[2]>=x[3]>=x[4]>=x[5] else 'Review cohort'
    return make('Subscription Cohort Retention','subscription-cohort-retention','Compare strict 30/60/90-day retention for original paid subscription cohorts, without mixing immature cohorts.',
      ['Cohort start month','Acquisition source','Starting subscribers','Retained M1','Retained M2','Retained M3','Month 1 retention','Month 2 retention','Month 3 retention','Cohort check'],rows,
      {6:(rform('D'),lambda x:safe(x[3],x[2])),
       7:(rform('E'),lambda x:safe(x[4],x[2])),
       8:(rform('F'),lambda x:safe(x[5],x[2])),
       9:(guard(lambda r:f'IF(COUNT(C{r}:F{r})<4,"",IF(OR(C{r}<=0,C{r}<D{r},D{r}<E{r},E{r}<F{r}),"Review cohort","OK"))'),state)},
      {0:dateval(),1:options(groups),2:integer(100000000),3:integer(100000000),4:integer(100000000),5:integer(100000000)},{0:'d',2:'i',3:'i',4:'i',5:'i',6:'p',7:'p',8:'p'},
      [metric('Eligible starting cohort size',f'=SUMIF({rng("J")},"OK",{rng("C")})',total(rows,2),'i'),metric('Weighted M1 retention',f'=IFERROR(SUMIF({rng("J")},"OK",{rng("D")})/SUMIF({rng("J")},"OK",{rng("C")}),0)',safe(total(rows,3),total(rows,2)),'p'),metric('Weighted M3 retention',f'=IFERROR(SUMIF({rng("J")},"OK",{rng("F")})/SUMIF({rng("J")},"OK",{rng("C")}),0)',safe(total(rows,5),total(rows,2)),'p')],
      groups,['Month 1','Month 2','Month 3'],lambda r,j:f'=IFERROR(SUMIFS({rng("DEF"[j])},{rng("B")},B{r},{rng("J")},"OK")/SUMIFS({rng("C")},{rng("B")},B{r},{rng("J")},"OK"),0)',lambda g,j:safe(sum(x[3+j] for x in rows if x[1]==g),sum(x[2] for x in rows if x[1]==g)),
      ['Use cohorts that have finished all three periods. Record only original subscribers who remained paid continuously, with no reactivated users or new signups in retained counts. Enter zero as zero, not blank.','Rows with incomplete or increasing retained counts do not enter the weighted dashboard. A zero denominator shows zero; absence of a cohort is not evidence of zero real retention. This is not billing automation.'],chart_title='M1 → M2 → M3 Weighted Retention by Source',chart_pct=True)
def sla():
    rows=[('SLA-demo-1','Support',D(2027,1,4),60,45,None,None),('SLA-demo-2','Operations',D(2027,1,5),30,45,None,None),('SLA-demo-3','Support',D(2027,1,6),120,100,None,None),('SLA-demo-4','Technical',D(2027,1,10),60,65,None,None),('SLA-demo-5','Operations',D(2027,1,12),15,15,None,None)]
    groups=['Support','Operations','Technical','Other']
    check=lambda x:'Met' if x[4]<=x[3] else 'Breached'
    over=lambda x:max(0,x[4]-x[3])
    return make('Recurring Service SLA Performance','recurring-service-sla-performance','Measure completed service cases against target response or resolution times and identify total breach minutes.',
      ['Case alias','Service queue','Cycle date','Target minutes','Measured minutes','SLA result','Breach minutes'],rows,
      {5:(guard(lambda r:f'IF(COUNT(D{r}:E{r})<2,"",IF(E{r}<=D{r},"Met","Breached"))'),check),
       6:(guard(lambda r:f'IF(COUNT(D{r}:E{r})<2,"",MAX(0,E{r}-D{r}))'),over)},
      {1:options(groups),2:dateval(),3:positive(1000000),4:positive(1000000)},{2:'d',3:'n',4:'n',6:'n'},
      [metric('Completed measured cases',f'=COUNT({rng("G")})',len(rows),'i'),metric('SLA met rate',f'=IFERROR(COUNTIF({rng("F")},"Met")/COUNT({rng("G")}),0)',safe(sum(check(x)=='Met' for x in rows),len(rows)),'p'),metric('Total breach minutes',f'=SUM({rng("G")})',sum(map(over,rows)),'n')],
      groups,['Met','Breached'],lambda r,j:f'=COUNTIFS({rng("B")},B{r},{rng("F")},"{"Met" if j==0 else "Breached"}")',lambda g,j:sum(check(x)==('Met' if j==0 else 'Breached') for x in rows if x[1]==g),
      ['Use consistent measurement types (response or resolution) and time definitions in each workbook. Fill one completed eligible case per row. Cases with missing measured minutes are excluded.','Targets are fictional, not guaranteed contract terms or actual customer performance claims. This sheet does not monitor the service or issue penalties/credits.'],chart_title='Measured SLA Cases: Met vs Breached')
def downtime():
    rows=[('Demo machine A','Production',D(2027,1,3),2,100,30,None,None),('Demo server','IT',D(2027,1,5),1.5,80,0,None,None),('Demo lift','Facilities',D(2027,1,8),4,50,100,None,None),('Demo scanner','IT',D(2027,1,10),.5,80,20,None,None)]
    groups=['Production','IT','Facilities','Other']
    loss=lambda x:x[3]*x[4];impact=lambda x:loss(x)+x[5]
    return make('Equipment Downtime Impact Estimator','equipment-downtime-impact-estimator','Estimate interruption impact from actual downtime hours, an entered hourly loss assumption and separately entered recovery cost.',
      ['Incident/asset alias','Asset category','Incident date','Downtime hours','Assumed lost contribution/hr','Recovery expense','Estimated time-loss impact','Estimated total impact'],rows,
      {6:(guard(lambda r:f'IF(COUNT(D{r}:E{r})<2,"",D{r}*E{r})'),loss),
       7:(guard(lambda r:f'IF(COUNT(F{r}:G{r})<2,"",F{r}+G{r})'),impact)},
      {1:options(groups),2:dateval(),3:positive(10000),4:positive(),5:positive()},{2:'d',3:'n',4:'a',5:'a',6:'a',7:'a'},
      [metric('Complete incident records',f'=COUNT({rng("H")})',len(rows),'i'),metric('Recorded downtime hours',f'=SUM({rng("D")})',total(rows,3),'n'),metric('Estimated total impact',f'=SUM({rng("H")})',sum(map(impact,rows)),'a')],
      groups,['Assumed time loss','Recovery expense'],lambda r,j:f'=SUMIF({rng("B")},B{r},{rng("G" if j==0 else "F")})',lambda g,j:sum((loss(x) if j==0 else x[5]) for x in rows if x[1]==g),
      ['Enter non-overlapping incident periods and a justified hourly lost-contribution assumption. Recovery expense should be incremental and excluded from the hourly assumption.','Estimated impact is not an actual accounting loss, insurance claim, SLA penalty or safety determination. Use accountable records and appropriate specialist advice where necessary.'],chart_title='Estimated Impact Components by Asset Category')
def access_qa():
    asof=D(2027,1,31)
    rows=[('QA-demo-1','Critical','Keyboard focus',D(2027,1,5),'Open',None,None,None),('QA-demo-2','High','Form labels',D(2027,1,10),'Verified closed',D(2027,1,13),None,None),('QA-demo-3','Medium','Contrast review',D(2027,1,20),'In progress',None,None,None),('QA-demo-4','High','Link names',D(2027,1,15),'Verified closed',D(2027,1,25),None,None),('QA-demo-5','Low','Heading notes',D(2027,1,22),'Verified closed',D(2027,1,25),None,None)]
    groups=['Critical','High','Medium','Low']
    elapsed=lambda x:((x[5] or asof)-x[3]).days
    state=lambda x:'Verified closed' if x[4]=='Verified closed' and x[5] else 'Open'
    return make('Accessibility QA Severity & Closure Metrics','accessibility-qa-severity-closure-metrics','Track issue severity, manual status, verified closure and issue age during an accessibility review.',
      ['Issue alias','Severity','Test finding','Opened date','Workflow status','Verified date','Age / closure days','Reporting status'],rows,
      {6:(guard(lambda r:f'IF(OR(D{r}="",E{r}="",H{r}="Review dates"),"",IF(H{r}="Verified closed",F{r}-D{r},Dashboard!$C$3-D{r}))'),elapsed),
       7:(guard(lambda r:f'IF(OR(D{r}="",E{r}=""),"",IF(OR(D{r}>Dashboard!$C$3,AND(E{r}="Verified closed",OR(F{r}="",F{r}<D{r},F{r}>Dashboard!$C$3)),AND(E{r}<>"Verified closed",F{r}<>"")),"Review dates",IF(E{r}="Verified closed","Verified closed","Open")))'),state)},
      {1:options(groups),3:dateval(),4:options(['Open','In progress','Fixed awaiting retest','Verified closed']),5:dateval()},{3:'d',5:'d',6:'i'},
      [metric('Reportable QA findings',f'=COUNTIF({rng("H")},"Open")+COUNTIF({rng("H")},"Verified closed")',len(rows),'i'),metric('Verified closure fraction',f'=IFERROR(COUNTIF({rng("H")},"Verified closed")/(COUNTIF({rng("H")},"Open")+COUNTIF({rng("H")},"Verified closed")),0)',safe(sum(state(x)=='Verified closed' for x in rows),len(rows)),'p'),metric('Open critical / high issues',f'=COUNTIFS({rng("B")},"Critical",{rng("H")},"Open")+COUNTIFS({rng("B")},"High",{rng("H")},"Open")',sum(state(x)=='Open' and x[1] in ['Critical','High'] for x in rows),'i')],
      groups,['Open','Verified closed'],lambda r,j:f'=COUNTIFS({rng("B")},B{r},{rng("H")},"{"Open" if j==0 else "Verified closed"}")',lambda g,j:sum(x[1]==g and state(x)==('Open' if j==0 else 'Verified closed') for x in rows),
      ['Use a fixed review date on Dashboard. Enter verified date only after an actual manual retest; use the same severity convention for every issue. Invalid date/status combinations display Review dates and are excluded.','Findings are fictional descriptions, not verified defects. A 100% closure fraction for logged issues does NOT establish WCAG conformance, accessibility, legal compliance or complete test coverage.'],asof,chart_title='Open vs Verified-closed Findings by Severity')
def cycle_time():
    rows=[('Demo article','Blog',D(2027,1,1),D(2027,1,3),D(2027,1,5),None,None,None,None),('Demo video','Video',D(2027,1,2),D(2027,1,5),D(2027,1,6),None,None,None,None),('Demo newsletter','Email',D(2027,1,10),D(2027,1,12),D(2027,1,15),None,None,None,None),('Demo article 2','Blog',D(2027,1,20),D(2027,1,25),D(2027,1,29),None,None,None,None),('Demo queue','Blog',D(2027,1,25),D(2027,1,30),None,None,None,None,None)]
    groups=['Blog','Video','Email','Social','Other']
    state=lambda x:'Published' if x[4] else 'Queued'
    production=lambda x:(x[3]-x[2]).days if x[4] else ''
    wait=lambda x:(x[4]-x[3]).days if x[4] else ''
    cycle=lambda x:(x[4]-x[2]).days if x[4] else ''
    finished=[x for x in rows if state(x)=='Published']
    return make('Content Publication Cycle-Time Analysis','content-publication-cycle-time-analysis','Separate production and post-ready waiting time for completed publications, alongside a simple queued-date status.',
      ['Content alias','Channel','Work started','Ready date','Published date','Production days','Ready-to-live days','Total cycle days','Delivery state'],rows,
      {5:(guard(lambda r:f'IF(I{r}="Published",D{r}-C{r},"")'),production),
       6:(guard(lambda r:f'IF(I{r}="Published",E{r}-D{r},"")'),wait),
       7:(guard(lambda r:f'IF(I{r}="Published",E{r}-C{r},"")'),cycle),
       8:(guard(lambda r:f'IF(C{r}="","",IF(OR(AND(D{r}<>"",D{r}<C{r}),AND(E{r}<>"",OR(D{r}="",E{r}<D{r}))),"Review dates",IF(E{r}<>"","Published",IF(D{r}<>"","Queued","In production"))))'),state)},
      {1:options(groups),2:dateval(),3:dateval(),4:dateval()},{2:'d',3:'d',4:'d',5:'i',6:'i',7:'i'},
      [metric('Published items included',f'=COUNTIF({rng("I")},"Published")',len(finished),'i'),metric('Average start-to-live days',f'=IFERROR(AVERAGE({rng("H")}),0)',safe(sum(map(cycle,finished)),len(finished)),'n'),metric('Average ready-to-live days',f'=IFERROR(AVERAGE({rng("G")}),0)',safe(sum(map(wait,finished)),len(finished)),'n')],
      groups,['Avg production days','Avg ready-to-live days'],lambda r,j:f'=IFERROR(AVERAGEIF({rng("B")},B{r},{rng("F" if j==0 else "G")}),0)',lambda g,j:avg_rate(finished,1,g,production if j==0 else wait),
      ['Record one content piece with dates in calendar days. If work is not yet ready/published, leave those dates blank. Published dates require valid ready dates.','Cycle-time averages include completed publication rows only, not queued or in-production work; stalled open items may not be reflected. This tracker does not publish content or measure engagement.'],chart_title='Production vs Post-ready Waiting Days by Channel')
if __name__=='__main__':
    records=[fn() for fn in (funnel,expense_variance,retention,sla,downtime,access_qa,cycle_time)]
    families=['lead-to-sale-funnel','event-expense-variance','subscription-cohort-retention','service-sla-performance','downtime-impact','accessibility-qa-closure','publication-cycle-time']
    for m,f in zip(records,families):m['workflow_family']=f
    (OUT/'manifest.json').write_text(json.dumps(records,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('Generated',len(records),'formula-bearing workbooks')
