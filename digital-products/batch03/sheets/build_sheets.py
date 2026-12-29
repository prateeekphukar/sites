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
        if types.get(j,'t')=='t':
            for word in ('Held','Review excess','Overdue','Short','Over capacity'):
                tracker.conditional_format(START-1,j,END-1,j,{'type':'text','criteria':'containing','value':word,'format':wb.add_format({'bg_color':'#FFE1D7','font_color':'#932D20','bold':True})})
        if types.get(j)=='p':
            tracker.conditional_format(START-1,j,END-1,j,{'type':'data_bar','bar_color':'#29B5AA'})
    dash=wb.add_worksheet('Dashboard');dash.hide_gridlines(2);dash.set_tab_color('#F3AC58')
    dash.set_column('A:A',4);dash.set_column('B:B',43);dash.set_column('C:E',19);dash.set_column('F:L',13);dash.set_row(1,44)
    dash.merge_range('B2:L2',title+'  |  Dashboard',title_style)
    if asof:
        dash.write('B3','Reporting as of',hint);dash.write_datetime('C3',datetime.combine(asof,datetime.min.time()),styles['d','input']);dash.data_validation('C3',dateval())
    else:dash.merge_range('B3:L3','Live snapshot based on all rows in Tracker',hint)
    dash.write_row('B5',['KEY METRIC','VALUE'],heading)
    for i,(label,formula,value,kind) in enumerate(metrics,5):
        dash.write(i,1,label,card);dash.write_formula(i,2,formula,styles[kind,'calc'],value);dash.set_row(i,28)
    gr=max(11,6+len(metrics));dash.write_row(gr-1,1,['BREAKDOWN',*series],heading)
    for i,g in enumerate(groups,gr):
        dash.write(i,1,g,styles['t','input'])
        for c in range(len(series)):
            dash.write_formula(i,c+2,gs(i+1,c),styles['n','calc'],gv(g,c))
    chart=wb.add_chart({'type':'column'})
    for j in range(len(series)):
        chart.show_blanks_as('gap')
        chart.add_series({'values_data':[None if gv(g,j) in ('',None) else gv(g,j) for g in groups],'name':['Dashboard',gr-1,j+2],'categories':['Dashboard',gr,1,gr+len(groups)-1,1],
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
# Corrective calculation helpers: a row is blank only when ALL its input cells are blank.
def q(v):return '"'+v+'"'
def blank(c):return f'LEN(TRIM({c}&""))=0'
def anyx(*cs):return 'OR('+','.join(cs)+')'
def allx(*cs):return 'AND('+','.join(cs)+')'
def notx(s):return 'NOT('+s+')'
def num(c,lo=0,hi=1e12,whole=False):return f'IF(ISNUMBER({c}),AND({c}>={lo},{c}<={hi}'+(f',{c}=INT({c})' if whole else '')+'),FALSE)'
def date_ok(c):return num(c,'DATE(2000,1,1)','DATE(2100,12,31)',True)
def choice(c,opts):return anyx(*(f'EXACT({c},{q(v)})' for v in opts))
def crit(c):return f'"="&SUBSTITUTE(SUBSTITUTE(SUBSTITUTE({c},"~","~~"),"*","~*"),"?","~?")'
def countid(c,val):return f'COUNTIF({rng(c)},{crit(val)})'
def ladder(pairs,good):
    ret=q(good)
    for cond,status in reversed(pairs):ret=f'IF({cond},{q(status)},{ret})'
    return ret
def gate(expr,last):
    return lambda r:f'=IF(COUNTA(A{r}:{last}{r})=0,"",IF({blank(f"A{r}")},"Held missing reference",{expr(r)}))'
def calc(status,expr):
    return lambda r:f'=IF({status}{r}="Eligible",{expr(r)},"")'
def cached(i):return lambda row:row[i]
def held(s,n=0):return metric('Held input rows',f'=COUNTIF({rng(s)},"Held*")',n,'i')
def eligible_sum(col,status):return f'SUMIF({rng(status)},"Eligible",{rng(col)})'
def valid_chart(gcol,col,status,r):
    # Both chart series use the same eligible population, and zero is a count / amount for it.
    return f'=SUMIFS({rng(col)},{rng(gcol)},B{r},{rng(status)},"Eligible")'
def heldnum(gatecol,expr,valid):
    return lambda r:f'=IF(AND(LEFT({gatecol}{r},4)="Held",{valid(r)}),{expr(r)},"")'
def events():
    groups=['Workshop','Meetup','Talk','Other']
    rows=[('Demo workshop A','Workshop',40,36,4,28,3,32,31,9,'Eligible','', 'Within listed capacity'),('Demo meetup B','Meetup',25,25,0,20,2,25,22,3,'Eligible','','Within listed capacity'),('Demo workshop C','Workshop',60,50,5,40,5,45,45,15,'Eligible','','Within listed capacity'),('Demo talk D','Talk',20,18,0,17,5,18,22,-2,'Eligible','','Over capacity')]
    def observed(r):return allx(*(num(f'{c}{r}',0,1000000,True) for c in 'CFG'))
    def expr(r):
      A,B,C,D,E,F,G=[f'{c}{r}' for c in 'ABCDEFG']
      return ladder([(countid('A',A)+'>1','Held duplicate session'),(notx(choice(B,groups)),'Held event type'),(anyx(*(notx(num(v,0,1000000,True)) for v in (C,D,E,F,G))),'Held missing/invalid count'),(E+'>'+D,'Held cancellations exceed reservations'),(F+'>'+D+'-'+E,'Held booked check-ins exceed active reservations')],'Eligible')
    k=[metric('Eligible recorded attendance',f'=SUM({rng("I")})',120,'i'),metric('Eligible sessions over capacity',f'=COUNTIF({rng("J")},"<0")',1,'i'),metric('Eligible unused seats (not transferable)',f'=SUMIF({rng("J")},">0",{rng("J")})',27,'i'),held('K'),metric('Held rows: observed over capacity',f'=COUNTIF({rng("L")},"<0")',0,'i')]
    return make('Event Session Capacity & Check-in','event-session-capacity-check-in','Reconcile explicit aggregate session counts; verified-subset and held observed capacity gaps stay separate.', ['Session reference','Event type','Venue capacity','Reservations','Cancellations','Booked check-ins','Walk-ins','Active reservations','Actual attendance','Capacity remaining (signed)','Input review','Held observed capacity gap','Capacity review'],rows,{7:(calc('K',lambda r:f'D{r}-E{r}'),cached(7)),8:(calc('K',lambda r:f'F{r}+G{r}'),cached(8)),9:(calc('K',lambda r:f'C{r}-I{r}'),cached(9)),10:(gate(expr,'G'),cached(10)),11:(heldnum('K',lambda r:f'C{r}-F{r}-G{r}',observed),cached(11)),12:(calc('K',lambda r:f'IF(J{r}<0,"Over capacity","Within listed capacity")'),cached(12))},{1:options(groups),**{j:integer(1000000) for j in range(2,7)}},{**{j:'i' for j in range(2,10)},11:'i'},k,groups,['Eligible listed capacity','Eligible actual attendance'],lambda r,j:valid_chart('B','C' if j==0 else 'I','K',r),lambda g,j:sum(x[2 if j==0 else 8] for x in rows if x[1]==g),['One uniquely identified session per row; integer counts incl explicit zero. Cancellations cannot exceed reservations, booked check-ins cannot exceed remaining booked reservations. Held rows are excluded consistently from all eligible totals/chart.','Held rows with known valid listed capacity and check-in counts still show signed observed gap and separate over-capacity count, not a verified session. Review held and over-capacity evidence with authorized on-site staff; no safety, legal or venue compliance claim.'])
def returns():
    groups=['Website','Marketplace','Direct','Other']
    rows=[('RETURN-DEMO-1','Website',2,30,30,0,'Matched','Eligible',''),('RETURN-DEMO-2','Marketplace',3,50,20,30,'Partial','Eligible',''),('RETURN-DEMO-3','Website',1,25,30,-5,'Review excess','Eligible',''),('RETURN-DEMO-4','Direct',1,0,0,0,'Matched','Eligible','')]
    def amounts(r):return allx(num(f'D{r}'),num(f'E{r}'))
    def expr(r):
      A,B,C,D,E=[f'{c}{r}' for c in 'ABCDE']
      return ladder([(countid('A',A)+'>1','Held duplicate return'),(notx(choice(B,groups)),'Held channel'),(notx(num(C,0,10000000,True)),'Held invalid units'),(notx(amounts(r)),'Held missing/invalid amount')],'Eligible')
    k=[metric('Eligible approved refunds','='+eligible_sum('D','H'),105,'a'),metric('Eligible actually refunded','='+eligible_sum('E','H'),80,'a'),metric('Eligible positive outstanding',f'=SUMIF({rng("F")},">0",{rng("F")})',30,'a'),held('H'),metric('Eligible excess refund total',f'=-SUMIF({rng("F")},"<0",{rng("F")})',5,'a'),metric('Held positive observed gap',f'=SUMIF({rng("I")},">0",{rng("I")})',0,'a'),metric('Held observed excess total',f'=-SUMIF({rng("I")},"<0",{rng("I")})',0,'a')]
    return make('Returns & Refunds Reconciliation','returns-refunds-reconciliation','Compare explicit approved and processed refunds, keeping held numeric evidence and excess visible.', ['Return reference','Sales channel','Units returned','Approved refund','Actually refunded','Still to refund (signed)','Reconciliation status','Input review','Held observed signed gap'],rows,{5:(calc('H',lambda r:f'ROUND(D{r}-E{r},2)'),cached(5)),6:(lambda r:f'=IF(H{r}="","",IF(H{r}<>"Eligible",H{r},IF(F{r}<0,"Review excess",IF(F{r}=0,"Matched",IF(E{r}>0,"Partial","Pending")))))',cached(6)),7:(gate(expr,'E'),cached(7)),8:(heldnum('H',lambda r:f'ROUND(D{r}-E{r},2)',amounts),cached(8))},{1:options(groups),2:integer(10000000),3:positive(),4:positive()},{2:'i',3:'a',4:'a',5:'a',8:'a'},k,groups,['Eligible approved','Eligible actually refunded'],lambda r,j:valid_chart('B','D' if j==0 else 'E','H',r),lambda g,j:sum(x[3+j] for x in rows if x[1]==g),['One unique return case or line reference, one consistent currency, explicit nonnegative amounts and count including zero. All eligible totals/chart use same row subset. Signed gap is rounded to 2 decimals; positive outstanding and excess summed separately, not netted against each other.','Held rows with numeric amounts show observed signed gap separately, not approved or verified. Negative gap is excess evidence to review, never silently clamped. No refund issued, payment, accounting or legal advice.'])
def resource():
    groups=['Design','Development','QA','Operations','Other']
    rows=[('Design Jan','Design',D(2027,1,1),2,120,.8,180,192,12,'Spare','Eligible',''),('Dev Jan','Development',D(2027,1,1),3,120,.75,300,270,-30,'Short','Eligible',''),('QA Jan','QA',D(2027,1,1),1,120,.8,65,96,31,'Spare','Eligible',''),('Dev Feb','Development',D(2027,2,1),2,120,.75,200,180,-20,'Short','Eligible','')]
    def expr(r):
      A,B,C,Dd,E,F,G=[f'{c}{r}' for c in 'ABCDEFG']
      dup=f'COUNTIFS({rng("B")},{crit(B)},{rng("C")},{C})'
      return ladder([(countid('A',A)+'>1','Held duplicate plan label'),(notx(choice(B,groups)),'Held role'),(notx(date_ok(C)),'Held missing/invalid month'),(f'DAY({C})<>1','Held month not first day'),(dup+'>1','Held duplicate role-month'),(anyx(*(notx(num(v,0,m)) for v,m in [(Dd,10000),(E,744),(F,1),(G,10000000)])),'Held missing/invalid hours or focus')],'Eligible')
    k=[metric('Eligible effective capacity hours',f'=SUM({rng("H")})',738),metric('Eligible demand hours','='+eligible_sum('G','K'),745),metric('Eligible shortage hours',f'=-SUMIF({rng("I")},"<0",{rng("I")})',50),held('K'),metric('Held recorded demand hours',f'=SUM({rng("L")})',0)]
    return make('Monthly Project Resource Capacity Forecast','monthly-project-resource-capacity-forecast','Compare role/month capacity and demand on one complete and identified planning row at a time.', ['Plan line','Staffing role','Month starts','Available FTE','Gross hours/FTE','Project focus %','Demand hours','Effective capacity','Capacity minus demand','Planning status','Input review','Held recorded demand hours'],rows,{7:(calc('K',lambda r:f'D{r}*E{r}*F{r}'),cached(7)),8:(calc('K',lambda r:f'H{r}-G{r}'),cached(8)),9:(lambda r:f'=IF(K{r}="","",IF(K{r}<>"Eligible",K{r},IF(I{r}<0,"Short",IF(I{r}=0,"Balanced","Spare"))))',cached(9)),10:(gate(expr,'G'),cached(10)),11:(heldnum('K',lambda r:f'G{r}',lambda r:num(f'G{r}',0,10000000)),cached(11))},{1:options(groups),2:dateval(),3:positive(10000),4:positive(744),5:positive(1),6:positive(10000000)},{2:'d',3:'n',4:'n',5:'p',6:'n',7:'n',8:'n',11:'n'},k,groups,['Eligible capacity hours','Eligible demand hours'],lambda r,j:valid_chart('B','H' if j==0 else 'G','K',r),lambda g,j:sum(x[7 if j==0 else 6] for x in rows if x[1]==g),['One distinct role/month first-day key and unique plan-line alias. All numeric inputs required; explicit zero valid. Missing label holds the known role/month rather than silently dropping its demand. Duplicate keys, blank/invalid values, bad month held.','Chart and three capacity/demand/shortage KPIs aligned to eligible rows; separately show recorded demand for held rows only when valid numeric. These are forecasts, not timesheets or advice. Hours across roles/months are not transferable.'])
def volunteer():
    groups=['Welcome','Support','Setup','Other']
    rows=[('AM desk','Welcome',D(2027,2,5),'09:00–11:00',6,4,2,'Short','Eligible',''),('AM support','Support',D(2027,2,5),'09:00–11:00',3,3,0,'Covered','Eligible',''),('PM desk','Welcome',D(2027,2,5),'13:00–15:00',4,5,0,'Extra coverage','Eligible',''),('PM setup','Setup',D(2027,2,5),'13:00–15:00',2,0,2,'Short','Eligible','')]
    def expr(r):
      A,B,C,D,E,F=[f'{c}{r}' for c in 'ABCDEF']
      dup=f'COUNTIFS({rng("B")},{crit(B)},{rng("C")},{C},{rng("D")},{crit(D)})'
      return ladder([(countid('A',A)+'>1','Held duplicate shift label'),(notx(choice(B,groups)),'Held role'),(notx(date_ok(C)),'Held missing/invalid date'),(blank(D),'Held missing time block'),(dup+'>1','Held duplicate role-date-block'),(anyx(notx(num(E,0,1000000,True)),notx(num(F,0,1000000,True))),'Held missing/invalid count')],'Eligible')
    k=[metric('Eligible required person-shifts','='+eligible_sum('E','I'),15,'i'),metric('Eligible confirmed person-shifts','='+eligible_sum('F','I'),12,'i'),metric('Eligible unfilled slots across shifts',f'=SUM({rng("G")})',4,'i'),held('I'),metric('Held recorded unfilled slots',f'=SUM({rng("J")})',0,'i')]
    return make('Volunteer Shift Coverage Planner','volunteer-shift-coverage-planner','Compare explicit required and confirmed role/time person-shift quantities; isolate held rows.', ['Shift label','Role','Shift date','Local time block','Volunteers required','Confirmed volunteers','Unfilled slots','Coverage status','Input review','Held observed unfilled slots'],rows,{6:(calc('I',lambda r:f'MAX(0,E{r}-F{r})'),cached(6)),7:(lambda r:f'=IF(I{r}="","",IF(I{r}<>"Eligible",I{r},IF(G{r}>0,"Short",IF(F{r}>E{r},"Extra coverage","Covered"))))',cached(7)),8:(gate(expr,'F'),cached(8)),9:(heldnum('I',lambda r:f'MAX(0,E{r}-F{r})',lambda r:allx(num(f'E{r}',0,1000000,True),num(f'F{r}',0,1000000,True))),cached(9))},{1:options(groups),2:dateval(),4:integer(1000000),5:integer(1000000)},{2:'d',4:'i',5:'i',6:'i',9:'i'},k,groups,['Eligible required','Eligible confirmed'],lambda r,j:valid_chart('B','E' if j==0 else 'F','I',r),lambda g,j:sum(x[4+j] for x in rows if x[1]==g),['One unique shift label and role/date/local time-block key. Time block is a descriptive exact label, not parsed or conflict checked. Enter both integer counts including true zero. Missing label holds known shift but preserves observed numeric gap separately; unknown/duplicate inputs held.','Person-shifts not unique people. Held rows are excluded equally from eligible required/confirmed and gap/chart, with numeric held gap shown separately. Extra coverage is not transferable. No personal data, staffing commitments or external action.'])
def maintenance():
    asof=D(2027,1,31);groups=['Equipment','IT','Facilities','Other']
    rows=[('Demo compressor','Equipment',D(2027,1,1),30,(D(2027,1,31)-D(1899,12,30)).days,0,'Due within 7 days','Eligible',''),('Demo laptop','IT',D(2027,1,5),15,(D(2027,1,20)-D(1899,12,30)).days,-11,'Overdue','Eligible',''),('Demo bench','Facilities',D(2027,1,20),30,(D(2027,2,19)-D(1899,12,30)).days,19,'Later','Eligible',''),('Demo scanner','IT',D(2027,1,30),7,(D(2027,2,6)-D(1899,12,30)).days,6,'Due within 7 days','Eligible','')]
    def arithmetic(r):return allx(date_ok(f'C{r}'),num(f'D{r}',1,3650,True),date_ok('Dashboard!$C$3'),f'C{r}<=Dashboard!$C$3')
    def expr(r):
      A,B,C,Dd=[f'{c}{r}' for c in 'ABCD']
      return ladder([(countid('A',A)+'>1','Held duplicate task alias'),(notx(choice(B,groups)),'Held category'),(notx(date_ok('Dashboard!$C$3')),'Held reporting date'),(notx(date_ok(C)),'Held missing/invalid completion date'),(C+'>Dashboard!$C$3','Held future completion'),(notx(num(Dd,1,3650,True)),'Held invalid interval')],'Eligible')
    k=[metric('Eligible overdue tasks',f'=COUNTIF({rng("G")},"Overdue")',1,'i'),metric('Eligible due today–7 days',f'=COUNTIF({rng("G")},"Due within 7 days")',2,'i'),metric('Eligible upcoming or overdue',f'=COUNTIF({rng("G")},"Overdue")+COUNTIF({rng("G")},"Due within 7 days")',3,'i'),held('H'),metric('Held observed overdue rows',f'=COUNTIF({rng("I")},"<0")',0,'i')]
    return make('Recurring Maintenance Interval Register','recurring-maintenance-interval-register','Record routine non-safety-critical task intervals against explicit completion and reporting dates.', ['Asset/task alias','Category','Last completion date','Repeat interval (days)','Next due date','Days until due','Planning status','Input review','Held observed days until due'],rows,{4:(calc('H',lambda r:f'C{r}+D{r}'),cached(4)),5:(calc('H',lambda r:f'E{r}-Dashboard!$C$3'),cached(5)),6:(lambda r:f'=IF(H{r}="","",IF(H{r}<>"Eligible",H{r},IF(F{r}<0,"Overdue",IF(F{r}<=7,"Due within 7 days","Later"))))',cached(6)),7:(gate(expr,'D'),cached(7)),8:(heldnum('H',lambda r:f'C{r}+D{r}-Dashboard!$C$3',arithmetic),cached(8))},{1:options(groups),2:dateval(),3:{'validate':'integer','criteria':'between','minimum':1,'maximum':3650}},{2:'d',3:'i',4:'d',5:'i',8:'i'},k,['Overdue','Due within 7 days','Later','Held'],['Task count'],lambda r,j:f'=IF(B{r}="Held",COUNTIF({rng("H")},"Held*"),COUNTIF({rng("G")},B{r}))',lambda g,j:sum(x[6]==g for x in rows),['Unique task alias, valid explicit completion date no later than reporting date, positive integer interval from user-approved plan. Report date valid; zero interval invalid. Date arithmetic is blank for invalid rows; held rows with valid observed date arithmetic separately flag overdue.','Only routine non-safety-critical administrative task organizer. No maintenance instructions, alerts, safety, manufacturer/inspection compliance guarantee. Dates not proof of completion. Chart includes held row count.'],asof)
def bundles():
    groups=['Starter','Pro','Complete','Premium']
    rows=[('Demo starter','Starter',12,9,1,20,.25,8,160,'Eligible'),('Demo professional','Pro',25,18,3,12,.28,15,180,'Eligible'),('Demo collection','Complete',40,32,4,5,.2,28,140,'Eligible'),('Demo premium test','Premium',10,12,2,6,-.2,10,60,'Eligible')]
    def expr(r):
      A,B,C,D,E,F=[f'{c}{r}' for c in 'ABCDEF']
      return ladder([(countid('A',A)+'>1','Held duplicate alternative'),(notx(choice(B,groups)),'Held offer label'),(countid('B',B)+'>1','Held duplicate offer'),(anyx(notx(num(C,0)),C+'<=0',notx(num(D)),notx(num(E)),notx(num(F,0,100000000,True))),'Held invalid scenario inputs')],'Eligible')
    k=[metric('Eligible scenario alternatives',f'=COUNT({rng("I")})',4,'i'),metric('Highest eligible projected contribution',f'=IF(COUNT({rng("I")})=0,"",MAX({rng("I")}))',180,'a'),metric('Largest eligible listed discount',f'=IF(COUNT({rng("G")})=0,"",MAX({rng("G")}))',.28,'p'),held('J')]
    return make('Digital Product Bundle Discount Scenarios','digital-product-bundle-discount-scenarios','Compare independent hypothetical bundle scenarios on complete inputs and explicit labels; no actual sales.', ['Bundle alternative','Offer label','Combined standalone list','Proposed bundle price','Direct cost per bundle','Assumed units sold','Discount %','Contribution per bundle','Projected contribution','Input review'],rows,{6:(calc('J',lambda r:f'1-D{r}/C{r}'),cached(6)),7:(calc('J',lambda r:f'D{r}-E{r}'),cached(7)),8:(calc('J',lambda r:f'F{r}*H{r}'),cached(8)),9:(gate(expr,'F'),cached(9))},{1:options(groups),2:positive(),3:positive(),4:positive(),5:integer(100000000)},{2:'a',3:'a',4:'a',5:'i',6:'p',7:'a',8:'a'},k,groups,['Eligible projected contribution'],lambda r,j:f'=IF(COUNTIFS({rng("B")},B{r},{rng("J")},"Eligible")=0,"",SUMIFS({rng("I")},{rng("B")},B{r},{rng("J")},"Eligible"))',lambda g,j:sum(x[8] for x in rows if x[1]==g),['One distinct alternative label and offer category per test; positive standalone list, nonnegative amounts and integer assumed units including true zero. Missing administrative label holds known offer, visible in held count. Chart blank when no eligible scenario; true zero contribution valid. Negative discount indicates price above list.','Hypothetical comparison in one currency, not a demand forecast, accounting statement, advertising claim or actual sale. Do not sum alternatives. Contribution excludes omitted costs.'])
def wholesale():
    groups=['Tier A','Tier B','Tier C','Tier D']
    rows=[('Demo tier A','Tier A',50,8,30,10,440,8.8,'Eligible'),('Demo tier B','Tier B',100,7.5,45,15,810,8.1,'Eligible'),('Demo tier C','Tier C',200,7,70,25,1495,7.475,'Eligible'),('Demo tier D','Tier D',300,6.8,125,50,2215,2215/300,'Eligible')]
    def expr(r):
      A,B,C,D,E,F=[f'{c}{r}' for c in 'ABCDEF']
      return ladder([(countid('A',A)+'>1','Held duplicate quote label'),(notx(choice(B,groups)),'Held tier label'),(countid('B',B)+'>1','Held duplicate tier'),(anyx(notx(num(C,1,10000000,True)),notx(num(D)),notx(num(E)),notx(num(F))),'Held invalid quote inputs')],'Eligible')
    k=[metric('Eligible compared tiers',f'=COUNT({rng("H")})',4,'i'),metric('Lowest eligible landed cost / unit',f'=IF(COUNT({rng("H")})=0,"",MIN({rng("H")}))',2215/300,'a'),metric('Smallest eligible total outlay',f'=IF(COUNT({rng("G")})=0,"",MIN({rng("G")}))',440,'a'),held('I')]
    return make('Wholesale Quantity-tier Landed Cost','wholesale-quantity-tier-landed-cost','Compare explicit complete tier alternatives in one currency, after entered freight and charges.', ['Quote/tier label','Tier','Units','Quote per unit','Freight total','Other charge total','Total landed cost','Landed cost per unit','Input review'],rows,{6:(calc('I',lambda r:f'C{r}*D{r}+E{r}+F{r}'),cached(6)),7:(calc('I',lambda r:f'G{r}/C{r}'),cached(7)),8:(gate(expr,'F'),cached(8))},{1:options(groups),2:{'validate':'integer','criteria':'between','minimum':1,'maximum':10000000},3:positive(),4:positive(),5:positive()},{2:'i',3:'a',4:'a',5:'a',6:'a',7:'a'},k,groups,['Eligible landed cost per unit'],lambda r,j:f'=IF(COUNTIFS({rng("B")},B{r},{rng("I")},"Eligible")=0,"",SUMIFS({rng("H")},{rng("B")},B{r},{rng("I")},"Eligible"))',lambda g,j:sum(x[7] for x in rows if x[1]==g),['One uniquely labeled alternative per declared tier, positive whole quantity, explicit nonnegative unit price/freight/charges (zero valid). Missing label holds known tier; not a silently cheaper or discarded alternative. Chart blank if no eligible tier, true zero valid.','Lowest unit cost and smallest total outlay may differ. One consistent currency, hypothetical comparison only, no purchase, financing decision or actual supplier verification.'])
if __name__=='__main__':
    records=[fn() for fn in (wholesale,returns,events,maintenance,volunteer,bundles,resource)]
    families=['wholesale-landed-cost-tier','returns-refunds','event-capacity','maintenance-interval','volunteer-coverage','bundle-pricing-scenarios','resource-capacity-forecast']
    for m,f in zip(records,families):m['workflow_family']=f
    (OUT/'manifest.json').write_text(json.dumps(records,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
