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
    if slug=='purchase-request-threshold-review':
        tracker.conditional_format('I6:I205',{'type':'text','criteria':'containing','value':'Above threshold','format':attention})
    if slug=='sop-competency-signoff-evidence-matrix':
        tracker.conditional_format('J6:J205',{'type':'text','criteria':'containing','value':'Evidence-backed sign-off','format':good})
    if slug=='packaging-fit-unit-cost-comparison':
        tracker.conditional_format('K6:K205',{'type':'text','criteria':'containing','value':'Fits dimensionally','format':good})
    if slug=='recurring-contract-renewal-decision-dashboard':
        tracker.conditional_format('K6:K205',{'type':'text','criteria':'containing','value':'Notice due','format':attention})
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
def supplier_scorecard():
    rows=[('Jan A','Supplier A',10,9,200,190,None,None,None),('Jan B','Supplier B',8,6,150,140,None,None,None),('Feb A','Supplier A',6,6,90,89,None,None,None),('Feb C','Supplier C',4,3,50,45,None,None,None)]
    groups=['Supplier A','Supplier B','Supplier C','Other']
    state=lambda x:'OK' if x[3]<=x[2] and x[5]<=x[4] else 'Review counts'
    ontime=lambda x:safe(x[3],x[2]);quality=lambda x:safe(x[5],x[4])
    return make('Supplier On-time & Quality Scorecard','supplier-on-time-quality-scorecard','Compare supplier on-time delivery and acceptance rate using aggregate period counts, weighted by actual deliveries and units.',
      ['Period / cohort','Supplier alias','Eligible deliveries','On-time deliveries','Units inspected','Units accepted','On-time delivery %','Acceptance %','Data check'],rows,
      {6:(guard(lambda r:f'IF(OR(I{r}<>"OK",C{r}<=0),"",D{r}/C{r})'),ontime),
       7:(guard(lambda r:f'IF(OR(I{r}<>"OK",E{r}<=0),"",F{r}/E{r})'),quality),
       8:(guard(lambda r:f'IF(COUNT(C{r}:F{r})<4,"",IF(OR(D{r}>C{r},F{r}>E{r}),"Review counts","OK"))'),state)},
      {1:options(groups),2:integer(100000000),3:integer(100000000),4:integer(100000000),5:integer(100000000)},{2:'i',3:'i',4:'i',5:'i',6:'p',7:'p'},
      [metric('Weighted on-time delivery rate',f'=IFERROR(SUMIF({rng("I")},"OK",{rng("D")})/SUMIF({rng("I")},"OK",{rng("C")}),0)',safe(total(rows,3),total(rows,2)),'p'),metric('Weighted unit acceptance rate',f'=IFERROR(SUMIF({rng("I")},"OK",{rng("F")})/SUMIF({rng("I")},"OK",{rng("E")}),0)',safe(total(rows,5),total(rows,4)),'p'),metric('Units not accepted',f'=SUMIF({rng("I")},"OK",{rng("E")})-SUMIF({rng("I")},"OK",{rng("F")})',total(rows,4)-total(rows,5),'i')],
      groups,['On-time delivery','Unit acceptance'],lambda r,j:f'=IFERROR(SUMIFS({rng("D" if j==0 else "F")},{rng("B")},B{r},{rng("I")},"OK")/SUMIFS({rng("C" if j==0 else "E")},{rng("B")},B{r},{rng("I")},"OK"),0)',lambda g,j:safe(sum(x[3 if j==0 else 5] for x in rows if x[1]==g),sum(x[2 if j==0 else 4] for x in rows if x[1]==g)),
      ['Use one non-overlapping supplier/period cohort per row and consistent definitions of on-time and inspected/accepted units. Enter zero for true zeros; exclude incomplete or impossible counts.','Results are data-entry examples, not real supplier ratings. A zero denominator displays zero in summary charts and does not establish zero performance. Never rely on this workbook alone for supplier compliance.'],chart_title='Weighted Delivery & Acceptance by Supplier',chart_pct=True)
def purchase_review():
    rows=[('PR-DEMO-1','Supplies',5,10,100,'Pending','',None,None,None),('PR-DEMO-2','Tools',10,20,100,'Approved','REF-DEMO-2',None,None,None),('PR-DEMO-3','Services',8,30,120,'Pending','',None,None,None),('PR-DEMO-4','Supplies',2,40,50,'Rejected','',None,None,None)]
    groups=['Supplies','Tools','Services','Other']
    cost=lambda x:x[2]*x[3];above=lambda x:'Above threshold' if cost(x)>x[4] else 'Within threshold'
    status=lambda x:'Rejected' if x[5]=='Rejected' else ('Evidence recorded' if x[5]=='Approved' and bool(x[6].strip()) else ('Review evidence' if above(x)=='Above threshold' or x[5]=='Approved' else 'Manual review'))
    return make('Purchase Request Threshold Review','purchase-request-threshold-review','Calculate purchase request value against a manually supplied review threshold and flag missing approval evidence, without making an approval decision or purchase.',
      ['Request alias','Category','Quantity','Unit cost','Review threshold','Manual decision','Evidence reference alias','Requested value','Threshold flag','Review flag'],rows,
      {7:(guard(lambda r:f'IF(COUNT(C{r}:D{r})<2,"",ROUND(C{r}*D{r},2))'),cost),
       8:(guard(lambda r:f'IF(COUNT(E{r},H{r})<2,"",IF(H{r}>E{r},"Above threshold","Within threshold"))'),above),
       9:(guard(lambda r:f'IF(OR(I{r}="",F{r}=""),"",IF(F{r}="Rejected","Rejected",IF(AND(F{r}="Approved",LEN(TRIM(G{r}))>0),"Evidence recorded",IF(OR(I{r}="Above threshold",F{r}="Approved"),"Review evidence","Manual review"))))'),status)},
      {1:options(groups),2:integer(10000000),3:positive(),4:positive(),5:options(['Pending','Approved','Rejected','Not reviewed'])},{2:'i',3:'a',4:'a',7:'a'},
      [metric('Total requested value (all rows)',f'=SUM({rng("H")})',sum(map(cost,rows)),'a'),metric('Requests above threshold',f'=COUNTIF({rng("I")},"Above threshold")',sum(above(x)=='Above threshold' for x in rows),'i'),metric('Needs approval-evidence review',f'=COUNTIF({rng("J")},"Review evidence")',sum(status(x)=='Review evidence' for x in rows),'i')],
      groups,['Requested value (all decisions)'],lambda r,j:f'=SUMIF({rng("B")},B{r},{rng("H")})',lambda g,j:sum(cost(x) for x in rows if x[1]==g),
      ['Enter the applicable internal threshold, quantity, unit cost, and manually verified decision for each request. Comparison uses strictly greater than the threshold; amend to match your policy if equality should also trigger review.','A value within threshold still requires appropriate human review. Evidence recorded is not automated approval or proof of authorization; verify evidence in source process. Rejected amounts are included in total requested value. This sheet does not approve, issue or pay purchase orders.'],chart_title='Requested Purchase Value by Category')
def sop_matrix():
    rows=[('Member-demo-1','Operator','Intake routine',D(2027,1,10),5,5,'Yes','REF-01',None,None),('Member-demo-2','Operator','Stock routine',D(2027,1,11),4,3,'Pending','',None,None),('Member-demo-3','Admin','Invoice routine',D(2027,1,12),3,3,'Yes','',None,None),('Member-demo-4','QA','Review routine',D(2027,1,13),6,6,'Yes','REF-02',None,None),('Member-demo-5','QA','Release notes',D(2027,1,14),2,0,'No','REF-03',None,None)]
    groups=['Operator','Admin','QA','Other']
    rate=lambda x:safe(x[5],x[4])
    status=lambda x:'Review counts' if x[4]<=0 or x[5]>x[4] else ('Partial demonstration' if x[5]<x[4] else ('Evidence-backed sign-off' if x[6]=='Yes' and bool(x[7].strip()) else 'Review sign-off/evidence'))
    return make('SOP Competency Sign-off Evidence Matrix','sop-competency-signoff-evidence-matrix','Track skills demonstrated against the required demonstration count and independently recorded assessor sign-off evidence.',
      ['Member alias','Role','SOP / competency','Assessment date','Required observations','Demonstrated observations','Assessor sign-off','Evidence reference alias','Demonstrated fraction','Evidence status'],rows,
      {8:(guard(lambda r:f'IF(OR(COUNT(E{r}:F{r})<2,E{r}<=0,F{r}>E{r}),"",F{r}/E{r})'),rate),
       9:(guard(lambda r:f'IF(OR(D{r}="",G{r}="",COUNT(E{r}:F{r})<2),"",IF(OR(E{r}<=0,F{r}>E{r}),"Review counts",IF(F{r}<E{r},"Partial demonstration",IF(AND(G{r}="Yes",LEN(TRIM(H{r}))>0),"Evidence-backed sign-off","Review sign-off/evidence"))))'),status)},
      {1:options(groups),3:dateval(),4:integer(100000),5:integer(100000),6:options(['Yes','No','Pending'])},{3:'d',4:'i',5:'i',8:'p'},
      [metric('Assessments with status',f'=COUNTIF({rng("J")},"?*")',len(rows),'i'),metric('Evidence-backed sign-offs',f'=COUNTIF({rng("J")},"Evidence-backed sign-off")',sum(status(x)=='Evidence-backed sign-off' for x in rows),'i'),metric('Sign-off fraction',f'=IFERROR(COUNTIF({rng("J")},"Evidence-backed sign-off")/COUNTIF({rng("J")},"?*"),0)',safe(sum(status(x)=='Evidence-backed sign-off' for x in rows),len(rows)),'p')],
      groups,['Sign-off recorded','Other reviewed assessments'],lambda r,j:f'=COUNTIFS({rng("B")},B{r},{rng("J")},"Evidence-backed sign-off")' if j==0 else f'=COUNTIFS({rng("B")},B{r},{rng("J")},"?*")-COUNTIFS({rng("B")},B{r},{rng("J")},"Evidence-backed sign-off")',lambda g,j:sum(((status(x)=='Evidence-backed sign-off')==(j==0)) for x in rows if x[1]==g),
      ['Use aliases, not real personnel names or evidence content, in public/shared copies. Enter required and observed demonstration counts under an approved SOP assessment process.','Sign-off comes from an authorized human. The workbook only flags completed demonstrated counts plus recorded sign-off and reference; it is not a certification, qualification, safety assessment or HR decision.'],chart_title='Recorded Sign-offs vs Other Assessments by Role')
def packaging():
    rows=[('Demo compact','Compact',20,10,6,18,8,5,.8,.2,None,None,None),('Demo medium','Medium',25,15,10,18,8,5,1.2,.4,None,None,None),('Demo flat','Flat',20,12,4,18,8,5,.5,.1,None,None,None),('Demo rotated','Rotated',8,18,5,18,8,5,.95,.15,None,None,None)]
    groups=['Compact','Medium','Flat','Rotated','Other']
    fits=lambda x:all(p<=b for p,b in zip(sorted(x[5:8]),sorted(x[2:5])))
    util=lambda x:safe(x[5]*x[6]*x[7],x[2]*x[3]*x[4]) if fits(x) else ''
    cost=lambda x:x[8]+x[9] if fits(x) else ''
    return make('Packaging Fit & Unit Cost Comparison','packaging-fit-unit-cost-comparison','Compare potential packaging options for one already-padded item using internal dimensions, 90-degree rotation and user-entered material costs.',
      ['Packaging option','Option group','Inside length cm','Inside width cm','Inside height cm','Packed item L cm','Packed item W cm','Packed item H cm','Box material cost','Filler cost','Dimension result','Volume utilization','Eligible unit cost'],rows,
      {10:(guard(lambda r:f'IF(OR(COUNT(C{r}:H{r})<6,MIN(C{r}:H{r})<=0),"",IF(AND(MIN(F{r}:H{r})<=MIN(C{r}:E{r}),MAX(F{r}:H{r})<=MAX(C{r}:E{r}),SUM(F{r}:H{r})-MIN(F{r}:H{r})-MAX(F{r}:H{r})<=SUM(C{r}:E{r})-MIN(C{r}:E{r})-MAX(C{r}:E{r})),"Fits dimensionally","Review fit"))'),lambda x:'Fits dimensionally' if fits(x) else 'Review fit'),
       11:(guard(lambda r:f'IF(K{r}="Fits dimensionally",PRODUCT(F{r}:H{r})/PRODUCT(C{r}:E{r}),"")'),util),
       12:(guard(lambda r:f'IF(AND(K{r}="Fits dimensionally",COUNT(I{r}:J{r})=2),I{r}+J{r},"")'),cost)},
      {1:options(groups),2:positive(100000),3:positive(100000),4:positive(100000),5:positive(100000),6:positive(100000),7:positive(100000),8:positive(),9:positive()},{2:'n',3:'n',4:'n',5:'n',6:'n',7:'n',8:'a',9:'a',11:'p',12:'a'},
      [metric('Dimensionally tested options',f'=COUNTIF({rng("K")},"?*")',len(rows),'i'),metric('Dimensionally fitting options',f'=COUNTIF({rng("K")},"Fits dimensionally")',sum(map(fits,rows)),'i'),metric('Lowest eligible material cost',f'=IF(COUNT({rng("M")})=0,"",MIN({rng("M")}))',min(cost(x) for x in rows if fits(x)),'a')],
      groups,['Eligible cost / unit (0 may mean no fit)'],lambda r,j:f'=IFERROR(AVERAGEIF({rng("B")},B{r},{rng("M")}),0)',lambda g,j:avg_rate([x for x in rows if fits(x)],1,g,cost),
      ['All dimensions must be in centimeters. Enter the dimensions of one rectangular item already including necessary padding/clearance, and internal usable box dimensions. The test allows only axis-aligned 90° rotation.','A dimensional fit does not establish transport safety, orientation, stackability, load limits, product protection, volumetric fees or actual shipment price; physically test packaging. No eligible comparison appears as zero in the chart, not zero cost.'],chart_title='Eligible Packaging Material Cost by Option')
def ageing():
    asof=D(2027,1,31)
    rows=[('LOT-DEMO-1','Accessories',D(2026,11,1),D(2026,12,20),10,5,None,None,None,None,None),('LOT-DEMO-2','Accessories',D(2026,7,1),D(2026,10,1),15,4,None,None,None,None,None),('LOT-DEMO-3','Packaging',D(2027,1,15),None,30,2,None,None,None,None,None),('LOT-DEMO-4','Consumables',D(2026,12,1),D(2026,12,1),4,12,None,None,None,None,None),('LOT-DEMO-5','Other',D(2026,10,1),None,0,10,None,None,None,None,None)]
    age=lambda x:(asof-x[2]).days;idle=lambda x:(asof-(x[3] or x[2])).days;value=lambda x:x[4]*x[5]
    bucket=lambda x:'0–29 days' if age(x)<30 else ('30–59 days' if age(x)<60 else ('60–89 days' if age(x)<90 else '90+ days'))
    flag=lambda x:'No stock' if x[4]==0 else ('Review inactive stock' if idle(x)>=90 else 'Recent movement')
    return make('Stock Ageing & Inactive Inventory Review','stock-ageing-inactive-inventory-review','Review stock lots by receipt age, last recorded movement and inventory carrying value.',
      ['Stock lot alias','Category','Receipt date','Last movement date','On-hand qty','Unit carrying cost','Received age days','Idle days','Carrying value','Age bucket','Movement review'],rows,
      {6:(guard(lambda r:f'IF(OR(C{r}="",C{r}>Dashboard!$C$3),"",Dashboard!$C$3-C{r})'),age),
       7:(guard(lambda r:f'IF(G{r}="","",IF(D{r}="",G{r},IF(OR(D{r}<C{r},D{r}>Dashboard!$C$3),"",Dashboard!$C$3-D{r})))'),idle),
       8:(guard(lambda r:f'IF(COUNT(E{r}:F{r})<2,"",E{r}*F{r})'),value),
       9:(guard(lambda r:f'IF(G{r}="","",IF(G{r}<30,"0–29 days",IF(G{r}<60,"30–59 days",IF(G{r}<90,"60–89 days","90+ days"))))'),bucket),
       10:(guard(lambda r:f'IF(OR(E{r}="",G{r}=""),"",IF(E{r}=0,"No stock",IF(H{r}="","Review dates",IF(H{r}>=90,"Review inactive stock","Recent movement"))))'),flag)},
      {1:options(['Accessories','Packaging','Consumables','Other']),2:dateval(),3:dateval(),4:integer(100000000),5:positive()},{2:'d',3:'d',4:'i',5:'a',6:'i',7:'i',8:'a'},
      [metric('Recorded stock carrying value',f'=SUM({rng("I")})',sum(map(value,rows)),'a'),metric('Received 90+ days value',f'=SUMIF({rng("J")},"90+ days",{rng("I")})',sum(value(x) for x in rows if age(x)>=90),'a'),metric('90+ days inactive review value',f'=SUMIF({rng("K")},"Review inactive stock",{rng("I")})',sum(value(x) for x in rows if flag(x)=='Review inactive stock'),'a')],
      ['0–29 days','30–59 days','60–89 days','90+ days'],['Stock carrying value'],lambda r,j:f'=SUMIF({rng("J")},B{r},{rng("I")})',lambda g,j:sum(value(x) for x in rows if bucket(x)==g),
      ['One stock lot per row at one reporting date. Use real receipt and last movement records; when no movement occurred leave that date blank and receipt is the idle reference. Enter zero on-hand only for genuinely absent stock.','90+ days is a review rule, not proof of dead stock, obsolescence, valuation impairment or write-off. Invalid dates may leave rows unbucketed or in review; total stock value remains based on supplied counts.'],asof,chart_title='Inventory Carrying Value by Receipt Age')
def contract():
    asof=D(2027,1,31)
    rows=[('CON-DEMO-1','IT',D(2027,2,20),30,1200,1500,'Undecided',None,None,None,None),('CON-DEMO-2','Operations',D(2027,4,1),30,600,650,'Renegotiate',None,None,None,None),('CON-DEMO-3','IT',D(2027,3,1),15,500,450,'Renew',None,None,None,None),('CON-DEMO-4','Support',D(2027,3,15),30,800,800,'Cancel',None,None,None,None),('CON-DEMO-5','Support',D(2027,7,1),30,200,200,'Undecided',None,None,None,None)]
    groups=['IT','Operations','Support','Other']
    notice=lambda x:x[2]-timedelta(days=x[3])
    days=lambda x:(notice(x)-asof).days
    change=lambda x:x[5]-x[4]
    status=lambda x:'Closed' if x[6]=='Closed' else ('Review overdue notice' if days(x)<0 else ('Notice due ≤30 days' if days(x)<=30 else 'Later'))
    return make('Recurring Contract Renewal Decision Dashboard','recurring-contract-renewal-decision-dashboard','Plan manual renewal decisions against notice deadlines, review unresolved current costs and compare hypothetical proposed rates.',
      ['Agreement alias','Contract family','Renewal date','Notice days','Current annual cost','Proposed annual cost','Manual decision','Notice deadline','Days until notice','Proposed change','Deadline review'],rows,
      {7:(guard(lambda r:f'IF(COUNT(C{r}:D{r})<2,"",C{r}-D{r})'),lambda x:(notice(x)-D(1899,12,30)).days),
       8:(guard(lambda r:f'IF(H{r}="","",H{r}-Dashboard!$C$3)'),days),
       9:(guard(lambda r:f'IF(COUNT(E{r}:F{r})<2,"",F{r}-E{r})'),change),
       10:(guard(lambda r:f'IF(OR(G{r}="",I{r}=""),"",IF(G{r}="Closed","Closed",IF(I{r}<0,"Review overdue notice",IF(I{r}<=30,"Notice due ≤30 days","Later"))))'),status)},
      {1:options(groups),2:dateval(),3:integer(36500),4:positive(),5:positive(),6:options(['Undecided','Renew','Renegotiate','Cancel','Closed'])},{2:'d',3:'i',4:'a',5:'a',7:'d',8:'i',9:'a'},
      [metric('Open notice deadlines ≤30 days',f'=COUNTIF({rng("K")},"Review overdue notice")+COUNTIF({rng("K")},"Notice due ≤30 days")',sum(days(x)<=30 and x[6]!='Closed' for x in rows),'i'),metric('Unresolved current annual cost',f'=SUMIF({rng("G")},"Undecided",{rng("E")})+SUMIF({rng("G")},"Renegotiate",{rng("E")})',sum(x[4] for x in rows if x[6] in ['Undecided','Renegotiate']),'a'),metric('Proposed annual cost change',f'=SUM({rng("J")})',sum(map(change,rows)),'a')],
      groups,['Current annual cost','Proposed annual cost'],lambda r,j:f'=SUMIF({rng("B")},B{r},{rng("E" if j==0 else "F")})',lambda g,j:breakdown(rows,1,4,g,j),
      ['Enter the renewal date and exact calendar-day notice rule from verified contract terms; complex business-day, anniversary or advance notice clauses need manual review. Set reporting date.','Choose Closed only after the appropriate human confirms the notice/action. Proposed costs are hypothetical: cancel intent is not a cancellation, and the sheet does not send notices or renew agreements. Follow actual contract terms and get advice if needed.'],asof,chart_title='Current vs Proposed Annual Cost by Contract Family')
if __name__=='__main__':
    records=[fn() for fn in (supplier_scorecard,purchase_review,sop_matrix,packaging,ageing,contract)]
    families=['supplier-performance-scorecard','purchase-threshold-review','sop-competency-evidence','packaging-fit-cost','stock-ageing','contract-renewal-decision']
    for m,f in zip(records,families):m['workflow_family']=f;m['dedup_note']='Treat matching Notion/Obsidian workflow as a format variant, not another unique family.'
    (OUT/'manifest.json').write_text(json.dumps(records,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('Generated',len(records),'formula-bearing workbooks')
