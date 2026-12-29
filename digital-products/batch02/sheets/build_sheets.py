#!/usr/bin/env python3
"""Seven original spreadsheet templates by Peedeefff; requires XlsxWriter."""
from pathlib import Path
from datetime import date, datetime
import json
import xlsxwriter
from xlsxwriter.utility import xl_col_to_name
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

# Eligibility policy: populated incomplete records held, explicit zero valid, empty rows excluded.
# The only accepted inputs are the documented category + numeric/date ranges.
POLICY={
 "inventory-value-restock-planner":("H",("C","D","E","F","G","H"),("C","D","G","H"),{"C":1e7,"D":1e7,"E":1e12,"F":1e7,"G":365,"H":1e7}),
 "order-fulfilment-backlog":("F",("C","D","E","F"),("C","D","E","F"),{"E":1e7,"F":1e7}),
 "break-even-units-scenario-lab":("E",("C","D","E"),(),{"C":1e12,"D":1e12,"E":1e12}),
 "payment-fee-scenario-estimator":("F",("C","D","E","F"),("C",),{"C":1e7,"D":1e12,"E":1,"F":1e12}),
 "stocktake-variance-register":("E",("C","D","E"),("C","D"),{"C":1e7,"D":1e7,"E":1e12}),
 "purchase-order-receiving-reconciliation":("F",("C","D","E","F"),("C","D","E"),{"C":1e7,"D":1e7,"E":1e7,"F":1e12}),
 "campaign-utm-performance-log":("H",("D","E","F","G","H"),("D","E","F"),{"D":1e8,"E":1e8,"F":1e8,"G":1e12,"H":1e12}),
}
def state_formula(slug,r,groups):
    last,nums,ints,limits=POLICY[slug]
    valid_group='OR('+','.join(f'B{r}="{g}"' for g in groups)+')'
    tests=[f'COUNT({",".join(c+str(r) for c in nums)})={len(nums)}']
    tests += [f'AND({c}{r}>=0,{c}{r}<={v:g})' for c,v in limits.items()]
    tests += [f'{c}{r}=INT({c}{r})' for c in ints]
    if slug=="order-fulfilment-backlog":
        tests += [f'AND(C{r}>=DATE(2000,1,1),C{r}<=DATE(2100,12,31),D{r}>=C{r},D{r}<=DATE(2100,12,31),ISNUMBER(Dashboard!$C$3),Dashboard!$C$3=INT(Dashboard!$C$3),Dashboard!$C$3>=DATE(2000,1,1),Dashboard!$C$3<=DATE(2100,12,31))']
    logical = f'LEN(TRIM(B{r}&""))=0'
    if slug=="campaign-utm-performance-log":logical=f'OR({logical},LEN(TRIM(C{r}&""))=0)'
    # Aliases case-insensitive; Excel COUNTIF wildcard escapes make literal comparisons.
    dup=f'COUNTIF($A$6:$A$205,"="&SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(A{r}&"","~","~~"),"*","~*"),"?","~?"))>1'
    extra='"Eligible"'
    if slug=="break-even-units-scenario-lab":extra=f'IF(COUNTIF($B$6:$B$205,B{r})>1,"Held duplicate scenario category","Eligible")'
    if slug=="purchase-order-receiving-reconciliation":extra=f'IF(D{r}+E{r}>C{r},"Held received excess","Eligible")'
    if slug=="order-fulfilment-backlog":extra=f'IF(F{r}>E{r},"Held excess dispatch","Eligible")'
    if slug=="campaign-utm-performance-log":extra=f'IF(E{r}>D{r},"Held clicks exceed impressions","Eligible")'
    return f'=IF(COUNTA(A{r}:{last}{r})=0,"",IFERROR(IF(LEN(TRIM(A{r}&""))=0,"Held missing alias",IF({logical},"Held missing logical field",IF(TRIM(A{r}&"")<>A{r}&"","Held invalid alias whitespace",IF({dup},"Held duplicate alias",IF(NOT({valid_group}),"Held unknown category",IF(NOT(AND({",".join(tests)})),"Held invalid/missing input",{extra})))))),"Held invalid/missing input"))'
def baseline_state(slug,row):
    if slug=="purchase-order-receiving-reconciliation" and row[3]+row[4]>row[2]:return "Held received excess"
    return "Eligible"
def apply_policy(slug,headers,rows,formulas,types,metrics,groups,series,gs,gv,instructions):
    status_index=len(headers);status_col=xl_col_to_name(status_index);status_range=rng(status_col)
    eligible=[x for x in rows if baseline_state(slug,x)=="Eligible"]
    new={}
    for col,(fn,v) in formulas.items():
        def fixed(r,fn=fn,col=col):
            old=fn(r);prefix=f'=IF(A{r}="","",';assert old.startswith(prefix)
            original=old[len(prefix):-1]
            # Existing textual status columns display the explicit reason, not a fictitious clear.
            fail=f'{status_col}{r}' if (slug,col) in [("order-fulfilment-backlog",7),("purchase-order-receiving-reconciliation",8)] else '""'
            return f'=IF({status_col}{r}="","",IF({status_col}{r}="Eligible",{original},{fail}))'
        def cache(x,v=v,col=col):
            status=baseline_state(slug,x)
            return v(x) if status=="Eligible" else status if (slug,col) in [("order-fulfilment-backlog",7),("purchase-order-receiving-reconciliation",8)] else ""
        new[col]=(fixed,cache)
    new[status_index]=(lambda r:state_formula(slug,r,groups),lambda x:baseline_state(slug,x))
    headers=[*headers,"Input review"]
    types={**types,status_index:"t"}
    def esum(c):return f'SUMIF({status_range},"Eligible",{rng(c)})'
    def egroup(c,r):return f'SUMIFS({rng(c)},{rng("B")},B{r},{status_range},"Eligible")'
    if slug=="payment-fee-scenario-estimator":
        metrics=[metric("Eligible aggregate gross",f'={esum("D")}',sum(x[3] for x in eligible),'a'),metrics[1],metrics[2]]
    elif slug=="purchase-order-receiving-reconciliation":
        metrics=[metric("Eligible units not accepted",f'=SUM({rng("G")})',sum(max(0,x[2]-x[3]) for x in eligible),'i'),metric("Eligible rejected units",f'={esum("E")}',sum(x[4] for x in eligible),'i'),metric("Eligible accepted at PO cost",f'=SUM({rng("H")})',sum(x[3]*x[5] for x in eligible),'a')]
        gs=lambda r,j:f'={egroup("G" if j==0 else "E",r)}'
        gv=lambda g,j:sum((max(0,x[2]-x[3]) if j==0 else x[4]) for x in eligible if x[1]==g)
    elif slug=="campaign-utm-performance-log":
        metrics=[metric("Eligible weighted click rate",f'=IF({esum("D")}=0,"",{esum("E")}/{esum("D")})',safe(total(eligible,4),total(eligible,3)),'p'),metric("Eligible conversions per click",f'=IF({esum("E")}=0,"",{esum("F")}/{esum("E")})',safe(total(eligible,5),total(eligible,4)),'p'),metric("Eligible revenue / spend",f'=IF({esum("H")}=0,"",{esum("G")}/{esum("H")})',safe(total(eligible,6),total(eligible,7)),'n')]
        gs=lambda r,j:f'={egroup("G" if j==0 else "H",r)}'
        gv=lambda g,j:breakdown(eligible,1,6,g,j)
        # Explicit denominator zero means undefined at row level, not 0.
    elif slug=="break-even-units-scenario-lab":
        metrics=[metric("Eligible alternatives",f'=COUNTIF({status_range},"Eligible")',len(eligible),'i'),*metrics[1:]]
        series=["Break-even units (blank if unavailable)"]
        gs=lambda r,j:f'=IF(COUNTIFS({rng("B")},B{r},{rng("G")},">=0",{rng("G")},"<>")=0,"",SUMIF({rng("B")},B{r},{rng("G")}))'
        import math
        gv=lambda g,j:sum(math.ceil(x[4]/(x[2]-x[3])) for x in eligible if x[1]==g and x[2]>x[3]) if any(x[1]==g and x[2]>x[3] for x in eligible) else ""
    metrics=[*metrics,metric("Held input rows",f'=COUNTIF({status_range},"Held*")',len(rows)-len(eligible),'i')]
    instructions=[*instructions,"Held input rows are excluded from calculated results and eligible totals. Review the last Tracker column; missing alias, missing logical field, duplicate alias, unknown category or invalid input remains visible. Fully empty rows are excluded."]
    if slug=="purchase-order-receiving-reconciliation":instructions.append("Excess receipts are held in full until reconciled; raw quantities remain visible in Tracker but are not included in eligible dashboard totals.")
    if slug=="payment-fee-scenario-estimator":instructions.append("Totals are arithmetic across only comparable non-overlapping scenarios/periods in one currency. Do not sum mutually exclusive alternatives.")
    if slug=="break-even-units-scenario-lab":instructions.append("No finite break-even shows a blank numeric result and dashboard breakdown cell; chart rendering of blanks varies by app. True numeric zero is distinct in the breakdown table.")
    return headers,new,types,metrics,series,gs,gv,instructions
def make(title,slug,description,headers,rows,formulas,validation,types,metrics,groups,series,gs,gv,instructions,asof=None):
    headers,formulas,types,metrics,series,gs,gv,instructions=apply_policy(slug,headers,rows,formulas,types,metrics,groups,series,gs,gv,instructions)
    wb=xlsxwriter.Workbook(OUT/(slug+'.xlsx'))
    wb.set_properties({'title':title,'author':'Peedeefff','comments':'Original template with fictional example data. No macros.'})
    wb.set_calc_mode('auto')
    navy,teal,ink,light='#122D3B','#087F78','#233849','#E6F5F2'
    title_style=wb.add_format({'font_name':'Aptos Display','font_size':22,'bold':True,'font_color':'#FFFFFF','bg_color':navy,'valign':'vcenter'})
    hint=wb.add_format({'font_size':11,'font_color':'#536E7B','text_wrap':True,'valign':'vcenter'})
    heading=wb.add_format({'font_color':'#FFFFFF','bg_color':teal,'bold':True,'text_wrap':True,'valign':'vcenter'})
    card=wb.add_format({'font_color':navy,'bg_color':light,'bold':True,'valign':'vcenter','text_wrap':True})
    attention=wb.add_format({'bg_color':'#FFE1D7','font_color':'#932D20','bold':True})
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
    tracker.conditional_format(START-1,n-1,END-1,n-1,{'type':'text','criteria':'containing','value':'Held','format':attention})
    dash=wb.add_worksheet('Dashboard');dash.hide_gridlines(2);dash.set_tab_color('#F3AC58')
    dash.set_column('A:A',4);dash.set_column('B:B',31);dash.set_column('C:E',19);dash.set_column('F:L',13);dash.set_row(1,44)
    dash.merge_range('B2:L2',title+'  |  Dashboard',title_style)
    if asof:
        dash.write('B3','Reporting as of',hint);dash.write_datetime('C3',datetime.combine(asof,datetime.min.time()),styles['d','input'])
    else:dash.merge_range('B3:L3','Live snapshot based on all rows in Tracker',hint)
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
            'values':['Dashboard',gr,j+2,gr+len(groups)-1,j+2],'values_data':[None if gv(g,j)=='' else gv(g,j) for g in groups],'fill':{'color':[teal,'#F3AC58','#617E93'][j]},'border':{'none':True}})
    chart.show_blanks_as('gap');chart.set_title({'name':'At a glance'});chart.set_legend({'position':'bottom'} if len(series)>1 else {'none':True})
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
def inventory():
    rows=[('SKU-A','Accessories',14,4,5,3,7,4,None,None),('SKU-B','Packaging',40,0,1,2,5,6,None,None),('SKU-C','Accessories',3,2,12,4,3,2,None,None),('SKU-D','Consumables',0,20,3,2,8,4,None,None)]
    groups=['Accessories','Packaging','Consumables','Other']
    value=lambda x:x[2]*x[4]
    reorder=lambda x:max(0,x[5]*x[6]+x[7]-x[2]-x[3])
    return make('Inventory Value & Restock Planner','inventory-value-restock-planner','Use daily demand, lead time, safety stock and incoming purchases to estimate replenishment quantities.',
      ['Product SKU','Category','On hand qty','On-order qty','Unit carrying cost','Daily demand','Lead days','Safety stock','Stock value','Indicative order qty'],rows,
      {8:(guard(lambda r:f'IF(COUNT(C{r},E{r})<2,"",C{r}*E{r})'),value),
       9:(guard(lambda r:f'IF(COUNT(C{r}:H{r})<6,"",MAX(0,ROUNDUP(F{r}*G{r}+H{r}-C{r}-D{r},0)))'),reorder)},
      {1:options(groups),2:integer(10000000),3:integer(10000000),4:positive(),5:positive(10000000),6:integer(365),7:integer(10000000)},{2:'i',3:'i',4:'a',5:'n',6:'i',7:'i',8:'a',9:'i'},
      [metric('Stock value',f'=SUM({rng("I")})',sum(map(value,rows)),'a'),metric('SKUs to reorder',f'=COUNTIF({rng("J")},">0")',sum(reorder(x)>0 for x in rows),'i'),metric('Indicative restock units',f'=SUM({rng("J")})',sum(map(reorder,rows)),'i')],
      groups,['Indicative restock units'],lambda r,j:f'=SUMIF({rng("B")},B{r},{rng("J")})',lambda g,j:sum(reorder(x) for x in rows if x[1]==g),
      ['Fill every numeric cell, including zero, so the suggested order quantity can calculate. Daily demand should come from your own recent sales.','Reorder quantity targets one lead-time demand window plus safety stock, net of on-hand and incoming units; adjust for pack sizes, demand swings and supplier minimums. This does not issue orders.'])
def backlog():
    asof=D(2027,1,31)
    rows=[('DEMO-01','Website',D(2027,1,12),D(2027,1,21),10,7,None,None),('DEMO-02','Marketplace',D(2027,1,17),D(2027,1,25),3,3,None,None),('DEMO-03','Website',D(2027,1,25),D(2027,2,5),12,5,None,None),('DEMO-04','Direct',D(2027,1,21),D(2027,1,29),2,0,None,None),('DEMO-05','Marketplace',D(2027,1,29),D(2027,2,3),1,0,None,None)]
    groups=['Website','Marketplace','Direct','Other']
    balance=lambda x:max(0,x[4]-x[5]);status=lambda x:'Review' if x[5]>x[4] else ('Complete' if balance(x)==0 else ('Overdue' if x[3]<asof else 'Open'))
    return make('Order Fulfilment Backlog','order-fulfilment-backlog','Write down dispatch commitments, partial shipments, open quantities and overdue work.',
      ['Order reference','Sales channel','Order date','Dispatch due','Units ordered','Units dispatched','Open units','Fulfilment status'],rows,
      {6:(guard(lambda r:f'IF(COUNT(E{r}:F{r})<2,"",MAX(0,E{r}-F{r}))'),balance),
       7:(guard(lambda r:f'IF(ISNUMBER(G{r}),IF(G{r}=0,"Complete",IF(D{r}<Dashboard!$C$3,"Overdue","Open")),"")'),status)},
      {1:options(groups),2:dateval(),3:dateval(),4:integer(10000000),5:integer(10000000)},{2:'d',3:'d',4:'i',5:'i',6:'i'},
      [metric('Open order units',f'=SUM({rng("G")})',sum(map(balance,rows)),'i'),metric('Overdue order units',f'=SUMIF({rng("H")},"Overdue",{rng("G")})',sum(balance(x) for x in rows if status(x)=='Overdue'),'i'),metric('Orders with outstanding units',f'=COUNTIF({rng("G")},">0")',sum(balance(x)>0 for x in rows),'i')],
      groups,['Open units'],lambda r,j:f'=SUMIF({rng("B")},B{r},{rng("G")})',lambda g,j:sum(balance(x) for x in rows if x[1]==g),
      ['Set the reporting date on Dashboard. One row per order line; use clear synthetic references when sharing. Update dispatched units after physical dispatch.','Due date marks the date for dispatch, not guaranteed delivery. Over-dispatched quantities display Review. This sheet is not a live shipping integration.'],asof)
def break_even():
    import math
    rows=[('Demo promo','Promo',20,8,120,None,None,None),('Demo regular','Base',25,10,200,None,None,None),('Demo no margin','No margin',12,12,500,None,None,None),('Demo upgrade','Premium',40,15,250,None,None,None)]
    groups=['Promo','Base','No margin','Premium']
    margin=lambda x:x[2]-x[3]
    units=lambda x:math.ceil(x[4]/margin(x)) if margin(x)>0 else ''
    return make('Break-even Units Scenario Lab','break-even-units-scenario-lab','Compare pricing scenarios and the whole units needed to cover an entered fixed-cost amount.',
      ['Product/scenario','Scenario label','Unit price','Variable cost/unit','Fixed cost to cover','Unit contribution','Break-even units','Revenue at break-even'],rows,
      {5:(guard(lambda r:f'IF(COUNT(C{r}:D{r})<2,"",C{r}-D{r})'),margin),
       6:(guard(lambda r:f'IF(OR(COUNT(E{r}:F{r})<2,F{r}<=0),"",ROUNDUP(E{r}/F{r},0))'),units),
       7:(guard(lambda r:f'IF(ISNUMBER(G{r}),G{r}*C{r},"")'),lambda x:units(x)*x[2] if isinstance(units(x),int) else '')},
      {1:options(groups),2:positive(),3:positive(),4:positive()},{2:'a',3:'a',4:'a',5:'a',6:'i',7:'a'},
      [metric('Alternative scenarios',cnt(),len(rows),'i'),metric('Positive-margin scenarios',f'=COUNT({rng("G")})',sum(isinstance(units(x),int) for x in rows),'i'),metric('Fewest break-even units',f'=IF(COUNT({rng("G")})=0,"",MIN({rng("G")}))',min(units(x) for x in rows if isinstance(units(x),int)),'i')],
      groups,['Break-even units (zero may mean unavailable)'],lambda r,j:f'=SUMIF({rng("B")},B{r},{rng("G")})',lambda g,j:sum(units(x) for x in rows if x[1]==g and isinstance(units(x),int)),
      ['Each row is a separate alternative price/cost scenario. Give each charted scenario a unique label to avoid summing alternative cases.','No positive unit contribution means no finite break-even under these assumptions; those cells are blank in the numeric result. A true zero can occur with zero fixed costs. Estimates exclude omitted expenses; not pricing or financial advice.'])
def fees():
    rows=[('Web Jan','Website',20,800,.03,.30,None,None),('Market Jan','Marketplace',10,300,.05,.20,None,None),('Direct Jan','Direct',4,200,0,0,None,None),('Store Jan','Physical POS',5,250,.02,.10,None,None)]
    groups=['Website','Marketplace','Direct','Physical POS','Other']
    fee=lambda x:x[3]*x[4]+x[2]*x[5]
    net=lambda x:x[3]-fee(x)
    return make('Payment Fee Scenario Estimator','payment-fee-scenario-estimator','Estimate percentage plus per-transaction costs using fee rates you explicitly enter.',
      ['Scenario/period','Payment channel','Transactions','Gross amount','Rate % (as %)','Fixed fee/transaction','Estimated fees','After estimated fees'],rows,
      {6:(guard(lambda r:f'IF(COUNT(C{r}:F{r})<4,"",D{r}*E{r}+C{r}*F{r})'),fee),
       7:(guard(lambda r:f'IF(ISNUMBER(G{r}),D{r}-G{r},"")'),net)},
      {1:options(groups),2:integer(10000000),3:positive(),4:positive(1),5:positive()},{2:'i',3:'a',4:'p',5:'a',6:'a',7:'a'},
      [metric('Scenario gross amount',f'=SUM({rng("D")})',total(rows,3),'a'),metric('Estimated fees',f'=SUM({rng("G")})',sum(map(fee,rows)),'a'),metric('After estimated fees',f'=SUM({rng("H")})',sum(map(net,rows)),'a')],
      groups,['Estimated fees'],lambda r,j:f'=SUMIF({rng("B")},B{r},{rng("G")})',lambda g,j:sum(fee(x) for x in rows if x[1]==g),
      ['Enter a percentage, e.g. 3% (not 3); the spreadsheet accepts 0–100%. Enter a zero when a rate or fixed charge does not apply.','Rates are synthetic examples, not prices quoted by PayPal, Stripe, or any processor. Include all known charges separately; the estimate excludes tiered rates, disputes, currency conversion, refunds and tax. No payment is processed here.'])
def stocktake():
    rows=[('SKU-DEMO-1','Packaging',20,18,3,None,None,None),('SKU-DEMO-2','Accessories',10,12,5,None,None,None),('SKU-DEMO-3','Consumables',30,30,2,None,None,None),('SKU-DEMO-4','Accessories',5,2,8,None,None,None)]
    groups=['Packaging','Accessories','Consumables','Other']
    variance=lambda x:x[3]-x[2];amount=lambda x:variance(x)*x[4]
    return make('Physical Stocktake Variance Register','stocktake-variance-register','Reconcile counted physical stock with system quantities and locate positive and negative value variances.',
      ['Product SKU','Category','System quantity','Physical count','Unit carrying cost','Qty variance','Value variance','Absolute value gap'],rows,
      {5:(guard(lambda r:f'IF(COUNT(C{r}:D{r})<2,"",D{r}-C{r})'),variance),
       6:(guard(lambda r:f'IF(COUNT(E{r}:F{r})<2,"",E{r}*F{r})'),amount),
       7:(guard(lambda r:f'IF(ISNUMBER(G{r}),ABS(G{r}),"")'),lambda x:abs(amount(x)))},
      {1:options(groups),2:integer(10000000),3:integer(10000000),4:positive()},{2:'i',3:'i',4:'a',5:'i',6:'a',7:'a'},
      [metric('Net value variance',f'=SUM({rng("G")})',sum(map(amount,rows)),'a'),metric('Absolute value gaps',f'=SUM({rng("H")})',sum(abs(amount(x)) for x in rows),'a'),metric('SKU lines with quantity variance',f'=COUNTIF({rng("F")},">0")+COUNTIF({rng("F")},"<0")',sum(variance(x)!=0 for x in rows),'i')],
      groups,['Net value variance'],lambda r,j:f'=SUMIF({rng("B")},B{r},{rng("G")})',lambda g,j:sum(amount(x) for x in rows if x[1]==g),
      ['Use one count session per workbook; enter physical quantity zero for genuinely absent stock and leave uncounted rows blank. Positive variance means extra stock, negative means short stock.','Absolute gaps flag material variances that can cancel in the net total. Investigate before posting adjustments. No inventory system is updated.'])
def receiving():
    rows=[('PO-DEMO-01','Supplier A',20,18,2,3,None,None,None),('PO-DEMO-02','Supplier B',10,10,0,8,None,None,None),('PO-DEMO-03','Supplier A',50,30,5,1,None,None,None),('PO-DEMO-04','Supplier C',5,6,0,10,None,None,None)]
    groups=['Supplier A','Supplier B','Supplier C','Other']
    remaining=lambda x:max(0,x[2]-x[3]);accepted=lambda x:x[3]*x[5]
    status=lambda x:'Review received excess' if x[3]+x[4]>x[2] else ('Complete' if remaining(x)==0 else ('Inspect rejection' if x[4]>0 else 'Outstanding'))
    return make('Purchase Order Receiving Reconciliation','purchase-order-receiving-reconciliation','Reconcile received accepted and rejected units against purchase order lines, including partial receipts and discrepancies.',
      ['PO line reference','Supplier alias','Ordered units','Accepted units','Rejected units','PO unit cost','Units not accepted','Accepted value','Review status'],rows,
      {6:(guard(lambda r:f'IF(COUNT(C{r}:D{r})<2,"",MAX(0,C{r}-D{r}))'),remaining),
       7:(guard(lambda r:f'IF(COUNT(D{r},F{r})<2,"",D{r}*F{r})'),accepted),
       8:(guard(lambda r:f'IF(COUNT(C{r}:E{r})<3,"",IF(D{r}+E{r}>C{r},"Review received excess",IF(D{r}>=C{r},"Complete",IF(E{r}>0,"Inspect rejection","Outstanding"))))'),status)},
      {1:options(groups),2:integer(10000000),3:integer(10000000),4:integer(10000000),5:positive()},{2:'i',3:'i',4:'i',5:'a',6:'i',7:'a'},
      [metric('Units not accepted yet',f'=SUM({rng("G")})',sum(map(remaining,rows)),'i'),metric('Rejected units',f'=SUM({rng("E")})',total(rows,4),'i'),metric('Accepted at PO cost',f'=SUM({rng("H")})',sum(map(accepted,rows)),'a')],
      groups,['Units not accepted yet','Rejected units'],lambda r,j:f'=SUMIF({rng("B")},B{r},{rng("G" if j==0 else "E")})',lambda g,j:sum((remaining(x) if j==0 else x[4]) for x in rows if x[1]==g),
      ['Enter cumulative quantities for one PO line, including zero rejected units. Units not accepted shows ordered less accepted, not ordered less received. Replacements can trigger excess review when cumulative received exceeds ordered.','Review rejected stock and any excess against supplier records, returns and credits. Accepted value is at PO cost, not proof of invoice amount or payment.'])
def campaign():
    rows=[('Demo Jan email','Email','january_launch',1000,100,10,200,10,None,None,None),('Demo Jan social','Social','january_launch',2000,100,4,80,40,None,None,None),('Demo Jan search','Paid search','january_search',500,50,5,150,50,None,None,None),('Demo Jan organic','Organic','january_content',200,20,1,20,0,None,None,None)]
    groups=['Email','Social','Paid search','Organic','Other']
    ctr=lambda x:safe(x[4],x[3]);conv=lambda x:safe(x[5],x[4]);roas=lambda x:safe(x[6],x[7]) if x[7]>0 else ''
    return make('Campaign UTM Performance Log','campaign-utm-performance-log','Manually compare aggregated performance from consistent attribution windows, including campaign cost and return ratios.',
      ['Campaign label','Channel','UTM campaign','Impressions','Clicks','Conversions','Attributed revenue','Ad spend','CTR %','Conversions/click %','Revenue/spend'],rows,
      {8:(guard(lambda r:f'IF(D{r}<=0,"",E{r}/D{r})'),ctr),
       9:(guard(lambda r:f'IF(E{r}<=0,"",F{r}/E{r})'),conv),
       10:(guard(lambda r:f'IF(H{r}<=0,"",G{r}/H{r})'),roas)},
      {1:options(groups),3:integer(100000000),4:integer(100000000),5:integer(100000000),6:positive(),7:positive()},{3:'i',4:'i',5:'i',6:'a',7:'a',8:'p',9:'p',10:'n'},
      [metric('Weighted click rate',f'=IFERROR(SUM({rng("E")})/SUM({rng("D")}),0)',safe(total(rows,4),total(rows,3)),'p'),metric('Conversions per click',f'=IFERROR(SUM({rng("F")})/SUM({rng("E")}),0)',safe(total(rows,5),total(rows,4)),'p'),metric('Attributed revenue / spend',f'=IF(SUM({rng("H")})=0,"",SUM({rng("G")})/SUM({rng("H")}))',safe(total(rows,6),total(rows,7)),'n')],
      groups,['Attributed revenue','Ad spend'],lambda r,j:f'=SUMIF({rng("B")},B{r},{rng("G" if j==0 else "H")})',lambda g,j:breakdown(rows,1,6,g,j),
      ['Use the same attribution window and counting definitions on every row. Enter aggregate counts from consent-compliant reports; do not insert click-level records or personal data. More than one conversion per click can yield a ratio above 100%.','Revenue attribution is indicative, not causal proof. No spend leaves row return blank; dashboard ratio includes all entered attributed revenue, including unpaid channels. This tracker does not create tracking links, collect analytics or contact external services.'])
if __name__=='__main__':
    records=[fn() for fn in (inventory,backlog,break_even,fees,stocktake,receiving,campaign)]
    (OUT/'manifest.json').write_text(json.dumps(records,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('Generated',len(records),'formula-bearing workbooks')
