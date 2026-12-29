#!/usr/bin/env python3
"""Six original event, peer review and named seat records spreadsheet templates by Peedeefff; requires XlsxWriter."""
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
            for word in ('Constraint satisfied','Order matched','Pair accepted','Review received','Entitlement valid','Release evidenced'):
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
def nonnegative(c):return valid_num(c,'0','100000',True)
def positive_int(c):return valid_num(c,'1','100000',True)
def record_chart(rows,groupidx,stateidx,groups,gcol,scol,states):
    return grouped(rows,groupidx,stateidx,groups,states,gcol,scol)
def seating():
    groups=['Together','Apart']; good='Constraint satisfied'
    rows=[
     ('R1','V1','G1','G2','Together','Confirmed','Confirmed','T1','T1','V1','V1','EA1','EA2',good),
     ('R2','V1','G3','G4','Apart','Confirmed','Confirmed','T2','T3','V1','V1','EA3','EA4',good),
     ('R3','V1','G5','G6','Together','Confirmed','Confirmed','T2','T3','V1','V1','EA5','EA6','Constraint violated'),
     ('R4','V1','G7','G8','Apart','Confirmed','Confirmed','T3','T3','V1','V1','EA7','EA8','Constraint violated'),
     ('R5','V1','G9','G10','Apart','Confirmed','Declined','T1','','V1','V1','EA9','EA10','Held attendance unresolved'),
     ('R6','V1','G11','G12','Together','Confirmed','Confirmed','T2','T2','V1','V0','EA11','EA12','Held wrong roster revision'),
     ('R7','V1','G13','G14','Together','Confirmed','Confirmed','T3','T3','V1','V1','EA13','EA14','Held repeated pair'),
     ('R8','V1','G14','G13','Apart','Confirmed','Confirmed','T3','T3','V1','V1','EA14','EA13','Held repeated pair'),
     ('R9','V1','G15','G15','Together','Confirmed','Confirmed','T1','T1','V1','V1','EA15','EA15','Held self pair'),
     ('','V1','G16','G17','Together','Confirmed','Confirmed','T2','T2','V1','V1','EA16','EA17','Held missing record ID'),
     ('R11','V1','G18','','Apart','Confirmed','Unknown','T2','','V1','','EA18','','Held missing pair facts')]
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M=[f'{c}{r}' for c in 'ABCDEFGHIJKLM']
      dup=group_count([('C',crit(C)),('D',crit(D))])+'+'+group_count([('C',crit(D)),('D',crit(C))])
      # Flattened roster evidence: repeat the exact same guest facts across both positions.
      def conflict(alias,state,table,ver,ev):
        n=countid('C',alias)+'+'+countid('D',alias)
        m=group_count([('C',crit(alias)),('F',crit(state)),('H',crit(table)),('J',crit(ver)),('L',crit(ev))])+'+'+group_count([('D',crit(alias)),('G',crit(state)),('I',crit(table)),('K',crit(ver)),('M',crit(ev))])
        return f'({n})<>({m})'
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,L,M),'Held missing pair facts'),(exact(C,D),'Held self pair'),(neg(valid_choice(E,groups)),'Held rule'),(dup+'>1','Held repeated pair'),(anyx(neg(exact(B,'$B$6')),neg(exact(B,J)),neg(exact(B,K))),'Held wrong roster revision'),(anyx(conflict(C,F,H,J,L),conflict(D,G,I,K,M)),'Held conflicting roster facts'),(anyx(neg(exact(F,q('Confirmed'))),neg(exact(G,q('Confirmed'))),missing(H,I)),'Held attendance unresolved'),(anyx(allx(exact(E,q('Together')),neg(exact(H,I))),allx(exact(E,q('Apart')),exact(H,I))),'Constraint violated')],good)
    k=[metric('Pair rows reviewed','='+all_assessed('N'),11,'i'),metric('Satisfied pair rows','='+row_count('N',good),2,'i'),metric('Violated pair rows','='+row_count('N','Constraint violated'),2,'i'),metric('Held rows','='+row_count('N','Held*'),7,'i')]
    gs,gv=record_chart(rows,4,13,groups,'E','N',[good,'Constraint violated','Held*'])
    return make('Event Seating Pair Constraint Audit','event-seating-pair-constraint-audit','Compare explicitly declared Together/Apart pairs against independently checked attending/seated roster facts in one event revision.', ['Rule row ID','Event roster revision','Guest A alias','Guest B alias','Rule','A attendance','B attendance','A table alias','B table alias','A roster revision','B roster revision','A roster evidence','B roster evidence','Review outcome'],rows,{13:(review_guard(expr,'M'),cached(13))},{4:options(groups),5:options(['Confirmed','Declined','Unknown']),6:options(['Confirmed','Declined','Unknown'])},{},k,groups,['Satisfied','Violated','Held'],gs,gv,['One event/roster revision per workbook, declared in B6. Only flatten facts after independently checking each guest alias occurs exactly once in authoritative roster and is confirmed/seated. Repeat exact attendance, table, revision and roster evidence for a guest across every pair position. Unknown or conflicting facts, repeated unordered pair (even conflicting rules), self pair held.','Pair review only, not complete roster/capacity audit; nonattending pairs not satisfied. No automatic assignments, real names, personal preferences, health, safety or venue suitability. Chart counts pair rows.'],chart_title='Recorded Pair Rule Review by Constraint')
def meals():
    groups=['Option A','Option B','Option C','Option D'];good='Guest confirmed'
    # Single event/version, row type Guest / Order. Guest alias in D, choice in F; order qty G.
    rows=[
     ('G1','Guest','V1','P1','Confirmed','Option A','','EG1',good,''),
     ('G2','Guest','V1','P2','Confirmed','Option A','','EG2',good,''),
     ('G3','Guest','V1','P3','Confirmed','Option B','','EG3',good,''),
     ('G4','Guest','V1','P4','Declined','None','','EG4','Declined recorded',''),
     ('G5','Guest','V1','P5','Confirmed','Pending','','EG5','Held unknown meal choice',''),
     ('G6','Guest','V1','P6','Confirmed','Option B','','EG6','Held duplicate guest',''),
     ('G7','Guest','V1','P6','Confirmed','Option B','','EG7','Held duplicate guest',''),
     ('G8','Guest','V0','P7','Confirmed','Option C','','EG8','Held wrong revision',''),
     ('O1','Order','V1','','','Option A',2,'EO1','Order valid','Order matched'),
     ('O2','Order','V1','','','Option B',0,'EO2','Order valid','Held unresolved guest roster'),
     ('','Order','V1','','','Option C',0,'EO3','Held missing record ID','Held order evidence'),
     ('O4','Order','V1','','','Option D','','EO4','Held invalid order quantity','Held order evidence')]
    def expr(r):
      A,B,C,D,E,F,G,H=[f'{c}{r}' for c in 'ABCDEFGH']
      dup=group_count([('B',q('Guest')),('D',crit(D))])
      orders=group_count([('B',q('Order')),('F',crit(F))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(neg(valid_choice(B,['Guest','Order'])),'Held record type'),(anyx(blank(C),neg(exact(C,'$C$6'))),'Held wrong revision'),(blank(H),'Held missing evidence'),(allx(exact(B,q('Guest')),blank(D)),'Held missing guest ID'),(allx(exact(B,q('Guest')),dup+'>1'),'Held duplicate guest'),(allx(exact(B,q('Guest')),neg(valid_choice(E,['Confirmed','Declined']))),'Held attendance'),(allx(exact(B,q('Guest')),neg(blank(G))),'Held unexpected order quantity'),(allx(exact(B,q('Guest')),exact(E,q('Declined'))),'Declined recorded'),(allx(exact(B,q('Guest')),exact(E,q('Confirmed')),exact(F,q('None'))),'No meal recorded'),(allx(exact(B,q('Guest')),neg(valid_choice(F,groups))),'Held unknown meal choice'),(exact(B,q('Guest')),good),(anyx(neg(blank(D)),neg(blank(E)),neg(valid_choice(F,groups))),'Held invalid order category'),(orders+'>1','Held duplicate order'),(neg(nonnegative(G)),'Held invalid order quantity')],'Order valid')
    def final(r):
      # All pending/unknown-category guests are unresolved globally; categorized holds only block that category.
      unknown=f'COUNTIFS({rng("B")},"Guest",{rng("I")},"Held*")-'+ '-'.join(f'COUNTIFS({rng("B")},"Guest",{rng("I")},"Held*",{rng("F")},{q(g)})' for g in groups)
      same=group_count([('B',q('Guest')),('I',q('Held*')),('F',crit(f'F{r}'))])
      exp=group_count([('B',q('Guest')),('I',q(good)),('F',crit(f'F{r}'))])
      # Order matched only when category has no unresolved guest and no pending unknown; update sample accordingly.
      return f'IF(B{r}<>"Order","",IF(I{r}<>"Order valid","Held order evidence",IF(OR(({unknown})>0,{same}>0),"Held unresolved guest roster",IF(G{r}={exp},"Order matched","Order count mismatch"))))'
    rows[8]=rows[8][:-1]+('Held unresolved guest roster',)
    k=[metric('Recorded confirmed meal choices','='+row_count('I',good),3,'i'),metric('Held guest rows',f'=COUNTIFS({rng("B")},"Guest",{rng("I")},"Held*")',4,'i'),metric('Known unique order categories',f'=SUMPRODUCT(--({rng("B")}="Order"),--({rng("F")}<>""),1/COUNTIF({rng("F")},{rng("F")}&""))',4,'i'),metric('Order rows matched','='+row_count('J','Order matched'),0,'i'),metric('Held order rows','='+row_count('J','Held*'),4,'i')]
    # Replace unique marker with dedicated calculated K (valid known category).
    def mark(r):return f'IF(AND(B{r}="Order",{valid_choice(f"F{r}",groups)}),IF(COUNTIFS($B$6:B{r},"Order",$F$6:F{r},{crit(f"F{r}")})=1,1,0),"")'
    rows=[x+(1 if x[1]=='Order' else '',) for x in rows];k[2]=metric('Known unique order categories',f'=SUM({rng("K")})',4,'i')
    def gs(r,j):
      known=f'COUNTIFS({rng("F")},B{r},{rng("B")},"Order")+COUNTIFS({rng("F")},B{r},{rng("B")},"Guest")'
      if j==0:return f'=IF({known}=0,"",COUNTIFS({rng("F")},B{r},{rng("I")},"{good}"))'
      return f'=IF(COUNTIFS({rng("F")},B{r},{rng("I")},"Order valid")<>1,"",SUMIFS({rng("G")},{rng("F")},B{r},{rng("I")},"Order valid"))'
    gv=lambda g,j:[[2,1,0,0],[2,0,'','']][j][groups.index(g)]
    return make('Event Confirmed Meal Count Reconcile','event-confirmed-meal-count-reconcile','Compare entered confirmed guest menu choices with one explicit final order count for each declared category, in one event revision.', ['Record ID','Record type','Event revision','Guest alias','Attendance','Menu option','Order count','Evidence alias','Input review','Order review','Known category marker'],rows,{8:(review_guard(expr,'H'),cached(8)),9:(checked_guard(final,'I'),cached(9)),10:(checked_guard(mark,'I'),cached(10))},{1:options(['Guest','Order']),4:options(['Confirmed','Declined','Unknown']),5:options(groups+['Pending','None']),6:integer(100000)},{6:'i',10:'i'},k,groups,['Recorded valid confirmed choices','Recorded valid order qty'],gs,gv,['Single event roster version C6; enter every authoritative guest once and every final order category once. Confirmed choice Option A–D, explicit None, or Pending; declined excluded. Order rows must have no guest fields and explicit nonnegative integer quantity (zero valid). Missing administrative ID on known order category retained but held. Duplicate IDs/categories or stale records held. Chart expected column is partial count of currently valid choices, not authoritative final quantity.','Pending/uncategorized held guest may affect any order and blocks all matching; categorized held guest blocks that category. Missing order evidence is blank, true zero numeric. No dietary, allergy, health, food advice, vendor contact, automated order or actual consumption claim.'],chart_title='Known Valid Choices vs Recorded Order (blank = no evidence)')
def allocation():
    groups=['P1','P2','P3','P4','P5']; good='Pair accepted'
    rows=[
     ('R1','Roster','V1','P1','Group A','Eligible',2,1,'','','ER1','Roster valid','Roster accepted',2,1,'Quota matched'),
     ('R2','Roster','V1','P2','Group B','Eligible',1,1,'','','ER2','Roster valid','Roster accepted',1,1,'Quota matched'),
     ('R3','Roster','V1','P3','Group B','Eligible',1,2,'','','ER3','Roster valid','Roster accepted',0,1,'Quota under/over'),
     ('R4','Roster','V1','P4','Group A','Ineligible',0,0,'','','ER4','Roster excluded','Roster excluded','','',''),
     ('','Roster','V1','P5','Group B','Eligible',1,1,'','','ER5','Held missing record ID','Held roster','','',''),
     ('P1','Pair','V1','','','','','','P1','P2','EP1','Pair input valid',good,'','',''),
     ('P2','Pair','V1','','','','','','P1','P3','EP2','Pair input valid',good,'','',''),
     ('P3','Pair','V1','','','','','','P2','P1','EP3','Pair input valid',good,'','',''),
     ('P4','Pair','V1','','','','','','P3','P3','EP4','Held self pair','Held pair','','',''),
     ('P5','Pair','V1','','','','','','P3','P2','EP5','Pair input valid','Held pair','','',''),
     ('P6','Pair','V1','','','','','','P3','P4','EP6','Pair input valid','Held pair','','',''),
     ('P7','Pair','V1','','','','','','P3','P5','EP7','Pair input valid','Held pair','','',''),
     ('P8','Pair','V0','','','','','','P2','P3','EP8','Held wrong revision','Held pair','','',''),
     ('P9','Pair','V1','','','','','','P2','P3','EP9','Held duplicate ordered pair','Held pair','','',''),
     ('','Pair','V1','','','','','','P3','P1','EP10','Held missing record ID','Held pair','','','')]
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K=[f'{c}{r}' for c in 'ABCDEFGHIJK']
      ro=group_count([('B',q('Roster')),('D',crit(D))])
      pa=group_count([('B',q('Pair')),('I',crit(I)),('J',crit(J))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(anyx(blank(C),neg(exact(C,'$C$6'))),'Held wrong revision'),(blank(K),'Held missing evidence'),(neg(valid_choice(B,['Roster','Pair'])),'Held row type'),(allx(exact(B,q('Roster')),anyx(missing(D,E),neg(valid_choice(F,['Eligible','Ineligible'])),neg(nonnegative(G)),neg(nonnegative(H)),f'COUNTA(I{r}:J{r})>0')),'Held invalid roster'),(allx(exact(B,q('Roster')),ro+'>1'),'Held duplicate roster'),(allx(exact(B,q('Roster')),exact(F,q('Ineligible')),anyx(G+'<>0',H+'<>0')),'Held excluded quota'),(allx(exact(B,q('Roster')),exact(F,q('Ineligible'))),'Roster excluded'),(exact(B,q('Roster')),'Roster valid'),(anyx(missing(I,J),f'COUNTA(D{r}:H{r})>0'),'Held invalid pair'),(exact(I,J),'Held self pair'),(pa+'>1','Held duplicate ordered pair')],'Pair input valid')
    def final(r):
      ri=group_count([('D',crit(f'I{r}')),('L',q('Roster valid'))]); rj=group_count([('D',crit(f'J{r}')),('L',q('Roster valid'))])
      # Explicit group restriction, use COUNTIFS to detect shared group via lookup.
      gi=f'IFERROR(INDEX({rng("E")},MATCH(I{r},{rng("D")},0)),"")'
      gj=f'IFERROR(INDEX({rng("E")},MATCH(J{r},{rng("D")},0)),"")'
      return f'IF(B{r}="Roster",IF(L{r}="Roster valid","Roster accepted",IF(L{r}="Roster excluded","Roster excluded","Held roster")),IF(AND(L{r}="Pair input valid",{ri}=1,{rj}=1,NOT(EXACT({gi},{gj}))),"{good}","Held pair"))'
    def num(r,j):
      return f'IF(M{r}="Roster accepted",COUNTIFS({rng("M")},"{good}",{rng("I" if j==0 else "J")},{crit(f"D{r}")}),"")'
    def quota(r):return f'IF(M{r}="Roster accepted",IF(AND(G{r}=N{r},H{r}=O{r}),"Quota matched","Quota under/over"),"")'
    rows=[x+((0,0,0,0) if x[0] in ('R1','R2') else (1,1,0,0) if x[0]=='R3' else ('','','','')) for x in rows]
    k=[metric('Eligible roster rows accepted','='+row_count('M','Roster accepted'),3,'i'),metric('Accepted directed pair rows','='+row_count('M',good),3,'i'),metric('Held pair rows','='+row_count('M','Held pair'),7,'i'),metric('Roster quotas exactly matched','='+row_count('P','Quota matched'),2,'i'),metric('Roster quotas under / over','='+row_count('P','Quota under/over'),1,'i'),metric('Held roster rows','='+row_count('M','Held roster'),1,'i'),metric('Unfilled outgoing slots',f'=SUM({rng("Q")})',1,'i'),metric('Unfilled incoming slots',f'=SUM({rng("R")})',1,'i')]
    def gs(r,j):
      c=f'COUNTIFS({rng("D")},B{r},{rng("M")},"Roster accepted")';col='N' if j==0 else 'O'
      return f'=IF({c}<>1,"",SUMIFS({rng(col)},{rng("D")},B{r},{rng("M")},"Roster accepted"))'
    gv=lambda g,j:[[2,1,0,'',''],[1,1,1,'','']][j][groups.index(g)]
    return make('Peer Review Pair Allocation Coverage','peer-review-pair-allocation-coverage','Audit directed proposed review pairs against an explicit eligible roster with required incoming/outgoing quotas in one project round revision.', ['Record ID','Record type','Project-round revision','Roster person alias','Declared group','Eligibility','Required outgoing','Required incoming','Pair reviewer alias','Pair author alias','Evidence alias','Input review','Final review','Valid outgoing count','Valid incoming count','Quota review','Unfilled outgoing','Unfilled incoming','Excess outgoing','Excess incoming'],rows,{11:(review_guard(expr,'K'),cached(11)),12:(checked_guard(final,'L'),cached(12)),13:(checked_guard(lambda r:num(r,0),'M'),cached(13)),14:(checked_guard(lambda r:num(r,1),'M'),cached(14)),15:(checked_guard(quota,'M'),cached(15)),16:(checked_guard(lambda r:f'IF(M{r}="Roster accepted",MAX(0,G{r}-N{r}),"")','M'),cached(16)),17:(checked_guard(lambda r:f'IF(M{r}="Roster accepted",MAX(0,H{r}-O{r}),"")','M'),cached(17)),18:(checked_guard(lambda r:f'IF(M{r}="Roster accepted",MAX(0,N{r}-G{r}),"")','M'),cached(18)),19:(checked_guard(lambda r:f'IF(M{r}="Roster accepted",MAX(0,O{r}-H{r}),"")','M'),cached(19))},{1:options(['Roster','Pair']),5:options(['Eligible','Ineligible']),6:integer(100000),7:integer(100000)},{6:'i',7:'i',13:'i',14:'i',16:'i',17:'i',18:'i',19:'i'},k,groups,['Accepted outgoing','Accepted incoming'],gs,gv,['Single project-round revision C6; enter authoritative roster first (one alias and group per person; explicit nonnegative incoming/outgoing quotas). This version always excludes same-group and self-review pairs; ineligible rows require zero quotas, not eligible denominator. Record independently proposed directed pair reviewer and author, one row per distinct ordered pair, proof alias. Missing administrative ID on known roster person holds eligibility; not silently included.','Counts accepted distinct directed pairs per accepted roster person, then compare explicit quotas. Held pairs contribute no quota counts; over or under never silently matched. Chart aliases editable; blank unknown/ineligible, numeric zero accepted roster with none. No assignments sent, grade, ability ranking, personal information or anonymity guarantee.'],chart_title='Accepted Directed Pair Counts by Eligible Alias')
def submissions():
    groups=['Round A','Round B','Round C','Round D'];good='Review received';t=T(2027,1,10,12)
    rows=[
     ('R1','Round A','V1','PAIR1','REV1','Required','PAIR1','V1','REV1','Received',t,'EV1',good,1),
     ('R2','Round A','V1','PAIR2','REV1','Required','','','','Missing',None,'','Missing receipt',1),
     ('R3','Round A','V1','PAIR3','REV2','Required','PAIR3','V1','REV1','Received',t,'EV3','Held wrong pair/revision',1),
     ('R4','Round B','V1','PAIR4','REV1','Required','PAIR4','V1','REV1','Received',T(2027,1,18,12),'EV4','Held after cutoff',1),
     ('R5','Round B','V1','PAIR5','REV1','Required','PAIR5','V1','REV1','Received',t,'EV5','Held duplicate required pair',1),
     ('R6','Round B','V1','PAIR5','REV1','Required','PAIR5','V1','REV1','Received',t,'EV6','Held duplicate required pair',0),
     ('R7','Round C','V2','PAIR6','REV1','Optional','PAIR6','V2','REV1','Received',t,'EV7',good,''),
     ('R8','Round C','V2','PAIR7','REV1','Required','PAIR7','V2','REV1','Unknown',None,'','Held unverified receipt',1),
     ('','Round A','V1','PAIR8','REV1','Required','PAIR8','V1','REV1','Received',t,'EV8','Held missing record ID',1),
     ('R10','Round C','V2','','REV1','Required','','','','Missing',None,'','Held incomplete pair key','')]
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L=[f'{c}{r}' for c in 'ABCDEFGHIJKL']
      dup=group_count([('B',crit(B)),('C',crit(C)),('D',crit(D))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,E),'Held incomplete pair key'),(dup+'>1','Held duplicate required pair'),(neg(valid_choice(F,['Required','Optional'])),'Held role'),(allx(exact(J,q('Missing')),anyx(f'COUNTA(G{r}:I{r})>0',f'COUNTA(K{r}:L{r})>0')),'Held contradictory missing receipt'),(exact(J,q('Missing')),'Missing receipt'),(neg(exact(J,q('Received'))),'Held unverified receipt'),(missing(G,H,I,K,L),'Held incomplete receipt'),(anyx(neg(exact(D,G)),neg(exact(C,H)),neg(exact(E,I))),'Held wrong pair/revision'),(countid('L',L)+'>1','Held repeated evidence'),(anyx(neg(tsvalid(K)),neg(tsvalid('Dashboard!$C$3'))),'Held invalid timestamp'),(K+'>Dashboard!$C$3','Held after cutoff')],good)
    def mark(r):
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$C$6:C{r},{crit(f"C{r}")},$D$6:D{r},{crit(f"D{r}")},$F$6:F{r},"Required")'
      return f'IF(OR(F{r}<>"Required",{missing(f"B{r}",f"C{r}",f"D{r}")}),"",IF({z}=1,1,0))'
    n=f'SUM({rng("N")})'; c=f'COUNTIFS({rng("N")},1,{rng("M")},"{good}")'
    k=[metric('Distinct required pair keys','='+n,7,'i'),metric('Receipt evidenced required pairs','='+c,1,'i'),metric('Required pairs without valid receipt','='+n+'-'+c,6,'i'),metric('Required receipt fraction',f'=IF({n}=0,"",{c}/{n})',1/7,'p'),metric('Late receipt rows','='+row_count('M','Held after cutoff'),1,'i'),metric('Held review rows','='+row_count('M','Held*'),7,'i')]
    def gs(r,j):
      d=f'SUMIF({rng("B")},B{r},{rng("N")})';v=f'COUNTIFS({rng("B")},B{r},{rng("N")},1,{rng("M")},"{good}")'
      return f'=IF({d}=0,"",{v}/{d})'
    gv=lambda g,j:[.25,0,0,''][groups.index(g)]
    return make('Peer Review Assignment Submission Reconcile','peer-review-assignment-submission-reconcile','Compare versioned required pair/draft records with explicit same-pair/version feedback receipt and UTC cutoff.', ['Record ID','Project-round alias','Round revision','Required pair ID','Expected draft revision','Inventory role','Observed pair ID','Observed round revision','Observed draft revision','Receipt state','Receipt UTC','Receipt evidence','Review outcome','Required key marker'],rows,{12:(review_guard(expr,'L'),cached(12)),13:(checked_guard(mark,'M'),cached(13))},{0:{'validate':'length','criteria':'less than or equal to','value':80},5:options(['Required','Optional']),9:options(['Received','Missing','Unknown']),10:tsopt()},{10:'ts',13:'i'},k,groups,['Required receipt fraction'],gs,gv,['One row per authoritative project-round/revision and required pair alias; expected draft revision is a required baseline fact, not inferred. Include each required pair even if feedback absent. Optional excluded. Received requires exact pair, round revision, draft revision, unique evidence and explicit timestamp at or before UTC cutoff. Duplicate pair across drafts held; missing administrative ID keeps valid known required logical key but cannot match.','Missing or late receipt is not proof of non-submission; this compares supplied records only. Unknown/unverified not completed. No feedback text, grading, sentiment, learner names, contact or anonymity guarantee. Chart group labels editable.'],asof=CUT,chart_title='Recorded Required Receipt Coverage (blank = no keys)',chart_pct=True)
def seats():
    groups=['Plan A','Plan B','Plan C','Plan D','Plan E','Plan F'];t=T(2027,1,10,12)
    rows=[
     ('R1','Plan','V1','Plan A',1,'','','',t,'EP1','Plan valid','Plan over allowance',2,-1),
     ('R2','Plan','V1','Plan B',3,'','','',t,'EP2','Plan valid','Held unresolved seat records',1,''),
     ('R3','Plan','V1','Plan C',0,'','','',t,'EP3','Plan valid','Plan balanced',0,0),
     ('','Plan','V1','Plan D',2,'','','',t,'EP4','Held missing record ID','Held plan evidence','',''),
     ('R5','Plan','V1','Plan E',3,'','','',t,'EP5','Plan valid','Plan under allowance',1,2),
     ('S1','Seat','V1','Plan A','','SA1','U1','Active',t,'ES1','Seat valid','Active accepted','',''),
     ('S2','Seat','V1','Plan A','','SA2','U2','Active',t,'ES2','Seat valid','Active accepted','',''),
     ('S3','Seat','V1','Plan B','','SB1','U3','Active',t,'ES3','Seat valid','Active accepted','',''),
     ('S4','Seat','V1','Plan B','','SB2','U4','Pending',t,'ES4','Held pending/unknown state','Held seat','',''),
     ('S5','Seat','V1','Plan B','','SB3','U5','Active',t,'ES5','Held duplicate active user','Held seat','',''),
     ('S6','Seat','V1','Plan B','','SB4','U5','Active',t,'ES6','Held duplicate active user','Held seat','',''),
     ('S7','Seat','V1','Plan C','','SC1','U6','Inactive',t,'ES7','Seat valid','Inactive accepted','',''),
     ('S8','Seat','V1','Plan D','','SD1','U7','Active',t,'ES8','Seat valid','Held seat','',''),
     ('S9','Seat','V1','Plan E','','SE1','U8','Active',t,'ES9','Seat valid','Active accepted','',''),
     ('S10','Seat','V1','Plan F','','SF1','U9','Active',t,'ES10','Seat valid','Held seat','','')]
    def expr(r):
      A,B,C,D,E,F,G,H,I,J=[f'{c}{r}' for c in 'ABCDEFGHIJ']
      pd=group_count([('B',q('Plan')),('D',crit(D))])
      sd=group_count([('B',q('Seat')),('F',crit(F))])
      ud=group_count([('B',q('Seat')),('D',crit(D)),('G',crit(G)),('H',q('Active'))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(neg(valid_choice(B,['Plan','Seat'])),'Held record type'),(anyx(blank(C),neg(exact(C,'$C$6'))),'Held wrong revision'),(missing(D,I,J),'Held incomplete evidence'),(anyx(neg(tsvalid(I)),neg(tsvalid('Dashboard!$C$3')),I+'>Dashboard!$C$3'),'Held observation timestamp'),(allx(exact(B,q('Plan')),anyx(neg(nonnegative(E)),f'COUNTA(F{r}:H{r})>0')),'Held invalid entitlement'),(allx(exact(B,q('Plan')),pd+'>1'),'Held duplicate plan'),(exact(B,q('Plan')),'Plan valid'),(anyx(missing(F,G),neg(blank(E))),'Held invalid seat fields'),(sd+'>1','Held duplicate seat'),(neg(valid_choice(H,['Active','Inactive'])),'Held pending/unknown state'),(allx(exact(H,q('Active')),ud+'>1'),'Held duplicate active user')],'Seat valid')
    def final(r):
      plan=group_count([('D',crit(f'D{r}')),('K',q('Plan valid'))])
      ac=group_count([('D',crit(f'D{r}')),('B',q('Seat')),('K',q('Seat valid')),('H',q('Active'))])
      held=group_count([('D',crit(f'D{r}')),('B',q('Seat')),('K',q('Held*'))])
      unknown=group_count([('B',q('Seat')),('D',q('')),('K',q('Held*'))])
      return f'IF(B{r}="Plan",IF(K{r}<>"Plan valid","Held plan evidence",IF(OR({held}>0,{unknown}>0),"Held unresolved seat records",IF({ac}>E{r},"Plan over allowance",IF({ac}=E{r},"Plan balanced","Plan under allowance")))),IF(AND(K{r}="Seat valid",{plan}=1),IF(H{r}="Active","Active accepted","Inactive accepted"),"Held seat"))'
    def active(r):return f'IF(K{r}="Plan valid",COUNTIFS({rng("D")},{crit(f"D{r}")},{rng("L")},"Active accepted"),"")'
    def net(r):return f'IF(OR(L{r}="Plan balanced",L{r}="Plan under allowance",L{r}="Plan over allowance"),E{r}-M{r},"")'
    k=[metric('Validly recorded plans','='+row_count('K','Plan valid'),4,'i'),metric('Accepted active seat rows','='+row_count('L','Active accepted'),4,'i'),metric('Held seat rows','='+row_count('L','Held seat'),5,'i'),metric('Plans over allowance','='+row_count('L','Plan over allowance'),1,'i'),metric('Held plan rows','='+row_count('L','Held*')+'-'+row_count('L','Held seat'),2,'i')]
    def gs(r,j):
      c=f'COUNTIFS({rng("D")},B{r},{rng("K")},"Plan valid")';col='E' if j==0 else 'M'
      return f'=IF({c}<>1,"",SUMIFS({rng(col)},{rng("D")},B{r},{rng("K")},"Plan valid"))'
    gv=lambda g,j:[[1,3,0,'',3,''],[2,1,0,'',1,'']][j][groups.index(g)]
    return make('Software Named Seat Entitlement Audit','software-named-seat-entitlement-audit','Compare manually approved named-seat allowance against explicit recorded seat state, version and as-of UTC cutoff.', ['Record ID','Record type','Workspace policy revision','Plan alias','Approved allowance','Seat alias','User alias','Seat state','Observed UTC','Evidence alias','Input review','Final review','Valid active count','Allowance minus active'],rows,{10:(review_guard(expr,'J'),cached(10)),11:(checked_guard(final,'K'),cached(11)),12:(checked_guard(active,'K'),cached(12)),13:(checked_guard(net,'L'),cached(13))},{1:options(['Plan','Seat']),4:integer(100000),7:options(['Active','Inactive','Pending','Unknown']),8:tsopt()},{4:'i',8:'ts',12:'i',13:'i'},k,groups,['Declared allowance','Accepted active seats'],gs,gv,['One workspace/software-plan policy version C6, declared named-user count policy: only explicitly Active consumes; Inactive does not, Pending/Unknown held. One Plan row per approved allowance and date, one Seat row per recorded unique seat alias and user. Distinct plans separate; duplicate active user in same plan held. Nonnegative allowance including zero. Every receipt at/before UTC cutoff. Unknown plan holds corresponding seat.','Accepted active totals are partial if held records remain; allowance-minus-active shown only when plan valid and no unresolved assigned rows. Positive values are not definitive free seats beyond supplied snapshot. No license policy interpretation, real credentials, admin access, purchase, revocation, billing or compliance claim. Chart plan labels editable.'],asof=CUT,chart_title='Recorded Allowance vs Accepted Active Rows (blank = no valid plan)')
def releases():
    groups=['Plan A','Plan B','Plan C','Plan D'];good='Release evidenced';start=T(2027,1,8,9);t=T(2027,1,10,12)
    rows=[
     ('R1','Plan A','V1','S1','U1',start,'Req1','Plan A','V1','S1','U1','Released',t,'EV1',good,1),
     ('R2','Plan A','V1','S2','U2',start,'Req2','','','','','Pending',None,'','Held pending release',1),
     ('R3','Plan A','V1','S3','U3',start,'Req3','Plan A','V1','S3','U3','Active',t,'EV3','Held contrary active record',1),
     ('R4','Plan B','V1','S4','U4',start,'Req4','Plan B','V0','S4','U4','Released',t,'EV4','Held release key mismatch',1),
     ('R5','Plan B','V1','S5','U5',start,'Req5','Plan B','V1','S5','U5','Released',T(2027,1,7,9),'EV5','Held outside release window',1),
     ('R6','Plan B','V1','S6','U6',start,'Req6','Plan B','V1','S6','U6','Released',T(2027,1,20,9),'EV6','Held outside release window',1),
     ('R7','Plan C','V2','S7','U7',start,'Req7','Plan C','V2','S7','U7','Released',t,'EV7','Held duplicate release requirement',1),
     ('R8','Plan C','V2','S7','U7',start,'Req7','Plan C','V2','S7','U7','Released',t,'EV8','Held duplicate release requirement',0),
     ('','Plan A','V1','S8','U8',start,'Req8','Plan A','V1','S8','U8','Released',t,'EV9','Held missing record ID',1),
     ('R10','Plan C','V2','','U9',start,'Req9','','','','','Unknown',None,'','Held incomplete requirement','')]
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N=[f'{c}{r}' for c in 'ABCDEFGHIJKLMN']
      dup=group_count([('B',crit(B)),('C',crit(C)),('D',crit(D))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,E,F,G),'Held incomplete requirement'),(dup+'>1','Held duplicate release requirement'),(anyx(neg(tsvalid(F)),neg(tsvalid('Dashboard!$C$3')),F+'>Dashboard!$C$3'),'Held invalid requirement window'),(exact(L,q('Active')),'Held contrary active record'),(neg(exact(L,q('Released'))),'Held pending release'),(missing(H,I,J,K,M,N),'Held missing release evidence'),(anyx(neg(exact(B,H)),neg(exact(C,I)),neg(exact(D,J)),neg(exact(E,K))),'Held release key mismatch'),(countid('N',N)+'>1','Held repeated release evidence'),(anyx(neg(tsvalid(M)),M+'<'+F,M+'>Dashboard!$C$3'),'Held outside release window')],good)
    def mark(r):
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$C$6:C{r},{crit(f"C{r}")},$D$6:D{r},{crit(f"D{r}")})'
      return f'IF({missing(f"B{r}",f"C{r}",f"D{r}")},"",IF({z}=1,1,0))'
    n=f'SUM({rng("P")})';c=f'COUNTIFS({rng("P")},1,{rng("O")},"{good}")'
    k=[metric('Distinct release requirement keys','='+n,8,'i'),metric('Requirements evidenced released','='+c,1,'i'),metric('Outstanding evidence keys','='+n+'-'+c,7,'i'),metric('Release evidence fraction',f'=IF({n}=0,"",{c}/{n})',1/8,'p'),metric('Held review rows','='+row_count('O','Held*'),9,'i')]
    def gs(r,j):
      den=f'SUMIF({rng("B")},B{r},{rng("P")})';num=f'COUNTIFS({rng("B")},B{r},{rng("P")},1,{rng("O")},"{good}")'
      return f'=IF({den}=0,"",{num}/{den})'
    gv=lambda g,j:[.25,0,0,''][groups.index(g)]
    return make('Software Seat Release Evidence Reconcile','software-seat-release-evidence-reconcile','Review recorded release evidence for exact approved plan/version/seat/user requirement within explicit UTC window.', ['Record ID','Expected plan alias','Expected policy revision','Expected seat alias','Expected user alias','Approved effective UTC','Requirement evidence','Observed plan alias','Observed revision','Observed seat alias','Observed user alias','Observed state','Release event UTC','Release evidence alias','Review outcome','Required key marker'],rows,{14:(review_guard(expr,'N'),cached(14)),15:(checked_guard(mark,'O'),cached(15))},{5:tsopt(),11:options(['Released','Active','Pending','Unknown']),12:tsopt()},{5:'ts',12:'ts',15:'i'},k,groups,['Release evidence fraction'],gs,gv,['One row per declared plan/version/seat alias and expected named user. Explicit approved requirement evidence and effective UTC must precede or equal recorded release UTC; both no later than cutoff. Record exact plan/revision/seat/user and unique release evidence only when Released. Active contrary observation, pending, unknown, wrong key, duplicates or early/late event held.','Known required logical key remains denominator even when administrative ID missing; absent seat key separately held. Zero required keys blank. No actual license changes, access revocations, credentials, employment or compliance determinations. Chart plan labels editable.'],asof=CUT,chart_title='Recorded Release Evidence Coverage (blank = no keys)',chart_pct=True)
if __name__=='__main__':
    funcs=[seating,meals,allocation,submissions,seats,releases]
    refs=['https://bigdaybinder.com/product/wedding-guest-seating-spreadsheet-pack/','https://gridhaven.gumroad.com/l/fpfsr','https://tlc.sols.asu.edu/support/canvas/canvas-peer-review-activities','https://www.jotform.com/form-templates/project-based-learning-peer-evaluation-form','https://orafiles.com/products/software-license-tracker','https://gsheetstemplates.com/templates/it-asset-license-tracker']
    results=[]
    for f,ref in zip(funcs,refs):
      e=f();e.update(workflow_family=e['slug'],demand_reference=ref,dedup_note='Other formats of this workflow are not additional independent workflow families.');results.append(e)
    (OUT/'manifest.json').write_text(json.dumps(results,indent=2)+'\n')
