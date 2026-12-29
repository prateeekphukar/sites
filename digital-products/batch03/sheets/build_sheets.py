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

def make(title,slug,description,headers,rows,formulas,validation,types,metrics,groups,series,gs,gv,instructions,asof=None):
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
            'values':['Dashboard',gr,j+2,gr+len(groups)-1,j+2],'fill':{'color':[teal,'#F3AC58','#617E93'][j]},'border':{'none':True}})
    chart.set_title({'name':'At a glance'});chart.set_legend({'position':'bottom'} if len(series)>1 else {'none':True})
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
def wholesale():
    rows=[('Demo tier A','Tier A',50,8,30,10,None,None),('Demo tier B','Tier B',100,7.5,45,15,None,None),('Demo tier C','Tier C',200,7,70,25,None,None),('Demo tier D','Tier D',300,6.8,125,50,None,None)]
    groups=['Tier A','Tier B','Tier C','Tier D']
    totalcost=lambda x:x[2]*x[3]+x[4]+x[5]
    unit=lambda x:totalcost(x)/x[2]
    return make('Wholesale Quantity-tier Landed Cost','wholesale-quantity-tier-landed-cost','Compare purchase tiers by total cash needed and effective per-unit landed cost after user-entered freight and other charges.',
      ['Quote/tier label','Tier','Units','Quote per unit','Freight total','Other charge total','Total landed cost','Landed cost per unit'],rows,
      {6:(guard(lambda r:f'IF(OR(C{r}<=0,COUNT(C{r}:F{r})<4),"",C{r}*D{r}+E{r}+F{r})'),totalcost),
       7:(guard(lambda r:f'IF(OR(C{r}<=0,G{r}=""),"",G{r}/C{r})'),unit)},
      {1:options(groups),2:integer(10000000),3:positive(),4:positive(),5:positive()},{2:'i',3:'a',4:'a',5:'a',6:'a',7:'a'},
      [metric('Compared tiers',f'=COUNT({rng("H")})',len(rows),'i'),metric('Lowest landed cost / unit',f'=IF(COUNT({rng("H")})=0,"",MIN({rng("H")}))',min(map(unit,rows)),'a'),metric('Smallest total outlay',f'=IF(COUNT({rng("G")})=0,"",MIN({rng("G")}))',min(map(totalcost,rows)),'a')],
      groups,['Landed cost per unit'],lambda r,j:f'=IFERROR(AVERAGEIF({rng("B")},B{r},{rng("H")}),0)',lambda g,j:avg_rate(rows,1,g,unit),
      ['Enter separate alternatives with unique tier labels; fill zero when no freight/other charge applies. Divide total cost by ordered units. Quote rates are fictional.','Lowest unit cost and lowest total outlay may be different tiers. Confirm quantity requirements, actual freight/charges and supplier terms before purchasing. Chart zeros may mean no tested tier.'])
def returns():
    rows=[('RETURN-DEMO-1','Website',2,30,30,None,None),('RETURN-DEMO-2','Marketplace',3,50,20,None,None),('RETURN-DEMO-3','Website',1,25,30,None,None),('RETURN-DEMO-4','Direct',1,0,0,None,None)]
    groups=['Website','Marketplace','Direct','Other']
    delta=lambda x:x[3]-x[4]
    status=lambda x:'Review excess' if delta(x)<0 else ('Matched' if delta(x)==0 else ('Partial' if x[4]>0 else 'Pending'))
    return make('Returns & Refunds Reconciliation','returns-refunds-reconciliation','Compare approved refund amounts against actually processed amounts, separate outstanding and excess refunds.',
      ['Return reference','Sales channel','Units returned','Approved refund','Actually refunded','Still to refund (signed)','Reconciliation status'],rows,
      {5:(guard(lambda r:f'IF(COUNT(D{r}:E{r})<2,"",ROUND(D{r}-E{r},2))'),delta),
       6:(guard(lambda r:f'IF(F{r}="","",IF(F{r}<0,"Review excess",IF(F{r}=0,"Matched",IF(E{r}>0,"Partial","Pending"))))'),status)},
      {1:options(groups),2:integer(10000000),3:positive(),4:positive()},{2:'i',3:'a',4:'a',5:'a'},
      [metric('Approved refunds',f'=SUM({rng("D")})',total(rows,3),'a'),metric('Actually refunded',f'=SUM({rng("E")})',total(rows,4),'a'),metric('Positive outstanding refunds',f'=SUMIF({rng("F")},">0",{rng("F")})',sum(max(0,delta(x)) for x in rows),'a')],
      groups,['Approved','Actually refunded'],lambda r,j:f'=SUMIF({rng("B")},B{r},{rng("D" if j==0 else "E")})',lambda g,j:breakdown(rows,1,3,g,j),
      ['Record one return line or case per row; amounts reflect your verified records, not automatic refund authorization. Enter 0 where applicable.','A negative signed balance means excess refund for review. Other adjustments, reversals and shipping compensation must be reconciled to source records. No refund is issued by the sheet.'])
def events():
    rows=[('Demo workshop A','Workshop',40,36,4,28,3,None,None,None),('Demo meetup B','Meetup',25,25,0,20,2,None,None,None),('Demo workshop C','Workshop',60,50,5,40,5,None,None,None),('Demo talk D','Talk',20,18,0,17,5,None,None,None)]
    groups=['Workshop','Meetup','Talk','Other']
    active=lambda x:max(0,x[3]-x[4]);att=lambda x:x[5]+x[6];spare=lambda x:x[2]-att(x)
    return make('Event Session Capacity & Check-in','event-session-capacity-check-in','Track aggregate reservations, cancellations and actual attendance for separate venue sessions.',
      ['Session reference','Event type','Venue capacity','Reservations','Cancellations','Booked check-ins','Walk-ins','Active reservations','Actual attendance','Capacity remaining (signed)'],rows,
      {7:(guard(lambda r:f'IF(COUNT(D{r}:E{r})<2,"",MAX(0,D{r}-E{r}))'),active),
       8:(guard(lambda r:f'IF(COUNT(F{r}:G{r})<2,"",F{r}+G{r})'),att),
       9:(guard(lambda r:f'IF(COUNT(C{r},I{r})<2,"",C{r}-I{r})'),spare)},
      {1:options(groups),2:integer(1000000),3:integer(1000000),4:integer(1000000),5:integer(1000000),6:integer(1000000)},{2:'i',3:'i',4:'i',5:'i',6:'i',7:'i',8:'i',9:'i'},
      [metric('Recorded attendance',f'=SUM({rng("I")})',sum(map(att,rows)),'i'),metric('Sessions over capacity',f'=COUNTIF({rng("J")},"<0")',sum(spare(x)<0 for x in rows),'i'),metric('Unused seats (not transferable)',f'=SUMIF({rng("J")},">0",{rng("J")})',sum(max(0,spare(x)) for x in rows),'i')],
      groups,['Listed capacity','Actual attendance'],lambda r,j:f'=SUMIF({rng("B")},B{r},{rng("C" if j==0 else "I")})',lambda g,j:sum((x[2] if j==0 else att(x)) for x in rows if x[1]==g),
      ['Enter aggregate counts only, not attendee names or contact details. Count booked check-ins and walk-ins separately; they should not overlap. Check-ins should be reconciled to reservations.','Negative remaining capacity requires immediate on-site review. Do not use a spreadsheet as your sole safety or venue compliance system; local authorized staff/official capacity limits take precedence.'])
def maintenance():
    asof=D(2027,1,31)
    rows=[('Demo compressor','Equipment',D(2027,1,1),30,None,None,None),('Demo laptop','IT',D(2027,1,5),15,None,None,None),('Demo bench','Facilities',D(2027,1,20),30,None,None,None),('Demo scanner','IT',D(2027,1,30),7,None,None,None)]
    groups=['Equipment','IT','Facilities','Other']
    due=lambda x:x[2]+timedelta(days=x[3])
    delta=lambda x:(due(x)-asof).days
    status=lambda x:'Overdue' if delta(x)<0 else ('Due within 7 days' if delta(x)<=7 else 'Later')
    return make('Recurring Maintenance Interval Register','recurring-maintenance-interval-register','Track recurring non-safety-critical maintenance tasks against an entered day interval and reporting date.',
      ['Asset/task alias','Category','Last completion date','Repeat interval (days)','Next due date','Days until due','Planning status'],rows,
      {4:(guard(lambda r:f'IF(OR(COUNT(C{r}:D{r})<2,D{r}<=0),"",C{r}+D{r})'),lambda x:(due(x)-D(1899,12,30)).days),
       5:(guard(lambda r:f'IF(E{r}="","",E{r}-Dashboard!$C$3)'),delta),
       6:(guard(lambda r:f'IF(F{r}="","",IF(F{r}<0,"Overdue",IF(F{r}<=7,"Due within 7 days","Later")))'),status)},
      {1:options(groups),2:dateval(),3:integer(3650)},{2:'d',3:'i',4:'d',5:'i'},
      [metric('Overdue tasks',f'=COUNTIF({rng("G")},"Overdue")',sum(status(x)=='Overdue' for x in rows),'i'),metric('Due today–7 days',f'=COUNTIF({rng("G")},"Due within 7 days")',sum(status(x)=='Due within 7 days' for x in rows),'i'),metric('Upcoming or overdue',f'=COUNTIF({rng("G")},"Overdue")+COUNTIF({rng("G")},"Due within 7 days")',sum(delta(x)<=7 for x in rows),'i')],
      ['Overdue','Due within 7 days','Later'],['Task count'],lambda r,j:f'=COUNTIF({rng("G")},B{r})',lambda g,j:sum(status(x)==g for x in rows),
      ['Set Dashboard reporting date. Enter the interval from an approved maintenance plan. Update last completion only when maintenance is actually performed. Zero interval leaves due date blank.','For routine administrative or equipment care only; follow manufacturer guidance and required inspection plans. Dates do not automatically trigger alerts or establish equipment safety.'],asof)
def volunteer():
    rows=[('AM desk','Welcome',D(2027,2,5),'09:00–11:00',6,4,None,None),('AM support','Support',D(2027,2,5),'09:00–11:00',3,3,None,None),('PM desk','Welcome',D(2027,2,5),'13:00–15:00',4,5,None,None),('PM setup','Setup',D(2027,2,5),'13:00–15:00',2,0,None,None)]
    groups=['Welcome','Support','Setup','Other']
    gap=lambda x:max(0,x[4]-x[5])
    status=lambda x:'Short' if gap(x)>0 else ('Extra coverage' if x[5]>x[4] else 'Covered')
    return make('Volunteer Shift Coverage Planner','volunteer-shift-coverage-planner','Compare required and confirmed volunteer headcount by role and shift; identify recruitment gaps.',
      ['Shift label','Role','Shift date','Local time block','Volunteers required','Confirmed volunteers','Unfilled slots','Coverage status'],rows,
      {6:(guard(lambda r:f'IF(COUNT(E{r}:F{r})<2,"",MAX(0,E{r}-F{r}))'),gap),
       7:(guard(lambda r:f'IF(G{r}="","",IF(G{r}>0,"Short",IF(F{r}>E{r},"Extra coverage","Covered")))'),status)},
      {1:options(groups),2:dateval(),4:integer(1000000),5:integer(1000000)},{2:'d',4:'i',5:'i',6:'i'},
      [metric('Required person-shifts',f'=SUM({rng("E")})',total(rows,4),'i'),metric('Confirmed person-shifts',f'=SUM({rng("F")})',total(rows,5),'i'),metric('Unfilled slots across shifts',f'=SUM({rng("G")})',sum(map(gap,rows)),'i')],
      groups,['Required','Confirmed'],lambda r,j:f'=SUMIF({rng("B")},B{r},{rng("E" if j==0 else "F")})',lambda g,j:breakdown(rows,1,4,g,j),
      ['A shift row is an aggregate role/time block with a dedicated headcount. Use aliases and avoid recording personal data in public/shared copies.','Counts across shifts represent person-shifts, not unique people. Spot overlapping volunteer commitments separately; extra volunteers on one shift do not automatically cover another.'])
def bundles():
    rows=[('Demo starter','Starter',12,9,1,20,None,None,None),('Demo professional','Pro',25,18,3,12,None,None,None),('Demo collection','Complete',40,32,4,5,None,None,None),('Demo premium test','Premium',10,12,2,6,None,None,None)]
    groups=['Starter','Pro','Complete','Premium']
    discount=lambda x:1-x[3]/x[2]
    per=lambda x:x[3]-x[4]
    projected=lambda x:per(x)*x[5]
    return make('Digital Product Bundle Discount Scenarios','digital-product-bundle-discount-scenarios','Evaluate bundle discount, per-bundle contribution and hypothetical sales volumes for distinct offers.',
      ['Bundle alternative','Offer label','Combined standalone list','Proposed bundle price','Direct cost per bundle','Assumed units sold','Discount %','Contribution per bundle','Projected contribution'],rows,
      {6:(guard(lambda r:f'IF(OR(C{r}<=0,D{r}=""),"",1-D{r}/C{r})'),discount),
       7:(guard(lambda r:f'IF(COUNT(D{r}:E{r})<2,"",D{r}-E{r})'),per),
       8:(guard(lambda r:f'IF(COUNT(F{r},H{r})<2,"",F{r}*H{r})'),projected)},
      {1:options(groups),2:positive(),3:positive(),4:positive(),5:integer(100000000)},{2:'a',3:'a',4:'a',5:'i',6:'p',7:'a',8:'a'},
      [metric('Scenario alternatives',cnt(),len(rows),'i'),metric('Highest projected contribution',f'=IF(COUNT({rng("I")})=0,"",MAX({rng("I")}))',max(map(projected,rows)),'a'),metric('Largest listed discount',f'=IF(COUNT({rng("G")})=0,"",MAX({rng("G")}))',max(map(discount,rows)),'p')],
      groups,['Projected contribution'],lambda r,j:f'=SUMIF({rng("B")},B{r},{rng("I")})',lambda g,j:sum(projected(x) for x in rows if x[1]==g),
      ['One independent offer per row. Use a unique offer label. List price total should be a truthful sum of separately offered products. A negative discount means the bundle is priced above that total.','Units sold are assumptions rather than demand forecasts. Projected contribution excludes all omitted fees, overhead and taxes. Do not sum mutually exclusive scenarios or advertise fictitious discounts.'])
def resource():
    rows=[('Design Jan','Design',D(2027,1,1),2,120,.8,180,None,None,None),('Dev Jan','Development',D(2027,1,1),3,120,.75,300,None,None,None),('QA Jan','QA',D(2027,1,1),1,120,.8,65,None,None,None),('Dev Feb','Development',D(2027,2,1),2,120,.75,200,None,None,None)]
    groups=['Design','Development','QA','Operations','Other']
    capacity=lambda x:x[3]*x[4]*x[5]
    variance=lambda x:capacity(x)-x[6]
    status=lambda x:'Short' if variance(x)<0 else ('Balanced' if variance(x)==0 else 'Spare')
    return make('Monthly Project Resource Capacity Forecast','monthly-project-resource-capacity-forecast','Estimate effective available team hours by month and role and compare against demand from planned projects.',
      ['Plan line','Staffing role','Month starts','Available FTE','Gross hours/FTE','Project focus %','Demand hours','Effective capacity','Capacity minus demand','Planning status'],rows,
      {7:(guard(lambda r:f'IF(COUNT(D{r}:F{r})<3,"",D{r}*E{r}*F{r})'),capacity),
       8:(guard(lambda r:f'IF(COUNT(G{r}:H{r})<2,"",H{r}-G{r})'),variance),
       9:(guard(lambda r:f'IF(I{r}="","",IF(I{r}<0,"Short",IF(I{r}=0,"Balanced","Spare")))'),status)},
      {1:options(groups),2:dateval(),3:positive(10000),4:positive(744),5:positive(1),6:positive(10000000)},{2:'d',3:'n',4:'n',5:'p',6:'n',7:'n',8:'n'},
      [metric('Effective capacity hours',f'=SUM({rng("H")})',sum(map(capacity,rows))),metric('Demand hours',f'=SUM({rng("G")})',total(rows,6)),metric('Resource shortage hours',f'=-SUMIF({rng("I")},"<0",{rng("I")})',sum(max(0,-variance(x)) for x in rows))],
      groups,['Capacity hours','Demand hours'],lambda r,j:f'=SUMIF({rng("B")},B{r},{rng("H" if j==0 else "G")})',lambda g,j:sum((capacity(x) if j==0 else x[6]) for x in rows if x[1]==g),
      ['Use one staffing role per month, with full-time-equivalent capacity, gross hours and a realistic focus percentage for project work. Enter the first date of the month.','Hours are multi-month totals; inspect each role-month separately because spare hours in another month or role may not cover shortages. This is resource forecasting, not timesheets or compensation advice.'])
if __name__=='__main__':
    records=[fn() for fn in (wholesale,returns,events,maintenance,volunteer,bundles,resource)]
    families=['wholesale-landed-cost-tier','returns-refunds','event-capacity','maintenance-interval','volunteer-coverage','bundle-pricing-scenarios','resource-capacity-forecast']
    for m,f in zip(records,families):m['workflow_family']=f
    (OUT/'manifest.json').write_text(json.dumps(records,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('Generated',len(records),'formula-bearing workbooks')
