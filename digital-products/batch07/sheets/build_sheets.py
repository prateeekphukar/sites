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
def input_guard(expr,last_input,missing_id):
    """Ignore only wholly empty input rows; missing administrative IDs are reviewable data gaps."""
    return lambda r:f'=IF(COUNTA(A{r}:{last_input}{r})=0,"",IF({blank(f"A{r}")},{q(missing_id)},{expr(r)}))'
def status_calc(expr):
    """Derived calculation depends on its validated status, not raw administrative ID."""
    return lambda r:'='+expr(r)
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
            for word in ('OK','Met','Verified closed','Published','Approval recorded','Cleared evidence recorded','Grounding recorded','Decision evidence recorded','Readiness evidence recorded','Passed evidence recorded','Evidence ready for review','Enough entered hours','Evidence checklist ready','Scope match recorded for review','Completeness recorded for review'):
                tracker.conditional_format(START-1,j,END-1,j,{'type':'text','criteria':'containing','value':word,'format':good,'stop_if_true':True})
            for word in ('Review','Breach','Open','Overdue','Short','Held','Blocked','Escalate','Failed','Missing current evidence','Awaiting retest','Recorded date passed','Recorded date ≤7 days','Shortfall'):
                tracker.conditional_format(START-1,j,END-1,j,{'type':'text','criteria':'containing','value':word,'format':attention})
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
        dash.write('B3','Reporting as of',hint);dash.write_datetime('C3',datetime.combine(asof,datetime.min.time()),styles['d','input']);dash.data_validation('C3',dateval())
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
    chart.set_x_axis({'label_position':'low','num_font':{'color':ink}});chart.set_y_axis({'num_format':'0%' if chart_pct else '0.##','major_gridlines':{'visible':True,'line':{'color':'#D6E9E5'}},'num_font':{'color':ink}});chart.set_legend({'position':'bottom'} if len(series)>1 else {'none':True})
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
def warranty():
    asof=D(2027,1,31)
    rows=[
      ('WAR-DEMO-1','Kitchen','ITEM-1',D(2026,5,1),D(2027,5,1),D(2027,1,5),'ITEM-1','RCT-1','Demo display issue',None),
      ('WAR-DEMO-2','Electronics','ITEM-2',D(2026,6,1),D(2027,6,1),D(2027,1,6),'ITEM-9','RCT-2','Demo power issue',None),
      ('WAR-DEMO-3','Home','ITEM-3',D(2026,7,1),D(2027,7,1),D(2027,1,7),'ITEM-3','RCT-3','',None),
      ('WAR-DEMO-4','Kitchen','ITEM-4',D(2027,1,15),D(2027,12,1),D(2027,1,1),'ITEM-4','RCT-4','Demo knob issue',None),
      ('WAR-DEMO-5','Home','ITEM-5',D(2026,1,1),D(2027,1,20),D(2027,1,15),'ITEM-5','RCT-5','Demo fitting issue',None),
      ('WAR-DEMO-6','Electronics','ITEM-6',D(2026,6,1),None,D(2027,1,12),'ITEM-6','RCT-6','Demo intermittent issue',None),
      ('WAR-DEMO-7','Kitchen','ITEM-7',D(2027,2,1),D(2027,1,1),D(2027,1,10),'ITEM-7','RCT-7','Demo door issue',None)
    ]
    groups=['Kitchen','Electronics','Home','Other'];success='Evidence ready for review'
    def state(x):
        if any(v in ('',None) for v in x[1:9]):return 'Review missing evidence'
        if x[3]>x[4] or x[5]>asof:return 'Review invalid dates'
        if x[2]!=x[6]:return 'Review receipt item mismatch'
        if x[5]<x[3] or x[5]>x[4]:return 'Review issue outside supplied dates'
        if asof>x[4]:return 'Review supplied dates ended'
        return success
    def expr(r):
        B,C,E0,E1,F,G,H,I=[f'{c}{r}' for c in 'BCDEFGHI']
        return ladder([(neg(valid_date('Dashboard!$C$3')),'Review invalid reporting date'),(missing(B,C,E0,E1,F,G,H,I),'Review missing evidence'),
          (anyx(*(neg(valid_date(c)) for c in [E0,E1,F]),E0+'>'+E1,F+'>Dashboard!$C$3'),'Review invalid dates'),
          (neg(exact(C,G)),'Review receipt item mismatch'),(anyx(F+'<'+E0,F+'>'+E1),'Review issue outside supplied dates'),
          ('Dashboard!$C$3>'+E1,'Review supplied dates ended')],success)
    return make('Warranty Evidence Readiness','warranty-evidence-readiness','Prepare an evidence checklist against explicitly supplied period dates, item and receipt identifiers and a manually entered issue description.',
      ['Record alias','Item category','Item identifier alias','Supplied start date','Supplied end date','Issue observed date','Receipt item alias','Receipt reference alias','Issue description (synthetic)','Readiness outcome'],rows,
      {9:(input_guard(expr,"I","Review missing record alias"),state)},
      {1:options(groups),3:dateval(),4:dateval(),5:dateval()},{3:'d',4:'d',5:'d'},
      review_metrics('J',rows,state,success),groups,['Ready for human review','Held / review'],review_chart('B','J',success),lambda g,j:sum(x[1]==g and (state(x)==success)==(j==0) for x in rows),
      ['Enter only synthetic aliases or private local references: no receipt image, address, serial number or personal information in shared copies. Provide period dates from the supplied terms, observed issue date, matching item/receipt alias, receipt reference and issue description. Set the reporting date.','Exact item identifiers are case-sensitive; reversed dates, issue date outside supplied terms, ended supplied period and missing evidence are review flags. Readiness is only data consistency, not warranty coverage, a legal conclusion, eligibility, repair safety or a claim submission.'],asof,chart_title='Evidence-ready vs Review-required Item Records')
def pantry():
    asof=D(2027,1,31)
    rows=[
      ('PAN-DEMO-1','Pantry',2,'packs',D(2027,2,2),'Best-before',None,None),
      ('PAN-DEMO-2','Fridge',3,'pcs',D(2027,1,29),'Use-by',None,None),
      ('PAN-DEMO-3','Pantry',500,'g',None,'Best-before',None,None),
      ('PAN-DEMO-4','Freezer',-2,'packs',D(2027,2,4),'Other',None,None),
      ('PAN-DEMO-5','Fridge',2,'',D(2027,2,3),'Use-by',None,None),
      ('PAN-DEMO-6','Pantry',0,'L',D(2027,2,4),'Best-before',None,None),
      ('PAN-DEMO-7','Pantry',1,'pcs',D(2027,2,20),'Best-before',None,None)
    ]
    groups=['Pantry','Fridge','Freezer','Other'];units=['pcs','g','kg','ml','L','packs'];labeltypes=['Best-before','Use-by','Other']
    def state(x):
        if any(v in ('',None) for v in x[1:6]):return 'Review missing label or amount'
        if x[2]<0 or x[3] not in units or x[5] not in labeltypes:return 'Review invalid label or amount'
        if x[2]==0:return 'No stock recorded'
        delta=(x[4]-asof).days
        return 'Recorded date passed' if delta<0 else ('Recorded date ≤7 days' if delta<=7 else 'Later recorded date')
    def days(x):return (x[4]-asof).days if not state(x).startswith('Review') else ''
    def expr(r):
        B,C,E0,E,F=[f'{c}{r}' for c in 'BCDEF']
        return ladder([(neg(valid_date('Dashboard!$C$3')),'Review invalid reporting date'),(missing(B,C,E0,E,F),'Review missing label or amount'),
          (anyx(neg(valid_num(C)),neg(valid_choice(E0,units)),neg(valid_date(E)),neg(valid_choice(F,labeltypes))),'Review invalid label or amount'),
          (C+'=0','No stock recorded'),(E+'<Dashboard!$C$3','Recorded date passed'),(E+'-Dashboard!$C$3<=7','Recorded date ≤7 days')],'Later recorded date')
    return make('Pantry Use-first Label-date Review','pantry-use-first-label-date-review','Sort attention by recorded label dates and stock quantity; hold missing or invalid entries for verification rather than guessing.',
      ['Item alias','Location','Quantity','Unit','Recorded label date','Label date type','Days until recorded date','Date review outcome'],rows,
      {6:(status_calc(lambda r:f'IF(OR(H{r}="",LEFT(H{r},6)="Review"),"",E{r}-Dashboard!$C$3)'),days),7:(input_guard(expr,"F","Review missing item alias"),state)},
      {1:options(groups),2:positive(),3:options(units),4:dateval(),5:options(labeltypes)},{2:'n',4:'d',6:'i'},
      [metric('Recorded date passed (positive stock)',f'=COUNTIF({rng("H")},"Recorded date passed")',sum(state(x)=='Recorded date passed' for x in rows),'i'),metric('Recorded date today–7 days',f'=COUNTIF({rng("H")},"Recorded date ≤7 days")',sum(state(x)=='Recorded date ≤7 days' for x in rows),'i'),metric('Missing or invalid input rows',f'=COUNTIF({rng("H")},"Review*")',sum(state(x).startswith('Review') for x in rows),'i')],
      groups,['Date passed','Date ≤7 days','Missing or invalid'],lambda r,j:f'=COUNTIFS({rng("B")},B{r},{rng("H")},"{["Recorded date passed","Recorded date ≤7 days","Review*"][j]}")',lambda g,j:sum(x[1]==g and (state(x)==['Recorded date passed','Recorded date ≤7 days','Review'][j] if j<2 else state(x).startswith('Review')) for x in rows),
      ['Transcribe the date and label type exactly as recorded. Choose the correct quantity/unit; do not combine different units. Enter zero for truly absent stock. Set a manual review date.','The chart highlights records, not food safety. Label dates, storage conditions and handling differ; this workbook makes no edibility, use, donation or disposal advice and does not inspect products. Missing or invalid information needs source review.'],asof,chart_title='Label-date Attention and Data Gaps by Location')
def capacity():
    asof=D(2027,1,31)
    rows=[
      ('ASS-DEMO-1','Math',D(2027,2,5),6,D(2027,2,1),2,D(2027,2,3),4,None,None,None,None,None,None),
      ('ASS-DEMO-2','History',D(2027,2,3),8,D(2027,2,1),3,D(2027,2,2),2,None,None,None,None,None,None),
      ('ASS-DEMO-3','Science',D(2027,2,4),5,D(2027,2,4),4,None,None,None,None,None,None,None,None),
      ('ASS-DEMO-4','Writing',D(2027,2,5),2,D(2027,2,1),None,None,None,None,None,None,None,None,None),
      ('ASS-DEMO-5','Design',D(2027,2,6),4,D(2027,2,2),2,D(2027,2,2),3,None,None,None,None,None,None),
      ('ASS-DEMO-6','Math',D(2027,2,5),3,D(2027,2,1),0,None,None,None,None,None,None,None,None),
      ('ASS-DEMO-7','Writing',D(2027,1,31),2,D(2027,2,1),3,None,None,None,None,None,None,None,None),
      ('ASS-DEMO-8','Science',D(2027,2,5),5,D(2027,2,2),-1,None,None,None,None,None,None,None,None)
    ]
    groups=['Math','History','Science','Writing','Design','Other']
    def gate(x):
        if x[2] is None or x[3] is None:return 'Review missing deadline/effort'
        if x[2]<=asof:return 'Review dated deadline'
        slots=[(x[i],x[i+1]) for i in (4,6,8)]
        if any((d is None)!=(h is None) for d,h in slots):return 'Review incomplete slot'
        slots=[(d,h) for d,h in slots if d is not None]
        if not slots:return 'Review no explicit slots'
        if x[3]<0 or any(h<0 or h>24 for d,h in slots):return 'Review invalid slot or effort'
        if any(d<asof or d>=x[2] for d,h in slots):return 'Review slot outside deadline window'
        if len({d for d,h in slots})!=len(slots):return 'Review duplicate slot dates'
        return 'Input ready'
    def hours(x):return sum(x[i] for i in (5,7,9) if x[i] is not None) if gate(x)=='Input ready' else ''
    def gap(x):return max(0,x[3]-hours(x)) if gate(x)=='Input ready' else ''
    def state(x):return ('Shortfall' if gap(x)>0 else 'Enough entered hours') if gate(x)=='Input ready' else 'Held for review'
    def expr(r):
        C,D0=[f'{c}{r}' for c in 'CD'];pairs=[(f'{a}{r}',f'{b}{r}') for a,b in [('E','F'),('G','H'),('I','J')]]
        incomplete=[anyx(allx(blank(a),neg(blank(b))),allx(neg(blank(a)),blank(b))) for a,b in pairs]
        invalid=[allx(neg(blank(a)),anyx(neg(valid_date(a)),neg(valid_num(b,'0','24')))) for a,b in pairs]
        late=[allx(neg(blank(a)),anyx(a+'<Dashboard!$C$3',a+'>='+C)) for a,b in pairs]
        duplicate=[allx(neg(blank(pairs[i][0])),neg(blank(pairs[j][0])),pairs[i][0]+'='+pairs[j][0]) for i,j in [(0,1),(0,2),(1,2)]]
        return ladder([(neg(valid_date('Dashboard!$C$3')),'Review invalid reporting date'),(missing(C,D0),'Review missing deadline/effort'),(neg(valid_date(C)),'Review invalid deadline'),(C+'<=Dashboard!$C$3','Review dated deadline'),
          (anyx(*incomplete),'Review incomplete slot'),(allx(*(blank(a) for a,b in pairs)),'Review no explicit slots'),
          (anyx(neg(valid_num(D0)),*invalid),'Review invalid slot or effort'),(anyx(*late),'Review slot outside deadline window'),(anyx(*duplicate),'Review duplicate slot dates')],'Input ready')
    return make('Assignment Deadline Capacity Check','assignment-deadline-capacity-check','Compare estimated assignment effort remaining with up to three explicit available daily slots before the supplied calendar-date deadline.',
      ['Assignment alias','Course','Due date','Remaining hours estimate','Available date 1','Available hours 1','Available date 2','Available hours 2','Available date 3','Available hours 3','Counted availability','Shortfall hours','Input gate','Capacity outcome'],rows,
      {10:(status_calc(lambda r:f'IF(M{r}="Input ready",SUM(F{r},H{r},J{r}),"")'),hours),
       11:(status_calc(lambda r:f'IF(M{r}="Input ready",MAX(0,D{r}-K{r}),"")'),gap),12:(input_guard(expr,"J","Review missing assignment alias"),gate),
       13:(status_calc(lambda r:f'IF(M{r}="","",IF(M{r}<>"Input ready","Held for review",IF(L{r}>0,"Shortfall","Enough entered hours")))'),state)},
      {1:options(groups),2:dateval(),3:positive(),4:dateval(),5:positive(24),6:dateval(),7:positive(24),8:dateval(),9:positive(24)},{2:'d',3:'n',4:'d',5:'n',6:'d',7:'n',8:'d',9:'n',10:'n',11:'n'},
      [metric('Assignment checks recorded',f'=COUNTIF({rng("N")},"?*")',len(rows),'i'),metric('Explicit-hour shortfalls',f'=COUNTIF({rng("N")},"Shortfall")',sum(state(x)=='Shortfall' for x in rows),'i'),metric('Held input checks',f'=COUNTIF({rng("N")},"Held for review")',sum(state(x)=='Held for review' for x in rows),'i')],
      groups,['Enough entered hours','Shortfall','Held input'],lambda r,j:f'=COUNTIFS({rng("B")},B{r},{rng("N")},"{["Enough entered hours","Shortfall","Held for review"][j]}")',lambda g,j:sum(x[1]==g and state(x)==['Enough entered hours','Shortfall','Held for review'][j] for x in rows),
      ['Enter remaining effort estimate and up to three separate daily slots; aggregate each available day once. Both date and hours must be supplied together; zero hours is explicit. Only dates from the reporting date through the day before the supplied due date count. Same-day deadlines and same-deadline slots are deliberately excluded.','This date-level scenario does not check actual timetable conflicts or multiple assignments sharing the same time. Allocate non-overlapping hours first; held inputs do not become capacity or shortfalls until checked. No homework, grade or completion guarantee.'],asof,chart_title='Assignment Readiness by Explicit Capacity')
def submission():
    rows=[
      ('SUB-DEMO-1','Math','v2','v2','RUB-1','Yes',2,2,'Yes','ATT-1','Yes','v2','RCT-1',None),
      ('SUB-DEMO-2','Science','v3','v2','RUB-2','Yes',1,1,'Yes','ATT-2','Yes','v3','RCT-2',None),
      ('SUB-DEMO-3','Writing','v2','v2','','No',2,2,'Yes','ATT-3','Yes','v2','RCT-3',None),
      ('SUB-DEMO-4','Math','v1','v1','RUB-4','Yes',3,2,'No','ATT-4','Yes','v1','RCT-4',None),
      ('SUB-DEMO-5','Science','v3','v3','RUB-5','Yes',0,0,'Yes','ATT-5','Yes','v2','RCT-5',None),
      ('SUB-DEMO-6','Design','v1','v1','RUB-6','Yes',1,1,'Yes','ATT-6','Yes','v1','',None)
    ]
    groups=['Math','Science','Writing','Design','Other'];success='Evidence checklist ready'
    def state(x):
        if not x[2] or not x[3] or x[2]!=x[3]:return 'Review artifact version'
        if not x[4] or x[5]!='Yes':return 'Review rubric evidence'
        if x[6]!=x[7] or x[8]!='Yes' or not x[9]:return 'Review required attachments'
        if x[10]!='Yes' or not x[12]:return 'Review submission receipt'
        if not x[11] or x[11]!=x[2]:return 'Review receipt version'
        return success
    def expr(r):
        B,C,D0,E,F,G,H,I,J,K,L,M=[f'{c}{r}' for c in 'BCDEFGHIJKLM']
        return ladder([(anyx(missing(B,C,D0),neg(exact(C,D0))),'Review artifact version'),
          (anyx(blank(E),neg(exact(F,q('Yes')))),'Review rubric evidence'),
          (anyx(neg(valid_num(G,'0','100000',True)),neg(valid_num(H,'0','100000',True)),G+'<>'+H,neg(exact(I,q('Yes'))),blank(J)),'Review required attachments'),
          (anyx(neg(exact(K,q('Yes'))),blank(M)),'Review submission receipt'),
          (anyx(blank(L),neg(exact(C,L))),'Review receipt version')],success)
    return make('Assignment Submission Evidence Check','assignment-submission-evidence-check','Review manually supplied evidence for the exact artifact version, rubric reference, required attachment list and version-specific receipt.',
      ['Assignment alias','Course','Target version','Checked artifact version','Rubric reference ID','Rubric reviewed?','Required attachment count','Observed required count','Exact required list verified?','Attachment list evidence alias','Receipt confirmed?','Receipt version','Receipt evidence alias','Submission evidence outcome'],rows,
      {13:(input_guard(expr,"M","Review missing assignment alias"),state)},
      {1:options(groups),5:options(['Yes','No']),6:integer(100000),7:integer(100000),8:options(['Yes','No']),10:options(['Yes','No'])},{6:'i',7:'i'},
      review_metrics('N',rows,state,success),groups,['Evidence checklist ready','Held / review'],review_chart('B','N',success),lambda g,j:sum(x[1]==g and (state(x)==success)==(j==0) for x in rows),
      ['Enter source aliases for the rubric and attachment manifest. Count only required attachments, and manually check the exact required list (including zero required). A count alone is not evidence of matching files. Record receipt reference and version only after verifying actual receipt.','Case-sensitive target, artifact and receipt versions must match; missing evidence holds readiness. This does not inspect attachments, submit homework, answer assignments, assess work or establish grades, deadlines met, or acceptance.'],chart_title='Submission Evidence Completeness by Course')
def usage():
    asof=D(2027,1,31)
    rows=[
      ('USE-DEMO-1','ASSET-1','v2','PERM-1','rev2','rev2','ASSET-1','v2',D(2027,1,1),D(2027,3,1),'Website','Website',D(2027,2,5),'No',None),
      ('USE-DEMO-2','ASSET-2','v1','PERM-2','rev3','rev2','ASSET-2','v1',D(2027,1,1),D(2027,3,1),'Email','Email',D(2027,2,5),'No',None),
      ('USE-DEMO-3','ASSET-3','v2','PERM-3','rev1','rev1','ASSET-3','v1',D(2027,1,1),D(2027,3,1),'Social','Social',D(2027,2,5),'No',None),
      ('USE-DEMO-4','ASSET-4','v1','PERM-4','rev1','rev1','ASSET-4','v1',D(2027,1,1),D(2027,2,1),'Website','Website',D(2027,2,5),'No',None),
      ('USE-DEMO-5','ASSET-5','v1','PERM-5','rev1','rev1','ASSET-5','v1',D(2027,1,1),D(2027,3,1),'Email','Social',D(2027,2,5),'No',None),
      ('USE-DEMO-6','ASSET-6','v1','','rev1','rev1','ASSET-6','v1',D(2027,1,1),D(2027,3,1),'Email','Email',D(2027,2,5),'No',None),
      ('USE-DEMO-7','ASSET-7','v1','PERM-7','rev1','rev1','ASSET-7','v1',D(2027,1,1),D(2027,3,1),'Print','Print',D(2027,2,5),'Yes',None)
    ]
    groups=['Website','Social','Email','Print','Other'];success='Scope match recorded for review'
    def state(x):
        if any(v in ('',None) for v in x[1:14]):return 'Review missing permission facts'
        if x[13]!='No':return 'Review permission conflict'
        if x[4]!=x[5]:return 'Review permission revision'
        if x[1]!=x[6] or x[2]!=x[7]:return 'Review asset ID/version'
        if x[8]>x[9] or x[12]<asof:return 'Review invalid dates'
        if x[12]<x[8] or x[12]>x[9]:return 'Review outside supplied dates'
        if x[10]!=x[11]:return 'Review channel mismatch'
        return success
    def expr(r):
        B,C,D0,E,F,G,H,I,J,K,L,M,N=[f'{c}{r}' for c in 'BCDEFGHIJKLMN']
        return ladder([(neg(valid_date('Dashboard!$C$3')),'Review invalid reporting date'),(missing(B,C,D0,E,F,G,H,I,J,K,L,M,N),'Review missing permission facts'),
          (neg(exact(N,q('No'))),'Review permission conflict'),
          (neg(exact(E,F)),'Review permission revision'),
          (anyx(neg(exact(B,G)),neg(exact(C,H))),'Review asset ID/version'),
          (anyx(neg(valid_date(I)),neg(valid_date(J)),neg(valid_date(M)),I+'>'+J,M+'<Dashboard!$C$3'),'Review invalid dates'),
          (anyx(M+'<'+I,M+'>'+J),'Review outside supplied dates'),
          (anyx(neg(valid_choice(K,groups)),neg(valid_choice(L,groups)),neg(exact(K,L))),'Review channel mismatch')],success)
    return make('Asset Usage Scope Review','asset-usage-scope-review','Compare manually supplied permission ID/revision, asset ID/version, date window and permitted channel against one planned use; flag missing facts or conflicts.',
      ['Usage record alias','Planned asset ID','Planned asset version','Supplied permission ID','Supplied permission revision','Planned permission revision','Permitted asset ID','Permitted asset version','Supplied start date','Supplied end date','Permitted channel','Planned channel','Planned use date','Conflicting evidence?','Scope review outcome'],rows,
      {14:(input_guard(expr,"N","Review missing usage record alias"),state)},
      {8:dateval(),9:dateval(),10:options(groups),11:options(groups),12:dateval(),13:options(['Yes','No'])},{8:'d',9:'d',12:'d'},
      review_metrics('O',rows,state,success,('Usage records reviewed','Matching supplied scope records','Held for review')),groups,['Scope match recorded','Held / review'],review_chart('L','O',success),lambda g,j:sum(x[11]==g and (state(x)==success)==(j==0) for x in rows),
      ['One planned asset use per row. Transcribe explicit supplied permission record ID/revision and permitted asset ID/version, dates and single named channel. Pin the planned permission revision and planned asset version. Exact ID and revision matching is case-sensitive. Planned dates must be on/after reporting date and within the supplied inclusive date range.','This verifies matching supplied facts, not the meaning, authenticity, validity or scope of a license/contract. Missing, conflicting, stale, out-of-window or different-channel evidence holds readiness. Human legal/rights review remains necessary; the workbook does not grant rights or publish assets.'],asof,chart_title='Matching Supplied Scope vs Held Uses by Planned Channel')
def attribution():
    rows=[
      ('ATTR-DEMO-1','Image','Creator A','SRC-1','CREDIT-1','format-v2','Creator A','SRC-1','CREDIT-1','format-v2','Yes','No',None),
      ('ATTR-DEMO-2','Video','','SRC-2','CREDIT-2','format-v1','Creator B','SRC-2','CREDIT-2','format-v1','Yes','No',None),
      ('ATTR-DEMO-3','Image','Creator C','SRC-3','CREDIT-3','format-v2','Creator C','SRC-9','CREDIT-3','format-v2','Yes','No',None),
      ('ATTR-DEMO-4','Audio','Creator D','SRC-4','CREDIT-4','format-v2','Creator D','SRC-4','CREDIT-4','format-v1','Yes','No',None),
      ('ATTR-DEMO-5','Graphic','Creator E','SRC-5','CREDIT-5','format-v1','Creator E','SRC-5','CREDIT-5','format-v1','Yes','Yes',None),
      ('ATTR-DEMO-6','Video','Creator F','SRC-6','CREDIT-6','format-v1','Creator F','SRC-6','CREDIT-6','format-v1','No','No',None),
      ('ATTR-DEMO-7','Audio','Creator G','SRC-7','CREDIT-7','format-v1','Creator G','SRC-7','','format-v1','Yes','No',None)
    ]
    groups=['Image','Video','Audio','Graphic','Other'];success='Completeness recorded for review'
    def state(x):
        if not all(v.strip() for v in x[1:6]):return 'Review missing supplied facts'
        if not all(v.strip() for v in x[6:10]):return 'Review missing credit fields'
        if x[11]!='No':return 'Review conflicting evidence'
        if x[2]!=x[6] or x[3]!=x[7] or x[4]!=x[8]:return 'Review credit mismatch'
        if x[5]!=x[9]:return 'Review credit format revision'
        if x[10]!='Yes':return 'Review credit format check'
        return success
    def expr(r):
        B,C,D0,E,F,G,H,I,J,K,L=[f'{c}{r}' for c in 'BCDEFGHIJKL']
        return ladder([(missing(B,C,D0,E,F),'Review missing supplied facts'),(missing(G,H,I,J),'Review missing credit fields'),
          (neg(exact(L,q('No'))),'Review conflicting evidence'),(anyx(neg(exact(C,G)),neg(exact(D0,H)),neg(exact(E,I))),'Review credit mismatch'),
          (neg(exact(F,J)),'Review credit format revision'),(neg(exact(K,q('Yes'))),'Review credit format check')],success)
    return make('Asset Attribution Completeness','asset-attribution-completeness','Compare manually supplied creator and source facts, credit instruction ID and format revision with the recorded credit details.',
      ['Asset alias','Media type','Supplied creator alias','Supplied source alias','Supplied credit rule ID','Supplied format revision','Recorded creator alias','Recorded source alias','Applied credit rule ID','Applied format revision','Format manually checked?','Conflicting evidence?','Completeness outcome'],rows,
      {12:(input_guard(expr,"L","Review missing asset alias"),state)},
      {1:options(groups),10:options(['Yes','No']),11:options(['Yes','No'])},{},
      review_metrics('M',rows,state,success,('Credit records reviewed','Completeness recorded','Held for review')),groups,['Completeness recorded','Held / review'],review_chart('B','M',success),lambda g,j:sum(x[1]==g and (state(x)==success)==(j==0) for x in rows),
      ['Use only supplied usable names or aliases, source reference, credit instruction ID and revision; do not invent a creator or licence. Match the internal applied credit/source/rule fields exactly and manually check the format against the actual credit text. Use aliases in shared/public copies.','Separate creator/source/rule mismatches, missing facts, stale format revision, conflict and unchecked format. Completeness records a human-checked checklist, not licence/authorship validation, permission or copyright/legal compliance. The workbook does not generate or publish credits.'],chart_title='Credit Completeness vs Held Records by Media Type')
if __name__=='__main__':
    records=[fn() for fn in (warranty,pantry,capacity,submission,usage,attribution)]
    families=['warranty-evidence-readiness','pantry-use-first-review','assignment-deadline-capacity-check','assignment-submission-evidence-check','asset-usage-scope-review','asset-attribution-completeness']
    refs=['https://www.etsy.com/listing/4584429761/appliance-warranty-tracker-spreadsheet','https://www.etsy.com/listing/4512435321/pantry-inventory-expiry-date-tracker','https://www.etsy.com/listing/4532012108/assignment-tracker-google-sheets-student','https://www.etsy.com/listing/4566845064/creator-usage-rights-tracker-excel-ugc']
    for m,f,ref in zip(records,families,[refs[0],refs[1],refs[2],refs[2],refs[3],refs[3]]):
        m['workflow_family']=f;m['demand_reference']=ref;m['dedup_note']='Treat matching workflows in other formats as a format variant, not another unique family.'
    (OUT/'manifest.json').write_text(json.dumps(records,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('Generated',len(records),'formula-bearing workbooks')
