#!/usr/bin/env python3
"""Six original household, in-kind and utility evidence records spreadsheet templates by Peedeefff; requires XlsxWriter."""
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
            for word in ('Reference matched','Task evidenced','Receipt matched','Purpose closed','Period complete','Statement reconciled'):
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
            'values':['Dashboard',gr,j+2,gr+len(groups)-1,j+2],'fill':{'color':[teal,'#F3AC58','#617E93'][j]},'border':{'none':True}}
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
def posint(c):return valid_num(c,'1','100000000',True)
def nzint(c):return valid_num(c,'0','100000000',True)
def intamount(c):return valid_num(c,'-100000000','100000000',True)
def held_count(col):return row_count(col,'Held*')
def part():
    groups=['Desk accessories','Label holders','Storage inserts','Other'];good='Reference matched'
    rows=[
     ('R1','IT1','Desk accessories','M1','V1','PART-A','REF1','M1','V1','PART-A','OBS1',good),
     ('R2','IT2','Label holders','M2','V2','PART-B','REF2','M2','V2','PART-B','OBS2',good),
     ('R3','IT3','Storage inserts','M3','V1','PART-C','REF3','M0','V1','PART-C','OBS3','Held model/reference mismatch'),
     ('R4','IT4','Desk accessories','M4','V1','PART-D','REF4','M4','V0','PART-D','OBS4','Held model/reference mismatch'),
     ('R5','IT5','Label holders','M5','V1','PART-E','REF5','M5','V1','PART-X','OBS5','Held part alias mismatch'),
     ('R6','IT6','Storage inserts','M6','V1','PART-F','REF6','M6','V1','PART-F','OBS6','Held duplicate reference key'),
     ('R7','IT6','Storage inserts','M6','V1','PART-F','REF7','M6','V1','PART-F','OBS7','Held duplicate reference key'),
     ('R8','IT7','Desk accessories','M7','V1','PART-G','','M7','V1','PART-G','OBS8','Held missing reference evidence'),
     ('','IT8','Label holders','M8','V1','PART-H','REF8','M8','V1','PART-H','OBS9','Held missing record ID'),
     ('R10','IT9','Other','M9','V1','PART-I','REF9','','','','','Held missing proposed record')]
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K=[f'{c}{r}' for c in 'ABCDEFGHIJK']
      dup=group_count([('B',crit(B)),('D',crit(D)),('E',crit(E)),('F',crit(F))])
      n=countid('B',B);same=group_count([('B',crit(B)),('D',crit(D)),('E',crit(E))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,D,E,F,G),'Held missing reference evidence'),(dup+'>1','Held duplicate reference key'),(n+'<>'+same,'Held conflicting item model/revision'),(missing(H,I,J,K),'Held missing proposed record'),(countid('K',K)+'>1','Held repeated observation evidence'),(anyx(neg(exact(D,H)),neg(exact(E,I))),'Held model/reference mismatch'),(neg(exact(F,J)),'Held part alias mismatch')],good)
    k=kpis('L',rows,11,good);gs,gv=grouped(rows,2,11,groups,[good,'Held*'],'C','L')
    return make('Household Part Reference Evidence Match','household-part-reference-evidence-match','Compare manually declared reference tuple with a recorded proposed benign household accessory alias.', ['Row ID','Item alias','Accessory group','Declared model alias','Reference version','Allowed part alias','Reference evidence','Proposed model alias','Proposed reference version','Proposed part alias','Proposed evidence','Review outcome'],rows,{11:(review_guard(expr,'K'),cached(11))},{2:options(groups)},{},k,groups,['Reference matched rows','Held rows'],gs,gv,['One row per allowed part tuple and separately recorded proposed accessory. Use benign desk tray inserts, label holders, stationery or storage organizers only. Independently verify declared model, document edition and allowed alias before entry. Repeated item/model/version/part key or conflicting model/version for same item held; distinct allowed part aliases permitted.','Exact model/version/part alias match, not functional compatibility or authenticity. Missing or repeated observation evidence held. No hazardous/mechanical/power/gas/water/medical components, instructions, actual purchasing or safety claims.'],chart_title='Recorded Reference Review by Accessory Group')
def visit():
    groups=['Visit A','Visit B','Visit C','Visit D'];good='Task evidenced';t=T(2027,1,10,12)
    rows=[
     ('R1','Visit A','T1','IT1','V1','Required','REQ1','Visit A','T1','IT1','V1','Completed',t,'EV1',good,1),
     ('R2','Visit A','T2','IT1','V1','Required','REQ2','','','','','Unknown',None,'','Held unknown completion',1),
     ('R3','Visit A','T3','IT2','V1','Required','REQ3','Visit A','T3','IT2','V0','Completed',t,'EV3','Held observed key mismatch',1),
     ('R4','Visit B','T4','IT3','V2','Required','REQ4','Visit B','T4','IT3','V2','Completed',T(2027,1,20,12),'EV4','Held after cutoff',1),
     ('R5','Visit B','T5','IT4','V1','Required','REQ5','Visit B','T5','IT4','V1','Completed',t,'EV5','Held duplicate task key',1),
     ('R6','Visit B','T5','IT4','V1','Required','REQ5','Visit B','T5','IT4','V1','Completed',t,'EV6','Held duplicate task key',0),
     ('R7','Visit C','T6','IT5','V1','Optional','REQ6','Visit C','T6','IT5','V1','Completed',t,'EV7',good,''),
     ('R8','Visit C','T7','IT5','V1','Required','REQ7','Visit C','T7','IT5','V1','Not completed',t,'EV8','Not completed recorded',1),
     ('','Visit A','T8','IT6','V1','Required','REQ8','Visit A','T8','IT6','V1','Completed',t,'EV9','Held missing record ID',1),
     ('R10','Visit C','','IT7','V1','Required','REQ9','','','','','Unknown',None,'','Held missing task key','')]
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N=[f'{c}{r}' for c in 'ABCDEFGHIJKLMN']
      dup=group_count([('B',crit(B)),('C',crit(C))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,E,G),'Held missing task key'),(dup+'>1','Held duplicate task key'),(neg(valid_choice(F,['Required','Optional'])),'Held inventory role'),(neg(valid_choice(L,['Completed','Not completed'])),'Held unknown completion'),(missing(H,I,J,K,M,N),'Held missing observation'),(anyx(neg(exact(B,H)),neg(exact(C,I)),neg(exact(D,J)),neg(exact(E,K))),'Held observed key mismatch'),(countid('N',N)+'>1','Held repeated observation'),(anyx(neg(tsvalid(M)),neg(tsvalid('Dashboard!$C$3'))),'Held invalid timestamp'),(M+'>Dashboard!$C$3','Held after cutoff'),(exact(L,q('Not completed')),'Not completed recorded')],good)
    def mark(r):
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$C$6:C{r},{crit(f"C{r}")},$F$6:F{r},"Required")'
      return f'IF(OR(F{r}<>"Required",{missing(f"B{r}",f"C{r}")}),"",IF({z}=1,1,0))'
    n=f'SUM({rng("P")})';c=f'COUNTIFS({rng("P")},1,{rng("O")},"{good}")'
    k=[metric('Distinct required visit tasks','='+n,7,'i'),metric('Required tasks evidenced','='+c,1,'i'),metric('Required tasks not evidenced','='+n+'-'+c,6,'i'),metric('Recorded task coverage',f'=IF({n}=0,"",{c}/{n})',1/7,'p'),metric('Held review rows','='+held_count('O'),7,'i')]
    def gs(r,j):
      den=f'SUMIF({rng("B")},B{r},{rng("P")})';num=f'COUNTIFS({rng("B")},B{r},{rng("P")},1,{rng("O")},"{good}")'
      return f'=IF({den}=0,"",{num}/{den})'
    gv=lambda g,j:[.25,0,0,''][groups.index(g)]
    return make('Household Service Visit Task Record Reconcile','household-service-visit-task-record-reconcile','Compare predeclared benign visit task scope to separately recorded completion evidence, by cutoff.', ['Row ID','Visit alias','Required task alias','Expected item alias','Expected revision','Inventory role','Requirement evidence','Observed visit','Observed task','Observed item','Observed revision','Completion state','Observation UTC','Observation evidence','Review outcome','Required key marker'],rows,{14:(review_guard(expr,'N'),cached(14)),15:(checked_guard(mark,'O'),cached(15))},{5:options(['Required','Optional']),11:options(['Completed','Not completed','Unknown']),12:tsopt()},{12:'ts',15:'i'},k,groups,['Required task coverage'],gs,gv,['One unique visit/task key, explicit item and version; include every required task (e.g. drawer labeling record, inventory check, filing). Optional outside denominator. Match observed visit/task/item/revision, manually supplied evidence and timestamp at/before cutoff. Not completed is distinct from unknown. Conflicting/repeated tasks held.','Known logical required key survives missing administrative ID, but is held unverified. Missing logical task separate; zero denominator blank. No instructions to perform repairs, no actual service/quality/safety conclusion, personal names or provider contact.'],asof=CUT,chart_title='Recorded Required Task Coverage (blank = no keys)',chart_pct=True)
def offer():
    groups=['book','piece','box'];good='Receipt matched';t=T(2027,1,10,12)
    # two receipt slots, each independently evidenced with exact offer/item/unit/version
    def r(id,o,v,it,u,qty,ref,s1,s2,state,accepted='',res=''):
      return (id,o,v,it,u,qty,ref,*s1,*s2,state,accepted,res)
    empty=('','','','','','',None,'','')
    def rec(id,o,v,it,u,qty,ev,state='Confirmed',stamp=t):return (id,o,v,it,u,qty,stamp,ev,state)
    rows=[
      r('R1','O1','V1','I1','book',10,'RA1',rec('RC1','O1','V1','I1','book',4,'EV1'),rec('RC2','O1','V1','I1','book',6,'EV2'),good,10,0),
      r('R2','O2','V1','I2','piece',10,'RA2',rec('RC3','O2','V1','I2','piece',3,'EV3'),empty,'Partial receipt',3,7),
      r('R3','O3','V1','I3','box',5,'RA3',rec('RC4','O3','V1','I3','box',6,'EV4'),empty,'Held receipt overage'),
      r('R4','O4','V1','I4','piece',5,'RA4',rec('RC5','O4','V1','I4','box',2,'EV5'),empty,'Held receipt tuple mismatch'),
      r('R5','O5','V1','I5','book',5,'RA5',rec('RC6','O5','V1','I5','book',2,'EV6','Pending'),empty,'Held unconfirmed receipt'),
      r('R6','O6','V1','I6','book',5,'RA6',rec('RC7','O6','V1','I6','book',2,'EV7'),empty,'Held repeated receipt/evidence'),
      r('R7','O7','V1','I7','book',5,'RA7',rec('RC7','O7','V1','I7','book',2,'EV8'),empty,'Held repeated receipt/evidence'),
      r('R8','O8','V1','I8','box',5,'RA8',rec('RC8','O8','V1','I8','box',2,'EV9',stamp=T(2027,1,20,9)),empty,'Held receipt timestamp'),
      r('','O9','V1','I9','piece',5,'RA9',rec('RC9','O9','V1','I9','piece',2,'EV10'),empty,'Held missing record ID'),
      r('R10','O10','V1','I10','box',5,'RA10',('','','','','','',None,'','None recorded'),empty,'No receipt recorded',0,5)]
    def expr(n):
      A,B,C,D,E,F,G=[f'{c}{n}' for c in 'ABCDEFG']
      tests=[(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,E,G),'Held missing offer evidence'),(countid('B',B)+'>1','Held duplicate offer'),(neg(valid_choice(E,groups)),'Held unit'),(neg(posint(F)),'Held invalid offered amount'),(neg(tsvalid('Dashboard!$C$3')),'Held invalid cutoff')]
      slots=[tuple(f'{c}{n}' for c in 'HIJKLMNOP'),tuple(f'{c}{n}' for c in 'QRSTUVWXY')]
      s1,s2=slots
      tests += [(allx(f'COUNTA(H{n}:P{n})=0',f'COUNTA(Q{n}:Y{n})=0'),'Held unknown receipt'),(allx(exact(s1[8],q('None recorded')),anyx(f'COUNTA(H{n}:O{n})>0',f'COUNTA(Q{n}:Y{n})>0')),'Held conflicting no receipt'),(exact(s1[8],q('None recorded')),'No receipt recorded')]
      for j,s in enumerate(slots):
        i,o,v,it,u,z,ts,ev,st=s;present=f'COUNTA({i}:{st})>0'
        tests += [(allx(present,neg(exact(st,q('Confirmed')))),'Held unconfirmed receipt'),(allx(present,missing(i,o,v,it,u,z,ts,ev)),'Held missing receipt fields'),(allx(present,anyx(neg(exact(B,o)),neg(exact(C,v)),neg(exact(D,it)),neg(exact(E,u)))),'Held receipt tuple mismatch'),(allx(present,neg(posint(z))),'Held invalid receipt quantity'),(allx(present,anyx(refs_unique(i,['H','Q'])+'>1',refs_unique(ev,['O','X'])+'>1')),'Held repeated receipt/evidence'),(allx(present,anyx(neg(tsvalid(ts)),ts+'>Dashboard!$C$3')),'Held receipt timestamp')]
      tests += [(f'SUM(M{n},V{n})>F{n}','Held receipt overage'),(f'SUM(M{n},V{n})<F{n}','Partial receipt')]
      return ladder(tests,good)
    k=[metric('Offer rows reviewed','='+all_assessed('Z'),10,'i'),metric('Exact receipt matched rows','='+row_count('Z',good),1,'i'),metric('Partial / no receipt rows','='+row_count('Z','Partial receipt')+'+'+row_count('Z','No receipt recorded'),2,'i'),metric('Held offer rows','='+held_count('Z'),7,'i')]
    def gs(r,j):
      den=f'COUNTIFS({rng("E")},B{r},{rng("Z")},"{good}")+COUNTIFS({rng("E")},B{r},{rng("Z")},"Partial receipt")+COUNTIFS({rng("E")},B{r},{rng("Z")},"No receipt recorded")'
      if j==0:
        v='+'.join(f'SUMIFS({rng("F")},{rng("E")},B{r},{rng("Z")},{q(s)})' for s in [good,'Partial receipt','No receipt recorded'])
      else:v=f'SUMIF({rng("E")},B{r},{rng("AA")})'
      return f'=IF(({den})=0,"",{v})'
    gv=lambda g,j:[[10,10,5],[10,3,0]][j][groups.index(g)]
    heads=['Record ID','Offer line alias','Offer revision','Item alias','Count unit','Approved offered quantity','Offer evidence']
    for i in (1,2):heads +=[f'Receipt {i} ID',f'Receipt {i} offer',f'Receipt {i} revision',f'Receipt {i} item',f'Receipt {i} unit',f'Receipt {i} quantity',f'Receipt {i} UTC',f'Receipt {i} evidence',f'Receipt {i} state']
    heads+=['Review outcome','Confirmed received quantity','Unreceived confirmed balance']
    eligible=lambda r:f'OR(Z{r}="{good}",Z{r}="Partial receipt",Z{r}="No receipt recorded")'
    return make('In-kind Offer Receipt Quantity Reconcile','in-kind-offer-receipt-quantity-reconcile','Reconcile an approved noncash goods offer line with up to two explicitly confirmed independent receipts in the same count unit.',heads,rows,{25:(review_guard(expr,'Y'),cached(25)),26:(guard(lambda r:f'IF({eligible(r)},SUM(M{r},V{r}),"")'),cached(26)),27:(guard(lambda r:f'IF({eligible(r)},F{r}-AA{r},"")'),cached(27))},{4:options(groups),5:integer(100000000),12:integer(100000000),13:tsopt(),15:options(['Confirmed','Pending','Unknown','None recorded']),21:integer(100000000),22:tsopt(),24:options(['Confirmed','Pending','Unknown'])},{5:'i',12:'i',13:'ts',21:'i',22:'ts',26:'i',27:'i'},k,groups,['Assessable offered qty','Confirmed receipt qty'],gs,gv,['One approved versioned offer line per alias, exact item and one count unit. Record up to TWO independently confirmed receipts; each positive integer quantity, exact offer/revision/item/unit, unique receipt and evidence, timestamp by cutoff. If no recorded receipt, explicitly select None recorded in first state and leave all receipt fields/second slot blank. More records require separate complete ledger, not truncation.','Partial receipt is distinct from pending/unknown and explicit no receipts (zero confirmed). Any mismatch, duplicate or overage holds whole offer and amounts blank. Chart compares assessable quantities only within the same declared count unit; unreceived balance does not establish promises or actual possession. Benign books/stationery/storage only. No donors, monetary value, tax, certification or inventory action.'],asof=CUT,chart_title='Assessable Offered vs Confirmed Receipt (blank = no rows)')
def disposition():
    groups=['book','piece','box','set'];good='Purpose closed';t=T(2027,1,10,12)
    # one lot row, up to two separately identified non-overlapping disposition observations.
    def rec(id,lot,ver,it,unit,pr,dst,n,state,ev,stamp=t):return (id,lot,ver,it,unit,pr,dst,n,state,stamp,ev)
    e=('','','','','','','','','',None,'')
    def row(id,lot,ver,it,unit,qty,pr,d1,d2,ref,v1,v2,s,n='',rem=''):
      return (id,lot,ver,it,unit,qty,pr,d1,d2,ref,*v1,*v2,s,n,rem)
    rows=[
     row('R1','L1','V1','I1','book',10,'PUR1','D1','D2','RA1',rec('EV1','L1','V1','I1','book','PUR1','D1',4,'Received','E1'),rec('EV2','L1','V1','I1','book','PUR1','D2',6,'Received','E2'),good,10,0),
     row('R2','L2','V1','I2','piece',8,'PUR2','D3','','RA2',rec('EV3','L2','V1','I2','piece','PUR2','D3',3,'Received','E3'),rec('EV4','L2','V1','I2','piece','PUR2','D3',5,'Sent','E4'),'Purpose outstanding',3,5),
     row('R3','L3','V1','I3','box',5,'PUR3','D4','','RA3',rec('EV5','L3','V1','I3','box','PUR3','D4',5,'Assigned','E5'),e,'Purpose outstanding',0,5),
     row('R4','L4','V1','I4','piece',5,'PUR4','D5','','RA4',rec('EV6','L4','V1','I4','piece','PUR4','D9',2,'Received','E6'),e,'Held destination not permitted'),
     row('R5','L5','V1','I5','book',4,'PUR5','D6','','RA5',rec('EV7','L5','V1','I5','book','PUR-X','D6',2,'Received','E7'),e,'Held disposition tuple mismatch'),
     row('R6','L6','V1','I6','book',4,'PUR6','D7','','RA6',rec('EV8','L6','V1','I6','book','PUR6','D7',5,'Received','E8'),e,'Held disposition overdraw'),
     row('R7','L7','V1','I7','piece',4,'PUR7','D8','','RA7',rec('EV9','L7','V1','I7','piece','PUR7','D8',2,'Unknown','E9'),e,'Held unknown disposition'),
     row('','L8','V1','I8','box',4,'PUR8','D9','','RA8',rec('EV10','L8','V1','I8','box','PUR8','D9',2,'Received','E10'),e,'Held missing record ID'),
     row('R9','L9','V1','I9','book',4,'PUR9','D1','','RA9',rec('EV11','L9','V1','I9','book','PUR9','D1',2,'Received','E11'),e,'Held repeated event/evidence'),
     row('R10','L10','V1','I10','book',4,'PUR10','D1','','RA10',rec('EV11','L10','V1','I10','book','PUR10','D1',2,'Received','E12'),e,'Held repeated event/evidence')]
    # K:U and V:AF
    cols1=['K','L','M','N','O','P','Q','R','S','T','U'];cols2=['V','W','X','Y','Z','AA','AB','AC','AD','AE','AF']
    def total_received(r):return f'IF(S{r}="Received",R{r},0)+IF(AD{r}="Received",AC{r},0)'
    def expr(r):
      A,B,C,D,E,F,G,H,I,J=[f'{c}{r}' for c in 'ABCDEFGHIJ']
      tests=[(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,E,G,H,J),'Held missing lot evidence'),(countid('B',B)+'>1','Held duplicate lot'),(neg(valid_choice(E,groups)),'Held unit'),(neg(posint(F)),'Held invalid received quantity'),(allx(neg(blank(I)),exact(H,I)),'Held duplicate destination alias'),(neg(tsvalid('Dashboard!$C$3')),'Held invalid cutoff'),(allx(f'COUNTA(K{r}:U{r})=0',f'COUNTA(V{r}:AF{r})=0'),'Held unknown disposition')]
      for cs in (cols1,cols2):
        a,b,c,d,e,f,g,h,i,j,k=[f'{x}{r}' for x in cs];present=f'COUNTA({a}:{k})>0'
        tests += [(allx(present,neg(valid_choice(i,['Received','Sent','Assigned']))),'Held unknown disposition'),(allx(present,missing(a,b,c,d,e,f,g,h,i,j,k)),'Held missing disposition evidence'),(allx(present,anyx(neg(exact(B,b)),neg(exact(C,c)),neg(exact(D,d)),neg(exact(E,e)),neg(exact(G,f)))),'Held disposition tuple mismatch'),(allx(present,neg(anyx(exact(H,g),allx(neg(blank(I)),exact(I,g))))),'Held destination not permitted'),(allx(present,neg(posint(h))),'Held invalid disposition quantity'),(allx(present,anyx(refs_unique(a,['K','V'])+'>1',refs_unique(k,['U','AF'])+'>1')),'Held repeated event/evidence'),(allx(present,anyx(neg(tsvalid(j)),j+'>Dashboard!$C$3')),'Held disposition timestamp')]
      tests += [(f'SUM(R{r},AC{r})>F{r}','Held disposition overdraw'),(f'({total_received(r)})<F{r}','Purpose outstanding')]
      return ladder(tests,good)
    k=[metric('Lot rows reviewed','='+all_assessed('AG'),10,'i'),metric('Purpose closed rows','='+row_count('AG',good),1,'i'),metric('Purpose outstanding assessable rows','='+row_count('AG','Purpose outstanding'),2,'i'),metric('Held lot rows','='+held_count('AG'),7,'i')]
    def gs(r,j):
      den=f'COUNTIFS({rng("E")},B{r},{rng("AG")},"{good}")+COUNTIFS({rng("E")},B{r},{rng("AG")},"Purpose outstanding")'
      v=f'SUMIFS({rng("F")},{rng("E")},B{r},{rng("AG")},"{good}")+SUMIFS({rng("F")},{rng("E")},B{r},{rng("AG")},"Purpose outstanding")' if j==0 else f'SUMIF({rng("E")},B{r},{rng("AH")})'
      return f'=IF(({den})=0,"",{v})'
    gv=lambda g,j:[[10,8,5,''],[10,3,0,'']][j][groups.index(g)]
    heads=['Record ID','Lot alias','Lot revision','Item alias','Count unit','Approved received quantity','Purpose label','Permitted destination 1','Permitted destination 2','Lot evidence']
    for i in (1,2):heads +=[f'Event {i} ID',f'Event {i} lot',f'Event {i} revision',f'Event {i} item',f'Event {i} unit',f'Event {i} purpose',f'Event {i} destination',f'Event {i} quantity',f'Event {i} state',f'Event {i} UTC',f'Event {i} evidence']
    heads+=['Review outcome','Confirmed received at permitted destination','Outstanding quantity']
    eligible=lambda r:f'OR(AG{r}="{good}",AG{r}="Purpose outstanding")'
    return make('In-kind Purpose Disposition Evidence Reconcile','in-kind-purpose-disposition-evidence-reconcile','Reconcile a declared goods lot to confirmed destination receipt under an explicit named permitted-purpose label.',heads,rows,{32:(review_guard(expr,'AF'),cached(32)),33:(guard(lambda r:f'IF({eligible(r)},{total_received(r)},"")'),cached(33)),34:(guard(lambda r:f'IF({eligible(r)},F{r}-AH{r},"")'),cached(34))},{4:options(groups),5:integer(100000000),17:integer(100000000),18:options(['Received','Sent','Assigned','Unknown']),19:tsopt(),28:integer(100000000),29:options(['Received','Sent','Assigned','Unknown']),30:tsopt()},{5:'i',17:'i',19:'ts',28:'i',30:'ts',33:'i',34:'i'},k,groups,['Assessable approved received qty','Confirmed permitted destination qty'],gs,gv,['One versioned goods lot, explicit approved received integer quantity, purpose label and up to two independently declared permitted destination aliases. Enter at most TWO distinct nonoverlapping allocation events at latest observed state; do not enter multiple milestones of the same allocation as separate events. Exact lot/version/item/unit/purpose/destination, unique event/evidence and date by UTC cutoff. Total event allocations cannot exceed lot. More events require a complete separate ledger.','Only explicit Received at permitted destination counts; Sent and Assigned with valid evidence do not close quantity. Unknown/missing, repeated event/evidence, purpose mismatch or overdraw hold whole lot. Chart quantities separate by exact declared count unit, blank unknown; no legal interpretation, recipient selection, private donors/beneficiaries, money, tax, inventory actions or actual receipt certification.'],asof=CUT,chart_title='Approved Received vs Confirmed Destination Quantity')
def periods():
    groups=['Unit A','Unit B','Unit C','Unit D'];d=D
    empty=('','','','',None,None,'')
    def rec(id,s,u,v,a,b,ev):return(id,s,u,v,a,b,ev)
    def row(id,s,u,v,a,b,ev,st,one,two,gate,n='',union='',gap='',over='',out='',mark=''):
      return (id,s,u,v,a,b,ev,st,*one,*two,gate,n,union,gap,over,out,mark)
    a=d(2027,1,1);b=d(2027,2,1);m=d(2027,1,15);j=d(2027,1,10);k=d(2027,1,20)
    rows=[
     row('R1','S1','Unit A','V1',a,b,'REQ1','Records',rec('B1','S1','Unit A','V1',a,m,'EV1'),rec('B2','S1','Unit A','V1',m,b,'EV2'),'Input valid',31,31,0,0,'Period complete',1),
     row('R2','S2','Unit A','V1',a,b,'REQ2','Records',rec('B3','S2','Unit A','V1',a,j,'EV3'),rec('B4','S2','Unit A','V1',m,b,'EV4'),'Input valid',31,26,5,0,'Gap recorded',1),
     row('R3','S3','Unit B','V1',a,b,'REQ3','Records',rec('B5','S3','Unit B','V1',a,k,'EV5'),rec('B6','S3','Unit B','V1',m,b,'EV6'),'Input valid',31,31,0,5,'Overlap recorded',1),
     row('R4','S4','Unit B','V1',a,b,'REQ4','Records',rec('B7','S4','Unit B','V1',a,k,'EV7'),rec('B8','S4','Unit B','V1',m,k,'EV8'),'Input valid',31,19,12,5,'Gap and overlap recorded',1),
     row('R5','S5','Unit C','V1',a,b,'REQ5','No recorded periods',empty,empty,'Input valid',31,0,31,0,'Gap recorded',1),
     row('R6','S6','Unit A','V1',a,b,'REQ6','Records',rec('B9','S6','Unit A','V0',a,b,'EV9'),empty,'Held bill tuple mismatch','','','','','Held bill tuple mismatch',1),
     row('R7','S7','Unit C','V1',a,b,'REQ7','Records',rec('B10','S7','Unit C','V1',b,a,'EV10'),empty,'Held invalid bill interval','','','','','Held invalid bill interval',1),
     row('R8','S8','Unit B','V1',a,b,'REQ8','Records',rec('B11','S8','Unit B','V1',a,b,'EV11'),empty,'Held duplicate bill/evidence','','','','','Held duplicate bill/evidence',1),
     row('R9','S9','Unit B','V1',a,b,'REQ9','Records',rec('B11','S9','Unit B','V1',a,b,'EV12'),empty,'Held duplicate bill/evidence','','','','','Held duplicate bill/evidence',1),
     row('','S10','Unit A','V1',a,b,'REQ10','Records',rec('B12','S10','Unit A','V1',a,b,'EV13'),empty,'Held missing record ID','','','','','Held missing record ID',1),
     row('R11','','Unit C','V1',a,b,'REQ11','No recorded periods',empty,empty,'Held missing boundary key','','','','','Held missing boundary key','')]
    # I:O and P:V receipt slot. Expected date interval E:F half-open.
    def expr(r):
      A,B,C,D,E,F,G,H=[f'{c}{r}' for c in 'ABCDEFGH']
      n=group_count([('B',crit(B)),('D',crit(D))])
      tests=[(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,G),'Held missing boundary key'),(neg(valid_choice(C,groups)),'Held unit'),(anyx(neg(valid_date(E)),neg(valid_date(F)),E+'>='+F),'Held invalid expected interval'),(n+'>1','Held duplicate service cycle'),(neg(valid_choice(H,['Records','No recorded periods'])),'Held unknown period inventory'),(allx(exact(H,q('No recorded periods')),f'COUNTA(I{r}:V{r})>0'),'Held contradictory no periods'),(allx(exact(H,q('Records')),f'COUNTA(I{r}:V{r})=0'),'Held unknown period inventory')]
      for cs in ('IJKLMNO','PQRSTUV'):
        i,s,u,v,a,b,ev=[f'{c}{r}' for c in cs];p=f'COUNTA({i}:{ev})>0'
        tests += [(allx(p,missing(i,s,u,v,a,b,ev)),'Held missing bill fields'),(allx(p,anyx(neg(exact(B,s)),neg(exact(C,u)),neg(exact(D,v)))),'Held bill tuple mismatch'),(allx(p,anyx(neg(valid_date(a)),neg(valid_date(b)),a+'>='+b,a+'<'+E,b+'>'+F)),'Held invalid bill interval'),(allx(p,anyx(refs_unique(i,['I','P'])+'>1',refs_unique(ev,['O','V'])+'>1')),'Held duplicate bill/evidence')]
      return ladder(tests,'Input valid')
    def mark(r):
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$D$6:D{r},{crit(f"D{r}")})'
      return f'IF(OR({missing(f"B{r}",f"C{r}",f"D{r}")},NOT({valid_date(f"E{r}")}),NOT({valid_date(f"F{r}")}),E{r}>=F{r}),"",IF({z}=1,1,0))'
    def cmp(r,s):return f'IF(W{r}="Input valid",{s},"")'
    def length(r):return f'IF(ISNUMBER(M{r}),N{r}-M{r},0)+IF(ISNUMBER(T{r}),U{r}-T{r},0)'
    def overlap(r):return f'IF(AND(ISNUMBER(M{r}),ISNUMBER(T{r})),MAX(0,MIN(N{r},U{r})-MAX(M{r},T{r})),0)'
    def status(r):return f'IF(W{r}<>"Input valid",W{r},IF(AND(Z{r}>0,AA{r}>0),"Gap and overlap recorded",IF(Z{r}>0,"Gap recorded",IF(AA{r}>0,"Overlap recorded","{good}"))))'
    good='Period complete';n=f'SUM({rng("AC")})'
    k=[metric('Distinct expected service cycles','='+n,10,'i'),metric('Complete cycles (no gap or overlap)',f'=COUNTIFS({rng("AC")},1,{rng("AB")},"{good}")',1,'i'),metric('Comparable cycles with gaps',f'=COUNTIF({rng("Z")},">0")',3,'i'),metric('Comparable cycles with overlaps',f'=COUNTIF({rng("AA")},">0")',2,'i'),metric('Held review rows','='+held_count('AB'),6,'i'),metric('Comparable uncovered days',f'=SUM({rng("Z")})',48,'i'),metric('Comparable duplicated days',f'=SUM({rng("AA")})',10,'i')]
    def gs(r,j):
      n=f'COUNTIFS({rng("C")},B{r},{rng("W")},"Input valid")'
      return f'=IF({n}=0,"",SUMIF({rng("C")},B{r},{rng("Z" if j==0 else "AA")}))'
    gv=lambda g,j:[[5,12,31,''],[0,10,0,'']][j][groups.index(g)]
    heads=['Row ID','Expected service alias','Declared count unit','Cycle version','Expected start date','Expected end exclusive','Expected interval evidence','Period inventory state']
    for i in (1,2):heads +=[f'Bill {i} ID',f'Bill {i} service',f'Bill {i} unit',f'Bill {i} cycle version',f'Bill {i} start date',f'Bill {i} end exclusive',f'Bill {i} evidence']
    heads+=['Input review','Expected days','Distinct covered days','Uncovered gap days','Duplicated overlap days','Cycle outcome','Known required cycle marker']
    return make('Utility Bill Period Coverage Audit','utility-bill-period-coverage-audit','Audit explicit date coverage of one declared service cycle using at most two supplied bill periods, half-open [start,end).',heads,rows,{22:(review_guard(expr,'V'),cached(22)),23:(guard(lambda r:cmp(r,f'F{r}-E{r}')),cached(23)),24:(guard(lambda r:cmp(r,f'({length(r)})-({overlap(r)})')),cached(24)),25:(guard(lambda r:cmp(r,f'X{r}-Y{r}')),cached(25)),26:(guard(lambda r:cmp(r,overlap(r))),cached(26)),27:(checked_guard(status,'W'),cached(27)),28:(checked_guard(mark,'W'),cached(28))},{2:options(groups),4:dateval(),5:dateval(),7:options(['Records','No recorded periods']),12:dateval(),13:dateval(),19:dateval(),20:dateval()},{4:'d',5:'d',12:'d',13:'d',19:'d',20:'d',23:'i',24:'i',25:'i',26:'i',28:'i'},k,groups,['Uncovered comparable days','Duplicated comparable days'],gs,gv,['One expected service alias/cycle version and unit, [start,end) dates (end excluded). Up to TWO distinct evidence-backed bill periods entirely within expected window; adjacent boundaries valid. More periods require separate complete ledger, never omit. Select No recorded periods explicitly when no records, blank all bill slots; unknown inventory held. Both records must match exact service/unit/cycle. Reversed/out-of-window dates and duplicates held.','Distinct coverage is duration union, not sum of overlapped intervals. Overlap days are their intersection; uncovered days = expected duration minus union. Gaps and overlaps may coexist. Known valid cycle key remains denominator on missing admin ID; no comparable rows means blank, valid zero days numeric. Chart sums days within editable unit groups; no meter/consumption inference, tariff, bill accuracy, tax, payment or legal advice.'],chart_title='Comparable Gap and Overlap Days (blank = no valid cycles)')
def statements():
    groups=['USD','EUR','INR','Other'];good='Statement reconciled'
    # header: explicit expected distinct keys = count of independently inventoried Line rows.
    def header(id,s,v,c,n,total,ref,gate,out,diff='',mark=1):
      return (id,'Statement',s,v,c,n,total,'','',ref,'','','','','','','',gate,out,diff,mark,'')
    def line(id,s,v,c,key,cat,ref,ss,sv,sc,sk,sa,amount,ev,gate,out,mark=1):
      return (id,'Line',s,v,c,'','',key,cat,ref,ss,sv,sc,sk,sa,amount,ev,gate,out,'','',mark)
    rows=[
      header('H1','ST1','V1','USD',2,1000,'REQ1','Header valid',good,0),
      line('L1','ST1','V1','USD','KEY1','Component A','IR1','ST1','V1','USD','KEY1','Component A',1200,'E1','Line valid','Line matched'),
      line('L2','ST1','V1','USD','KEY2','Component B','IR2','ST1','V1','USD','KEY2','Component B',-200,'E2','Line valid','Line matched'),
      header('H2','ST2','V1','EUR',2,500,'REQ2','Header valid','Statement total mismatch',-100),
      line('L3','ST2','V1','EUR','KEY1','Component A','IR3','ST2','V1','EUR','KEY1','Component A',0,'E3','Line valid','Line matched'),
      line('L4','ST2','V1','EUR','KEY2','Component B','IR4','ST2','V1','EUR','KEY2','Component B',400,'E4','Line valid','Line matched'),
      header('H3','ST3','V2','USD',2,300,'REQ3','Header valid','Held incomplete line set'),
      line('L5','ST3','V2','USD','KEY1','Component A','IR5','ST3','V2','USD','KEY1','Component A',200,'E5','Line valid','Line matched'),
      line('','ST3','V2','USD','KEY2','Component B','IR6','ST3','V2','USD','KEY2','Component B',100,'E6','Held missing record ID','Held line'),
      header('','ST4','V1','INR',1,100,'REQ4','Held missing record ID','Held statement header'),
      line('L7','ST4','V1','INR','KEY1','Component A','IR7','ST4','V1','INR','KEY1','Component A',100,'E7','Line valid','Held line'),
      header('H5','ST5','V1','INR',1,0,'REQ5','Header valid',good,0),
      line('L8','ST5','V1','INR','KEY1','Component A','IR8','ST5','V1','INR','KEY1','Component A',0,'E8','Line valid','Line matched'),
      header('H6','ST6','V1','USD',2,100,'REQ6','Header valid','Held incomplete line set'),
      line('L9','ST6','V1','USD','KEY1','Component A','IR9','ST6','V1','USD','KEY1','Component A',50,'E9','Held duplicate component key','Held line'),
      line('L10','ST6','V1','USD','KEY1','Component A','IR10','ST6','V1','USD','KEY1','Component A',50,'E10','Held duplicate component key','Held line',0),
      ('R17','Unknown','ST7','V1','USD','','','','','','','','','','','','','Held record type','Held unclassified row','','','')]
    def matchkey(r):return [('C',crit(f'C{r}')),('D',crit(f'D{r}'))]
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOPQ']
      h=group_count([('B',q('Statement'))]+matchkey(r));l=group_count([('B',q('Line'))]+matchkey(r)+[('H',crit(H))])
      return ladder([(neg(valid_choice(B,['Statement','Line'])),'Held record type'),(countid('A',A)+'>1','Held duplicate row ID'),(missing(C,D,E,J),'Held missing inventory facts'),(neg(valid_choice(E,groups[:-1])),'Held unknown currency'),(allx(exact(B,q('Statement')),h+'>1'),'Held duplicate statement header'),(allx(exact(B,q('Statement')),anyx(neg(posint(F)),neg(intamount(G)),f'COUNTA(H{r}:I{r})>0',f'COUNTA(K{r}:Q{r})>0')),'Held invalid statement header'),(exact(B,q('Statement')),'Header valid'),(anyx(missing(H,I),f'COUNTA(F{r}:G{r})>0'),'Held invalid expected component'),(l+'>1','Held duplicate component key'),(missing(K,L,M,N,O,Q),'Held missing line evidence'),(anyx(neg(exact(C,K)),neg(exact(D,L)),neg(exact(E,M)),neg(exact(H,N)),neg(exact(I,O))),'Held observed line mismatch'),(neg(intamount(P)),'Held missing/invalid signed amount'),(countid('Q',Q)+'>1','Held repeated line evidence')],'Line valid')
    def hdr_ok(r):
      return group_count([('B',q('Statement'))]+matchkey(r)+[('E',crit(f'E{r}')),('R',q('Header valid'))])+'=1'
    def validset(r):
      allrows=group_count([('B',q('Line'))]+matchkey(r)); validrows=group_count([('B',q('Line'))]+matchkey(r)+[('E',crit(f'E{r}')),('R',q('Line valid'))])
      unknown=f'COUNTIFS({rng("C")},{crit(f"C{r}")},{rng("D")},{crit(f"D{r}")},{rng("S")},"Held unclassified row")'
      # S dependency would produce circular via itself; count unclassified raw B instead.
      unknown=f'COUNTIFS({rng("C")},{crit(f"C{r}")},{rng("D")},{crit(f"D{r}")})-COUNTIFS({rng("C")},{crit(f"C{r}")},{rng("D")},{crit(f"D{r}")},{rng("B")},"Line")-COUNTIFS({rng("C")},{crit(f"C{r}")},{rng("D")},{crit(f"D{r}")},{rng("B")},"Statement")'
      return allx(f'R{r}="Header valid"',allrows+f'=F{r}',validrows+f'=F{r}',f'({unknown})=0')
    def sumlines(r):return f'SUMIFS({rng("P")},{rng("C")},{crit(f"C{r}")},{rng("D")},{crit(f"D{r}")},{rng("E")},{crit(f"E{r}")},{rng("B")},"Line",{rng("R")},"Line valid")'
    def final(r):return f'IF(B{r}="Statement",IF(R{r}<>"Header valid","Held statement header",IF({validset(r)},IF({sumlines(r)}=G{r},"{good}","Statement total mismatch"),"Held incomplete line set")),IF(B{r}="Line",IF(AND(R{r}="Line valid",{hdr_ok(r)}),"Line matched","Held line"),"Held unclassified row"))'
    def mark(r,kind):
      z=f'COUNTIFS($B$6:B{r},{q(kind)},$C$6:C{r},{crit(f"C{r}")},$D$6:D{r},{crit(f"D{r}")}'+(f',$H$6:H{r},{crit(f"H{r}")}' if kind=='Line' else '')+')'
      fields=[f'C{r}',f'D{r}']+([f'H{r}'] if kind=='Line' else [])
      return f'IF(OR(B{r}<>{q(kind)},{missing(*fields)}),"",IF({z}=1,1,0))'
    n=f'SUM({rng("U")})';c=f'COUNTIFS({rng("U")},1,{rng("S")},"{good}")';mis=f'COUNTIFS({rng("U")},1,{rng("S")},"Statement total mismatch")'
    k=[metric('Known distinct statement keys','='+n,6,'i'),metric('Reconciled statement keys','='+c,2,'i'),metric('Comparable total mismatch keys','='+mis,1,'i'),metric('Held statement keys','='+n+'-'+c+'-'+mis,3,'i'),metric('Distinct inventoried component keys',f'=SUM({rng("V")})',9,'i'),metric('Held line rows','='+row_count('S','Held line'),4,'i'),metric('Held unclassified rows','='+row_count('S','Held unclassified row'),1,'i'),metric('Held unlinked header/line rows',f'=COUNTIFS({rng("B")},"Statement",{rng("S")},"Held*",{rng("U")},"")+COUNTIFS({rng("B")},"Line",{rng("S")},"Held*",{rng("V")},"")',0,'i')]
    def gs(r,j):
      num=f'COUNTIFS({rng("E")},B{r},{rng("U")},1,{rng("S")},"{good}")'
      mis=f'COUNTIFS({rng("E")},B{r},{rng("U")},1,{rng("S")},"Statement total mismatch")'
      den=f'COUNTIFS({rng("E")},B{r},{rng("U")},1)'
      return '='+[num,mis,den+'-'+num+'-'+mis][j]
    gv=lambda g,j:[[1,0,1,0],[0,1,0,0],[2,0,1,0]][j][groups.index(g)]
    return make('Utility Bill Line Total Evidence Reconcile','utility-bill-line-total-evidence-reconcile','Compare each authoritative statement total against its complete explicit inventoried signed component keys in the same currency.', ['Record ID','Record type','Statement ID','Statement revision','Declared currency','Required component count','Statement total minor units','Expected line key','Expected category alias','Inventory evidence','Observed statement ID','Observed revision','Observed currency','Observed line key','Observed category alias','Signed amount minor units','Observation evidence','Input review','Final review','Signed difference minor units','Known statement key marker','Known component key marker'],rows,{17:(review_guard(expr,'Q'),cached(17)),18:(checked_guard(final,'R'),cached(18)),19:(checked_guard(lambda r:f'IF(AND(B{r}="Statement",{validset(r)}),{sumlines(r)}-G{r},"")','R'),cached(19)),20:(checked_guard(lambda r:mark(r,'Statement'),'R'),cached(20)),21:(checked_guard(lambda r:mark(r,'Line'),'R'),cached(21))},{1:options(['Statement','Line']),4:options(groups[:-1]),5:integer(200),6:{'validate':'integer','criteria':'between','minimum':-100000000,'maximum':100000000},12:options(groups[:-1]),15:{'validate':'integer','criteria':'between','minimum':-100000000,'maximum':100000000}},{5:'i',6:'i',15:'i',19:'i',20:'i',21:'i'},k,groups,['Reconciled statement keys','Comparable mismatches','Held statement keys'],gs,gv,['Enter one Statement header per statement ID/version with exact declared currency, required positive component count, signed statement total integer minor units and evidence; leave component fields empty. Enter one Line row for each authoritative required component key/category and inventory evidence, repeated statement/version/currency, no header count/total. Enter explicit observed statement/version/currency/key/category, signed integer amount (zero allowed) and evidence. All required lines must be supplied; extra, duplicate, missing, mismatched or unknown records hold whole statement.','Difference is sum of valid signed lines minus declared total, only if complete exact line set and evidence. Known statement and component keys retained even missing administrative ID; unlinked and unclassified held separately. Chart counts keys by currency; amounts never pooled across currencies. No tariff, billing/legal/tax advice, dispute, actual financial details or payments.'],chart_title='Recorded Statement Review Keys by Currency')
if __name__=='__main__':
    funcs=[part,visit,offer,disposition,periods,statements]
    refs=['https://www.etsy.com/listing/1891831895/home-maintenance-log-google-sheets','https://payhip.com/b/fQFdR','https://www.jotform.com/form-templates/in-kind-donation-form','https://mlinjanastudios.com/goodledger/p/in-kind-donations-log','https://gsheetstemplates.com/templates/energy-utility-usage-tracker','https://beatthebill.com/tools/spreadsheets/utility-usage-log/']
    entries=[]
    for f,ref in zip(funcs,refs):
      e=f();e.update(workflow_family=e['slug'],demand_reference=ref,dedup_note='Other formats of this workflow are not additional independent workflow families.');entries.append(e)
    (OUT/'manifest.json').write_text(json.dumps(entries,indent=2)+'\n')
