#!/usr/bin/env python3
"""Six original workout, travel and wardrobe evidence records spreadsheet templates by Peedeefff; requires XlsxWriter."""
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
            for word in ('Set evidenced','Total matched','Booking matched','Coverage matched','Available recorded','Wear count matched'):
                tracker.conditional_format(START-1,j,END-1,j,{'type':'text','criteria':'containing','value':word,'format':good,'stop_if_true':True})
            for word in ('Held','Missing','Mismatch','Overlap','Orphan','Below threshold','Deficit','Unexpected'):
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
            'values':['Dashboard',gr,j+2,gr+len(groups)-1,j+2],'fill':{'color':[teal,'#F3AC58','#617E93','#A078AC'][j]},'border':{'none':True}}
        opts['values_data']=[None if gv(g,j)=='' else gv(g,j) for g in groups]
        chart.show_blanks_as('gap')
        chart.add_series(opts)
    chart.set_title({'name':chart_title,'name_font':{'color':navy,'size':13}});
    chart.set_x_axis({'label_position':'low','num_font':{'color':ink}});chart.set_y_axis({'num_format':'0%' if chart_pct else '0.##','major_gridlines':{'visible':True,'line':{'color':'#D6E9E5'}},'num_font':{'color':ink},'min':0});chart.set_legend({'position':'bottom'} if len(series)>1 else {'none':True})
    chart.set_chartarea({'border':{'none':True},'fill':{'color':'#FFFFFF'}})
    chart.set_plotarea({'border':{'none':True},'fill':{'color':'#F3FAF8'}})
    chart.set_size({'width':565 if len(series)>3 else 600,'height':340});dash.insert_chart('G5' if len(series)>3 else 'F5',chart)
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
def positiveint(c,hi='100000000'):return valid_num(c,'1',str(hi),True)
def nonnegative(c,hi='100000000'):return valid_num(c,'0',str(hi),True)
def signed(c):return valid_num(c,'-100000000','100000000',True)
def held_count(c):return row_count(c,'Held*')
def sets():
    groups=['Category A','Category B','Category C','Category D'];good='Set evidenced';t=T(2027,1,10,12)
    rows=[
     ('R1','Session A','V1','EX1','Category A','SET1','Required','REQ1','Session A','V1','EX1','SET1','Performed',5,t,'EV1',good,1),
     ('R2','Session A','V1','EX1','Category A','SET2','Required','REQ2','Session A','V1','EX1','SET2','Performed',0,t,'EV2',good,1),
     ('R3','Session A','V1','EX1','Category A','SET3','Required','REQ3','Session A','V1','EX1','SET3','Skipped',0,t,'EV3','Skipped evidenced',1),
     ('R4','Session B','V1','EX2','Category B','SET1','Required','REQ4','','','','','Missing','',None,'','Held missing/unknown set',1),
     ('R5','Session B','V1','EX2','Category B','SET2','Required','REQ5','Session B','V0','EX2','SET2','Performed',8,t,'EV5','Held observed key/revision mismatch',1),
     ('R6','Session C','V1','EX3','Category C','SET1','Required','REQ6','Session C','V1','EX3','SET1','Performed',4,t,'EV6','Held duplicate expected set key',1),
     ('R7','Session C','V1','EX3','Category C','SET1','Required','REQ6','Session C','V1','EX3','SET1','Performed',3,t,'EV7','Held duplicate expected set key',0),
     ('R8','Session C','V1','EX3','Category C','SET2','Optional','REQ8','Session C','V1','EX3','SET2','Performed',1,t,'EV8',good,''),
     ('','Session B','V1','EX2','Category B','SET3','Required','REQ9','Session B','V1','EX2','SET3','Performed',1,t,'EV9','Held missing record ID',1),
     ('R10','Session C','V1','EX3','Category C','SET3','Required','REQ10','Session C','V1','EX3','SET3','Skipped',1,t,'EV10','Held contradictory skipped reps',1),
     ('R11','Session D','V1','EX4','Category D','SETX','Unexpected','REQ11','Session D','V1','EX4','SETX','Performed',1,t,'EV11','Held unexpected set',''),
     ('R12','Session D','V1','EX4','Category D','SETU','Unknown','REQ12','Session D','V1','EX4','SETU','Performed',1,t,'EV12','Held unclassified set role','')]
    def key(r):return [(x,crit(f'{x}{r}')) for x in 'BCDF']
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P=[f'{x}{r}' for x in 'ABCDEFGHIJKLMNOP']
      dup=group_count(key(r))
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,F,H),'Held missing expected set key'),(neg(valid_choice(G,['Required','Optional','Unexpected'])),'Held unclassified set role'),(dup+'>1','Held duplicate expected set key'),(neg(valid_choice(M,['Performed','Skipped'])),'Held missing/unknown set'),(missing(I,J,K,L,O,P),'Held missing observation evidence'),(anyx(neg(exact(B,I)),neg(exact(C,J)),neg(exact(D,K)),neg(exact(F,L))),'Held observed key/revision mismatch'),(neg(nonnegative(N,'100000')),'Held invalid/missing recorded reps'),(allx(exact(M,q('Skipped')),N+'<>0'),'Held contradictory skipped reps'),(anyx(neg(tsvalid(O)),neg(tsvalid('Dashboard!$C$3')),O+'>Dashboard!$C$3'),'Held observation timestamp'),(countid('P',P)+'>1','Held repeated set evidence'),(exact(G,q('Unexpected')),'Held unexpected set'),(exact(M,q('Skipped')),'Skipped evidenced')],good)
    def mark(r):
      z='COUNTIFS('+','.join(f'${c}$6:{c}{r},{crit(f"{c}{r}")}' for c in 'BCDF')+f',$G$6:G{r},"Required")'
      return f'IF(OR(G{r}<>"Required",{missing(*(f"{c}{r}" for c in "BCDF"))}),"",IF({z}=1,1,0))'
    n=f'SUM({rng("R")})';p=f'COUNTIFS({rng("R")},1,{rng("Q")},"{good}")';s=f'COUNTIFS({rng("R")},1,{rng("Q")},"Skipped evidenced")'
    k=[metric('Known distinct required set keys','='+n,8,'i'),metric('Required performed evidenced keys','='+p,2,'i'),metric('Required skipped evidenced keys','='+s,1,'i'),metric('Required keys without valid evidence','='+n+'-'+p+'-'+s,5,'i'),metric('Held review rows','='+held_count('Q'),8,'i'),metric('Held unclassified role rows','='+row_count('Q','Held unclassified set role'),1,'i')]
    def gs(r,j):
      den=f'SUMIF({rng("E")},B{r},{rng("R")})';p=f'COUNTIFS({rng("E")},B{r},{rng("R")},1,{rng("Q")},"{good}")';s=f'COUNTIFS({rng("E")},B{r},{rng("R")},1,{rng("Q")},"Skipped evidenced")'
      return '='+[p,s,den+'-'+p+'-'+s][j]
    gv=lambda g,j:[[2,0,0,0],[1,0,0,0],[0,3,2,0]][j][groups.index(g)]
    return make('Workout Planned Set Record Coverage','workout-planned-set-record-coverage','Compare explicitly inventoried synthetic session/revision/exercise/set keys with separate observed set-state and repetition evidence.', ['Row ID','Session alias','Routine revision','Exercise alias','Generic category','Expected set key','Inventory role','Inventory evidence','Observed session','Observed revision','Observed exercise','Observed set key','Observed set state','Recorded whole repetitions','Observation UTC','Observation evidence','Review outcome','Known required set marker'],rows,{16:(review_guard(expr,'P'),cached(16)),17:(checked_guard(mark,'Q'),cached(17))},{4:options(groups),6:options(['Required','Optional','Unexpected','Unknown']),12:options(['Performed','Skipped','Missing','Unknown']),13:integer(100000),14:tsopt()},{13:'i',14:'ts',17:'i'},k,groups,['Performed evidenced','Skipped evidenced','Other known required keys'],gs,gv,['One expected session/routine-revision/exercise/set key, Required/Optional/Unexpected role. Include every required set even absent observations. Observed exact key/revision and unique evidence, UTC timestamp by cutoff, explicit whole nonnegative recorded repetitions. Performed zero valid recorded fact; Skipped must explicitly record zero. Missing/Unknown not performed or skipped. Duplicate/competing keys and stale or unclassified held.','Required logical key remains denominator when administrative ID missing; optional/unexpected outside required coverage. Chart counts recorded evidence, not actual fitness, effort or completion. No bodyweight, real records, training routine/instructions, targets, medical/health/safety or personal data.'],asof=CUT,chart_title='Recorded Required Set Evidence by Category')
def booking():
    groups=['Transport','Lodging','Other','Untimed'];good='Booking matched';d=T(2027,1,10,12);obs=T(2027,1,11,12);x=T(2027,2,1,10);y=T(2027,2,1,12)
    # canonical seconds since declared epoch 2000-01-01 UTC. Explicit local timestamps+offset minute per endpoint.
    def sec(ts,offset):return '' if ts is None or offset=='' else round((ts-T(2000,1,1)).total_seconds()-60*offset)
    def r(id,trip,bk,typ,rev,ref,status,mode,st,so,en,eo,ots,oa,bt,br,brev,bref,bs,bmode,bst,bso,ben,beo,when,oe,state,marker=1):
      return (id,trip,bk,typ,rev,ref,status,mode,st,so,en,eo,d,oa,ots,bt,br,brev,bref,bs,bmode,bst,bso,ben,beo,when,oe,sec(st,so),sec(en,eo),sec(bst,bso),sec(ben,beo),state,marker)
    rows=[
     r('R1','Trip A','B1','Transport','V1','REF1','Confirmed','Timed',x,120,y,120,'Trip A','REQ1','B1','Transport','V1','REF1','Confirmed','Timed',T(2027,2,1,9),60,T(2027,2,1,11),60,obs,'EV1',good),
     r('R2','Trip A','B2','Lodging','V1','REF2','Confirmed','Timed',x,0,y,0,'Trip A','REQ2','B2','Lodging','V1','REF2','Confirmed','Timed',x,0,y,0,obs,'EV2',good),
     r('R3','Trip B','B1','Untimed','V1','REF3','Not booked','No times',None,'',None,'','Trip B','REQ3','B1','Untimed','V1','REF3','Not booked','No times',None,'',None,'',obs,'EV3',good),
     r('R4','Trip B','B2','Transport','V1','REF4','Canceled','Timed',x,0,y,0,'Trip B','REQ4','B2','Transport','V1','REF4','Confirmed','Timed',x,0,y,0,obs,'EV4','Held observed status/metadata mismatch'),
     r('R5','Trip C','B1','Transport','V2','REF5','Confirmed','Timed',x,0,y,0,'Trip C','REQ5','B1','Transport','V1','REF5','Confirmed','Timed',x,0,y,0,obs,'EV5','Held observed key/revision mismatch'),
     r('R6','Trip C','B2','Lodging','V1','REF6','Confirmed','Timed',x,0,y,0,'Trip C','REQ6','B2','Lodging','V1','REF6','Confirmed','Timed',x,30,y,0,obs,'EV6','Held normalized instant mismatch'),
     r('R7','Trip D','B1','Transport','V1','REF7','Confirmed','Timed',x,0,y,0,'Trip D','REQ7','B1','Transport','V1','REF7','Confirmed','Timed',x,0,y,0,T(2027,1,9,12),'EV7','Held stale/after-cutoff observation'),
     r('','Trip D','B2','Other','V1','REF8','Confirmed','Timed',x,0,y,0,'Trip D','REQ8','B2','Other','V1','REF8','Confirmed','Timed',x,0,y,0,obs,'EV8','Held missing record ID'),
     r('R9','Trip E','','Other','V1','REF9','Confirmed','Timed',x,0,y,0,'','REQ9','','','','','','',None,'',None,'',None,'','Held missing booking key',''),
     r('R10','Trip E','B2','Untimed','V1','REF10','Not booked','No times',None,'',None,'','Trip E','REQ10','B2','Untimed','V1','REF10','Not booked','No times',None,'',None,'',obs,'EV10','Held duplicate booking key'),
     r('R11','Trip E','B2','Untimed','V2','REF10','Not booked','No times',None,'',None,'','Trip E','REQ11','B2','Untimed','V2','REF10','Not booked','No times',None,'',None,'',obs,'EV11','Held duplicate booking key',0)]
    def canonical(r,mode,local,off):
      return f'=IF(AND({mode}{r}="Timed",{tsvalid(f"{local}{r}")},{valid_num(f"{off}{r}","-840","840",True)}),ROUND(({local}{r}-DATE(2000,1,1))*86400-{off}{r}*60,0),"")'
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,Tt,U,V,W,X,Y,Z=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ']
      AA=f'AA{r}';AB=f'AB{r}';AC=f'AC{r}';AD=f'AD{r}';AE=f'AE{r}'
      dup=group_count([('B',crit(B)),('C',crit(C))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,E,F,N),'Held missing booking key'),(dup+'>1','Held duplicate booking key'),(anyx(neg(valid_choice(D,groups)),neg(valid_choice(G,['Confirmed','Canceled','Not booked'])),neg(valid_choice(H,['Timed','No times']))),'Held invalid declared metadata'),(anyx(neg(tsvalid(M)),neg(tsvalid('Dashboard!$C$3')),M+'>Dashboard!$C$3'),'Held invalid declaration timestamp'),(missing(O,P,Q,R,S,Tt,U,Z,AA),'Held missing observation'),(anyx(neg(exact(B,O)),neg(exact(C,P)),neg(exact(D,Q)),neg(exact(E,R))),'Held observed key/revision mismatch'),(anyx(neg(exact(F,S)),neg(exact(G,Tt)),neg(exact(H,U))),'Held observed status/metadata mismatch'),(anyx(neg(tsvalid(Z)),Z+'<'+M,Z+'>Dashboard!$C$3'),'Held stale/after-cutoff observation'),(countid('AA',AA)+'>1','Held repeated booking evidence'),(allx(exact(H,q('No times')),anyx(f'COUNTA(I{r}:L{r})>0',f'COUNTA(V{r}:Y{r})>0')),'Held contradictory no-times metadata'),(allx(exact(H,q('Timed')),anyx(*[f'NOT(ISNUMBER({v}))' for v in (AB,AC,AD,AE)],AB+'>='+AC,AD+'>='+AE)),'Held invalid time/offset interval'),(allx(exact(H,q('Timed')),anyx(AB+'<>'+AD,AC+'<>'+AE)),'Held normalized instant mismatch')],good)
    def mark(r):
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$C$6:C{r},{crit(f"C{r}")})'
      return f'IF({missing(f"B{r}",f"C{r}")},"",IF({z}=1,1,0))'
    n=f'SUM({rng("AG")})';c=f'COUNTIFS({rng("AG")},1,{rng("AF")},"{good}")'
    k=[metric('Known distinct required booking keys','='+n,9,'i'),metric('Matched booking revision keys','='+c,3,'i'),metric('Unmatched known booking keys','='+n+'-'+c,6,'i'),metric('Held review rows','='+held_count('AF'),8,'i'),metric('Matched explicit not-booked rows',f'=COUNTIFS({rng("AF")},"{good}",{rng("G")},"Not booked")',1,'i')]
    def gs(r,j):
      den=f'SUMIF({rng("D")},B{r},{rng("AG")})';c=f'COUNTIFS({rng("D")},B{r},{rng("AG")},1,{rng("AF")},"{good}")'
      return '='+c if j==0 else '='+den+'-'+c
    gv=lambda g,j:[[1,1,0,1],[2,1,1,1]][j][groups.index(g)]
    # Transport unmatched R4,R5,R7 =3; known 4, matched1. Other R8=1, Untimed R3,R10 duplicate=2. totals 9.
    gv=lambda g,j:[[1,1,0,1],[3,1,1,1]][j][groups.index(g)]
    heads=['Row ID','Trip alias','Required booking key','Booking type','Expected revision','Expected reference alias','Expected status','Expected time mode','Expected start local','Expected start offset min','Expected end local','Expected end offset min','Declaration UTC','Declaration evidence','Observed trip','Observed booking key','Observed type','Observed revision','Observed reference alias','Observed status','Observed time mode','Observed start local','Observed start offset min','Observed end local','Observed end offset min','Observation UTC','Observation evidence','Expected start UTC seconds','Expected end UTC seconds','Observed start UTC seconds','Observed end UTC seconds','Review outcome','Known booking marker']
    offsetval={'validate':'integer','criteria':'between','minimum':-840,'maximum':840}
    return make('Travel Booking Revision Field Reconcile','travel-booking-revision-field-reconcile','Audit explicit synthetic declared booking revision/status and normalized service time instants against separately recorded latest observations.',heads,rows,{27:((lambda r:canonical(r,'H','I','J')),cached(27)),28:((lambda r:canonical(r,'H','K','L')),cached(28)),29:((lambda r:canonical(r,'U','V','W')),cached(29)),30:((lambda r:canonical(r,'U','X','Y')),cached(30)),31:(review_guard(expr,'AA'),cached(31)),32:(checked_guard(mark,'AF'),cached(32))},{3:options(groups),6:options(['Confirmed','Canceled','Not booked']),7:options(['Timed','No times']),8:tsopt(),9:offsetval,10:tsopt(),11:offsetval,12:tsopt(),16:options(groups),19:options(['Confirmed','Canceled','Not booked']),20:options(['Timed','No times']),21:tsopt(),22:offsetval,23:tsopt(),24:offsetval,25:tsopt()},{8:'ts',9:'i',10:'ts',11:'i',12:'ts',21:'ts',22:'i',23:'ts',24:'i',25:'ts',27:'i',28:'i',29:'i',30:'i',32:'i'},k,groups,['Matched booking keys','Other known booking keys'],gs,gv,['One required booking key per trip, current expected revision, type, reference alias and explicit status including Canceled/Not booked. Timed records require each local date-time and explicit signed UTC offset integer minutes (local = UTC + offset), no offset guessing. Canonical seconds = rounded seconds since 2000-01-01 00:00 UTC minus offset×60; expected and observed start/end must be same instants, strictly positive interval. No times records must have all time/offset fields blank. Reference alias is a synthetic evidence label even for Not booked.','Observed latest tuple/revision/status/time mode, independent evidence and UTC timestamp at/after declaration and by cutoff. Duplicate booking key across revisions held. Known logical booking key retained on missing admin ID. Canonical numeric metadata may remain calculable on a held row but only matched review is comparable. No live booking, passenger data, passports, addresses, link, time-zone inference, changes or travel feasibility/advice.'],asof=CUT,chart_title='Recorded Booking Revision Keys by Type')
def outfit():
    groups=['Clothing A','Clothing B','Accessory','Other'];good='Available recorded';d=D(2027,2,5)
    rows=[
     ('R1','Outfit A','V1',d,'ITEM1','INV1','Clothing A','Required','REQ1','Outfit A','V1','ITEM1','INV1',d,'Available','EV1',good,1),
     ('R2','Outfit A','V1',d,'ITEM2','INV2','Accessory','Required','REQ2','Outfit A','V1','ITEM2','INV2',d,'Laundry','EV2','Laundry recorded',1),
     ('R3','Outfit A','V1',d,'ITEM3','INV3','Clothing B','Required','REQ3','Outfit A','V1','ITEM3','INV3',d,'Repair','EV3','Repair recorded',1),
     ('R4','Outfit B','V1',d,'ITEM1','INV1','Clothing A','Required','REQ4','Outfit B','V1','ITEM1','INV1',D(2027,2,4),'Available','EV4','Held observation date mismatch',1),
     ('R5','Outfit B','V1',d,'ITEM4','INV4','Accessory','Required','REQ5','Outfit B','V1','ITEM4','INV0',d,'Available','EV5','Held observed key/revision mismatch',1),
     ('R6','Outfit C','V2',d,'ITEM5','INV5','Clothing B','Required','REQ6','Outfit C','V2','ITEM5','INV5',d,'Available','EV6','Held duplicate required item key',1),
     ('R7','Outfit C','V2',d,'ITEM5','INV5','Clothing B','Required','REQ6','Outfit C','V2','ITEM5','INV5',d,'Available','EV7','Held duplicate required item key',0),
     ('R8','Outfit C','V2',d,'ITEM6','INV6','Accessory','Optional','REQ8','Outfit C','V2','ITEM6','INV6',d,'Available','EV8',good,''),
     ('','Outfit B','V1',d,'ITEM7','INV7','Clothing A','Required','REQ9','Outfit B','V1','ITEM7','INV7',d,'Available','EV9','Held missing record ID',1),
     ('R10','Outfit D','V1',d,'ITEM8','INV8','Clothing B','Required','REQ10','Outfit D','V1','ITEM8','INV8',d,'Unavailable','EV10','Unavailable recorded',1),
     ('R11','Outfit D','V1',d,'ITEM9','INV9','Other','Unknown','REQ11','Outfit D','V1','ITEM9','INV9',d,'Available','EV11','Held unclassified role',''),
     ('R12','Outfit D','V1',d,'ITEM10','INV10','Other','Required','REQ12','Outfit D','V1','ITEM10','INV10',d,'Unknown','EV12','Held unknown availability',1)]
    def key(r):return [(x,crit(f'{x}{r}')) for x in 'BCE']+[('D',f'D{r}')]
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P=[f'{x}{r}' for x in 'ABCDEFGHIJKLMNOP']
      du=group_count(key(r))
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,E,F,I),'Held missing expected item key'),(neg(valid_choice(H,['Required','Optional'])),'Held unclassified role'),(neg(valid_date(D)),'Held invalid plan date'),(du+'>1','Held duplicate required item key'),(neg(valid_choice(O,['Available','Laundry','Repair','Unavailable'])),'Held unknown availability'),(missing(J,K,L,M,N,P),'Held missing availability evidence'),(anyx(neg(exact(B,J)),neg(exact(C,K)),neg(exact(E,L)),neg(exact(F,M))),'Held observed key/revision mismatch'),(anyx(neg(valid_date(N)),D+'<>'+N),'Held observation date mismatch'),(countid('P',P)+'>1','Held repeated availability evidence'),(exact(O,q('Laundry')),'Laundry recorded'),(exact(O,q('Repair')),'Repair recorded'),(exact(O,q('Unavailable')),'Unavailable recorded')],good)
    def mark(r):
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$C$6:C{r},{crit(f"C{r}")},$D$6:D{r},D{r},$E$6:E{r},{crit(f"E{r}")},$H$6:H{r},"Required")'
      return f'IF(OR(H{r}<>"Required",{missing(f"B{r}",f"C{r}",f"E{r}")},NOT({valid_date(f"D{r}")})),"",IF({z}=1,1,0))'
    n=f'SUM({rng("R")})';c=f'COUNTIFS({rng("R")},1,{rng("Q")},"{good}")'
    non='+'.join(f'COUNTIFS({rng("R")},1,{rng("Q")},{q(s)})' for s in ['Laundry recorded','Repair recorded','Unavailable recorded'])
    k=[metric('Known required outfit-item keys','='+n,9,'i'),metric('Available required keys recorded','='+c,1,'i'),metric('Required keys recorded unavailable','='+non,3,'i'),metric('Other known required keys','='+n+'-'+c+'-('+non+')',5,'i'),metric('Held review rows','='+held_count('Q'),7,'i'),metric('Held unclassified role rows','='+row_count('Q','Held unclassified role'),1,'i')]
    def gs(r,j):
      den=f'SUMIF({rng("G")},B{r},{rng("R")})';c=f'COUNTIFS({rng("G")},B{r},{rng("R")},1,{rng("Q")},"{good}")';non='+'.join(f'COUNTIFS({rng("G")},B{r},{rng("R")},1,{rng("Q")},{q(s)})' for s in ['Laundry recorded','Repair recorded','Unavailable recorded'])
      return '='+[c,non,den+'-'+c+'-('+non+')'][j]
    gv=lambda g,j:[[1,0,0,0],[0,2,1,0],[2,1,1,1]][j][groups.index(g)]
    return make('Wardrobe Outfit Item Availability Audit','wardrobe-outfit-item-availability-audit','Compare declared versioned outfit item inventory and exact date against separately recorded synthetic wardrobe availability evidence.', ['Row ID','Outfit alias','Outfit revision','Plan local date','Required item alias','Expected inventory revision','Generic item category','Inventory role','Requirement evidence','Observed outfit','Observed outfit revision','Observed item','Observed inventory revision','Observation local date','Availability state','Availability evidence','Review outcome','Known required item marker'],rows,{16:(review_guard(expr,'P'),cached(16)),17:(checked_guard(mark,'Q'),cached(17))},{3:dateval(),6:options(groups),7:options(['Required','Optional','Unknown']),13:dateval(),14:options(['Available','Laundry','Repair','Unavailable','Unknown'])},{3:'d',13:'d',17:'i'},k,groups,['Available recorded','Unavailable states recorded','Other known required keys'],gs,gv,['One exact outfit alias/revision/plan local date + required item alias key, explicit inventory revision and category. Include all required items, optional excluded. Exact observed outfit/version/item/inventory revision and same plan calendar date, unique evidence. Available/Laundry/Repair/Unavailable are user-recorded states; Unknown missing distinct. No earlier or future observation inferred current.','Duplicate item key, missing/unknown/admin ID held; known required key survives missing admin. Chart counts recorded required keys by editable category. No actual people, clothing fit/sizing, brands, images, care advice, shopping or styling recommendations.'],chart_title='Recorded Outfit Item Availability by Category')
def loadvolume():
    groups=['kg','lb','Other'];good='Total matched'
    # one Total header per session/revision/exercise/equipment context, expected Set rows and separate observations.
    def head(id,s,v,ex,eq,u,n,total,ev,gate,out,calc='',diff='',mark=1):return(id,'Total',s,v,ex,eq,u,n,total,'',ev,'','','','','','','','','',gate,out,calc,diff,mark,'')
    def line(id,s,v,ex,eq,u,key,ref,ss,sv,se,sq,su,sk,load,reps,ev,gate,out,mark=1):return(id,'Set',s,v,ex,eq,u,'','',key,ref,ss,sv,se,sq,su,sk,load,reps,ev,gate,out,'','','',mark)
    rows=[
     head('H1','S1','V1','EX1','EQ1','kg',2,50,'REQ1','Total valid',good,50,0),
     line('L1','S1','V1','EX1','EQ1','kg','SET1','IR1','S1','V1','EX1','EQ1','kg','SET1',10,5,'EV1','Set valid','Set matched'),
     line('L2','S1','V1','EX1','EQ1','kg','SET2','IR2','S1','V1','EX1','EQ1','kg','SET2',0,10,'EV2','Set valid','Set matched'),
     head('H2','S2','V1','EX2','EQ1','lb',2,40,'REQ2','Total valid','Volume mismatch',35,-5),
     line('L3','S2','V1','EX2','EQ1','lb','SET1','IR3','S2','V1','EX2','EQ1','lb','SET1',7,5,'EV3','Set valid','Set matched'),
     line('L4','S2','V1','EX2','EQ1','lb','SET2','IR4','S2','V1','EX2','EQ1','lb','SET2',10,0,'EV4','Set valid','Set matched'),
     head('H3','S3','V2','EX3','EQ2','kg',2,40,'REQ3','Total valid','Held incomplete set inventory'),
     line('L5','S3','V2','EX3','EQ2','kg','SET1','IR5','S3','V2','EX3','EQ2','kg','SET1',10,2,'EV5','Set valid','Set matched'),
     line('','S3','V2','EX3','EQ2','kg','SET2','IR6','S3','V2','EX3','EQ2','kg','SET2',10,2,'EV6','Held missing record ID','Held set'),
     head('','S4','V1','EX4','EQ2','lb',1,10,'REQ4','Held missing record ID','Held total header'),
     line('L7','S4','V1','EX4','EQ2','lb','SET1','IR7','S4','V1','EX4','EQ2','lb','SET1',10,1,'EV7','Set valid','Held set'),
     head('H5','S5','V1','EX5','EQ2','kg',1,0,'REQ5','Total valid',good,0,0),
     line('L8','S5','V1','EX5','EQ2','kg','SET1','IR8','S5','V1','EX5','EQ2','kg','SET1',0,0,'EV8','Set valid','Set matched'),
     head('H6','S6','V1','EX6','EQ3','kg',2,20,'REQ6','Total valid','Held incomplete set inventory'),
     line('L9','S6','V1','EX6','EQ3','kg','SET1','IR9','S6','V1','EX6','EQ3','kg','SET1',10,1,'EV9','Held duplicate set key','Held set'),
     line('L10','S6','V1','EX6','EQ3','kg','SET1','IR10','S6','V1','EX6','EQ3','kg','SET1',10,1,'EV10','Held duplicate set key','Held set',0),
     ('R17','Unknown','S7','V1','EX7','EQ3','kg','','','','','','','','','','','','','','Held record type','Held unclassified row','','','','')]
    rows=[v+((round(v[17]*v[18],3) if v[20]=='Set valid' else ''),) for v in rows]
    # A ID B type C session D rev E exercise F equip G unit H count I total J set K inventory L obs session M rev N exercise O equip P unit Q set R load S reps T ev U gate V final W calc X delta Y header marker Z set marker
    def key(r):return [(c,crit(f'{c}{r}')) for c in 'CDEF']
    def dec(c):return f'IF(ISNUMBER({c}),AND({c}>=0,{c}<=100000000,ROUND({c},3)={c}),FALSE)'
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T=[f'{x}{r}' for x in 'ABCDEFGHIJKLMNOPQRST']
      h=group_count([('B',q('Total'))]+key(r));l=group_count([('B',q('Set'))]+key(r)+[('J',crit(J))])
      return ladder([(neg(valid_choice(B,['Total','Set'])),'Held record type'),(countid('A',A)+'>1','Held duplicate row ID'),(missing(C,D,E,F,G,K),'Held missing inventory facts'),(neg(valid_choice(G,groups[:-1])),'Held unsupported unit'),(allx(exact(B,q('Total')),h+'>1'),'Held duplicate total header'),(allx(exact(B,q('Total')),anyx(neg(positiveint(H,'200')),neg(dec(I)),neg(blank(J)),f'COUNTA(L{r}:T{r})>0')),'Held invalid total header'),(exact(B,q('Total')),'Total valid'),(anyx(blank(J),f'COUNTA(H{r}:I{r})>0'),'Held invalid expected set'),(l+'>1','Held duplicate set key'),(missing(L,M,N,O,P,Q,T),'Held missing set evidence'),(anyx(neg(exact(C,L)),neg(exact(D,M)),neg(exact(E,N)),neg(exact(F,O)),neg(exact(G,P)),neg(exact(J,Q))),'Held observed set/unit mismatch'),(anyx(neg(dec(R)),neg(nonnegative(S,'100000'))),'Held invalid/missing load or reps'),(countid('T',T)+'>1','Held repeated set evidence')],'Set valid')
    def hdr(r):return group_count([('B',q('Total'))]+key(r)+[('G',crit(f'G{r}')),('U',q('Total valid'))])+'=1'
    def validset(r):
      allrows=group_count([('B',q('Set'))]+key(r));valid=group_count([('B',q('Set'))]+key(r)+[('G',crit(f'G{r}')),('U',q('Set valid'))])
      unknown=group_count(key(r))+'-'+group_count(key(r)+[('B',q('Set'))])+'-'+group_count(key(r)+[('B',q('Total'))])
      return allx(f'U{r}="Total valid"',allrows+f'=H{r}',valid+f'=H{r}',f'({unknown})=0')
    # SUMPRODUCT uses explicit valid rows and user-supplied numeric load/reps. IFERROR prevents malformed held inputs polluting comparison.
    def total(r):
      return 'ROUND(SUMIFS('+rng('AA')+','+','.join(rng(c)+','+v for c,v in key(r)+[('G',crit(f'G{r}')),('B',q('Set')),('U',q('Set valid'))])+'),3)'
    def final(r):
      return f'IF(B{r}="Total",IF(U{r}<>"Total valid","Held total header",IF({validset(r)},IF(ROUND({total(r)}-I{r},3)=0,"{good}","Volume mismatch"),"Held incomplete set inventory")),IF(B{r}="Set",IF(AND(U{r}="Set valid",{hdr(r)}),"Set matched","Held set"),"Held unclassified row"))'
    def mark(r,kind):
      z=f'COUNTIFS($B$6:B{r},{q(kind)},'+','.join(f'${c}$6:{c}{r},{crit(f"{c}{r}")}' for c in 'CDEF')+(f',$J$6:J{r},{crit(f"J{r}")}' if kind=='Set' else '')+')'
      return f'IF(OR(B{r}<>{q(kind)},{missing(*([f"{c}{r}" for c in "CDEF"]+([f"J{r}"] if kind=="Set" else [])))}),"",IF({z}=1,1,0))'
    n=f'SUM({rng("Y")})';c=f'COUNTIFS({rng("Y")},1,{rng("V")},"{good}")';mis=f'COUNTIFS({rng("Y")},1,{rng("V")},"Volume mismatch")'
    k=[metric('Known distinct total context keys','='+n,6,'i'),metric('Matched context keys','='+c,2,'i'),metric('Comparable mismatched context keys','='+mis,1,'i'),metric('Held known context keys','='+n+'-'+c+'-'+mis,3,'i'),metric('Known distinct set keys',f'=SUM({rng("Z")})',9,'i'),metric('Held set rows','='+row_count('V','Held set'),4,'i'),metric('Held unclassified rows','='+row_count('V','Held unclassified row'),1,'i'),metric('Held unlinked rows',f'=COUNTIFS({rng("B")},"Total",{rng("V")},"Held*",{rng("Y")},"")+COUNTIFS({rng("B")},"Set",{rng("V")},"Held*",{rng("Z")},"")',0,'i')]
    def gs(r,j):
      c=f'COUNTIFS({rng("G")},B{r},{rng("Y")},1,{rng("V")},"{good}")';mis=f'COUNTIFS({rng("G")},B{r},{rng("Y")},1,{rng("V")},"Volume mismatch")';den=f'COUNTIFS({rng("G")},B{r},{rng("Y")},1)'
      return '='+[c,mis,den+'-'+c+'-'+mis][j]
    gv=lambda g,j:[[2,0,0],[0,1,0],[2,1,0]][j][groups.index(g)]
    return make('Workout External Load Volume Reconcile','workout-external-load-volume-reconcile','Reconcile user-reported external load×repetitions total for one exact synthetic exercise/equipment/session context and mass unit against complete distinct set evidence.', ['Record ID','Record type','Session alias','Routine revision','Exercise alias','Equipment context alias','Declared mass unit','Required set count','Reported load×reps total','Expected set key','Inventory evidence','Observed session','Observed revision','Observed exercise','Observed equipment','Observed unit','Observed set key','Recorded external load','Recorded whole reps','Set evidence','Input review','Final review','Calculated load×reps','Calculated minus reported','Known context marker','Known set marker','Valid set load×reps'],rows,{20:(review_guard(expr,'T'),cached(20)),21:(checked_guard(final,'U'),cached(21)),22:(checked_guard(lambda r:f'IF(AND(B{r}="Total",{validset(r)}),{total(r)},"")','U'),cached(22)),23:(checked_guard(lambda r:f'IF(ISNUMBER(W{r}),ROUND(W{r}-I{r},3),"")','U'),cached(23)),24:(checked_guard(lambda r:mark(r,'Total'),'U'),cached(24)),25:(checked_guard(lambda r:mark(r,'Set'),'U'),cached(25)),26:(checked_guard(lambda r:f'IF(U{r}="Set valid",ROUND(R{r}*S{r},3),"")','U'),cached(26))},{1:options(['Total','Set']),6:options(groups[:-1]),7:integer(200),8:positive(100000000),15:options(groups[:-1]),17:positive(100000000),18:integer(100000)},{7:'i',8:'n',17:'n',18:'i',22:'n',23:'n',24:'i',25:'i',26:'n'},k,groups,['Matched context keys','Comparable mismatches','Held context keys'],gs,gv,['One Total header per session/revision/exercise/equipment context, explicit mass unit kg or lb, count of required unique Set keys and declared reported external load×reps total. Enter all authoritative set aliases as Set rows, same tuple/unit and inventory evidence; independently observed exact tuple/key, external load nonnegative decimal up to 3 places, whole nonnegative repetitions, evidence unique. No inferred body mass; explicit zero load/reps valid.','Calculate sum(load×reps) and difference at 3 decimal places only when all required set keys present/valid; mixed unit, unknown/unclassified/unlinked/duplicate or missing held. Chart counts review outcomes separately by unit, no cross-context load aggregation, conversion, bodyweight, training or health advice, comparisons or fitness claims.'],chart_title='Recorded Context Review Keys by Declared Unit')
def lodging():
    groups=['Trip A','Trip B','Trip C','Trip D','Trip E','Trip F','Trip G'];good='Coverage matched';a=D(2027,2,1);b=D(2027,2,6);m=D(2027,2,3);j=D(2027,2,2);k=D(2027,2,4);empty=('','','','','','',None,None,'')
    # bounded two lodging interval observations per declared trip/group.
    def rec(id,tr,grp,v,status,ref,op,en,ev):return(id,tr,grp,v,status,ref,op,en,ev)
    def row(id,tr,grp,v,start,end,req,state,x,y,g,n='',union='',gap='',over='',out='',mark=''):
      return(id,tr,grp,v,start,end,req,state,*x,*y,g,n,union,gap,over,out,mark)
    rows=[
     row('R1','Trip A','Group A','V1',a,b,'REQ1','Records',rec('B1','Trip A','Group A','V1','Confirmed','REF1',a,m,'EV1'),rec('B2','Trip A','Group A','V1','Confirmed','REF2',m,b,'EV2'),'Input valid',5,5,0,0,good,1),
     row('R2','Trip B','Group B','V1',a,b,'REQ2','Records',rec('B3','Trip B','Group B','V1','Confirmed','REF3',a,j,'EV3'),rec('B4','Trip B','Group B','V1','Confirmed','REF4',m,b,'EV4'),'Input valid',5,4,1,0,'Gap recorded',1),
     row('R3','Trip C','Group C','V1',a,b,'REQ3','Records',rec('B5','Trip C','Group C','V1','Confirmed','REF5',a,k,'EV5'),rec('B6','Trip C','Group C','V1','Confirmed','REF6',m,b,'EV6'),'Input valid',5,5,0,1,'Held overlapping lodging evidence',1),
     row('R4','Trip D','Group D','V1',a,b,'REQ4','No recorded lodging',empty,empty,'Input valid',5,0,5,0,'Gap recorded',1),
     row('R5','Trip E','Group E','V1',a,a,'REQ5','No recorded lodging',empty,empty,'Input valid',0,0,0,0,'Zero-night period recorded',1),
     row('R6','Trip F','Group F','V1',a,b,'REQ6','Records',rec('B7','Trip F','Group F','V1','Canceled','REF7',a,b,'EV7'),empty,'Held unconfirmed lodging','','','','','Held unconfirmed lodging',1),
     row('R7','Trip F','Group G','V1',a,b,'REQ7','Records',rec('B8','Trip F','Group G','V1','Confirmed','REF8',b,a,'EV8'),empty,'Held reversed/outside lodging','','','','','Held reversed/outside lodging',1),
     row('','Trip G','Group H','V1',a,b,'REQ8','Records',rec('B9','Trip G','Group H','V1','Confirmed','REF9',a,b,'EV9'),empty,'Held missing record ID','','','','','Held missing record ID',1),
     row('R9','','Group I','V1',a,b,'REQ9','Unknown',empty,empty,'Held missing lodging key','','','','','Held missing lodging key',''),
     row('R10','Trip G','Group J','V1',a,b,'REQ10','Records',rec('B10','Trip G','Group J','V1','Confirmed','REF10',a,b,'EV10'),empty,'Held duplicate lodging evidence','','','','','Held duplicate lodging evidence',1),
     row('R11','Trip G','Group K','V1',a,b,'REQ11','Records',rec('B10','Trip G','Group K','V1','Confirmed','REF11',a,b,'EV11'),empty,'Held duplicate lodging evidence','','','','','Held duplicate lodging evidence',1)]
    # I:Q and R:Z, AA gate AB expected AC union AD gap AE overlap AF outcome AG marker
    def key(r):return [(c,crit(f'{c}{r}')) for c in 'BCD']
    def expr(r):
      A,B,C,D,E,F,G,H=[f'{c}{r}' for c in 'ABCDEFGH']
      du=group_count([('B',crit(B)),('C',crit(C))])
      tests=[(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,G),'Held missing lodging key'),(du+'>1','Held duplicate trip/group window'),(anyx(neg(valid_date(E)),neg(valid_date(F)),E+'>'+F),'Held invalid expected date window'),(neg(valid_choice(H,['Records','No recorded lodging'])),'Held unknown lodging inventory'),(allx(exact(H,q('No recorded lodging')),f'COUNTA(I{r}:Z{r})>0'),'Held contradictory no lodging'),(allx(exact(H,q('Records')),f'COUNTA(I{r}:Z{r})=0'),'Held unknown lodging inventory')]
      for cs in ('IJKLMNOPQ','RSTUVWXYZ'):
        i,tr,gr,v,st,ref,op,en,ev=[f'{c}{r}' for c in cs];pr=f'COUNTA({i}:{ev})>0'
        tests += [(allx(pr,neg(exact(st,q('Confirmed')))),'Held unconfirmed lodging'),(allx(pr,missing(i,tr,gr,v,ref,op,en,ev)),'Held missing lodging evidence'),(allx(pr,anyx(neg(exact(B,tr)),neg(exact(C,gr)),neg(exact(D,v)))),'Held observed lodging key mismatch'),(allx(pr,anyx(neg(valid_date(op)),neg(valid_date(en)),op+'>='+en,op+'<'+E,en+'>'+F)),'Held reversed/outside lodging'),(allx(pr,anyx(refs_unique(i,['I','R'])+'>1',refs_unique(ref,['N','W'])+'>1',refs_unique(ev,['Q','Z'])+'>1')),'Held duplicate lodging evidence')]
      return ladder(tests,'Input valid')
    def mark(r):
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$C$6:C{r},{crit(f"C{r}")},$D$6:D{r},{crit(f"D{r}")})'
      return f'IF(OR({missing(f"B{r}",f"C{r}",f"D{r}")},NOT({valid_date(f"E{r}")}),NOT({valid_date(f"F{r}")}),E{r}>F{r}),"",IF({z}=1,1,0))'
    def cmp(r,x):return f'IF(AA{r}="Input valid",{x},"")'
    def length(r):return f'IF(ISNUMBER(O{r}),P{r}-O{r},0)+IF(ISNUMBER(X{r}),Y{r}-X{r},0)'
    def overlap(r):return f'IF(AND(ISNUMBER(O{r}),ISNUMBER(X{r})),MAX(0,MIN(P{r},Y{r})-MAX(O{r},X{r})),0)'
    def out(r):return f'IF(AA{r}<>"Input valid",AA{r},IF(AB{r}=0,"Zero-night period recorded",IF(AE{r}>0,"Held overlapping lodging evidence",IF(AD{r}>0,"Gap recorded","{good}"))))'
    n=f'SUM({rng("AG")})'
    k=[metric('Known distinct trip-group windows','='+n,10,'i'),metric('Positive-night coverage matched','='+row_count('AF',good),1,'i'),metric('Comparable windows with gaps',f'=COUNTIF({rng("AD")},">0")',2,'i'),metric('Overlapping evidence windows',f'=COUNTIF({rng("AE")},">0")',1,'i'),metric('Explicit zero-night windows','='+row_count('AF','Zero-night period recorded'),1,'i'),metric('Held review rows','='+held_count('AF'),7,'i')]
    def gs(r,j):
      den=f'COUNTIFS({rng("B")},B{r},{rng("AA")},"Input valid")'
      return f'=IF({den}=0,"",SUMIF({rng("B")},B{r},{rng("AD" if j==0 else "AE")}))'
    gv=lambda g,j:[[0,1,0,5,0,'',''],[0,0,1,0,0,'','']][j][groups.index(g)]
    heads=['Row ID','Trip alias','Traveler group alias','Window revision','Expected local start date','Expected local end exclusive','Window evidence','Lodging inventory state']
    for jn in (1,2):heads +=[f'Lodging {jn} ID',f'Lodging {jn} trip',f'Lodging {jn} group',f'Lodging {jn} revision',f'Lodging {jn} recorded state',f'Lodging {jn} reference alias',f'Lodging {jn} start local date',f'Lodging {jn} end exclusive',f'Lodging {jn} evidence']
    heads+=['Input review','Expected nights','Observed union nights','Uncovered nights','Duplicated overlap nights','Window outcome','Known lodging window marker']
    return make('Travel Accommodation Night Coverage Audit','travel-accommodation-night-coverage-audit','Audit one synthetic trip/group local calendar lodging-night window and at most two explicit confirmed lodging intervals.',heads,rows,{26:(review_guard(expr,'Z'),cached(26)),27:(guard(lambda r:cmp(r,f'F{r}-E{r}')),cached(27)),28:(guard(lambda r:cmp(r,f'({length(r)})-({overlap(r)})')),cached(28)),29:(guard(lambda r:cmp(r,f'AB{r}-AC{r}')),cached(29)),30:(guard(lambda r:cmp(r,overlap(r))),cached(30)),31:(checked_guard(out,'AA'),cached(31)),32:(checked_guard(mark,'AA'),cached(32))},{4:dateval(),5:dateval(),7:options(['Records','No recorded lodging','Unknown']),12:options(['Confirmed','Canceled','Unknown']),14:dateval(),15:dateval(),21:options(['Confirmed','Canceled','Unknown']),23:dateval(),24:dateval()},{4:'d',5:'d',14:'d',15:'d',23:'d',24:'d',27:'i',28:'i',29:'i',30:'i',32:'i'},k,groups,['Recorded uncovered nights','Duplicated overlap nights'],gs,gv,['One declared local date window per trip/group alias, half-open [start,end) calendar nights. At most TWO independently evidenced Confirmed lodging interval records, positive-length wholly within expected interval; exact trip/group/revision, unique booking/ref/evidence. More intervals require complete alternate ledger. No recorded lodging explicit with all slots blank, Unknown held. Zero expected nights valid only when no recorded positive intervals.','Observed union = interval lengths minus intersection; separate gap and overlap counts, overlapping confirmed evidence held despite numeric observed geometry. Adjacent nights do not overlap. Known logical window survives missing admin ID; chart sums nights by trip, blank no comparable rows. No inferred timezone/midnight, real traveler or address, actual booking, cancellation guidance, hotel recommendation, legal or safety claim.'],chart_title='Recorded Gap and Overlap Date-Nights by Trip')
def wear():
    groups=['Clothing A','Clothing B','Accessory','Other'];good='Wear count matched'
    d=D(2027,2,1);e=D(2027,2,5);e1=D(2027,2,2);e2=D(2027,2,4);empty=('','','',None,'')
    def rec(id,item,rev,date,ev):return(id,item,rev,date,ev)
    def row(id,item,v,cat,start,end,op,cl,state,ref,p1,p2,p3,review,n='',calc='',diff='',mark=''):
      return(id,item,v,cat,start,end,op,cl,state,ref,*p1,*p2,*p3,review,n,calc,diff,mark)
    rows=[
     row('R1','I1','V1','Clothing A',d,e,5,7,'Complete records','REQ1',rec('E1','I1','V1',e1,'EV1'),rec('E2','I1','V1',e2,'EV2'),empty,good,2,7,0,1),
     row('R2','I2','V1','Clothing A',d,e,0,0,'Complete no wear','REQ2',empty,empty,empty,good,0,0,0,1),
     row('R3','I3','V1','Clothing B',d,e,8,10,'Complete records','REQ3',rec('E3','I3','V1',e1,'EV3'),empty,empty,'Wear count mismatch',1,9,-1,1),
     row('R4','I4','V1','Clothing B',d,e,3,5,'Complete records','REQ4',rec('E4','I4','V1',e1,'EV4'),rec('E5','I4','V1',e1,'EV5'),empty,'Held duplicate wear day','','','',1),
     row('R5','I5','V1','Accessory',d,e,0,1,'Complete records','REQ5',rec('E6','I5','V0',e1,'EV6'),empty,empty,'Held observed item/revision mismatch','','','',1),
     row('R6','I6','V1','Accessory',d,e,0,1,'Complete records','REQ6',rec('E7','I6','V1',D(2027,2,6),'EV7'),empty,empty,'Held event outside date range','','','',1),
     row('R7','I7','V1','Clothing A',d,e,0,1,'Unknown','REQ7',empty,empty,empty,'Held unknown completeness','','','',1),
     row('','I8','V1','Clothing B',d,e,0,1,'Complete records','REQ8',rec('E8','I8','V1',e1,'EV8'),empty,empty,'Held missing record ID','','','',1),
     row('R9','I9','V1','Accessory',d,e,0,1,'Complete records','REQ9',rec('E9','I9','V1',e1,'EV9'),empty,empty,'Held repeated event/evidence','','','',1),
     row('R10','I10','V1','Accessory',d,e,0,1,'Complete records','REQ10',rec('E9','I10','V1',e2,'EV10'),empty,empty,'Held repeated event/evidence','','','',1),
     row('R11','','V1','Other',d,e,0,0,'Complete no wear','REQ11',empty,empty,empty,'Held missing item key','','','','')]
    slots=['KLMNO','PQRST','UVWXY']
    def expr(r):
      A,B,C,D,E,F,G,H,I,J=[f'{c}{r}' for c in 'ABCDEFGHIJ']
      tests=[(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,J),'Held missing item key'),(countid('B',B)+'>1','Held competing item period'),(anyx(neg(valid_date(E)),neg(valid_date(F)),E+'>'+F),'Held invalid date range'),(anyx(neg(nonnegative(G)),neg(nonnegative(H))),'Held invalid/missing wear counts'),(neg(valid_choice(I,['Complete records','Complete no wear'])),'Held unknown completeness'),(allx(exact(I,q('Complete no wear')),f'COUNTA(K{r}:Y{r})>0'),'Held contradictory no wear'),(allx(exact(I,q('Complete records')),f'COUNTA(K{r}:Y{r})=0'),'Held unknown completeness')]
      for cs in slots:
        id,it,v,day,ev=[f'{x}{r}' for x in cs];pr=f'COUNTA({id}:{ev})>0'
        tests += [(allx(pr,missing(id,it,v,day,ev)),'Held missing event evidence'),(allx(pr,anyx(neg(exact(B,it)),neg(exact(C,v)))),'Held observed item/revision mismatch'),(allx(pr,anyx(neg(valid_date(day)),day+'<'+E,day+'>'+F)),'Held event outside date range'),(allx(pr,anyx(refs_unique(id,['K','P','U'])+'>1',refs_unique(ev,['O','T','Y'])+'>1')),'Held repeated event/evidence')]
      tests += [(anyx(*(allx(f'ISNUMBER({a}{r})',f'ISNUMBER({b}{r})',f'{a}{r}={b}{r}') for a,b in [('N','S'),('N','X'),('S','X')])),'Held duplicate wear day'),(f'G{r}+COUNT(N{r},S{r},X{r})<>H{r}','Wear count mismatch')]
      return ladder(tests,good)
    def marker(r):
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$C$6:C{r},{crit(f"C{r}")},$E$6:E{r},E{r},$F$6:F{r},F{r})'
      return f'IF(OR({missing(f"B{r}",f"C{r}")},NOT({valid_date(f"E{r}")}),NOT({valid_date(f"F{r}")}),E{r}>F{r}),"",IF({z}=1,1,0))'
    n=f'SUM({rng("AD")})';c=f'COUNTIFS({rng("AD")},1,{rng("Z")},"{good}")'
    k=[metric('Known distinct item-period keys','='+n,10,'i'),metric('Matched closing count keys','='+c,2,'i'),metric('Comparable count mismatch keys','='+row_count('Z','Wear count mismatch'),1,'i'),metric('Other known item-period keys','='+n+'-'+c+'-'+row_count('Z','Wear count mismatch'),7,'i'),metric('Held review rows','='+held_count('Z'),8,'i')]
    def gs(r,j):
      n=f'COUNTIFS({rng("D")},B{r},{rng("Z")},"{good}")+COUNTIFS({rng("D")},B{r},{rng("Z")},"Wear count mismatch")';co=['G','AB','H'][j]
      v=f'SUMIFS({rng(co)},{rng("D")},B{r},{rng("Z")},"{good}")+SUMIFS({rng(co)},{rng("D")},B{r},{rng("Z")},"Wear count mismatch")'
      return f'=IF(({n})=0,"",{v})'
    gv=lambda g,j:[[5,8,'',''],[7,9,'',''],[7,10,'','']][j][groups.index(g)]
    eligible=lambda r:f'OR(Z{r}="{good}",Z{r}="Wear count mismatch")'
    heads=['Row ID','Item alias','Inventory revision','Generic category','Inclusive start local date','Inclusive end local date','Recorded opening wear days','Reported closing wear days','Inventory completeness','Count evidence']
    for j in [1,2,3]:heads+=[f'Event {j} ID',f'Event {j} item',f'Event {j} revision',f'Event {j} local date',f'Event {j} evidence']
    heads+=['Review outcome','Distinct recorded wear days','Calculated closing wear days','Calculated minus reported','Known item-period marker']
    return make('Wardrobe Item Wear Day Count Reconcile','wardrobe-item-wear-day-count-reconcile','Reconcile declared opening/closing wear-day counts against up to three distinct independently recorded item-day events and explicit completeness statement.',heads,rows,{25:(review_guard(expr,'Y'),cached(25)),26:(guard(lambda r:f'IF({eligible(r)},COUNT(N{r},S{r},X{r}),"")'),cached(26)),27:(guard(lambda r:f'IF({eligible(r)},G{r}+AA{r},"")'),cached(27)),28:(guard(lambda r:f'IF({eligible(r)},AB{r}-H{r},"")'),cached(28)),29:(checked_guard(marker,'Z'),cached(29))},{3:options(groups),4:dateval(),5:dateval(),6:integer(100000000),7:integer(100000000),8:options(['Complete records','Complete no wear','Unknown']),13:dateval(),18:dateval(),23:dateval()},{4:'d',5:'d',6:'i',7:'i',13:'d',18:'d',23:'d',26:'i',27:'i',28:'i',29:'i'},k,groups,['Opening recorded count','Calculated closing count','Reported closing count'],gs,gv,['One item alias per workbook, with revision/category and valid inclusive local date range. Nonnegative opening/reported closing counts. Explicit Complete records with up to THREE distinct event IDs/days and same exact item/revision, unique evidence; event day inside inclusive window. One wear day per item/day; duplicate day held. More events need complete alternate ledger, never omit. Complete no wear only if all event slots blank; Unknown held.','Compare opening+distinct evidenced days to reported closing only complete. Repeated item alias/period held, unknown/missing admin held, known valid item-period key retained. Chart sums comparable counts by generic category (item-days, not unique calendar days or real person wear). No people, brands, clothing care, body images, styling, recommendations, cost or financial claims.'],chart_title='Comparable Opening and Closing Wear-day Counts')
if __name__=='__main__':
    funcs=[sets,loadvolume,booking,lodging,outfit,wear]
    refs=['https://payhip.com/b/1OMF8','https://nextgentemplates.com/product/workout-log-tracker-in-google-sheets/','https://payhip.com/b/N4W3v','https://trip-cache.com/templates/travel-itinerary-google-sheets','https://www.etsy.com/in-en/listing/1242698322/capsule-wardrobe-tracker-outfit-builder','https://labelshelf.com/p/wardrobe-tracker']
    entries=[]
    for f,ref in zip(funcs,refs):
      e=f();e.update(workflow_family=e['slug'],demand_reference=ref,dedup_note='Other formats of this workflow are not separate independent workflow families.');entries.append(e)
    (OUT/'manifest.json').write_text(json.dumps(entries,indent=2)+'\n')
