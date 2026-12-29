#!/usr/bin/env python3
"""Six original analytical spreadsheet templates (legacy corrective QA) by Peedeefff; requires XlsxWriter."""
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
def entered(r,last): return f'COUNTA(A{r}:{last}{r})'
def known(r,c): return f'LEN(TRIM({c}{r}&""))>0'
def allowed(r,c,values): return 'OR('+','.join(f'EXACT({c}{r},"{v}")' for v in values)+')'
def number(r,c,limit,whole=False,minimum=0):
    cell=f'{c}{r}'
    test=f'AND({cell}>={minimum},{cell}<={limit}'+(f',{cell}=INT({cell})' if whole else '')+')'
    return f'IF(ISNUMBER({cell}),{test},FALSE)'
def valid_date(cell):
    return f'IF(ISNUMBER({cell}),AND({cell}>=DATE(2000,1,1),{cell}<=DATE(2100,12,31),{cell}=INT({cell})),FALSE)'
def criterion(cell):
    return f'"="&SUBSTITUTE(SUBSTITUTE(SUBSTITUTE({cell},"~","~~"),"*","~*"),"?","~?")'
def dup(r,c): return f'COUNTIF({rng(c)},{criterion(c+str(r))})>1'
def review_guard(r,last,logical_columns,checks,ok):
    cond='AND('+','.join(known(r,c) for c in logical_columns)+')' if len(logical_columns)>1 else known(r,logical_columns[0])
    out='"'+ok+'"'
    for test,state in reversed(checks):out=f'IF({test},"{state}",{out})'
    whitespace='OR('+','.join(f'{c}{r}&""<>TRIM({c}{r}&"")' for c in logical_columns)+')'
    return f'=IF({entered(r,last)}=0,"",IF(NOT({cond}),"Review missing identity",IF({whitespace},"Review identity spacing",{out})))'
def formula_if_state(r,c,state,value):
    return f'=IF({c}{r}="{state}",{value},"")'
def sum_scoped(c,statuscol,status):
    return f'SUMIF({rng(statuscol)},"{status}",{rng(c)})'
def count_scoped(statuscol,status):
    return f'COUNTIF({rng(statuscol)},"{status}")'
def holds(statuscol):
    return f'COUNTIF({rng(statuscol)},"Review*")-COUNTIF({rng(statuscol)},"Review missing identity")'
def unidentified(statuscol):
    return f'COUNTIF({rng(statuscol)},"Review missing identity")'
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
        'Dashboard reviews input rows through 205; duplicate alias matching is case-insensitive and wildcard-safe; noncanonical spacing is held. Extend formulas, filters, validation and totals together if adding more rows.']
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
            for word in ('Review','Breach','Open','Overdue','Short','Does not fit'):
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
    chart.show_blanks_as('gap')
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
    def duplicate(r):return f'COUNTIFS({rng("A")},{criterion("A"+str(r))},{rng("B")},{criterion("B"+str(r))})>1'
    def state(r):return review_guard(r,'F',['A','B'],[(duplicate(r),'Review duplicate supplier-period'),(f'NOT({allowed(r,"B",groups)})','Review supplier category'),(f'NOT(AND({",".join(number(r,c,100000000,True) for c in "CDEF")}))','Review counts'),(f'OR(D{r}>C{r},F{r}>E{r})','Review counts')],'OK')
    def pct(r,c,d):return f'=IF(I{r}<>"OK","",IF({d}{r}=0,"",{c}{r}/{d}{r}))'
    def ratio(n,d):
        denominator=sum_scoped(d,"I","OK"); numerator=sum_scoped(n,"I","OK")
        return f'=IF({denominator}=0,"",{numerator}/{denominator})'
    def chart(r,j):
        den,numer=("C","D") if j==0 else ("E","F")
        a=f'SUMIFS({rng(numer)},{rng("B")},B{r},{rng("I")},"OK")';b=f'SUMIFS({rng(den)},{rng("B")},B{r},{rng("I")},"OK")'
        return f'=IF({b}=0,"",{a}/{b})'
    def chart_cache(g,j):
        num,den=(3,2) if j==0 else (5,4);b=sum(x[den] for x in rows if x[1]==g);return sum(x[num] for x in rows if x[1]==g)/b if b else ''
    return make('Supplier On-time & Quality Scorecard','supplier-on-time-quality-scorecard','Compare weighted on-time deliveries and inspected-unit acceptance within a single valid identified supplier-period scope.',
      ['Period / cohort','Supplier alias','Eligible deliveries','On-time deliveries','Units inspected','Units accepted','On-time delivery %','Acceptance %','Data check'],rows,
      {6:(lambda r:pct(r,"D","C"),lambda x:x[3]/x[2]),7:(lambda r:pct(r,"F","E"),lambda x:x[5]/x[4]),8:(state,lambda x:'OK')},
      {1:options(groups),2:integer(100000000),3:integer(100000000),4:integer(100000000),5:integer(100000000)},{2:'i',3:'i',4:'i',5:'i',6:'p',7:'p'},
      [metric('Assessed weighted on-time rate',ratio("D","C"),24/28,'p'),metric('Assessed weighted acceptance rate',ratio("F","E"),464/490,'p'),metric('Assessed units not accepted',f'=IF({count_scoped("I","OK")}=0,"",{sum_scoped("E","I","OK")}-{sum_scoped("F","I","OK")})',26,'i'),metric('Held identified input rows',f'={holds("I")}',0,'i'),metric('Unlinked supplier-period rows',f'={unidentified("I")}',0,'i')],
      groups,['On-time delivery','Unit acceptance'],chart,chart_cache,
      ['Use one non-overlapping period/supplier pair per row. Duplicate pair, missing identity, unknown supplier group or invalid counts held/unlinked and excluded consistently. Enter whole nonnegative counts, true zeros explicitly; on-time cannot exceed eligible and accepted cannot exceed inspected.','Zero denominator leaves that specific rate blank, not zero performance; the two measures may have distinct denominators. Dashboard weighted totals and chart both use OK rows. Unlinked and held counts disclose excluded rows. No supplier compliance or quality certification.'],chart_title='Assessed Delivery & Acceptance by Supplier',chart_pct=True)
def purchase_review():
    rows=[('PR-DEMO-1','Supplies',5,10,100,'Pending','',None,None,None,None),('PR-DEMO-2','Tools',10,20,100,'Approved','REF-DEMO-2',None,None,None,None),('PR-DEMO-3','Services',8,30,120,'Pending','',None,None,None,None),('PR-DEMO-4','Supplies',2,40,50,'Rejected','',None,None,None,None)]
    groups=['Supplies','Tools','Services','Other']; decisions=['Pending','Approved','Rejected','Not reviewed']
    cost=lambda x:x[2]*x[3];above=lambda x:'Above threshold' if cost(x)>x[4] else 'Within threshold'
    status=lambda x:'Rejected' if x[5]=='Rejected' else ('Evidence recorded' if x[5]=='Approved' and bool(x[6].strip()) else ('Review evidence' if above(x)=='Above threshold' or x[5]=='Approved' else 'Manual review'))
    def scope(r):
        return review_guard(r,'G',['A'],[(dup(r,'A'),'Review duplicate request'),(f'NOT({allowed(r,"B",groups)})','Review category'),(f'NOT(AND({number(r,"C",10000000,True)},{number(r,"D",1e12)}))','Review quantity/cost'),(f'NOT({number(r,"E",1e12)})','Review threshold')],'Measured')
    def decision(r):
        return f'=IF(K{r}="","",IF(K{r}<>"Measured",K{r},IF(NOT({allowed(r,"F",decisions)}),"Review decision",IF(F{r}="Rejected","Rejected",IF(AND(F{r}="Approved",{known(r,"G")}),"Evidence recorded",IF(OR(I{r}="Above threshold",F{r}="Approved"),"Review evidence","Manual review"))))))'
    return make('Purchase Request Threshold Review','purchase-request-threshold-review','Compare unique, identified and numerically valid requests to an explicit threshold. Separate recorded value from authorization evidence and flag held/incomplete rows.',
      ['Request alias','Category','Quantity','Unit cost','Review threshold','Manual decision','Evidence reference alias','Requested value','Threshold flag','Review flag','Value scope'],rows,
      {7:(lambda r:formula_if_state(r,'K','Measured',f'ROUND(C{r}*D{r},2)'),cost),
       8:(lambda r:formula_if_state(r,'K','Measured',f'IF(H{r}>E{r},"Above threshold","Within threshold")'),above),
       9:(decision,status),10:(scope,lambda x:'Measured')},
      {1:options(groups),2:integer(10000000),3:positive(),4:positive(),5:options(decisions)},{2:'i',3:'a',4:'a',7:'a'},
      [metric('Measured requested value',f'=IF(COUNT({rng("H")})=0,"",SUM({rng("H")}))',sum(map(cost,rows)),'a'),metric('Measured requests above threshold',f'=IF(COUNT({rng("H")})=0,"",COUNTIF({rng("I")},"Above threshold"))',sum(above(x)=='Above threshold' for x in rows),'i'),metric('Measured: needs human review',f'=COUNTIFS({rng("K")},"Measured",{rng("J")},"Review*")+COUNTIFS({rng("K")},"Measured",{rng("J")},"Manual review")',2,'i'),metric('Held identified input rows',f'={holds("K")}',0,'i'),metric('Unlinked input rows (missing ID)',f'={unidentified("K")}',0,'i')],
      groups,['Measured value (all decisions)'],lambda r,j:f'=IF(COUNTIFS({rng("B")},B{r},{rng("K")},"Measured")=0,"",SUMIFS({rng("H")},{rng("B")},B{r},{rng("K")},"Measured"))',lambda g,j:sum(cost(x) for x in rows if x[1]==g) if any(x[1]==g for x in rows) else '',
      ['Enter one unique request alias, allowed category, nonnegative whole quantity and numeric cost/threshold (zero is valid). Missing identity, duplicates, unknown category or invalid quantity/cost/threshold are visibly held; only Measured rows enter totals and chart. Empty scope leaves value and threshold count blank.','Record a permitted manual decision and reference for any approved claim. Missing/invalid decision, missing approval evidence and pending above threshold require review; within-threshold pending also remains manual review. Held identified input rows and unlinked rows are separately counted, never silently dropped. Rejected values remain included if measured.','Comparison uses strictly greater threshold; evidence recorded is not proof of authorization or automatic approval. No purchase order, payment or purchasing decision.'],chart_title='Measured Requested Purchase Value by Category')
def sop_matrix():
    rows=[('Member-demo-1','Operator','Intake routine',D(2027,1,10),5,5,'Yes','REF-01',None,None,None),('Member-demo-2','Operator','Stock routine',D(2027,1,11),4,3,'Pending','',None,None,None),('Member-demo-3','Admin','Invoice routine',D(2027,1,12),3,3,'Yes','',None,None,None),('Member-demo-4','QA','Review routine',D(2027,1,13),6,6,'Yes','REF-02',None,None,None),('Member-demo-5','QA','Release notes',D(2027,1,14),2,0,'No','REF-03',None,None,None)]
    roles=['Operator','Admin','QA','Other'];groups=roles+['Unclassified']; decisions=['Yes','No','Pending']
    rate=lambda x:x[5]/x[4]
    status=lambda x:'Partial demonstration' if x[5]<x[4] else ('Evidence-backed sign-off' if x[6]=='Yes' and bool(x[7].strip()) else 'Review sign-off/evidence')
    def duplicate(r):
        return f'COUNTIFS({rng("A")},{criterion("A"+str(r))},{rng("C")},{criterion("C"+str(r))},{rng("D")},D{r})>1'
    def checks(r):
        return [(f'NOT({valid_date("D"+str(r))})','Review date'),(duplicate(r),'Review duplicate assessment'),(f'NOT({allowed(r,"B",roles)})','Review role'),(f'NOT(AND({number(r,"E",100000,True,1)},{number(r,"F",100000,True)}))','Review counts'),(f'F{r}>E{r}','Review counts')]
    def fraction(r):
        guard=review_guard(r,'H',['A','C'],checks(r),'Comparable')
        return f'=IF({guard[1:]}="Comparable",F{r}/E{r},"")'
    def outcome(r):
        base=review_guard(r,'H',['A','C'],checks(r)+[(f'NOT({allowed(r,"G",decisions)})','Review sign-off decision'),(f'AND(G{r}="Yes",OR(F{r}<E{r},NOT({known(r,"H")})))','Review sign-off/evidence')],'Comparable')
        return f'=IF({base[1:]}="Comparable",IF(F{r}<E{r},"Partial demonstration",IF(G{r}="Yes","Evidence-backed sign-off","Review sign-off/evidence")),{base[1:]})'
    named=f'COUNTIF({rng("J")},"?*")-COUNTIF({rng("J")},"Review missing identity")'
    def group_metric(r,j):
        if j==0:return f'=COUNTIFS({rng("K")},B{r},{rng("J")},"Evidence-backed sign-off")'
        return f'=COUNTIF({rng("K")},B{r})-COUNTIFS({rng("K")},B{r},{rng("J")},"Evidence-backed sign-off")'
    def chart_role(r):return f'=IF(OR(J{r}="",J{r}="Review missing identity"),"",IF({allowed(r,"B",roles)},B{r},"Unclassified"))' 
    sign=f'COUNTIF({rng("J")},"Evidence-backed sign-off")'
    return make('SOP Competency Sign-off Evidence Matrix','sop-competency-signoff-evidence-matrix','Review recorded member/SOP assessment rows, including missing/held evidence. Evidence-backed sign-off is not an actual qualification or certification.',
      ['Member alias','Role','SOP / competency','Assessment date','Required observations','Demonstrated observations','Assessor sign-off','Evidence reference alias','Demonstrated fraction','Evidence status','Chart role'],rows,
      {8:(fraction,rate),9:(outcome,status),10:(chart_role,lambda x:x[1])},
      {1:options(roles),3:dateval(),4:integer(100000),5:integer(100000),6:options(decisions)},{3:'d',4:'i',5:'i',8:'p'},
      [metric('Named member/SOP assessment rows',f'={named}',len(rows),'i'),metric('Evidence-backed sign-off rows',f'={sign}',sum(status(x)=='Evidence-backed sign-off' for x in rows),'i'),metric('Sign-off share of named rows',f'=IF(({named})=0,"",{sign}/({named}))',.4,'p'),metric('Held named assessment rows',f'={holds("J")}',1,'i'),metric('Unlinked rows (member/SOP missing)',f'={unidentified("J")}',0,'i')],
      groups,['Sign-off recorded','Other named rows'],group_metric,lambda g,j:sum((status(x)=='Evidence-backed sign-off')==(j==0) for x in rows if x[1]==g),
      ['Review rows, not unique people or distinct competencies. A named member and SOP remain in the denominator even if date, role or sign-off evidence is missing; duplicate member/SOP/date entries held as distinct submitted rows, not separate competency certifications. Missing member or SOP is unlinked and separately counted.','Known date (2000–2100), role and valid whole nonnegative counts required; required count positive. Zero observed with positive requirement valid. Demonstrated fraction reflects count evidence only; missing assessor decision/reference can leave that ratio visible but never sign off. Chart groups all named records, including held or partial and unclassified roles.','Only human-recorded Yes with complete counts, valid identity/date and nonblank evidence is evidence-backed sign-off. No certification, safety determination, HR decision or actual qualification claim.'],chart_title='Recorded Sign-offs vs Other Named Rows by Role')
def packaging():
    rows=[('Demo compact','Compact',20,10,6,18,8,5,.8,.2,None,None,None,None),('Demo medium','Medium',25,15,10,18,8,5,1.2,.4,None,None,None,None),('Demo flat','Flat',20,12,4,18,8,5,.5,.1,None,None,None,None),('Demo rotated','Rotated',8,18,5,18,8,5,.95,.15,None,None,None,None)]
    groups=['Compact','Medium','Flat','Rotated','Other']
    fits=lambda x:all(p<=b for p,b in zip(sorted(x[5:8]),sorted(x[2:5])))
    util=lambda x:x[5]*x[6]*x[7]/(x[2]*x[3]*x[4]) if fits(x) else ''
    cost=lambda x:x[8]+x[9] if fits(x) else ''
    def dimension(r):
        scope=review_guard(r,'J',['A'],[(dup(r,'A'),'Review duplicate option'),(f'NOT({allowed(r,"B",groups)})','Review group'),(f'NOT(AND({",".join(number(r,c,100000) for c in "CDEFGH")}))','Review dimensions'),(f'MIN(C{r}:H{r})<=0','Review dimensions')],'Comparable')
        gate=scope[1:]
        fit=f'AND(MIN(F{r}:H{r})<=MIN(C{r}:E{r}),MAX(F{r}:H{r})<=MAX(C{r}:E{r}),SUM(F{r}:H{r})-MIN(F{r}:H{r})-MAX(F{r}:H{r})<=SUM(C{r}:E{r})-MIN(C{r}:E{r})-MAX(C{r}:E{r}))'
        return f'=IF({gate}="Comparable",IF({fit},"Fits dimensionally","Does not fit"),{gate})'
    def cost_state(r):return f'=IF(K{r}="","",IF(K{r}="Fits dimensionally",IF(AND({number(r,"I",1e12)},{number(r,"J",1e12)}),"Eligible cost","Review costs"),IF(K{r}="Does not fit","Not a fit",K{r})))'
    return make('Packaging Fit & Unit Cost Comparison','packaging-fit-unit-cost-comparison','Compare potential packaging options for one already-padded item, using distinct identified options, valid dimensions, 90-degree axis-aligned rotations and supplied material costs.',
      ['Packaging option','Option group','Inside length cm','Inside width cm','Inside height cm','Packed item L cm','Packed item W cm','Packed item H cm','Box material cost','Filler cost','Dimension result','Volume utilization','Eligible unit cost','Cost/review scope'],rows,
      {10:(dimension,lambda x:'Fits dimensionally' if fits(x) else 'Does not fit'),
       11:(lambda r:formula_if_state(r,"K","Fits dimensionally",f'PRODUCT(F{r}:H{r})/PRODUCT(C{r}:E{r})'),util),
       12:(lambda r:formula_if_state(r,"N","Eligible cost",f'I{r}+J{r}'),cost),
       13:(cost_state,lambda x:'Eligible cost' if fits(x) else 'Not a fit')},
      {1:options(groups),2:positive(100000),3:positive(100000),4:positive(100000),5:positive(100000),6:positive(100000),7:positive(100000),8:positive(),9:positive()},{2:'n',3:'n',4:'n',5:'n',6:'n',7:'n',8:'a',9:'a',11:'p',12:'a'},
      [metric('Dimensionally assessed options',f'=COUNTIF({rng("K")},"Fits dimensionally")+COUNTIF({rng("K")},"Does not fit")',4,'i'),metric('Dimensionally fitting options',f'=COUNTIF({rng("K")},"Fits dimensionally")',3,'i'),metric('Lowest eligible material cost',f'=IF(COUNT({rng("M")})=0,"",MIN({rng("M")}))',1,'a'),metric('Held identified input rows',f'={holds("N")}',0,'i'),metric('Unlinked options (missing ID)',f'={unidentified("N")}',0,'i')],
      groups,['Eligible average cost / unit'],lambda r,j:f'=IF(COUNTIFS({rng("B")},B{r},{rng("N")},"Eligible cost")=0,"",SUMIFS({rng("M")},{rng("B")},B{r},{rng("N")},"Eligible cost")/COUNTIFS({rng("B")},B{r},{rng("N")},"Eligible cost"))',lambda g,j:avg_rate([x for x in rows if fits(x)],1,g,cost) if any(x[1]==g and fits(x) for x in rows) else '',
      ['Use one unique option alias; all six dimensions are positive numeric centimeters; test only axis-aligned 90° rotation. Missing identity/duplicate/unsupported group or invalid measurements held, never labeled non-fit automatically.','Fitting options require two explicit nonnegative numeric costs for monetary comparisons (zero valid); missing/negative cost held in review, not counted eligible. Blank cost/chart means no eligible measured value, not free. Dimensional test count includes measured non-fitting options; held/unlinked counts separate.','Dimensional fit alone does not establish transport safety, actual protection, stackability, orientation/load or price. No purchase, shipping or safety determination.'],chart_title='Eligible Packaging Material Cost by Option')
def ageing():
    asof=D(2027,1,31)
    rows=[('LOT-DEMO-1','Accessories',D(2026,11,1),D(2026,12,20),10,5,None,None,None,None,None,'Recorded movement',None),('LOT-DEMO-2','Accessories',D(2026,7,1),D(2026,10,1),15,4,None,None,None,None,None,'Recorded movement',None),('LOT-DEMO-3','Packaging',D(2027,1,15),None,30,2,None,None,None,None,None,'No movement recorded',None),('LOT-DEMO-4','Consumables',D(2026,12,1),D(2026,12,1),4,12,None,None,None,None,None,'Recorded movement',None),('LOT-DEMO-5','Other',D(2026,10,1),None,0,10,None,None,None,None,None,'No movement recorded',None)]
    groups=['Accessories','Packaging','Consumables','Other'];basis=['Recorded movement','No movement recorded','Unknown']
    age=lambda x:(asof-x[2]).days;idle=lambda x:(asof-(x[3] or x[2])).days;value=lambda x:x[4]*x[5]
    bucket=lambda x:'0–29 days' if age(x)<30 else ('30–59 days' if age(x)<60 else ('60–89 days' if age(x)<90 else '90+ days'))
    flag=lambda x:'No stock' if x[4]==0 else ('Review inactive stock' if idle(x)>=90 else 'Recent movement')
    def scope(r):
        return review_guard(r,'L',['A'],[(dup(r,'A'),'Review duplicate lot'),(f'NOT({valid_date("Dashboard!$C$3")})','Review reporting cutoff'),(f'NOT({allowed(r,"B",groups)})','Review category'),(f'NOT({valid_date("C"+str(r))})','Review receipt date'),(f'C{r}>Dashboard!$C$3','Review receipt date'),(f'NOT(AND({number(r,"E",100000000,True)},{number(r,"F",1e12)}))','Review stock/cost'),(f'NOT({allowed(r,"L",basis[:2])})','Review movement evidence'),(f'AND(L{r}="Recorded movement",NOT({valid_date("D"+str(r))}))','Review movement date'),(f'AND(L{r}="Recorded movement",OR(D{r}<C{r},D{r}>Dashboard!$C$3))','Review movement date'),(f'AND(L{r}="No movement recorded",D{r}<>"")','Review movement conflict')],'Assessed').replace(f'COUNTA(A{r}:L{r})',f'COUNTA(A{r}:F{r},L{r})')
    assessed=count_scoped("M","Assessed")
    return make('Stock Ageing & Inactive Inventory Review','stock-ageing-inactive-inventory-review','Review identified lot receipt age, explicit last movement evidence and stock carrying value using an aligned assessed scope, with held rows visible.',
      ['Stock lot alias','Category','Receipt date','Last movement date','On-hand qty','Unit carrying cost','Received age days','Idle days','Carrying value','Age bucket','Movement review','Movement record basis','Assessment scope'],rows,
      {6:(lambda r:formula_if_state(r,"M","Assessed",f'Dashboard!$C$3-C{r}'),age),
       7:(lambda r:formula_if_state(r,"M","Assessed",f'IF(L{r}="No movement recorded",G{r},Dashboard!$C$3-D{r})'),idle),
       8:(lambda r:formula_if_state(r,"M","Assessed",f'E{r}*F{r}'),value),
       9:(lambda r:formula_if_state(r,"M","Assessed",f'IF(G{r}<30,"0–29 days",IF(G{r}<60,"30–59 days",IF(G{r}<90,"60–89 days","90+ days")))'),bucket),
       10:(lambda r:f'=IF(M{r}="","",IF(M{r}<>"Assessed",M{r},IF(E{r}=0,"No stock",IF(H{r}>=90,"Review inactive stock","Recent movement"))))',flag),
       12:(scope,lambda x:'Assessed')},
      {1:options(groups),2:dateval(),3:dateval(),4:integer(100000000),5:positive(),11:options(basis)},{2:'d',3:'d',4:'i',5:'a',6:'i',7:'i',8:'a'},
      [metric('Assessed stock carrying value',f'=IF({assessed}=0,"",SUM({rng("I")}))',218,'a'),metric('Assessed receipt 90+ days value',f'=IF({assessed}=0,"",SUMIF({rng("J")},"90+ days",{rng("I")}))',110,'a'),metric('Assessed inactive 90+ days value',f'=IF({assessed}=0,"",SUMIF({rng("K")},"Review inactive stock",{rng("I")}))',60,'a'),metric('Held identified input rows',f'={holds("M")}',0,'i'),metric('Unlinked rows (missing lot ID)',f'={unidentified("M")}',0,'i')],
      ['0–29 days','30–59 days','60–89 days','90+ days'],['Assessed carrying value'],lambda r,j:f'=IF(COUNTIF({rng("J")},B{r})=0,"",SUMIF({rng("J")},B{r},{rng("I")}))',lambda g,j:sum(value(x) for x in rows if bucket(x)==g) if any(bucket(x)==g for x in rows) else '',
      ['Enter one unique lot alias and known category at a valid reporting cutoff. Nonnegative whole quantity and supplied cost (zero allowed), valid receipt date no later than cutoff. Held/duplicate or unlinked rows excluded consistently from all three measures and chart.','Movement basis in white input column L: choose Recorded movement plus valid last movement date, or No movement recorded and leave last movement date blank (explicit observed absence, idle uses receipt). Unknown or missing basis and conflicting/date-invalid evidence are held, never inferred from blank date.','Blank KPI means no assessed row, not zero value. 90+ days is recorded review rule, not proof of dead stock, impairment, write-off or actual valuation; no financial advice.'],asof,chart_title='Assessed Carrying Value by Receipt Age')
def contract():
    asof=D(2027,1,31)
    rows=[('CON-DEMO-1','IT',D(2027,2,20),30,1200,1500,'Undecided',None,None,None,None,None),('CON-DEMO-2','Operations',D(2027,4,1),30,600,650,'Renegotiate',None,None,None,None,None),('CON-DEMO-3','IT',D(2027,3,1),15,500,450,'Renew',None,None,None,None,None),('CON-DEMO-4','Support',D(2027,3,15),30,800,800,'Cancel',None,None,None,None,None),('CON-DEMO-5','Support',D(2027,7,1),30,200,200,'Undecided',None,None,None,None,None)]
    groups=['IT','Operations','Support','Other'];decisions=['Undecided','Renew','Renegotiate','Cancel','Closed']
    notice=lambda x:x[2]-timedelta(days=x[3])
    days=lambda x:(notice(x)-asof).days
    change=lambda x:x[5]-x[4]
    status=lambda x:'Closed' if x[6]=='Closed' else ('Review overdue notice' if days(x)<0 else ('Notice due ≤30 days' if days(x)<=30 else 'Later'))
    def scope(r):
        return review_guard(r,'G',['A'],[(dup(r,'A'),'Review duplicate agreement'),(f'NOT({valid_date("Dashboard!$C$3")})','Review reporting cutoff'),(f'NOT({allowed(r,"B",groups)})','Review contract family'),(f'NOT(AND({valid_date("C"+str(r))},{number(r,"D",36500,True)}))','Review notice inputs'),(f'C{r}-D{r}<DATE(1900,1,1)','Review notice date range'),(f'NOT(AND({number(r,"E",1e12)},{number(r,"F",1e12)}))','Review costs'),(f'NOT({allowed(r,"G",decisions)})','Review decision')],'Assessed')
    def deadline(r):return f'=IF(L{r}="","",IF(L{r}<>"Assessed",L{r},IF(G{r}="Closed","Closed",IF(I{r}<0,"Review overdue notice",IF(I{r}<=30,"Notice due ≤30 days","Later")))))'
    assessed=count_scoped("L","Assessed")
    return make('Recurring Contract Renewal Decision Dashboard','recurring-contract-renewal-decision-dashboard','Plan manual renewal decisions against notice deadlines and compare hypothetical proposed rates using one explicitly assessed row scope.',
      ['Agreement alias','Contract family','Renewal date','Notice days','Current annual cost','Proposed annual cost','Manual decision','Notice deadline','Days until notice','Proposed change','Deadline review','Assessment scope'],rows,
      {7:(lambda r:formula_if_state(r,'L','Assessed',f'C{r}-D{r}'),lambda x:(notice(x)-D(1899,12,30)).days),
       8:(lambda r:formula_if_state(r,'L','Assessed',f'H{r}-Dashboard!$C$3'),days),
       9:(lambda r:formula_if_state(r,'L','Assessed',f'F{r}-E{r}'),change),
       10:(deadline,status),11:(scope,lambda x:'Assessed')},
      {1:options(groups),2:dateval(),3:integer(36500),4:positive(),5:positive(),6:options(decisions)},{2:'d',3:'i',4:'a',5:'a',7:'d',8:'i',9:'a'},
      [metric('Assessed open deadlines ≤30 days',f'=IF({assessed}=0,"",COUNTIF({rng("K")},"Review overdue notice")+COUNTIF({rng("K")},"Notice due ≤30 days"))',sum(days(x)<=30 and x[6]!='Closed' for x in rows),'i'),
       metric('Assessed unresolved annual cost',f'=IF({assessed}=0,"",SUMIFS({rng("E")},{rng("L")},"Assessed",{rng("G")},"Undecided")+SUMIFS({rng("E")},{rng("L")},"Assessed",{rng("G")},"Renegotiate"))',sum(x[4] for x in rows if x[6] in ['Undecided','Renegotiate']),'a'),
       metric('Assessed proposed cost change',f'=IF({assessed}=0,"",SUM({rng("J")}))',sum(map(change,rows)),'a'),metric('Held identified input rows',f'={holds("L")}',0,'i'),metric('Unlinked rows (missing agreement)',f'={unidentified("L")}',0,'i')],
      groups,['Assessed current cost','Assessed proposed cost'],lambda r,j:f'=IF(COUNTIFS({rng("B")},B{r},{rng("L")},"Assessed")=0,"",SUMIFS({rng("E" if j==0 else "F")},{rng("B")},B{r},{rng("L")},"Assessed"))',lambda g,j:breakdown(rows,1,4,g,j) if any(x[1]==g for x in rows) else '',
      ['Enter one unique agreement alias and known family, valid calendar renewal date and nonnegative whole notice days from verified terms, explicit costs (zero valid), permitted manual decision and reporting date. Complex notice clauses or unsupported prior dates need human review.','All deadline/cost comparisons and chart share the same Assessed scope. Missing cutoff holds all identified rows and hides the comparative metrics (blank means not assessed, not zero). Missing/duplicated alias, invalid date/notice/cost or decision are separately disclosed as held or unlinked rows. No assessed group appears blank in chart; actual zero cost remains zero.','Choose Closed only after human-confirmed action. Proposed costs are hypothetical: cancel intent is not cancellation. No notice, renewal, account change or legal/financial advice.'],asof,chart_title='Assessed Current vs Proposed Cost by Family')
if __name__=='__main__':
    records=[fn() for fn in (supplier_scorecard,purchase_review,sop_matrix,packaging,ageing,contract)]
    families=['supplier-performance-scorecard','purchase-threshold-review','sop-competency-evidence','packaging-fit-cost','stock-ageing','contract-renewal-decision']
    for m,f in zip(records,families):m['workflow_family']=f;m['dedup_note']='Treat matching Notion/Obsidian workflow as a format variant, not another unique family.'
    (OUT/'manifest.json').write_text(json.dumps(records,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('Generated',len(records),'formula-bearing workbooks')
