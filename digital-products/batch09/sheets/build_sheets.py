#!/usr/bin/env python3
"""Six original household and shared-resource spreadsheet templates by Peedeefff; requires XlsxWriter."""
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
            for word in ('Arrival matched','Condition unchanged recorded','Assignment recorded','Within capacity at start','Return evidence complete','Usage matched within tolerance'):
                tracker.conditional_format(START-1,j,END-1,j,{'type':'text','criteria':'containing','value':word,'format':good,'stop_if_true':True})
            for word in ('Held','Review','Missing recorded','Unexpected arrival','Wrong destination','Condition change recorded','Over capacity at start','Usage discrepancy'):
                tracker.conditional_format(START-1,j,END-1,j,{'type':'text','criteria':'containing','value':word,'format':attention})
    dash=wb.add_worksheet('Dashboard');dash.hide_gridlines(2);dash.set_tab_color('#F3AC58')
    dash.set_column('A:A',4);dash.set_column('B:B',42);dash.set_column('C:E',19);dash.set_column('F:L',13);dash.set_row(1,44)
    dash.merge_range('B2:L2',title+'  |  Dashboard',title_style)
    if asof:
        dash.write('B3','Reporting as of',hint);dash.write_datetime('C3',datetime.combine(asof,datetime.min.time()),styles['d','input']);dash.data_validation('C3',dateval())
    else:dash.merge_range('B3:L3','Live snapshot based on all rows in Tracker',hint)
    if period:
        dash.set_row(2,32);dash.write('E3','Period start (UTC)',hint);dash.write_datetime('F3',datetime.combine(period[0],datetime.min.time()),styles['d','input']);dash.data_validation('F3',dateval());dash.write('G3','Period end (UTC)',hint);dash.write_datetime('H3',datetime.combine(period[1],datetime.min.time()),styles['d','input']);dash.data_validation('H3',dateval())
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
def move_arrival():
    rooms=['Kitchen','Living','Bedroom','Other']
    rows=[
       ('BOX-01','Kitchen','Dispatched','D-01','Arrived','Kitchen','AR-01','Arrival matched'),
       ('BOX-02','Living','Dispatched','D-02','Not located','','SEARCH-02','Missing recorded'),
       ('BOX-03','Bedroom','Dispatched','D-03','Arrived','Living','AR-03','Wrong destination'),
       ('BOX-04','','Not dispatched','','Arrived','Other','AR-04','Unexpected arrival'),
       ('BOX-D','Kitchen','Dispatched','D-05','Arrived','Kitchen','AR-05','Held duplicate box ID'),
       ('box-d','Kitchen','Dispatched','D-06','Arrived','Kitchen','AR-06','Held duplicate box ID'),
       ('BOX-07','Bedroom','Dispatched','D-07','Unknown','','','Held unknown arrival'),
       ('BOX-08','Living','Dispatched','','Arrived','Living','AR-08','Held dispatch evidence'),
       ('BOX-09','Kitchen','Dispatched','D-09','Arrived','Kitchen','','Held arrival evidence'),
       ('BOX-10','Other','Dispatched','D-10','Arrived','Other','AR-10','Arrival matched'),
    ]
    success='Arrival matched'
    def expr(r):
        A,B,C0,D0,E,F,G=[f'{c}{r}' for c in 'ABCDEFG']
        return ladder([(countid('A',A)+'>1','Held duplicate box ID'),
        (neg(valid_choice(C0,['Dispatched','Not dispatched'])),'Held unknown dispatch'),
        (anyx(allx(exact(C0,q('Dispatched')),anyx(blank(D0),neg(valid_choice(B,rooms)))),allx(exact(C0,q('Not dispatched')),neg(blank(D0)))),'Held dispatch evidence'),
        (neg(valid_choice(E,['Arrived','Not located'])),'Held unknown arrival'),
        (anyx(blank(G),allx(exact(E,q('Arrived')),neg(valid_choice(F,rooms))),allx(exact(E,q('Not located')),neg(blank(F)))),'Held arrival evidence'),
        (allx(exact(C0,q('Not dispatched')),exact(E,q('Not located'))),'Held neither event recorded'),
        (exact(C0,q('Not dispatched')),'Unexpected arrival'),
        (exact(E,q('Not located')),'Missing recorded'),
        (neg(exact(B,F)),'Wrong destination')],success)
    # Chart categories by audit result rather than excluding unexpected boxes without a planned room.
    groups=['Arrival matched','Missing recorded','Wrong destination','Unexpected arrival','Held']
    def chart(r,j):
        return f'=COUNTIF({rng("H")},IF(B{r}="Held","Held*",B{r}))'
    return make('Move Box Arrival Manifest Reconcile','move-box-arrival-manifest-reconcile','Match dispatch and observed arrival facts by a single box alias. Record exceptions rather than presuming packed means delivered.',
      ['Box ID alias','Expected room','Dispatch state','Dispatch evidence alias','Arrival state','Actual room','Arrival/search evidence alias','Audit outcome'],rows,
      {7:(review_guard(expr,'G'),cached(7))},{1:options(rooms),2:options(['Dispatched','Not dispatched','Unknown']),4:options(['Arrived','Not located','Unknown']),5:options(rooms)}, {},
      standard_metrics('H',rows,7,success)+[metric('Rows recorded missing',f'=COUNTIF({rng("H")},"Missing recorded")',1,'i'),metric('Rows wrong room or unexpected',f'=COUNTIF({rng("H")},"Wrong destination")+COUNTIF({rng("H")},"Unexpected arrival")',2,'i')],
      groups,['Recorded rows'],chart,lambda g,j:sum((x[7].startswith('Held') if g=='Held' else x[7]==g) for x in rows),
      ['Compile the union of dispatch and arrival IDs. One row per box; if two records use the same ID, enter separately to highlight ambiguity, then reconcile source records. Use consistent case-insensitive IDs.','Choose Not located only with recorded search evidence; use Unknown for unobserved boxes. Not dispatched plus observed arrival is unexpected; room values are fixed options. Absence of a row is not proof of absence. No moving service or liability decision.'],chart_title='Dispatch / Arrival Review Rows')
def condition():
    rooms=['Kitchen','Living','Bedroom','Other']
    states=['Intact','Marked','Damaged']
    rows=[
       ('ITEM-01','Kitchen',D(2027,2,1),'Intact','BE-1',D(2027,2,2),'Intact','AE-1','Condition unchanged recorded'),
       ('ITEM-02','Living',D(2027,2,1),'Intact','BE-2',D(2027,2,2),'Marked','AE-2','Condition change recorded'),
       ('ITEM-03','Bedroom',D(2027,2,1),'Marked','BE-3',None,'Unknown','','Held incomplete evidence'),
       ('ITEM-04','Living',D(2027,2,2),'Intact','BE-4',D(2027,2,1),'Damaged','AE-4','Held invalid dates'),
       ('ITEM-05','Other',D(2027,2,1),'Intact','SAME',D(2027,2,2),'Intact','SAME','Held reused evidence'),
       ('ITEM-D','Kitchen',D(2027,2,1),'Intact','BE-6',D(2027,2,2),'Intact','AE-6','Held duplicate item ID'),
       ('ITEM-D','Living',D(2027,2,1),'Marked','BE-7',D(2027,2,2),'Intact','AE-7','Held duplicate item ID'),
       ('ITEM-08','Bedroom',D(2027,2,1),'Intact','BE-8',D(2027,2,2),'Unknown','AE-8','Held unknown condition'),
       ('ITEM-09','Other',D(2027,2,1),'Damaged','BE-9',D(2027,2,2),'Damaged','AE-9','Condition unchanged recorded'),
       ('ITEM-10','Kitchen',D(2027,2,1),'Intact','BE-10',D(2027,2,2),'Intact','AE-11','Held reused evidence'),
       ('ITEM-11','Living',D(2027,2,1),'Intact','BE-11',D(2027,2,2),'Intact','AE-11','Held reused evidence')
    ]
    success='Condition unchanged recorded'
    def expr(r):
        A,B,C0,D0,E,F,G,H=[f'{c}{r}' for c in 'ABCDEFGH']
        return ladder([(countid('A',A)+'>1','Held duplicate item ID'),
         (anyx(missing(E,H,C0,F),neg(valid_choice(B,rooms))),'Held incomplete evidence'),
         (anyx(neg(valid_date(C0)),neg(valid_date(F)),F+'<'+C0),'Held invalid dates'),
         (anyx('('+refs_unique(E,['E','H'])+')>1','('+refs_unique(H,['E','H'])+')>1'),'Held reused evidence'),
         (anyx(neg(valid_choice(D0,states)),neg(valid_choice(G,states))),'Held unknown condition'),
         (neg(exact(D0,G)),'Condition change recorded')],success)
    paired=sum(x[8] in (success,'Condition change recorded') for x in rows)
    return make('Move Item Condition Evidence Pair','move-item-condition-evidence-pair','Link distinct dated before/after item records; highlight changed condition, incomplete pairs and reused evidence aliases.',
      ['Item alias','Room','Before date','Before condition','Before evidence alias','After date','After condition','After evidence alias','Review outcome'],rows,{8:(review_guard(expr,'H'),cached(8))},
      {1:options(rooms),2:dateval(),3:options(states+['Unknown']),5:dateval(),6:options(states+['Unknown'])},{2:'d',5:'d'},
      [metric('Complete recorded pairs',f'=COUNTIF({rng("I")},"Condition * recorded")',paired,'i'),metric('Condition change recorded',f'=COUNTIF({rng("I")},"Condition change recorded")',1,'i'),metric('Held / incomplete pairs',f'=COUNTIF({rng("I")},"Held*")',8,'i'),metric('Complete-pair coverage',f'=IF({all_assessed("I")}=0,"",COUNTIF({rng("I")},"Condition * recorded")/{all_assessed("I")})',paired/len(rows),'p')],
      rooms,['Unchanged','Changed','Held'],lambda r,j:f'=COUNTIFS({rng("B")},B{r},{rng("I")},"{[success,"Condition change recorded","Held*"][j]}")',lambda g,j:sum(x[1]==g and (x[8].startswith('Held') if j==2 else x[8]==[success,'Condition change recorded'][j]) for x in rows),
      ['Use one row per item and separate, unique evidence references for before and after, even if the photo itself is in a private folder. Use local aliases, not public links. Same-day pairs are permitted, enter only known chronological order; if sequence is unknown, hold manually.','Intact/Marked/Damaged describe observed condition only; no automated inference of causation, insurer claim, valuation or responsibility. Changed records can be improvement or worsening. Unknown and duplicated/reused evidence held.'],chart_title='Condition Evidence by Room')
def essentials():
    groups=['Kitchen','Bath','Living','Other']
    rows=[
       ('C-01','K-SET','Kitchen','Shared','HOUSE-A',2,2,'Committed','REF-01','Assignment recorded'),
       ('C-02','B-TOWELS','Bath','Shared','HOUSE-B',2,2,'Committed','REF-02','Held overlapping commitment'),
       ('C-03','B-TOWELS','Bath','Shared','HOUSE-C',2,2,'Committed','REF-03','Held overlapping commitment'),
       ('C-04','L-LAMP','Living','Shared','',1,0,'Unassigned','','Held missing owner'),
       ('C-05','K-MUG','Kitchen','Personal','HOUSE-A',2,2,'Committed','REF-05','Personal only'),
       ('C-06','K-MUG','Kitchen','Personal','HOUSE-B',2,2,'Committed','REF-06','Personal only'),
       ('C-07','L-RUG','Living','Shared','HOUSE-A',1,2,'Committed','REF-07','Held quantity mismatch'),
       ('C-08','O-TOOLS','Other','Shared','HOUSE-A',2,2,'Committed','REF-08','Held conflicting shared facts'),
       ('C-09','O-TOOLS','Other','Shared','HOUSE-B',3,3,'Committed','REF-09','Held conflicting shared facts'),
       ('C-D','Kitchen-X','Kitchen','Shared','HOUSE-A',1,1,'Committed','REF-10','Held duplicate commitment ID'),
       ('c-d','Bath-X','Bath','Shared','HOUSE-A',1,1,'Committed','REF-11','Held duplicate commitment ID'),
       ('C-12','O-BAG','Other','Shared','HOUSE-B',1,1,'Cancelled','REF-12','Excluded cancelled'),
       ('C-13','O-CLEAN','Other','Shared','HOUSE-B',1,1,'Committed','','Held missing commitment evidence'),
    ]
    success='Assignment recorded'
    def expr(r):
        A,B,C0,D0,E,F,G,H,I=[f'{c}{r}' for c in 'ABCDEFGHI']
        shared=f'COUNTIFS({rng("B")},{crit(B)},{rng("D")},"Shared",{rng("H")},"<>Cancelled")'
        consistent=f'COUNTIFS({rng("B")},{crit(B)},{rng("D")},"Shared",{rng("H")},"<>Cancelled",{rng("C")},{crit(C0)},{rng("F")},{F})'
        return ladder([(countid('A',A)+'>1','Held duplicate commitment ID'),
          (anyx(blank(B),neg(valid_choice(C0,groups)),neg(valid_choice(D0,['Shared','Personal']))),'Held missing item/scope/category'),
          (neg(valid_choice(H,['Committed','Unassigned','Cancelled'])),'Held unknown commitment'),
          (exact(H,q('Cancelled')),'Excluded cancelled'),
          (anyx(blank(E),exact(H,q('Unassigned'))),'Held missing owner'),
          (anyx(neg(valid_num(F,'1','10000',True)),neg(valid_num(G,'1','10000',True))),'Held invalid quantities'),
          (blank(I),'Held missing commitment evidence'),
          (exact(D0,q('Personal')),'Personal only'),
          (shared+'<>'+consistent,'Held conflicting shared facts'),
          (shared+'>1','Held overlapping commitment'),(F+'<>'+G,'Held quantity mismatch')],success)
    return make('Shared Home Essentials Assignment Conflict','shared-home-essentials-assignment-conflict','Flag conflicting household commitments by item alias before duplicates are bought. Keep personal items separate.',
      ['Commitment alias','Item key alias','Setup zone','Scope','Assigned owner alias','Required quantity','Committed quantity','Commitment state','Commitment evidence alias','Review outcome'],rows,
      {9:(review_guard(expr,'I'),cached(9))},{2:options(groups),3:options(['Shared','Personal']),5:integer(10000),6:integer(10000),7:options(['Committed','Unassigned','Cancelled'])},{5:'i',6:'i'},
      [metric('Shared matched assignments',f'=COUNTIF({rng("J")},"{success}")',1,'i'),metric('Held for review',f'=COUNTIF({rng("J")},"Held*")',9,'i'),metric('Personal only records',f'=COUNTIF({rng("J")},"Personal only")',2,'i'),metric('Cancelled records',f'=COUNTIF({rng("J")},"Excluded cancelled")',1,'i')],
      groups,['Matched shared','Held','Personal only'],lambda r,j:f'=COUNTIFS({rng("C")},B{r},{rng("J")},"{[success,"Held*","Personal only"][j]}")',lambda g,j:sum(x[2]==g and (x[9].startswith('Held') if j==1 else x[9]==[success,'','Personal only'][j]) for x in rows),
      ['Use same item key for shared essentials, case-insensitive. Each shared essential needs one current owner and exact committed quantity; splitting quantities across owners is deliberately held for review, not treated as a valid split. Record cancelled rows explicitly. Personal records do not conflict with shared commitments.','This is a planning review, not a purchase order. Clear duplicate or incomplete commitments using records before assigning new ones. No payment, order or message sent.'],chart_title='Shared Setup Assignment by Zone')
def gear_capacity():
    pools=['Camera','Tripod','Projector','Other','Audio']
    # One reporting interval per loan. Timestamps converted to integer minute serials
    # to avoid floating-point boundary errors (UTC date serial * 1440 + minute).
    rows=[
       ('L-01','Camera',5,3,D(2027,2,1),540,D(2027,2,1),720,'Confirmed','EV-01','Input ready',None,None,3,'Within capacity at start'),
       ('L-02','Camera',5,3,D(2027,2,1),600,D(2027,2,1),780,'Confirmed','EV-02','Input ready',None,None,6,'Over capacity at start'),
       ('L-03','Camera',5,2,D(2027,2,1),780,D(2027,2,1),840,'Confirmed','EV-03','Input ready',None,None,2,'Within capacity at start'),
       ('L-04','Tripod',3,1,D(2027,2,1),1380,D(2027,2,2),60,'Confirmed','EV-04','Input ready',None,None,1,'Within capacity at start'),
       ('L-05','Tripod',3,2,D(2027,2,2),0,D(2027,2,2),30,'Confirmed','EV-05','Input ready',None,None,3,'Within capacity at start'),
       ('L-06','Tripod',3,2,D(2027,2,2),60,D(2027,2,2),90,'Confirmed','EV-06','Input ready',None,None,2,'Within capacity at start'),
       ('L-07','Projector',2,1,D(2027,2,1),540,D(2027,2,1),660,'Confirmed','EV-07','Input ready',None,None,None,'Held pool input incomplete'),
       ('L-08','Projector',3,1,D(2027,2,1),600,D(2027,2,1),720,'Confirmed','EV-08','Input ready',None,None,None,'Held pool input incomplete'),
       ('L-D','Other',2,1,D(2027,2,1),540,D(2027,2,1),720,'Confirmed','EV-09','Held duplicate loan ID',None,None,None,'Held loan input'),
       ('l-d','Other',2,1,D(2027,2,1),600,D(2027,2,1),720,'Confirmed','EV-10','Held duplicate loan ID',None,None,None,'Held loan input'),
       ('L-11','Other',2,1,D(2027,2,1),540,D(2027,2,1),720,'Confirmed','EV-11','Input ready',None,None,None,'Held pool input incomplete'),
       ('L-12','Camera',5,3,D(2027,2,1),600,D(2027,2,1),720,'Cancelled','EV-12','Excluded cancelled',None,None,None,'Excluded cancelled'),
       ('L-13','Other',2,1,D(2027,2,1),720,D(2027,2,1),600,'Confirmed','EV-13','Held invalid interval','', '',None,'Held loan input'),
       ('L-14','Audio',0,1,D(2027,2,1),540,D(2027,2,1),720,'Confirmed','EV-14','Input ready',None,None,1,'Over capacity at start'),
    ]
    def serial(day,minute):return (day-D(1899,12,30)).days*1440+minute
    rows=[x[:11]+((serial(x[4],x[5]),serial(x[6],x[7])) if x[10]=='Input ready' else ('',''))+x[13:] for x in rows]
    def input_expr(r):
        A,B,C0,D0,E,F,G,H,I,J=[f'{c}{r}' for c in 'ABCDEFGHIJ']
        return ladder([(neg(valid_choice(B,pools)),'Held unknown pool'),
        (countid('A',A)+'>1','Held duplicate loan ID'),
        (neg(valid_choice(I,['Confirmed','Cancelled'])),'Held unknown loan state'),
        (blank(J),'Held missing loan evidence'),
        (exact(I,q('Cancelled')),'Excluded cancelled'),
        (anyx(neg(valid_num(C0,'0','10000',True)),neg(valid_num(D0,'1','10000',True))),'Held stock/units'),
        (anyx(neg(valid_date(E)),neg(valid_date(G)),neg(valid_num(F,'0','1439',True)),neg(valid_num(H,'0','1439',True))),'Held invalid interval'),
        (E+'*1440+'+F+'>='+G+'*1440+'+H,'Held invalid interval')],'Input ready')
    def group_ready(r):
        B,C0,K=[f'{c}{r}' for c in 'BCK']
        valid=f'COUNTIFS({rng("B")},{crit(B)},{rng("K")},"Input ready")'
        consistent=f'COUNTIFS({rng("B")},{crit(B)},{rng("K")},"Input ready",{rng("C")},{C0})'
        held=f'COUNTIFS({rng("B")},{crit(B)},{rng("K")},"Held*")'
        unknown=f'COUNTIF({rng("K")},"?*")-('+ '+'.join(f'COUNTIFS({rng("B")},"{p}",{rng("K")},"?*")' for p in pools)+')'
        # Unknown pool row may affect any pool, so all capacity results held.
        return allx(K+'="Input ready"',valid+'='+consistent,held+'=0',unknown+'=0')
    def load_expr(r):
        return xif(group_ready(r),f'SUMIFS({rng("D")},{rng("B")},{crit("B"+str(r))},{rng("K")},"Input ready",{rng("L")},"<="&L{r},{rng("M")},">"&L{r})','""')
    def outcome_expr(r):
        return ladder([(f'K{r}="Excluded cancelled"','Excluded cancelled'),(f'K{r}<>"Input ready"','Held loan input'),(neg(group_ready(r)),'Held pool input incomplete'),(f'N{r}>C{r}','Over capacity at start')],'Within capacity at start')
    # Each timestamp at a confirmed loan start is assessed; maximum across these
    # event times equals peak simultaneous confirmed units for the entire pool.
    # Chart compares peak of per-row results to stated stock, with blank held pools.
    def chart(r,j):
        # SUMPRODUCT is not needed here: a per-pool peak is max of valid start loads
        # by using MAXIFS and an explicit no-eligible guard. XlsxWriter prefixes it
        # for Excel; Google Sheets conversion behavior must be independently checked.
        assessed=f'COUNTIFS({rng("B")},B{r},{rng("O")},"Within capacity at start")+COUNTIFS({rng("B")},B{r},{rng("O")},"Over capacity at start")'
        return f'=IF(({assessed})=0,"",_xlfn.MAXIFS({rng(["N","C"][j])},{rng("B")},B{r},{rng("K")},"Input ready"))'
    def chart_cache(g,j):
        candidates=[x for x in rows if x[1]==g and isinstance(x[13],int)]
        return max(x[13 if j==0 else 2] for x in candidates) if candidates else ''
    return make('Shared Gear Loan Capacity Check','shared-gear-loan-capacity-check','Calculate confirmed simultaneous quantities at every eligible loan start against consistent usable stock. Half-open UTC intervals allow adjacent returns and starts.',
       ['Loan ID alias','Gear pool','Usable stock units','Loan quantity','Start UTC date','Start UTC minute','End UTC date','End UTC minute','Loan state','Recorded event alias','Input check','Absolute start minute','Absolute end minute','Concurrent units at start','Capacity outcome'],rows,
       {10:(review_guard(input_expr,'J'),cached(10)),11:(guard(lambda r:f'IF(K{r}="Input ready",E{r}*1440+F{r},"")'),cached(11)),
        12:(guard(lambda r:f'IF(K{r}="Input ready",G{r}*1440+H{r},"")'),cached(12)),13:(guard(load_expr),lambda x:'' if x[13] is None else x[13]),14:(checked_guard(outcome_expr,'K'),cached(14))},
       {1:options(pools),2:integer(10000),3:integer(10000),4:dateval(),5:integer(1439),6:dateval(),7:integer(1439),8:options(['Confirmed','Cancelled','Unknown'])},{2:'i',3:'i',4:'d',5:'i',6:'d',7:'i',11:'i',12:'i',13:'i'},
       [metric('Assessed loan-start rows',f'=COUNT({rng("N")})',7,'i'),metric('Over-capacity start rows',f'=COUNTIF({rng("O")},"Over capacity at start")',2,'i'),metric('Held / incomplete rows',f'=COUNTIF({rng("O")},"Held*")',6,'i'),metric('Over-capacity start fraction',f'=IF(COUNT({rng("N")})=0,"",COUNTIF({rng("O")},"Over capacity at start")/COUNT({rng("N")}))',2/7,'p')],
       pools,['Peak simultaneous','Usable stock'],chart,chart_cache,
       ['Use UTC dates and integer minutes 0–1439, not local times or Excel time fractions; midnight end is next day with minute 0. Include every relevant confirmed loan interval and record cancellations explicitly. Enter one repeatable usable-stock figure per pool, after excluding unavailable gear; pool categories are fixed.','Intervals are half-open: [start,end). Start-time concurrent load is the sum of quantities of all valid confirmed overlapping records in the same pool. Max across all start events = pool peak (chart). A green start row does not establish the entire loan is safe: later starts may exceed capacity.','An invalid row in a named pool or inconsistent stock holds all capacity outcomes for that pool; an unknown pool holds all results. Blank chart means no assessable capacity; not zero load. No reservation confirmation, pricing, equipment suitability or safety certification.'],chart_title='Peak Simultaneous Units vs Stock')
def return_clearance():
    groups=['Camera','Tripod','Projector','Other']
    rows=[
       ('LN-01','Camera','BODY',1,1,'Intact','RT-01','Ready recorded','INS-01','Return evidence complete'),
       ('LN-01','Camera','LENS',1,1,'Damaged','RT-02','Hold recorded','INS-02','Held returned condition'),
       ('LN-02','Tripod','LEGS',1,0,'Unknown','RT-03','Pending','','Held component count mismatch'),
       ('LN-03','Projector','CABLE',2,3,'Intact','RT-04','Ready recorded','INS-04','Held component count mismatch'),
       ('LN-04','Other','CASE',1,1,'Intact','RT-05','Pending','','Held inspection evidence'),
       ('LN-05','Camera','BODY',1,1,'Intact','RT-D','Ready recorded','INS-06','Held duplicate return evidence'),
       ('LN-06','Tripod','BODY',1,1,'Intact','RT-D','Ready recorded','INS-07','Held duplicate return evidence'),
       ('LN-D','Other','CASE',1,1,'Intact','RT-08','Ready recorded','INS-08','Held duplicate loan/component'),
       ('ln-d','Other','case',1,1,'Intact','RT-09','Ready recorded','INS-09','Held duplicate loan/component'),
       ('LN-10','Projector','REMOTE',1,1,'Intact','RT-10','Ready recorded','INS-10','Return evidence complete'),
       ('LN-11','Projector','CASE',1,1,'Intact','','Ready recorded','INS-11','Held missing return evidence'),
       ('LN-12','Other','BATTERY',1,1,'Intact','RT-12','Ready recorded','INS-D','Held duplicate inspection evidence'),
       ('LN-13','Other','BATTERY',1,1,'Intact','RT-13','Ready recorded','INS-D','Held duplicate inspection evidence'),
    ]
    success='Return evidence complete'
    def expr(r):
        A,B,C0,D0,E,F,G,H,I=[f'{c}{r}' for c in 'ABCDEFGHI']
        pair=f'COUNTIFS({rng("A")},{crit(A)},{rng("C")},{crit(C0)})'
        return ladder([(anyx(blank(C0),neg(valid_choice(B,groups))),'Held missing component/pool'),
          (pair+'>1','Held duplicate loan/component'),
          (anyx(neg(valid_num(D0,'1','10000',True)),neg(valid_num(E,'0','10000',True))),'Held invalid component quantities'),
          (blank(G),'Held missing return evidence'),
          (countid('G',G)+'>1','Held duplicate return evidence'),
          (D0+'<>'+E,'Held component count mismatch'),
          (neg(exact(F,q('Intact'))),'Held returned condition'),
          (anyx(neg(exact(H,q('Ready recorded'))),blank(I)),'Held inspection evidence'),
          (countid('I',I)+'>1','Held duplicate inspection evidence')],success)
    # Dashboard also tracks fully documented loans without falsely passing a
    # partial loan when a single component has complete evidence.
    def loan_formula(r):
        A=f'A{r}'
        eligible=f'COUNTIFS({rng("A")},{crit(A)},{rng("J")},"{success}")'
        allrows=countid('A',A)
        return f'IF({allrows}={eligible},"All entered components documented","Held loan review")'
    rows=[x+('All entered components documented' if all(y[9]==success for y in rows if y[0].casefold()==x[0].casefold()) else 'Held loan review',) for x in rows]
    return make('Gear Return Inspection Clearance','gear-return-inspection-clearance','Match component quantities with recorded return and inspection evidence, keeping damaged, incomplete and duplicate component records on hold.',
      ['Loan ID alias','Gear pool','Component key alias','Checked-out quantity','Returned quantity','Observed condition','Return line evidence alias','Inspection decision','Inspection evidence alias','Component evidence review','Loan evidence review'],rows,
      {9:(review_guard(expr,'I'),cached(9)),10:(checked_guard(loan_formula,'J'),cached(10))},{1:options(groups),3:integer(10000),4:integer(10000),5:options(['Intact','Damaged','Unknown']),7:options(['Ready recorded','Hold recorded','Pending','Unknown'])},{3:'i',4:'i'},
      [metric('Component lines reviewed','='+all_assessed('J'),13,'i'),metric('Complete component evidence',f'=COUNTIF({rng("J")},"{success}")',2,'i'),metric('Held component lines',f'=COUNTIF({rng("J")},"Held*")',11,'i'),metric('Rows in held loan groups',f'=COUNTIF({rng("K")},"Held loan review")',12,'i')],
      groups,['Complete evidence','Held'],status_chart('B','J',success),status_cache(rows,1,9,success),
      ['Make a line for every checked-out component from the authoritative manifest, including wholly missing components. Unique loan/component pairs and unique return line evidence aliases (not one shared receipt number; append a verified line key) required.','Complete component evidence requires matched count, Intact observed condition, explicit Ready recorded inspection and a distinct inspection line evidence alias (if one report covers multiple components, use a verified line key for each). Loan review requires all entered component lines complete; omitted lines cannot be detected. Verify manifest completeness and use qualified inspection where required. No automatic reuse, equipment safety certification, fee, charge or repair instruction.'],chart_title='Recorded Return Evidence by Gear Pool')
def utility():
    units=['kWh','m³','L','therm']
    rows=[
       ('U-01','METER-A','kWh',D(2027,2,1),D(2027,3,1),100,160,'Actual','Actual','R1','R2',D(2027,2,1),D(2027,3,1),'METER-A','kWh',59,2,'REPORT1',60,1,'Usage matched within tolerance'),
       ('U-02','METER-B','m³',D(2027,2,1),D(2027,3,1),11,16,'Actual','Actual','R3','R4',D(2027,2,1),D(2027,3,1),'METER-B','m³',3,0.5,'REPORT2',5,2,'Usage discrepancy'),
       ('U-03','METER-C','L',D(2027,2,1),D(2027,3,1),100,50,'Actual','Actual','R5','R6',D(2027,2,1),D(2027,3,1),'METER-C','L',50,1,'REPORT3','','','Held rollover/reset'),
       ('U-04','METER-D','kWh',D(2027,2,1),D(2027,3,1),100,120,'Estimated','Actual','R7','R8',D(2027,2,1),D(2027,3,1),'METER-D','kWh',20,1,'REPORT4','','','Held missing actual readings'),
       ('U-05','METER-E','kWh',D(2027,2,1),D(2027,3,1),100,120,'Actual','Actual','R9','R10',D(2027,2,2),D(2027,3,1),'METER-E','kWh',20,1,'REPORT5','','','Held reported interval mismatch'),
       ('U-06','METER-F','m³',D(2027,2,1),D(2027,3,1),100,120,'Actual','Actual','R11','R12',D(2027,2,1),D(2027,3,1),'METER-F','L',20,1,'REPORT6','','','Held reported meter/unit mismatch'),
       ('U-07','METER-DUP','kWh',D(2027,2,1),D(2027,3,1),100,120,'Actual','Actual','R13','R14',D(2027,2,1),D(2027,3,1),'METER-DUP','kWh',20,1,'REPORT7','','','Held duplicate interval'),
       ('U-08','METER-DUP','kWh',D(2027,2,1),D(2027,3,1),100,130,'Actual','Actual','R15','R16',D(2027,2,1),D(2027,3,1),'METER-DUP','kWh',30,1,'REPORT8','','','Held duplicate interval'),
       ('U-09','METER-G','L',D(2027,2,1),D(2027,3,1),20,20,'Actual','Actual','R17','R18',D(2027,2,1),D(2027,3,1),'METER-G','L',0,0,'REPORT9',0,0,'Usage matched within tolerance'),
       ('U-10','METER-H','therm',D(2027,2,1),D(2027,3,1),1,5,'Actual','Actual','R19','R19',D(2027,2,1),D(2027,3,1),'METER-H','therm',4,0,'REPORT10','','','Held repeated evidence'),
       ('U-11','METER-I','kWh',D(2027,2,1),D(2027,3,1),1,5,'Actual','Actual','R20','R21',D(2027,2,1),D(2027,3,1),'METER-I','kWh',None,0,'REPORT11','','','Held invalid numeric facts'),
       ('U-12','METER-J','kWh',D(2027,2,1),D(2027,3,1),2.3,2.6,'Actual','Actual','R22','R23',D(2027,2,1),D(2027,3,1),'METER-J','kWh',0.1,0.2,'REPORT12',0.3,0.2,'Usage matched within tolerance'),
       ('U-13','METER-A','kWh',D(2027,3,1),D(2027,4,1),160,190,'Actual','Actual','R2','R24',D(2027,3,1),D(2027,4,1),'METER-A','kWh',30,0,'REPORT13',30,0,'Usage matched within tolerance'),
       ('U-14','METER-X','L',D(2027,2,1),D(2027,3,1),20,30,'Actual','Actual','R25','R26',D(2027,2,1),D(2027,3,1),'METER-X','L',10,0,'REPORT14','','','Held conflicting reading evidence'),
       ('U-15','METER-X','L',D(2027,3,1),D(2027,4,1),31,40,'Actual','Actual','R26','R27',D(2027,3,1),D(2027,4,1),'METER-X','L',9,0,'REPORT15','','','Held conflicting reading evidence'),
    ]
    success='Usage matched within tolerance'
    def eligibility(r):
        A,B,C0,D0,E,F,G,H,I,J,K,L,M,N,O,P,Q,R=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOPQR']
        dup=f'COUNTIFS({rng("B")},{crit(B)},{rng("D")},{D0},{rng("E")},{E})'
        def evidence_conflict(ref,day,reading):
            totalrefs=refs_unique(ref,['J','K'])
            consistent=[]
            for sign,dt,rv,kind in [('J','D','F','H'),('K','E','G','I')]:
                consistent.append(f'COUNTIFS({rng(sign)},{crit(ref)},{rng("B")},{crit(B)},{rng("C")},{crit(C0)},{rng(dt)},{day},{rng(rv)},{reading},{rng(kind)},"Actual")')
            return '('+totalrefs+')<>('+'+'.join(consistent)+')'
        return [
          (countid('A',A)+'>1','Held duplicate review ID'),
          (anyx(blank(B),neg(valid_choice(C0,units))),'Held missing meter/unit'),
          (anyx(neg(valid_date(D0)),neg(valid_date(E)),neg(valid_date(L)),neg(valid_date(M)),D0+'>='+E,L+'>='+M),'Held invalid dates'),
          (dup+'>1','Held duplicate interval'),
          (anyx(neg(exact(H,q('Actual'))),neg(exact(I,q('Actual'))),missing(J,K,R)),'Held missing actual readings'),
          (exact(J,K),'Held repeated evidence'),
          (anyx(neg(exact(B,N)),neg(exact(C0,O))),'Held reported meter/unit mismatch'),
          (anyx(D0+'<>'+L,E+'<>'+M),'Held reported interval mismatch'),
          (anyx(neg(valid_num(F)),neg(valid_num(G)),neg(valid_num(P)),neg(valid_num(Q))),'Held invalid numeric facts'),
          (G+'<'+F,'Held rollover/reset'),
          (anyx(evidence_conflict(J,D0,F),evidence_conflict(K,E,G)),'Held conflicting reading evidence'),
          (countid('R',R)+'>1','Held duplicate reported interval evidence'),
        ]
    def expr(r):
        return ladder(eligibility(r)+[(f'ROUND(ABS(G{r}-F{r}-P{r}),6)>ROUND(Q{r},6)','Usage discrepancy')],success)
    return make('Utility Meter Reading Discrepancy','utility-meter-reading-discrepancy','Compare known observed start/end readings to reported usage only for matching meter, unit and interval. Flag incomplete or conflicting records.',
      ['Review ID alias','Observed meter alias','Observed unit','Observed start date','Observed end date','Start reading','End reading','Start evidence type','End evidence type','Start evidence alias','End evidence alias','Reported start date','Reported end date','Reported meter alias','Reported unit','Reported usage','Allowed tolerance','Reported interval alias','Observed usage','Absolute discrepancy','Review outcome'],rows,
      {18:(guard(lambda r:f'IF(OR(U{r}="{success}",U{r}="Usage discrepancy"),ROUND(G{r}-F{r},6),"")'),cached(18)),
       19:(guard(lambda r:f'IF(ISNUMBER(S{r}),ROUND(ABS(S{r}-P{r}),6),"")'),cached(19)),20:(review_guard(expr,'R'),cached(20))},
      {2:options(units),3:dateval(),4:dateval(),5:positive(1e8),6:positive(1e8),7:options(['Actual','Estimated','Unknown']),8:options(['Actual','Estimated','Unknown']),11:dateval(),12:dateval(),14:options(units),15:positive(1e8),16:positive(1e8)},
      {3:'d',4:'d',5:'n',6:'n',11:'d',12:'d',15:'n',16:'n',18:'n',19:'n'},
      [metric('Assessable intervals',f'=COUNT({rng("S")})',5,'i'),metric('Usage discrepancy intervals',f'=COUNTIF({rng("U")},"Usage discrepancy")',1,'i'),metric('Held intervals',f'=COUNTIF({rng("U")},"Held*")',10,'i'),metric('Assessable discrepancy fraction',f'=IF(COUNT({rng("S")})=0,"",COUNTIF({rng("U")},"Usage discrepancy")/COUNT({rng("S")}))',1/5,'p')],
      units,['Within tolerance','Discrepancy','Held'],lambda r,j:f'=COUNTIFS({rng("C")},B{r},{rng("U")},"{[success,"Usage discrepancy","Held*"][j]}")',lambda g,j:sum(x[2]==g and (x[20].startswith('Held') if j==2 else x[20]==[success,'Usage discrepancy'][j]) for x in rows),
      ['Enter interval boundary dates (not reading times), observed meter alias and unit, independently recorded Actual readings and distinct evidence aliases per boundary. Adjacent intervals may reuse one exactly consistent reading alias (same meter, unit, date, reading and Actual type); otherwise hold. Enter reported interval dates, meter alias, unit, usage amount and an explicit tolerance in the same units. Report evidence aliases are line-specific. Differences and tolerance use six decimal places to avoid spreadsheet floating-point noise; only enter readings meaningful at this precision. One row per meter/interval, case-insensitive duplicate detection.','Reading decreases may reflect reset/rollover or incorrect input; do not infer usage. Zero actual usage is valid when observed start/end match. Do not add incompatible units or overlapping date ranges. Dashboard counts intervals, not total consumption. No bill amount, tariff, financial or legal conclusion.'],chart_title='Interval Evidence Outcomes by Unit')
if __name__=='__main__':
    results=[]
    refs=['https://www.etsy.com/listing/1718587608/moving-planner-google-sheets-home-moving','https://www.vertex42.com/ExcelTemplates/inventory-spreadsheet.html','https://ko-fi.com/s/fe15a74489','https://n8n.io/workflows/21972-track-equipment-loans-waitlists-and-late-returns-with-google-sheets-gmail-telegram-and-deepseek/','https://www.etsy.com/listing/4512507473/tool-checkout-tracker-excel-template','https://www.etsy.com/listing/4340646123/home-utility-usage-tracker-google-sheets']
    for fn,ref in zip((move_arrival,condition,essentials,gear_capacity,return_clearance,utility),refs):
        entry=fn()
        entry['workflow_family']=entry['slug']
        entry['demand_reference']=ref
        entry['dedup_note']='Matching workflows in other formats are format variants, not additional unique families.'
        results.append(entry)
    (OUT/'manifest.json').write_text(json.dumps(results,indent=2)+'\n')
