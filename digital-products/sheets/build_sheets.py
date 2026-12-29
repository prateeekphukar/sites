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

# Review gates: no numeric result until the whole business record is identified and valid.
def blank(c,r): return f'LEN(TRIM({c}{r}&""))=0'
def date_ok(c,r): return f'AND(ISNUMBER({c}{r}),{c}{r}=INT({c}{r}),{c}{r}>=DATE(2000,1,1),{c}{r}<=DATE(2100,12,31))'
def numeric(c,r,upper=1000000000000,lower=0,whole=False):
    x=f'{c}{r}'; terms=[f'ISNUMBER({x})',f'{x}>={lower}',f'{x}<={upper}']
    if whole:terms.append(f'{x}=INT({x})')
    return 'AND('+','.join(terms)+')'
def listed(c,r,values):return 'OR('+','.join(f'{c}{r}="{v}"' for v in values)+')'
def allof(*expr):return 'AND('+','.join(expr)+')'
def escaped(c):
    return f'SUBSTITUTE(SUBSTITUTE(SUBSTITUTE({c},"~","~~"),"*","~*"),"?","~?")'
def review_formula(slug,r,groups,last):
    # Input range is contiguous and excludes all formula cells.
    checks=[]
    def check(test,message):checks.append((test,message))
    def required(c,label): check(blank(c,r),f'Held missing {label}')
    def invalid(test,label):check(f'NOT({test})',f'Held invalid {label}')
    date_first=slug in {'weekly-habit-scorecard','weekly-time-budget-audit','cash-movement-ledger'}
    required('A', 'date' if date_first else {'2027-resolution-milestones':'resolution','invoice-follow-up-desk':'invoice reference','subscription-renewal-cost-planner':'subscription','freelance-project-profitability':'project'}[slug])
    if date_first:invalid(date_ok('A',r),'date')
    required('B',{'cash-movement-ledger':'direction','invoice-follow-up-desk':'client alias'}.get(slug,'category'))
    if slug=='cash-movement-ledger':
        invalid(listed('B',r,['Income','Expense']),'direction')
        required('C','category');invalid(listed('C',r,groups),'category')
        invalid(numeric('E',r),'amount')
    elif slug=='invoice-follow-up-desk':
        # Exact textual identifier, escaped wildcards; trimmed alias must be canonical.
        invalid(f'A{r}=TRIM(A{r}&"")','invoice reference')
        check(f'COUNTIF($A$6:$A$205,"="&{escaped(f"A{r}")})>1','Held duplicate invoice reference')
        invalid(date_ok('C',r),'issue date');invalid(date_ok('D',r),'due date')
        invalid('AND(ISNUMBER(Dashboard!$C$3),Dashboard!$C$3=INT(Dashboard!$C$3),Dashboard!$C$3>=DATE(2000,1,1),Dashboard!$C$3<=DATE(2100,12,31))','reporting date')
        check(f'OR(D{r}<C{r},C{r}>Dashboard!$C$3)','Held date sequence')
        invalid(numeric('E',r),'invoiced amount');invalid(numeric('F',r),'received amount')
        check(f'F{r}>E{r}','Held excess receipt')
    else:
        invalid(listed('B',r,groups),'category')
        if slug=='2027-resolution-milestones':
            invalid(numeric('C',r),'target');check(f'C{r}<=0','Held nonpositive target')
            invalid(numeric('D',r),'completed units');invalid(date_ok('E',r),'target date')
        elif slug=='weekly-habit-scorecard':
            invalid(numeric('C',r,7,1,True),'target days');invalid(numeric('D',r,7,0,True),'completed days')
            check(f'COUNTIFS($A$6:$A$205,A{r},$B$6:$B$205,B{r})>1','Held duplicate habit week')
        elif slug=='weekly-time-budget-audit':
            invalid(numeric('C',r,168),'planned hours');invalid(numeric('D',r,168),'actual hours')
            check(f'COUNTIFS($A$6:$A$205,A{r},$B$6:$B$205,B{r})>1','Held duplicate activity week')
        elif slug=='subscription-renewal-cost-planner':
            required('C','billing cycle');invalid(listed('C',r,['Monthly','Quarterly','Annual']),'billing cycle')
            invalid(numeric('D',r),'charge');invalid(date_ok('E',r),'renewal date')
        elif slug=='freelance-project-profitability':
            for c,label in [('C','revenue'),('D','direct cost'),('F','actual hours'),('G','labor rate')]:
                invalid(numeric(c,r),label)
            # Estimated hours are contextual, optional; a provided value must be valid.
            invalid(f'OR(ISBLANK(E{r}),{numeric("E",r)})','estimated hours')
    core='"Valid"'
    for cond,msg in reversed(checks):core=f'IF({cond},"{msg}",{core})'
    return f'=IF(COUNTA(A{r}:{last}{r})=0,"",IFERROR({core},"Held invalid input"))'

def prepare_review(slug,headers,rows,formulas,types,metrics,groups,gs,gv,instructions):
    from string import ascii_uppercase as COL
    n=len(headers);last=COL[min(formulas)-1];status_col=COL[n];status_range=rng(status_col)
    headers=headers+['Review status']
    # Numeric existing calculated outputs always rely on review gate, including downstream formulas.
    expressions={
        '2027-resolution-milestones':{5:'MIN(1,D{r}/C{r})'},
        'weekly-habit-scorecard':{4:'MIN(1,D{r}/C{r})'},
        'weekly-time-budget-audit':{4:'D{r}-C{r}'},
        'cash-movement-ledger':{5:'IF(B{r}="Income",E{r},-E{r})'},
        'invoice-follow-up-desk':{6:'E{r}-F{r}',7:'IF(G{r}=0,"Paid",IF(D{r}<Dashboard!$C$3,"Overdue","Open"))'},
        'subscription-renewal-cost-planner':{5:'IF(C{r}="Monthly",D{r},IF(C{r}="Quarterly",D{r}/3,D{r}/12))',6:'12*F{r}'},
        'freelance-project-profitability':{7:'C{r}-D{r}-F{r}*G{r}',8:'IF(C{r}=0,"",H{r}/C{r})'},
    }[slug]
    revised={}
    for j,(_,v) in formulas.items():
        expr=expressions[j]
        revised[j]=(lambda r,expr=expr:f'=IF({status_col}{r}="Valid",{expr.format(r=r)},"")',v)
    revised[n]=(lambda r:review_formula(slug,r,groups,last),lambda row:'Valid')
    types=dict(types);types[n]='t'
    valid_count=f'COUNTIF({status_range},"Valid")'
    held_count=f'COUNTIF({status_range},"Held*")'
    def sum_valid(c):return f'SUMIF({status_range},"Valid",{rng(c)})'
    def sum_by(c,selector,group):return f'SUMIFS({rng(c)},{status_range},"Valid",{rng(selector)},{group})'
    def setmetric(i,f,label=None):
        l,old,v,k=metrics[i];metrics[i]=(label or l,f,v,k)
    metrics=list(metrics)
    if slug=='2027-resolution-milestones':
        setmetric(0,'='+valid_count);setmetric(2,f'=IF(COUNT({rng("F")})=0,"",AVERAGE({rng("F")}))')
    elif slug=='weekly-habit-scorecard':
        setmetric(0,'='+valid_count);setmetric(2,f'=IF(COUNT({rng("E")})=0,"",AVERAGE({rng("E")}))')
    elif slug=='subscription-renewal-cost-planner':setmetric(0,'='+valid_count)
    elif slug=='weekly-time-budget-audit':
        setmetric(0,'='+sum_valid('C'));setmetric(1,'='+sum_valid('D'))
        gs=lambda r,j:f'={sum_by("C" if j==0 else "D","B",f"B{r}")}'
    elif slug=='cash-movement-ledger':
        setmetric(0,'='+sum_by('E','B','"Income"'));setmetric(1,'='+sum_by('E','B','"Expense"'))
        gs=lambda r,j:f'=SUMIFS({rng("E")},{status_range},"Valid",{rng("C")},B{r},{rng("B")},"{"Income" if j==0 else "Expense"}")'
    elif slug=='invoice-follow-up-desk':setmetric(0,'='+sum_valid('E'))
    elif slug=='freelance-project-profitability':
        setmetric(0,'='+sum_valid('C'));setmetric(2,f'=IF({sum_valid("C")}=0,"",SUM({rng("H")})/{sum_valid("C")})')
        gs=lambda r,j:f'={sum_by("C" if j==0 else "H","B",f"B{r}")}'
    if slug in {'2027-resolution-milestones','weekly-habit-scorecard'}:
        col='F' if slug=='2027-resolution-milestones' else 'E'
        gs=lambda r,j:f'=IF(COUNTIFS({rng("B")},B{r},{status_range},"Valid")=0,"",AVERAGEIF({rng("B")},B{r},{rng(col)}))'
        oldgv=gv;gv=lambda g,j:oldgv(g,j) if any(x[1]==g for x in rows) else ''
    metrics += [('Held rows','='+held_count,0,'i'),('Valid rows','='+valid_count,len(rows),'i')]
    instructions=list(instructions)+['The Review status identifies populated incomplete, invalid or duplicated records. Held rows are excluded from all verified metrics and chart totals; fix inputs before relying on totals. Entirely empty rows remain blank. Zero is a recorded number; blanks are not zero.']
    if slug in {'weekly-habit-scorecard','weekly-time-budget-audit','2027-resolution-milestones','subscription-renewal-cost-planner','freelance-project-profitability','cash-movement-ledger'}:
        instructions+=['Choose one listed category (or Other where offered). If changing categories, update validation, review checks and chart labels together.']
    if slug=='invoice-follow-up-desk':
        instructions+=['Use unique trimmed invoice references. Report only issued invoices as of the review date with consistent issue/due dates and recorded amounts. Excess receipts are held; no later receipt history is inferred.']
    if slug=='freelance-project-profitability':
        instructions+=['Estimated hours are optional context; actual hours and labor rate are required. Weighted margin is undefined when verified revenue totals zero.']
    return headers,revised,types,metrics,gs,gv,instructions

def make(title,slug,description,headers,rows,formulas,validation,types,metrics,groups,series,gs,gv,instructions,asof=None):
    headers,formulas,types,metrics,gs,gv,instructions=prepare_review(slug,headers,rows,formulas,types,metrics,groups,gs,gv,instructions)
    wb=xlsxwriter.Workbook(OUT/(slug+'.xlsx'))
    wb.set_properties({'title':title,'author':'Peedeefff','comments':'Original template with fictional example data. No macros.'})
    wb.set_calc_mode('auto')
    navy,teal,ink,light='#122D3B','#087F78','#233849','#E6F5F2'
    title_style=wb.add_format({'font_name':'Aptos Display','font_size':22,'bold':True,'font_color':'#FFFFFF','bg_color':navy,'valign':'vcenter'})
    hint=wb.add_format({'font_size':11,'font_color':'#536E7B','text_wrap':True,'valign':'vcenter'})
    heading=wb.add_format({'font_color':'#FFFFFF','bg_color':teal,'bold':True,'text_wrap':True,'valign':'vcenter'})
    card=wb.add_format({'font_color':navy,'bg_color':light,'bold':True,'valign':'vcenter','text_wrap':True})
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
        intro.merge_range(i,1,i,6,f'{i-6}. {inst}',text_style);intro.set_row(i,50 if len(inst)>145 else 40)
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
    tracker.set_column(n-1,n-1,35)
    tracker.conditional_format(START-1,n-1,END-1,n-1,{'type':'text','criteria':'containing','value':'Held','format':wb.add_format({'bg_color':'#FCE4D6','font_color':'#9C2A16','bold':True})})
    dash=wb.add_worksheet('Dashboard');dash.hide_gridlines(2);dash.set_tab_color('#F3AC58')
    dash.set_column('A:A',4);dash.set_column('B:B',31);dash.set_column('C:E',19);dash.set_column('F:L',13);dash.set_row(1,44)
    dash.merge_range('B2:L2',title+'  |  Dashboard',title_style)
    if asof:
        dash.write('B3','Reporting as of',hint);dash.write_datetime('C3',datetime.combine(asof,datetime.min.time()),styles['d','input']);dash.merge_range('E3:L3','Verified rows only | Held rows excluded; review Tracker',hint);dash.data_validation('C3', {'error_type':'stop', **dateval()})
    else:dash.merge_range('B3:L3','Verified rows only | Held rows excluded; review Tracker',hint)
    dash.write_row('B5',['KEY METRIC','VALUE'],heading)
    for i,(label,formula,value,kind) in enumerate(metrics,5):
        dash.write(i,1,label,card);dash.write_formula(i,2,formula,styles[kind,'calc'],value);dash.set_row(i,28)
    gr=11;dash.write_row(gr-1,1,['BREAKDOWN',*series],heading)
    for i,g in enumerate(groups,gr):
        dash.write(i,1,g,styles['t','input'])
        for c in range(len(series)):
            dash.write_formula(i,c+2,gs(i+1,c),styles['n','calc'],gv(g,c))
    chart=wb.add_chart({'type':'column'})
    for j in range(len(series)):
        chart.add_series({'name':['Dashboard',gr-1,j+2],'categories':['Dashboard',gr,1,gr+len(groups)-1,1],
            'values':['Dashboard',gr,j+2,gr+len(groups)-1,j+2],
            'values_data':[None if gv(g,j)=='' else gv(g,j) for g in groups],'fill':{'color':[teal,'#F3AC58','#617E93'][j]},'border':{'none':True}})
    chart.show_blanks_as('gap')
    chart.set_title({'name':'Verified rows — at a glance'});chart.set_legend({'position':'bottom'} if len(series)>1 else {'none':True})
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
def goals():
    rows=[('Read 12 books','Learning',12,3,D(2027,12,31),None),('Build 3 demos','Career',3,1,D(2027,6,30),None),('Walk 100 times','Wellbeing',100,15,D(2027,12,31),None),('Save milestone','Finances',5,5,D(2027,4,30),None),('Visit parks','Personal',4,2,D(2027,10,31),None)]
    groups=['Learning','Career','Wellbeing','Finances','Personal'];rate=lambda row:min(1,safe(row[3],row[2]))
    return make('2027 Resolution Milestones','2027-resolution-milestones','Turn resolutions into measurable outcomes and compare progress across life areas.',
      ['Resolution','Life area','Target units','Completed units','Target date','Progress %'],rows,
      {5:(guard(lambda r:f'IF(OR(C{r}<=0,D{r}=""),"",MIN(1,D{r}/C{r}))'),rate)},
      {1:options(groups),2:positive(),3:positive(),4:dateval()},{2:'n',3:'n',4:'d',5:'p'},
      [metric('Active resolutions',cnt(),len(rows),'i'),metric('Reached target',f'=COUNTIF({rng("F")},">=1")',sum(rate(x)>=1 for x in rows),'i'),metric('Average progress',f'=IFERROR(AVERAGE({rng("F")}),0)',safe(sum(map(rate,rows)),len(rows)),'p')],
      groups,['Progress (fraction)'],lambda r,j:f'=IFERROR(AVERAGEIF({rng("B")},B{r},{rng("F")}),0)',lambda g,j:avg_rate(rows,1,g,rate),
      ['Use a positive numeric target and choose a meaningful unit such as books, sessions or milestones.','A zero target is held; values beyond target cap at 100%.'])
def habits():
    rows=[(D(2027,1,4),'Reading',5,4,None),(D(2027,1,4),'Exercise',3,3,None),(D(2027,1,4),'Journal',7,5,None),(D(2027,1,11),'Reading',5,5,None),(D(2027,1,11),'Exercise',3,1,None),(D(2027,1,11),'Journal',7,7,None)]
    groups=['Reading','Exercise','Journal','Meditation','Learning'];rate=lambda row:min(1,safe(row[3],row[2]))
    return make('Flexible Weekly Habit Scorecard','weekly-habit-scorecard','Replace brittle daily streaks with weekly targets and track recovery week by week.',
      ['Week starts','Habit','Target days','Days completed','Completion %'],rows,
      {4:(guard(lambda r:f'IF(OR(C{r}<=0,D{r}=""),"",MIN(1,D{r}/C{r}))'),rate)},
      {0:dateval(),1:options(groups),2:integer(7),3:integer(7)},{0:'d',2:'i',3:'i',4:'p'},
      [metric('Habit-week records',cnt(),len(rows),'i'),metric('Targets met',f'=COUNTIF({rng("E")},">=1")',sum(rate(x)>=1 for x in rows),'i'),metric('Average completion',f'=IFERROR(AVERAGE({rng("E")}),0)',safe(sum(map(rate,rows)),len(rows)),'p')],
      groups,['Completion (fraction)'],lambda r,j:f'=IFERROR(AVERAGEIF({rng("B")},B{r},{rng("E")}),0)',lambda g,j:avg_rate(rows,1,g,rate),
      ['Enter one row per habit per week and choose a realistic 1–7 day target.','A missed day is not a reset; add a new row next week. Choose one listed habit; each habit-week key must be unique.'])
def time_audit():
    rows=[(D(2027,1,4),'Deep work',12,10,None),(D(2027,1,4),'Admin',4,6,None),(D(2027,1,4),'Learning',5,3,None),(D(2027,1,4),'Rest',7,8,None),(D(2027,1,11),'Deep work',10,12,None)]
    groups=['Deep work','Admin','Learning','Rest','Other']
    return make('Weekly Time Budget & Audit','weekly-time-budget-audit','Plan your weekly capacity, log actual hours and review where time went.',
      ['Week starts','Activity bucket','Planned hours','Actual hours','Actual minus plan'],rows,
      {4:(guard(lambda r:f'IF(OR(C{r}="",D{r}=""),"",D{r}-C{r})'),lambda row:row[3]-row[2])},
      {0:dateval(),1:options(groups),2:positive(168),3:positive(168)},{0:'d',2:'n',3:'n',4:'n'},
      [metric('Planned hours',f'=SUM({rng("C")})',total(rows,2)),metric('Actual hours',f'=SUM({rng("D")})',total(rows,3)),metric('Variance hours',f'=SUM({rng("E")})',total(rows,3)-total(rows,2))],
      groups,['Planned hours','Actual hours'],lambda r,j:f'=SUMIF({rng("B")},B{r},{rng("C" if j==0 else "D")})',lambda g,j:breakdown(rows,1,2,g,j),
      ['Record one category total per week; duplicated category-week keys are held.','The dashboard aggregates all recorded weeks. Filter Tracker to review an individual week.'])
def cash_ledger():
    rows=[(D(2027,1,2),'Income','Sales','Demo invoice',1200,None),(D(2027,1,3),'Expense','Software','Demo tool',45,None),(D(2027,1,4),'Expense','Travel','Demo travel',35,None),(D(2027,1,8),'Income','Services','Demo project',480,None),(D(2027,1,9),'Expense','Supplies','Demo supplies',92,None)]
    groups=['Sales','Services','Software','Supplies','Travel','Other']
    direction=lambda typ:sum(x[4] for x in rows if x[1]==typ)
    return make('Simple Cash Movement Ledger','cash-movement-ledger','Track small-project cash inflows and outflows. A practical organizer, not a statutory ledger.',
      ['Transaction date','Direction','Category','Description','Amount','Net cash impact'],rows,
      {5:(guard(lambda r:f'IF(OR(B{r}="",E{r}=""),"",IF(B{r}="Income",E{r},IF(B{r}="Expense",-E{r},"")))'),lambda x:x[4] if x[1]=='Income' else -x[4])},
      {0:dateval(),1:options(['Income','Expense']),2:options(groups),4:positive()},{0:'d',4:'a',5:'a'},
      [metric('Cash received',f'=SUMIF({rng("B")},"Income",{rng("E")})',direction('Income'),'a'),metric('Cash paid',f'=SUMIF({rng("B")},"Expense",{rng("E")})',direction('Expense'),'a'),metric('Net cash movement',f'=SUM({rng("F")})',direction('Income')-direction('Expense'),'a')],
      groups,['Inflow','Outflow'],lambda r,j:f'=SUMIFS({rng("E")},{rng("C")},B{r},{rng("B")},"{"Income" if j==0 else "Expense"}")',lambda g,j:sum(x[4] for x in rows if x[2]==g and x[1]==('Income' if j==0 else 'Expense')),
      ['Enter positive amounts and choose Income or Expense; the Net column applies direction.','Exclude inter-account transfers unless they represent external cash movement. Reconcile to your own records.'])
def invoices():
    asof=D(2027,1,31)
    rows=[('INV-DEMO-01','Example A',D(2027,1,1),D(2027,1,15),450,450,None,None),('INV-DEMO-02','Example B',D(2027,1,3),D(2027,1,25),800,350,None,None),('INV-DEMO-03','Example C',D(2027,1,18),D(2027,2,10),600,0,None,None),('INV-DEMO-04','Example D',D(2027,1,20),D(2027,1,28),300,0,None,None)]
    balance=lambda x:max(0,x[4]-x[5]);status=lambda x:'Paid' if balance(x)==0 else ('Overdue' if x[3]<asof else 'Open')
    return make('Invoice Follow-up Desk','invoice-follow-up-desk','Identify unpaid and overdue invoice balances using an editable reporting date.',
      ['Invoice reference','Client alias','Issue date','Due date','Invoiced amount','Received amount','Open balance','Status'],rows,
      {6:(guard(lambda r:f'IF(OR(E{r}="",F{r}=""),"",MAX(0,E{r}-F{r}))'),balance),
       7:(guard(lambda r:f'IF(OR(D{r}="",G{r}=""),"",IF(G{r}=0,"Paid",IF(D{r}<Dashboard!$C$3,"Overdue","Open")))'),status)},
      {2:dateval(),3:dateval(),4:positive(),5:positive()},{2:'d',3:'d',4:'a',5:'a',6:'a'},
      [metric('Total invoiced',f'=SUM({rng("E")})',total(rows,4),'a'),metric('Total outstanding',f'=SUM({rng("G")})',sum(map(balance,rows)),'a'),metric('Overdue balance',f'=SUMIF({rng("H")},"Overdue",{rng("G")})',sum(balance(x) for x in rows if status(x)=='Overdue'),'a')],
      ['Paid','Open','Overdue'],['Open balance'],lambda r,j:f'=SUMIF({rng("H")},B{r},{rng("G")})',lambda g,j:sum(balance(x) for x in rows if status(x)==g),
      ['Change Dashboard reporting date to your chosen review date. Enter zero received when unpaid and update on actual receipt.','This workbook does not send invoices, reminders, or collect payments. Use client aliases when sharing; record excess receipts separately.'],asof)
def subscriptions():
    rows=[('Demo design tool','Software','Monthly',18,D(2027,2,1),None,None),('Demo cloud','Infrastructure','Annual',96,D(2027,5,12),None,None),('Demo course','Learning','Quarterly',30,D(2027,3,1),None,None),('Demo domain','Infrastructure','Annual',14,D(2027,7,4),None,None)]
    groups=['Software','Infrastructure','Learning','Media','Other'];divisor={'Monthly':1,'Quarterly':3,'Annual':12};cost=lambda x:x[3]/divisor[x[2]]
    return make('Subscription Renewal Cost Planner','subscription-renewal-cost-planner','Convert recurring charges to monthly and annual equivalents and review renewal dates.',
      ['Subscription','Category','Billing cycle','Charge amount','Next renewal','Monthly equivalent','Annual estimate'],rows,
      {5:(guard(lambda r:f'IF(OR(C{r}="",D{r}=""),"",IF(C{r}="Monthly",D{r},IF(C{r}="Quarterly",D{r}/3,IF(C{r}="Annual",D{r}/12,""))))'),cost),
       6:(guard(lambda r:f'IF(F{r}="","",12*F{r})'),lambda x:12*cost(x))},
      {1:options(groups),2:options(divisor),3:positive(),4:dateval()},{3:'a',4:'d',5:'a',6:'a'},
      [metric('Active subscriptions',cnt(),len(rows),'i'),metric('Monthly equivalent',f'=SUM({rng("F")})',sum(map(cost,rows)),'a'),metric('Annual estimate',f'=SUM({rng("G")})',12*sum(map(cost,rows)),'a')],
      groups,['Monthly equivalent'],lambda r,j:f'=SUMIF({rng("B")},B{r},{rng("F")})',lambda g,j:sum(cost(x) for x in rows if x[1]==g),
      ['Enter the amount charged for each selected billing cycle.','Renewal dates are manual references, not automatic reminders. Remove ended plans from Tracker.'])
def profitability():
    rows=[('Demo landing page','Web design',500,40,8,9,20,None,None),('Demo data cleanup','Operations',160,10,3,4,20,None,None),('Demo brand refresh','Design',350,35,6,7,25,None,None),('Demo content kit','Content',100,15,3,5,25,None,None)]
    groups=['Web design','Operations','Design','Content','Other'];net=lambda x:x[2]-x[3]-x[5]*x[6];margin=lambda x:safe(net(x),x[2])
    return make('Freelance Project Profitability','freelance-project-profitability','Estimate project contribution after direct expenses and an internal cost of work time.',
      ['Project','Service category','Revenue','Direct cost','Estimate hours','Actual hours','Labor rate/hour','Contribution','Margin %'],rows,
      {7:(guard(lambda r:f'IF(COUNT(C{r}:G{r})<5,"",C{r}-D{r}-F{r}*G{r})'),net),
       8:(guard(lambda r:f'IF(OR(C{r}<=0,H{r}=""),"",H{r}/C{r})'),margin)},
      {1:options(groups),2:positive(),3:positive(),4:positive(),5:positive(),6:positive()},{2:'a',3:'a',4:'n',5:'n',6:'a',7:'a',8:'p'},
      [metric('Revenue',f'=SUM({rng("C")})',total(rows,2),'a'),metric('Estimated contribution',f'=SUM({rng("H")})',sum(map(net,rows)),'a'),metric('Weighted margin',f'=IFERROR(SUM({rng("H")})/SUM({rng("C")}),0)',safe(sum(map(net,rows)),total(rows,2)),'p')],
      groups,['Revenue','Contribution'],lambda r,j:f'=SUMIF({rng("B")},B{r},{rng("C" if j==0 else "H")})',lambda g,j:sum(x[2] if j==0 else net(x) for x in rows if x[1]==g),
      ['Labor rate is your internal estimated time cost. Avoid counting labor as both direct cost and hourly cost.','Contribution is not statutory profit: general overhead, taxes, financing and adjustments are excluded.'])
if __name__=='__main__':
    records=[fn() for fn in (goals,habits,time_audit,cash_ledger,invoices,subscriptions,profitability)]
    (OUT/'manifest.json').write_text(json.dumps(records,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('Generated',len(records),'formula-bearing workbooks')
