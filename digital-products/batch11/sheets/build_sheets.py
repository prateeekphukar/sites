#!/usr/bin/env python3
"""Six original garden, pet handoff and craft workshop spreadsheet templates by Peedeefff; requires XlsxWriter."""
from pathlib import Path
from datetime import date, datetime, timedelta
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
    kpi_fmt={k:wb.add_format({'font_name':'Aptos','font_size':16,'bold':True,'font_color':teal,'bg_color':'#E6F5F2','num_format':n,'valign':'vcenter','bottom':1,'bottom_color':'#D0E6E2'}) for k,n in {'t':'@','n':'0.00','i':'0','a':'#,##0.00;[Red]-#,##0.00','p':'0.0%','d':'yyyy-mm-dd','ts':'yyyy-mm-dd hh:mm'}.items()}
    text_style=wb.add_format({'font_size':12,'font_color':ink,'text_wrap':True,'valign':'vcenter'})
    styles={}
    for k,numfmt in {'t':'@','n':'0.00','i':'0','a':'#,##0.00;[Red]-#,##0.00','p':'0%','d':'yyyy-mm-dd','ts':'yyyy-mm-dd hh:mm'}.items():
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
            elif isinstance(row[j],datetime):
                tracker.write_datetime(r-1,j,row[j],styles[typ,'input'])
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
            for word in ('Observation recorded','Quantity matched','Done recorded','Requirement matched','Allocation sufficient','Component matched','Kit evidence complete'):
                tracker.conditional_format(START-1,j,END-1,j,{'type':'text','criteria':'containing','value':word,'format':good,'stop_if_true':True})
            for word in ('Held','Missing','Unexpected','Mismatch','Skipped','Shortage','Unmatched','Not observed'):
                tracker.conditional_format(START-1,j,END-1,j,{'type':'text','criteria':'containing','value':word,'format':attention})
    dash=wb.add_worksheet('Dashboard');dash.hide_gridlines(2);dash.set_tab_color('#F3AC58')
    dash.set_column('A:A',4);dash.set_column('B:B',42);dash.set_column('C:E',19);dash.set_column('F:L',13);dash.set_row(1,44)
    dash.merge_range('B2:L2',title+'  |  Dashboard',title_style)
    if asof:
        dash.write('B3','Cutoff (UTC)',hint);dash.write_datetime('C3',asof if isinstance(asof,datetime) else datetime.combine(asof,datetime.min.time()),styles['ts' if isinstance(asof,datetime) else 'd','input']);dash.set_column('C:C',23)
    else:dash.merge_range('B3:L3','Live snapshot based on all rows in Tracker',hint)
    if period:
        dash.set_row(2,32);dash.write('E3','Period start (UTC)',hint);dash.write_datetime('F3',datetime.combine(period[0],datetime.min.time()),styles['d','input']);dash.data_validation('F3',dateval());dash.write('G3','Period end (UTC)',hint);dash.write_datetime('H3',datetime.combine(period[1],datetime.min.time()),styles['d','input']);dash.data_validation('H3',dateval())
    dash.write_row('B5',['KEY METRIC','VALUE'],heading)
    for i,(label,formula,value,kind) in enumerate(metrics,5):
        dash.write(i,1,label,card);dash.write_formula(i,2,formula,kpi_fmt[kind],value);dash.set_row(i,36)
    gr=max(11,6+len(metrics));dash.write_row(gr-1,1,['BREAKDOWN',*series],heading)
    for i,g in enumerate(groups,gr):
        dash.write(i,1,g,styles['t','input'])
        for c in range(len(series)):
            dash.write_formula(i,c+2,gs(i+1,c),styles['p' if chart_pct else 'n','calc'],gv(g,c))
    chart=wb.add_chart({'type':'column'})
    for j in range(len(series)):
        opts={'name':['Dashboard',gr-1,j+2],'categories':['Dashboard',gr,1,gr+len(groups)-1,1],
            'values':['Dashboard',gr,j+2,gr+len(groups)-1,j+2],'fill':{'color':[teal,'#F3AC58','#617E93'][j]},'border':{'none':True}}
        if slug=='seedling-stage-quantity-reconcile':
            opts['values_data']=[None if gv(g,j)=='' else gv(g,j) for g in groups]
            chart.show_blanks_as('gap')
        chart.add_series(opts)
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
T=datetime
CUT=T(2027,1,15,12)
def tsvalid(c):return valid_num(c,'DATE(2000,1,1)','DATE(2101,1,1)-1/86400')
def tsopt():return {'validate':'decimal','criteria':'between','minimum':36526,'maximum':73415}
def group_count(fields):return 'COUNTIFS('+','.join(rng(col)+','+expr for col,expr in fields)+')'
def row_count(col,status):return f'COUNTIF({rng(col)},{q(status)})'
def kpis(col,rows,idx,good):
    n=sum(x[idx]==good for x in rows)
    return [metric('Rows reviewed','='+all_assessed(col),len(rows),'i'),metric('Recorded match','='+row_count(col,good),n,'i'),metric('Other review rows','='+all_assessed(col)+'-'+row_count(col,good),len(rows)-n,'i')]
def grouped(rows,gidx,sidx,groups,states,groupcol,statuscol):
    return (lambda r,j:f'=COUNTIFS({rng(groupcol)},B{r},{rng(statuscol)},{q(states[j])})',
            lambda g,j:sum(x[gidx]==g and (x[sidx].startswith(states[j][:-1]) if states[j].endswith('*') else x[sidx]==states[j]) for x in rows))
def seed():
    groups=['Herb','Flower','Vegetable','Other'];good='Observation recorded'
    d=D(2027,1,1);obs=D(2027,1,12);future=D(2027,1,20)
    # Batch ID, group, cultivar alias, sown date/count/evidence, observed date/count/evidence, rate, status.
    rows=[
      ('S1','Herb','CV-A',d,20,'SE1',obs,12,'OB1',.6,good),
      ('S2','Flower','CV-B',d,10,'SE2',obs,0,'OB2',0,good),
      ('S3','Vegetable','CV-C',d,8,'SE3',None,None,'','','Not observed'),
      ('S4','Herb','CV-D',d,10,'SE4',future,5,'OB4','','Future observation'),
      ('S5','Flower','CV-E',d,0,'SE5',obs,0,'OB5','','Held zero sown denominator'),
      ('S6','Vegetable','CV-F',d,4,'SE6',obs,5,'OB6','','Held emerged exceeds sown'),
      ('S7','Other','CV-G',d,None,'SE7',obs,2,'OB7','','Held unknown sown count'),
      ('S8','Other','CV-H',d,3,'SE8',obs,1,'OB8','','Held duplicate batch ID'),
      ('s8','Other','CV-H',d,3,'SE9',obs,1,'OB9','','Held duplicate batch ID'),
      ('S10','Vegetable','CV-I',d,5,'SE10',D(2026,12,31),1,'OB10','','Held chronology'),
      ('S11','Vegetable','CV-J',d,5,'SE11',obs,5,'OB11',1,good)]
    def expr(r):
      A,B,C,Ds,E,F,G,H,I=[f'{c}{r}' for c in 'ABCDEFGHI']
      return ladder([(countid('A',A)+'>1','Held duplicate batch ID'),(missing(C,Ds,F),'Held missing sow evidence'),(anyx(neg(valid_date(Ds)),neg(valid_date('Dashboard!$C$3'))),'Held chronology'),(Ds+'>Dashboard!$C$3','Held future sow date'),(neg(valid_num(E,'0','100000',True)),'Held unknown sown count'),
       (E+'=0','Held zero sown denominator'),(f'COUNTA(G{r}:I{r})=0','Not observed'),(missing(G,H,I),'Held incomplete observation'),(neg(valid_date(G)),'Held chronology'),(G+'<'+Ds,'Held chronology'),(countid('I',I)+'>1','Held repeated observation evidence'),(neg(valid_num(H,'0','100000',True)),'Held invalid emerged count'),(H+'>'+E,'Held emerged exceeds sown'),(G+'>Dashboard!$C$3','Future observation')],good)
    n=f'COUNTIF({rng("K")},"{good}")';s=f'SUMIF({rng("K")},"{good}",{rng("E")})';e=f'SUMIF({rng("K")},"{good}",{rng("H")})'
    k=[metric('Assessable batch rows','='+n,3,'i'),metric('Observed emerged (assessable)','='+e,17,'i'),metric('Sown (assessable only)','='+s,35,'i'),metric('Observed cohort emergence fraction',f'=IF({s}=0,"",{e}/{s})',17/35,'p'),metric('Held / not yet assessed rows','='+all_assessed('K')+'-'+n,8,'i'),metric('Future observation rows','='+row_count('K','Future observation'),1,'i')]
    def gs(r,j):
      a=f'SUMIFS({rng("H")},{rng("B")},B{r},{rng("K")},"{good}")';b=f'SUMIFS({rng("E")},{rng("B")},B{r},{rng("K")},"{good}")'
      return f'=IF({b}=0,"",{a}/{b})'
    def gv(g,j):
      matches=[x for x in rows if x[1]==g and x[10]==good]
      return sum(x[7] for x in matches)/sum(x[4] for x in matches) if matches else ''
    return make('Seed Batch Emergence Observation','seed-batch-emergence-observation','Compare one recorded cumulative emergence observation per batch at an explicit as-of cutoff, never treating absent observation as zero.', ['Batch ID alias','Crop group','Cultivar alias','Sown date','Recorded seed count','Sowing evidence alias','Observation date','Cumulative emerged count','Observation evidence alias','Observed fraction','Review outcome'],rows,{9:(guard(lambda r:f'IF(K{r}="{good}",H{r}/E{r},"")'),cached(9)),10:(review_guard(expr,'I'),cached(10))},{1:options(groups),3:dateval(),4:integer(100000),6:dateval(),7:integer(100000)},{3:'d',4:'i',6:'d',7:'i',9:'p'},k,groups,['Observed emergence fraction'],gs,gv,['Enter one batch row, one manually selected cumulative observation at/before cutoff, not every observation as separate duplicate rows. Keep actual historical records separately. Dates use UTC calendar dates, not recommended gardening dates. Enter zero only when explicitly observed; leave all observation fields blank for not yet observed.','Rates combine observed emerged and sown only within assessable sown-count rows; held, not observed or future rows are excluded. Chart group values blank if no eligible denominator. This is a record check, not germination viability, health, prediction or climate advice.'],asof=D(2027,1,15),chart_title='Observed Emergence Fraction by Crop Group',chart_pct=True)
def stages():
    groups=['Tray','Pot','Bed','Other'];good='Quantity matched'
    t1=T(2027,1,1,9);t2=T(2027,1,10,10);t3=T(2027,1,11,10)
    # row one complete transition per cohort; split/merge explicitly held.
    def rr(id,cohort,src,dst,prior,moved,loss,actual,transfer,*,lossref='',obs=t3,stage='Complete transfer',outcome='',expected=''):
      return (id,cohort,src,dst,t1,prior,'PR-'+id,transfer,moved,loss,lossref,'TR-'+id if transfer else '',stage,obs,actual,'SN-'+id if obs else '',expected,outcome)
    rows=[
      rr('T1','C1','Tray','Pot',15,13,2,13,t2,lossref='LOSS1',outcome=good,expected=13),
      rr('T2','C2','Pot','Bed',10,10,0,8,t2,outcome='Quantity mismatch',expected=10),
      rr('T3','C3','Tray','Pot',10,7,0,7,t2,stage='Split/merge',outcome='Held split or merge'),
      rr('T4','C4','Tray','Pot',8,7,1,7,t2,outcome='Held loss evidence'),
      rr('T5','C5','Tray','Bed',8,9,0,9,t2,outcome='Held quantity reconciliation'),
      rr('T6','C6','Pot','Bed',5,5,0,5,t2,obs=t1,outcome='Held chronology'),
      rr('T7','C7','Tray','Pot',5,5,0,5,t2,outcome='Held duplicate cohort'),
      rr('T8','C7','Pot','Bed',5,5,0,5,t2,outcome='Held duplicate cohort'),
      rr('T9','C9','Tray','Other',0,0,0,0,t2,outcome=good,expected=0),
      rr('T10','C10','Tray','Pot',8,8,0,None,t2,obs=None,outcome='Held incomplete snapshot')]
    def expr(r):
      A,B,C,Dd,E,F,G,H,I,J,K,L,M,N,O,P=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOP']
      return ladder([(countid('A',A)+'>1','Held duplicate transfer ID'),(missing(B,C,Dd,E,G,H,L),'Held incomplete transfer'),(countid('B',B)+'>1','Held duplicate cohort'),(neg(exact(M,q('Complete transfer'))),'Held split or merge'),(exact(C,Dd),'Held same stage'),(anyx(neg(tsvalid(E)),neg(tsvalid(H)),neg(tsvalid('Dashboard!$C$3')),E+'>='+H,H+'>Dashboard!$C$3'),'Held chronology'),(anyx(neg(valid_num(F,'0','100000',True)),neg(valid_num(I,'0','100000',True)),neg(valid_num(J,'0','100000',True))),'Held invalid transfer quantity'),(I+'+'+J+'<>'+F,'Held quantity reconciliation'),(allx(J+'>0',blank(K)),'Held loss evidence'),(missing(N,O,P),'Held incomplete snapshot'),(anyx(neg(tsvalid(N)),N+'<'+H,N+'>Dashboard!$C$3'),'Held chronology'),(neg(valid_num(O,'0','100000',True)),'Held invalid snapshot quantity'),(anyx(countid('P',P)+'>1',countid('G',G)+'>1',countid('L',L)+'>1',allx(J+'>0',countid('K',K)+'>1')),'Held duplicate movement evidence'),(I+'<>'+O,'Quantity mismatch')],good)
    k=[metric('Transfer rows reviewed','='+all_assessed('R'),10,'i'),metric('Matched transfer rows','='+row_count('R',good),2,'i'),metric('Quantity mismatch rows','='+row_count('R','Quantity mismatch'),1,'i'),metric('Held transfer rows','='+row_count('R','Held*'),7,'i')]
    def gs(r,j):
      comparable=f'COUNTIFS({rng("D")},B{r},{rng("R")},"{good}")+COUNTIFS({rng("D")},B{r},{rng("R")},"Quantity mismatch")'
      total=f'SUMIFS({rng(["Q","O"][j])},{rng("D")},B{r},{rng("R")},"{good}")+SUMIFS({rng(["Q","O"][j])},{rng("D")},B{r},{rng("R")},"Quantity mismatch")'
      return f'=IF(({comparable})=0,"",{total})'
    def gv(g,j):
      valid=[x for x in rows if x[3]==g and x[17] in (good,'Quantity mismatch')]
      return sum(x[[16,14][j]] for x in valid) if valid else '' 
    return make('Seedling Stage Quantity Reconcile','seedling-stage-quantity-reconcile','Reconcile a complete single-cohort transfer with a later actual destination snapshot. Held split/merge or missing evidence is not assumed zero.', ['Transfer ID alias','Cohort alias','From stage','To stage','Prior snapshot UTC','Prior quantity','Prior evidence alias','Transfer UTC','Moved quantity','Recorded loss qty','Loss evidence alias','Transfer evidence alias','Transfer scope','Actual next snapshot UTC','Actual destination quantity','Snapshot evidence alias','Expected destination qty','Review outcome'],rows,{16:(guard(lambda r:f'IF(OR(R{r}="{good}",R{r}="Quantity mismatch"),I{r},"")'),cached(16)),17:(review_guard(expr,'P'),cached(17))},{2:options(groups),3:options(groups),4:tsopt(),5:integer(100000),7:tsopt(),8:integer(100000),9:integer(100000),12:options(['Complete transfer','Split/merge','Unknown']),13:tsopt(),14:integer(100000)},{4:'ts',5:'i',7:'ts',8:'i',9:'i',13:'ts',14:'i',16:'i'},k,groups,['Expected quantity','Actual observed quantity'],gs,gv,['One complete transfer per unique cohort for this review cutoff. Prior quantity must equal moved quantity plus separately recorded loss; destination must be a new stage for this cohort (no pre-existing units). Split/merge or multiple movements require a separate complete ledger; never truncate or double-count them.','Input UTC timestamps, actual destination quantity observed no later than cutoff, do not infer from plan. Explicit zero is valid if known. Charts include matched/mismatch only, exclude held cases; a destination with no comparable rows is blank, while an explicitly recorded zero remains numeric zero. No transplant timing, plant condition, viability or horticultural recommendation.'],asof=CUT,chart_title='Stage Quantities (blank = no comparable rows)')
def routine():
    groups=['Setup','Tidying','Enrichment','Logging'];good='Done recorded'
    start=T(2027,1,15,9);end=T(2027,1,15,10);done=T(2027,1,15,9,30)
    rows=[
      ('O1','P-A','V-A','Setup','TASK1','AG1',start,end,'Done',done,'EV1',good),
      ('O2','P-A','V-A','Tidying','TASK2','AG2',start,end,'Skipped',done,'EV2','Skipped recorded'),
      ('O3','P-A','V-A','Logging','TASK3','AG3',start,end,'Unknown',None,'','Held unknown task evidence'),
      ('O4','P-B','V-B','Enrichment','TASK1','AG4',start,end,'Done',T(2027,1,15,10,1),'EV4','Held outside task window'),
      ('O5','P-B','V-B','Logging','TASK2','AG5',start,end,'Done',done,'EV5','Held duplicate occurrence'),
      ('O6','P-B','V-B','Logging','TASK2','AG5',start,end,'Skipped',done,'EV6','Held duplicate occurrence'),
      ('O7','P-C','V-C','Setup','TASK1','',start,end,'Done',done,'EV7','Held missing agreed evidence'),
      ('O8','P-C','V-C','Tidying','TASK2','AG8',start,end,'Done',done,'','Held missing recorded evidence'),
      ('O9','P-C','V-D','Logging','TASK1','AG9',T(2027,1,15,13),T(2027,1,15,14),'Unknown',None,'','Future task window'),
      ('O10','P-C','V-C','Enrichment','TASK3','AG10',start,end,'Done',end,'EV10',good),
      ('O11','P-D','V-E','Setup','TASK1','AG11',start,end,'Done',done,'EV11',good)]
    def expr(r):
      A,B,C,Dd,E,F,G,H,I,J,K=[f'{c}{r}' for c in 'ABCDEFGHIJK']
      dup=group_count([('B',crit(B)),('C',crit(C)),('E',crit(E)),('G',G),('H',H)])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,E,F),'Held missing agreed evidence'),(neg(valid_choice(Dd,groups)),'Held unsupported task class'),(anyx(neg(tsvalid(G)),neg(tsvalid(H)),G+'>='+H,neg(tsvalid('Dashboard!$C$3'))),'Held invalid task window'),(dup+'>1','Held duplicate occurrence'),(G+'>Dashboard!$C$3','Future task window'),(neg(valid_choice(I,['Done','Skipped'])),'Held unknown task evidence'),(missing(J,K),'Held missing recorded evidence'),(countid('K',K)+'>1','Held repeated recorded evidence'),(anyx(neg(tsvalid(J)),J+'<'+G,J+'>'+H,J+'>Dashboard!$C$3'),'Held outside task window'),(exact(I,q('Skipped')),'Skipped recorded')],good)
    n=row_count('L',good);skip=row_count('L','Skipped recorded')
    k=[metric('Task occurrence rows reviewed','='+all_assessed('L'),11,'i'),metric('Done recorded','='+n,3,'i'),metric('Skipped recorded','='+skip,1,'i'),metric('Held rows','='+row_count('L','Held*'),6,'i'),metric('Future task windows','='+row_count('L','Future task window'),1,'i'),metric('Recorded done fraction',f'=IF(({n}+{skip})=0,"",{n}/({n}+{skip}))',.75,'p')]
    gs,gv=grouped(rows,3,11,groups,[good,'Skipped recorded','Held*'],'D','L')
    return make('Pet Sitter Routine Task Evidence','pet-sitter-routine-task-evidence','Compare only explicit agreed nonmedical task occurrences against supplied record evidence. Visit attendance itself is not sufficient.', ['Occurrence ID alias','Pet alias','Visit alias','Neutral task group','Agreed task alias','Agreement evidence alias','Window start UTC','Window end UTC','Recorded state','Record UTC','Record evidence alias','Review outcome'],rows,{11:(review_guard(expr,'K'),cached(11))},{3:options(groups),6:tsopt(),7:tsopt(),8:options(['Done','Skipped','Unknown']),9:tsopt()},{6:'ts',7:'ts',9:'ts'},k,groups,['Done recorded','Skipped recorded','Held rows'],gs,gv,['One row per explicitly agreed nonmedical task occurrence (pet, visit, task alias, time window) and evidence alias. Examples are neutral owner-defined setup/tidying/enrichment/logging administration only; use no medical, medication, food/diet or health records. Distinct evidence alias per occurrence. UTC time windows include both endpoints for recorded evidence; unknown/missing/duplicate records held.','An occurrence recorded as done/skipped must be dated no later than cutoff and inside the agreed window. Future starts separate. Recorded-done fraction includes only assessable done/skipped rows, not a guarantee of completion or care quality. No actual contacts, schedules/access or pet health conclusions.'],asof=CUT,chart_title='Routine Evidence Review by Neutral Task Group')
def handoff():
    groups=['Bags','Scoop','Bowl','Towel'];units=['piece','pack'];good='Requirement matched'
    p1=D(2027,1,16);p2=D(2027,1,18);e=D(2027,1,15)
    # One row per required nonmedical item+pet period; location is abstract storage alias.
    rows=[
      ('H1','P-A','Bags','ITEM1',p1,p2,2,'pack','AG1',2,'pack','Confirmed','STORE-A',e,p2,'EV1',0,good),
      ('H2','P-A','Scoop','ITEM2',p1,p2,1,'piece','AG2',0,'piece','Confirmed','STORE-A',e,p2,'EV2',1,'Shortage recorded'),
      ('H3','P-A','Bowl','ITEM3',p1,p2,1,'piece','AG3',1,'pack','Confirmed','STORE-A',e,p2,'EV3','','Held unit mismatch'),
      ('H4','P-A','Towel','ITEM4',p1,p2,1,'piece','AG4',1,'piece','Unknown','STORE-B',e,p2,'EV4','','Held uncertain availability'),
      ('H5','P-B','Bags','ITEM1',p1,p2,2,'pack','AG5',2,'pack','Confirmed','STORE-C',e,p1,'EV5','','Held availability expires early'),
      ('H6','P-B','Scoop','ITEM2',p1,p2,1,'piece','AG6',1,'piece','Confirmed','STORE-C',e,p2,'EV6','','Held duplicate item-period'),
      ('H7','P-B','Scoop','ITEM2',p1,p2,1,'piece','AG6',1,'piece','Confirmed','STORE-C',e,p2,'EV7','','Held duplicate item-period'),
      ('H8','P-C','Towel','ITEM1',p1,p2,2,'piece','AG8',2,'piece','Confirmed','',e,p2,'EV8','','Held missing handoff evidence'),
      ('H9','P-C','Bowl','ITEM2',p1,p2,1,'piece','AG9',3,'piece','Confirmed','STORE-B',D(2027,1,16),p2,'EV9','','Held observation after cutoff'),
      ('H10','P-C','Bowl','ITEM3',p1,p2,1,'piece','AG10',None,'piece','Confirmed','STORE-B',e,p2,'EV10','','Held invalid quantity'),
      ('H11','P-D','Towel','ITEM1',p1,p2,1,'piece','AG11',2,'piece','Confirmed','STORE-B',e,p2,'EV11',0,good)]
    def expr(r):
      A,B,C,Dd,E,F,G,H,I,J,K,L,M,N,O,P=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOP']
      dup=group_count([('B',crit(B)),('D',crit(Dd)),('E',E),('F',F)])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,Dd,I),'Held missing requirement evidence'),(neg(valid_choice(C,groups)),'Held unsupported item class'),(anyx(neg(valid_date(E)),neg(valid_date(F)),E+'>='+F,neg(valid_date('Dashboard!$C$3'))),'Held period'),(dup+'>1','Held duplicate item-period'),(neg(exact(L,q('Confirmed'))),'Held uncertain availability'),(missing(M,N,O,P),'Held missing handoff evidence'),(countid('P',P)+'>1','Held duplicate handoff evidence'),(anyx(neg(valid_choice(H,units)),neg(valid_choice(K,units)),neg(exact(H,K))),'Held unit mismatch'),(anyx(neg(valid_num(G,'1','10000',True)),neg(valid_num(J,'0','10000',True))),'Held invalid quantity'),(anyx(neg(valid_date(N)),N+'>Dashboard!$C$3',N+'>E'),'Held observation after cutoff'),(anyx(neg(valid_date(O)),O+'<'+N,O+'<'+F),'Held availability expires early'),(J+'<'+G,'Shortage recorded')],good)
    k=kpis('R',rows,17,good)+[metric('Shortage rows','='+row_count('R','Shortage recorded'),1,'i'),metric('Held rows','='+row_count('R','Held*'),8,'i')]
    gs,gv=grouped(rows,2,17,groups,[good,'Shortage recorded','Held*'],'C','R')
    return make('Pet Sitter Supply Handoff Readiness','pet-sitter-supply-handoff-readiness','Compare explicitly required nonmedical supplies to confirmed stored quantities, matching units and dated handoff evidence for a care period.', ['Requirement ID alias','Pet alias','Item class','Item alias','Care period start UTC','Care period end UTC','Required quantity','Required unit','Agreed requirement evidence','Stored qty','Stored unit','Availability state','Storage alias (not address)','Observed date UTC','Confirmed available through','Handoff evidence alias','Recorded shortage same unit','Review outcome'],rows,{16:(guard(lambda r:f'IF(OR(R{r}="{good}",R{r}="Shortage recorded"),MAX(0,G{r}-J{r}),"")'),cached(16)),17:(review_guard(expr,'P'),cached(17))},{2:options(groups),4:dateval(),5:dateval(),6:integer(10000),7:options(units),9:integer(10000),10:options(units),11:options(['Confirmed','Unknown']),13:dateval(),14:dateval()},{4:'d',5:'d',6:'i',9:'i',13:'d',14:'d',16:'i'},k,groups,['Matched rows','Shortage rows','Held rows'],gs,gv,['Use one row per pet/item and exact date period. Nonmedical item categories limited to bags, scoop, washable bowl, towel. No food/medication, doses, diet, health or care safety. Record owner-provided requirement (not inferred), stored observed qty and same unit, storage alias (not actual address or access detail) and explicit confirmed availability through period end. If supply is shared across care periods/pets, reserve separately and reconcile before claiming coverage.','Cutoff uses UTC calendar date, availability must cover the end-exclusive period boundary, observation at/before cutoff and start. Zero stored qty is valid recorded shortage. Chart counts rows by item class, no unlike-unit totals; no ordering, buying or care adequacy conclusion.'],asof=D(2027,1,15),chart_title='Recorded Handoff Supply Review Rows by Item Class')
def allocation():
    groups=['Paper','Cards','Envelopes','Ribbon'];units=['sheet','piece','strip'];good='Allocation sufficient'
    # RowID session/project/group BOM expected/plan versions component pool unit(s)
    def rr(id,session,project,group,expected,version,comp,pool,unit,stockunit,seats,per,spare,stock,committed,ev,base='Input valid',demand='',pooldemand='',net='',outcome=''):
      return (id,session,project,group,expected,version,comp,pool,unit,stockunit,seats,per,spare,stock,committed,ev,base,demand,pooldemand,net,outcome)
    rows=[
      rr('A1','W1','PROJ1','Paper','B1','B1','C1','POOL1','sheet','sheet',6,2,2,30,3,'EV1',demand=14,pooldemand=26,net=27,outcome=good),
      rr('A2','W2','PROJ2','Paper','B2','B2','C1','POOL1','sheet','sheet',4,3,0,30,3,'EV1',demand=12,pooldemand=26,net=27,outcome=good),
      rr('A3','W1','PROJ1','Cards','B1','B1','C2','POOL2','piece','piece',6,2,1,13,1,'EV2',demand=13,pooldemand=13,net=12,outcome='Shortage recorded'),
      rr('A4','W1','PROJ1','Envelopes','B1','B0','C3','POOL3','piece','piece',6,1,0,10,0,'EV3',base='Held BOM version mismatch',outcome='Held pool or input'),
      rr('A5','W2','PROJ2','Ribbon','B2','B2','C2','POOL4','strip','piece',4,2,0,10,0,'EV4',base='Held unit mismatch',outcome='Held pool or input'),
      rr('A6','W3','PROJ3','Cards','B3','B3','C1','POOL5','piece','piece',2,2,0,10,1,'EV5',demand=4,pooldemand='',net='',outcome='Held pool or input'),
      rr('A7','W4','PROJ4','Cards','B4','B4','C1','POOL5','piece','piece',2,2,0,11,1,'EV5',demand=4,pooldemand='',net='',outcome='Held pool or input'),
      rr('A8','W5','PROJ5','Paper','B5','B5','C1','POOL6','sheet','sheet',5,1,0,10,0,'EV6',base='Held duplicate plan key',outcome='Held pool or input'),
      rr('A9','W5','PROJ5','Paper','B5','B5','C1','POOL6','sheet','sheet',5,1,0,10,0,'EV6',base='Held duplicate plan key',outcome='Held pool or input'),
      rr('A10','W6','PROJ6','Envelopes','B6','B6','C2','POOL7','piece','piece',0,1,1,1,0,'EV7',demand=1,pooldemand=1,net=1,outcome=good),
      rr('A11','W7','PROJ7','Ribbon','B7','B7','C1','POOL8','strip','strip',1,1,0,0,0,'EV8',demand=1,pooldemand=1,net=0,outcome='Shortage recorded')]
    def base(r):
      A,B,C,Dd,E,F,G,H,I,J,K,L,M,N,O,P=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOP']
      dup=group_count([('B',crit(B)),('C',crit(C)),('G',crit(G))])
      # seat_count and expected BOM consistency across session/project rows
      # fixture W1 mismatched plan version only held per row, shared pool unaffected.
      plan=group_count([('B',crit(B)),('C',crit(C))])
      validPlan=group_count([('B',crit(B)),('C',crit(C)),('E',crit(E)),('K',K)])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,E,F,G,H,P),'Held missing plan or stock evidence'),(dup+'>1','Held duplicate plan key'),(neg(exact(E,F)),'Held BOM version mismatch'),(anyx(neg(valid_choice(I,units)),neg(valid_choice(J,units)),neg(exact(I,J))),'Held unit mismatch'),(anyx(*[neg(valid_num(x,'0','100000',True)) for x in (K,L,M,N,O)]),'Held invalid quantity'),(O+'>'+N,'Held stock commitments exceed stock'),(plan+'<>'+validPlan,'Held inconsistent workshop plan')],'Input valid')
    def pool_ok(r):
      H,Dd,I,N,O,P=[f'{c}{r}' for c in 'H DINOP'.replace(' ','')]
      allpool=countid('H',H)
      same=group_count([('H',crit(H)),('I',crit(I)),('N',N),('O',O),('P',crit(P)),('D',crit(Dd)),('Q',q('Input valid'))])
      return allx(f'Q{r}="Input valid"',allpool+'='+same)
    k=[metric('Plan rows reviewed','='+all_assessed('U'),11,'i'),metric('Sufficient plan rows','='+row_count('U',good),3,'i'),metric('Shortage-plan rows','='+row_count('U','Shortage recorded'),2,'i'),metric('Held plan rows','='+row_count('U','Held*'),6,'i')]
    gs,gv=grouped(rows,3,20,groups,[good,'Shortage recorded','Held*'],'D','U')
    return make('Workshop Consumable Kit Allocation','workshop-consumable-kit-allocation','Aggregate required quantities against each manually recorded shared consumable pool net of existing reservations; no ordering action.', ['Plan row ID alias','Workshop session alias','Project alias','Material class','Expected BOM version','Selected BOM version','Component alias','Stock pool alias','Requirement unit','Stock unit','Confirmed participant seats','Per-kit qty','Spare qty','Observed pool qty','Prior committed qty','Pool evidence alias','Input review','Plan requirement qty','Total pool demand','Pool net available','Review outcome'],rows,{16:(review_guard(base,'P'),cached(16)),17:(guard(lambda r:f'IF(Q{r}="Input valid",K{r}*L{r}+M{r},"")'),cached(17)),18:(guard(lambda r:f'IF({pool_ok(r)},SUMIF({rng("H")},{crit(f"H{r}")},{rng("R")}),"")'),cached(18)),19:(guard(lambda r:f'IF({pool_ok(r)},N{r}-O{r},"")'),cached(19)),20:(checked_guard(lambda r:f'IF(OR(NOT(ISNUMBER(S{r})),NOT(ISNUMBER(T{r}))),"Held pool or input",IF(S{r}>T{r},"Shortage recorded","{good}"))',"Q"),cached(20))},{3:options(groups),8:options(units),9:options(units),10:integer(100000),11:integer(100000),12:integer(100000),13:integer(100000),14:integer(100000)},{10:'i',11:'i',12:'i',13:'i',14:'i',17:'i',18:'i',19:'i'},k,groups,['Sufficient plan rows','Shortage plan rows','Held rows'],gs,gv,['One row per confirmed workshop session/project/component. Use the authoritative BOM version and same confirmed seats across that project. Per-kit units plus explicit spare units only; for optional extras enter agreed quantity as spare. Only ordinary paper craft supply classes and exact units. Repeat SAME observed stock quantity, prior committed quantity, evidence alias and material/unit for every row using the same stock pool. Pool demand is summed once per row but displayed repeatedly; never add repeated pool totals across rows.','A pool is assessable only if ALL its rows have consistent known stock and valid plan evidence. Duplicate plan keys, mismatched BOM, inconsistent stock or unknown units held. Zero seats or available stock can be genuine. No purchases, costs, safety certification, hazardous materials/tools or claim of actual packing. Chart counts plan rows, not units across different materials.'],chart_title='Recorded Allocation Plan Outcomes by Material')
def completeness():
    groups=['Paper','Cards','Envelopes','Ribbon'];units=['sheet','piece','strip'];good='Component matched'
    # explicit known kit+component expected row, actual component record same version + qty/evidence.
    rows=[
      ('R1','KIT1','PROJ1','Paper','B1','C1','Required',2,'sheet','B1','C1',2,'sheet','EV1',good,'Kit evidence complete'),
      ('R2','KIT1','PROJ1','Cards','B1','C2','Required',1,'piece','B1','C2',1,'piece','EV2',good,'Kit evidence complete'),
      ('R3','KIT2','PROJ1','Paper','B1','C1','Required',2,'sheet','B1','C1',1,'sheet','EV3','Quantity mismatch','Held kit review'),
      ('R4','KIT2','PROJ1','Cards','B1','C2','Required',1,'piece','','',None,'','','Missing component record','Held kit review'),
      ('R5','KIT3','PROJ2','Ribbon','B2','C1','Required',1,'strip','B1','C1',1,'strip','EV5','Held BOM mismatch','Held kit review'),
      ('R6','KIT4','PROJ2','Ribbon','B2','C1','Required',1,'strip','B2','C1',1,'strip','EV6','Held duplicate kit component','Held kit review'),
      ('R7','KIT4','PROJ2','Ribbon','B2','C1','Required',1,'strip','B2','C1',1,'strip','EV7','Held duplicate kit component','Held kit review'),
      ('R8','KIT5','PROJ3','Paper','B3','C1','Unexpected',0,'sheet','B3','C1',1,'sheet','EV8','Unexpected component record','Held kit review'),
      ('R9','KIT6','PROJ4','Paper','B4','C1','Required',0,'sheet','B4','C1',0,'sheet','EV9','Held invalid required quantity','Held kit review'),
      ('R10','KIT7','PROJ5','Envelopes','B5','C1','Required',1,'piece','B5','C1',1,'sheet','EV10','Held unit mismatch','Held kit review'),
      ('R11','KIT8','PROJ6','Paper','B6','C1','Required',1,'sheet','B6','C1',1,'sheet','EV11','Held repeated pack evidence','Held kit review'),
      ('R12','KIT8','PROJ6','Cards','B6','C2','Required',1,'piece','B6','C2',1,'piece','EV11','Held repeated pack evidence','Held kit review')]
    def expr(r):
      A,B,C,Dd,E,F,G,H,I,J,K,L,M,N=[f'{c}{r}' for c in 'ABCDEFGHIJKLMN']
      dup=group_count([('B',crit(B)),('F',crit(F))])
      same=group_count([('B',crit(B)),('C',crit(C)),('E',crit(E))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,E,F),'Held incomplete kit manifest'),(dup+'>1','Held duplicate kit component'),(countid('B',B)+'<>'+same,'Held inconsistent kit BOM'),(neg(valid_choice(G,['Required','Unexpected'])),'Held component role'),(exact(G,q('Unexpected')),'Unexpected component record'),(neg(valid_num(H,'1','100000',True)),'Held invalid required quantity'),(f'COUNTA(J{r}:N{r})=0','Missing component record'),(missing(J,K,L,M,N),'Held incomplete packed record'),(countid('N',N)+'>1','Held repeated pack evidence'),(neg(exact(E,J)),'Held BOM mismatch'),(neg(exact(F,K)),'Held component mismatch'),(anyx(neg(valid_choice(I,units)),neg(valid_choice(M,units)),neg(exact(I,M))),'Held unit mismatch'),(neg(valid_num(L,'0','100000',True)),'Held invalid packed quantity'),(H+'<>'+L,'Quantity mismatch')],good)
    def kit(r):
      B=f'B{r}'
      n=countid('B',B); m=group_count([('B',crit(B)),('O',q(good))])
      return f'IF(AND({n}>0,{n}={m}),"Kit evidence complete","Held kit review")'
    # Count uniquely known kit IDs on first physical row. All its row status consistent.
    def first(r):return f'IF(LEN(TRIM(B{r}&""))=0,"",IF(COUNTIF($B$6:B{r},{crit(f"B{r}")})=1,1,0))'
    marks=[1,0,1,0,1,1,0,1,1,1,1,0];rows=[x+(mark,) for x,mark in zip(rows,marks)]
    n=f'SUM({rng("Q")})';c=f'COUNTIFS({rng("P")},"Kit evidence complete",{rng("Q")},1)'
    k=[metric('Known kit IDs','='+n,8,'i'),metric('Complete entered kit evidence','='+c,1,'i'),metric('Other known kit IDs','='+n+'-'+c,7,'i'),metric('Complete component rows','='+row_count('O',good),2,'i'),metric('Completeness fraction (known kits)',f'=IF({n}=0,"",{c}/{n})',1/8,'p')]
    gs=lambda r,j:f'=COUNTIFS({rng("D")},B{r},{rng("O")},"{good}")' if j==0 else f'=COUNTIFS({rng("D")},B{r},{rng("O")},"?*")-COUNTIFS({rng("D")},B{r},{rng("O")},"{good}")'
    gv=lambda g,j:sum(x[3]==g and (x[14]==good)==(j==0) for x in rows)
    return make('Workshop Kit Component Completeness','workshop-kit-component-completeness','Review recorded packed components against the known kit ID and authoritative required BOM version. A matching component alone never clears an incomplete kit.', ['Manifest row ID alias','Kit ID alias','Project alias','Material class','Expected BOM version','Expected component alias','Manifest role','Required qty','Expected unit','Recorded packed BOM version','Recorded component alias','Packed qty','Packed unit','Pack evidence alias','Component review','Whole kit review','Unique known kit marker'],rows,{14:(review_guard(expr,'N'),cached(14)),15:(checked_guard(kit,"O"),cached(15)),16:(checked_guard(first,"O"),cached(16))},{3:options(groups),6:options(['Required','Unexpected']),7:integer(100000),8:options(units),11:integer(100000),12:options(units)},{7:'i',11:'i',16:'i'},k,groups,['Matched component rows','Other review rows'],gs,gv,['Enter every required component per known kit from authoritative BOM, including missing packed records. Record unexpected packed components as their own entered rows marked Unexpected. One row per kit/component; exact required version, component alias, quantity and unit and unique packing evidence needed. Missing component records, invalid zero requirements, duplicate rows, conflicting versions and unexpected items hold the entire known kit.','Whole-kit evidence complete only when every entered manifest row matches, including at least one positive required component. Known kit counts use distinct IDs; chart counts component rows. A wholly omitted kit or component cannot be discovered, so first independently verify manifest completeness. Never claim actual packing, physical guarantee, safety certification, automated distribution, or buying.'],chart_title='Recorded Component Review Rows by Material')
if __name__=='__main__':
    refs=['https://www.etsy.com/listing/4340710536/seed-starting-germination-tracker-google','https://upkeeppapers.com/sheets/garden-and-growing/seed-starting-log/','https://www.etsy.com/listing/4586170088/pet-sitting-visit-report-handoff-kit','https://payhip.com/b/Ff9cw','https://www.etsy.com/listing/4596804827/holiday-craft-night-planner-christmas','https://www.etsy.com/listing/4596804827/holiday-craft-night-planner-christmas']
    results=[]
    for fn,ref in zip((seed,stages,routine,handoff,allocation,completeness),refs):
      entry=fn();entry.update(workflow_family=entry['slug'],demand_reference=ref,dedup_note='Matching workflows in other formats are format variants, not additional unique families.')
      results.append(entry)
    (OUT/'manifest.json').write_text(json.dumps(results,indent=2)+'\n')
