#!/usr/bin/env python3
"""Six original catalog, rental and newsletter evidence records spreadsheet templates by Peedeefff; requires XlsxWriter."""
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
            for word in ('Mapping matched','Price matched','Task evidenced','Count matched','Block matched','Link matched'):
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
    chart.set_size({'width':565 if slug=='rental-linen-state-count-reconcile' else 640,'height':340});dash.insert_chart('G5' if slug=='rental-linen-state-count-reconcile' else 'F5',chart)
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
def held_count(c):return row_count(c,'Held*')
def turnover():
    groups=['Turn A','Turn B','Turn C','Turn D','Turn E','Turn F'];good='Task evidenced'
    s=T(2027,1,10,10);e=T(2027,1,10,14);a=T(2027,1,10,11);b=T(2027,1,10,12);c=T(2027,1,10,13)
    # A admin, B property C turn D version E expected count F task G resource H opening I ending J inventory K obs property L turn M rev N task O start P end Q evidence R input S interval outcome T aggregate U task marker V turnover marker
    rows=[
     ('R1','Prop A','Turn A','V1',2,'T1','Res1',s,e,'REQ1','Prop A','Turn A','V1','T1',s,a,'EV1','Input valid',good,'Complete task evidence',1,1),
     ('R2','Prop A','Turn A','V1',2,'T2','Res1',s,e,'REQ2','Prop A','Turn A','V1','T2',a,b,'EV2','Input valid',good,'Complete task evidence',1,0),
     ('R3','Prop B','Turn B','V1',2,'T1','Res2',s,e,'REQ3','Prop B','Turn B','V1','T1',s,b,'EV3','Input valid','Held shared-resource overlap','Held incomplete turnover',1,1),
     ('R4','Prop B','Turn B','V1',2,'T2','Res2',s,e,'REQ4','Prop B','Turn B','V1','T2',a,c,'EV4','Input valid','Held shared-resource overlap','Held incomplete turnover',1,0),
     ('R5','Prop C','Turn C','V1',1,'T1','',s,e,'REQ5','Prop C','Turn C','V1','T1',b,b,'EV5','Held invalid/outside interval','Held invalid/outside interval','Held incomplete turnover',1,1),
     ('R6','Prop D','Turn D','V1',1,'T1','Res3',s,e,'REQ6','Prop D','Turn D','V0','T1',a,b,'EV6','Held observed key mismatch','Held observed key mismatch','Held incomplete turnover',1,1),
     ('','Prop E','Turn E','V1',1,'T1','Res4',s,e,'REQ7','Prop E','Turn E','V1','T1',a,b,'EV7','Held missing record ID','Held missing record ID','Held incomplete turnover',1,1),
     ('R8','Prop F','Turn F','V1',2,'T1','Res5',s,e,'REQ8','Prop F','Turn F','V1','T1',a,b,'EV8','Input valid',good,'Held incomplete turnover',1,1),
     ('R9','Prop F','Turn F','V1',2,'T2','Res6',s,e,'REQ9','','','','',None,None,'','Held missing observation','Held missing observation','Held incomplete turnover',1,0),
     ('R10','Prop F','Turn F','V1',2,'','Res6',s,e,'REQ10','','','','',None,None,'','Held missing task key','Held missing task key','Held incomplete turnover','',0)]
    def key(r):return [(x,crit(f'{x}{r}')) for x in 'BCD']
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q=[f'{x}{r}' for x in 'ABCDEFGHIJKLMNOPQ']
      n=group_count([('B',crit(B)),('C',crit(C))]);same=group_count(key(r)+[('E',E),('H',H),('I',I)])
      dup=group_count(key(r)+[('F',crit(F))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,F,J),'Held missing task key'),(anyx(neg(positiveint(E,'200')),neg(tsvalid(H)),neg(tsvalid(I)),H+'>='+I),'Held invalid declared window'),(n+'<>'+same,'Held conflicting turnover inventory'),(dup+'>1','Held duplicate required task'),(missing(K,L,M,N,O,P,Q),'Held missing observation'),(anyx(neg(exact(B,K)),neg(exact(C,L)),neg(exact(D,M)),neg(exact(F,N))),'Held observed key mismatch'),(anyx(neg(tsvalid(O)),neg(tsvalid(P)),O+'>='+P,O+'<'+H,P+'>'+I),'Held invalid/outside interval'),(countid('Q',Q)+'>1','Held repeated task evidence')],'Input valid')
    def interval(r):
      # Compare all input-valid rows for the same explicit resource alias, across the tracker, when dates overlap.
      count=group_count([('G',crit(f'G{r}')),('R',q('Input valid')),('O',f'"<"&P{r}'),('P',f'">"&O{r}')])
      return f'IF(R{r}<>"Input valid",R{r},IF(AND(LEN(TRIM(G{r}&""))>0,{count}>1),"Held shared-resource overlap","{good}"))'
    def aggregate(r):
      n=group_count(key(r));v=group_count(key(r)+[('S',q(good))])
      return f'IF(OR({missing(f"B{r}",f"C{r}",f"D{r}")},NOT({positiveint(f"E{r}","200")}),{n}<>E{r},{v}<>E{r}),"Held incomplete turnover","Complete task evidence")'
    def mark(r,task):
      cs='BCDF' if task else 'BCD';z='COUNTIFS('+','.join(f'${c}$6:{c}{r},{crit(f"{c}{r}")}' for c in cs)+')'
      return f'IF({missing(*(f"{c}{r}" for c in cs))},"",IF({z}=1,1,0))'
    n=f'SUM({rng("U")})';c=f'COUNTIFS({rng("U")},1,{rng("S")},"{good}")';en=f'SUM({rng("V")})';ec=f'COUNTIFS({rng("V")},1,{rng("T")},"Complete task evidence")'
    k=[metric('Known required task keys','='+n,9,'i'),metric('Task keys evidenced','='+c,3,'i'),metric('Required task keys not evidenced','='+n+'-'+c,6,'i'),metric('Known turnover keys','='+en,6,'i'),metric('Complete turnover task sets','='+ec,1,'i'),metric('Held task review rows','='+held_count('S'),7,'i'),metric('Shared-resource overlap rows','='+row_count('S','Held shared-resource overlap'),2,'i')]
    def gs(r,j):
      den=f'SUMIF({rng("C")},B{r},{rng("U")})';num=f'COUNTIFS({rng("C")},B{r},{rng("U")},1,{rng("S")},"{good}")'
      return '='+num if j==0 else '='+den+'-'+num
    gv=lambda g,j:[[2,0,0,0,0,1],[0,2,1,1,1,1]][j][groups.index(g)]
    return make('Rental Turnover Window Task Time Evidence','rental-turnover-window-task-time-evidence','Audit recorded required task intervals against explicitly declared synthetic turnover UTC windows and revisions.', ['Row ID','Property alias','Turnover alias','Expected revision','Required task count','Task alias','Optional shared resource alias','Window opening UTC','Window end exclusive UTC','Inventory evidence','Observed property','Observed turnover','Observed revision','Observed task','Task start UTC','Task end exclusive UTC','Task evidence','Input review','Task review','Turnover review','Known task marker','Known turnover marker'],rows,{17:(review_guard(expr,'Q'),cached(17)),18:(checked_guard(interval,'R'),cached(18)),19:(checked_guard(aggregate,'R'),cached(19)),20:(checked_guard(lambda r:mark(r,True),'R'),cached(20)),21:(checked_guard(lambda r:mark(r,False),'R'),cached(21))},{4:integer(200),7:tsopt(),8:tsopt(),14:tsopt(),15:tsopt()},{4:'i',7:'ts',8:'ts',14:'ts',15:'ts',20:'i',21:'i'},k,groups,['Task keys evidenced','Other known task keys'],gs,gv,['One declared current revision per property/turnover alias; repeat identical UTC [opening,end) window and required task count, one distinct expected task per row. Complete explicit inventory required; observed property/turnover/revision/task, start/end and unique evidence exact. Positive-length task interval wholly inside window; end equal to window end allowed, adjacent intervals do not overlap.','Optional shared resource alias must be globally meaningful across workbook: overlapping input-valid task intervals of the same nonblank alias held for both; blank resource does not assert absence of overlap. Complete set only if all expected keys and evidence valid. Known logical task survives missing admin ID. No guest/cleaner identities, addresses, bookings, cleaning instructions, safety or actual readiness claim.'],chart_title='Recorded Required Task Evidence by Turnover')
def linen():
    groups=['piece','set','bundle'];good='Count matched'
    # key tuple observed once for all explicit buckets, unique evidence for each.
    def row(id,prop,snap,v,kind,u,total,ref,op,os,ov,ok,ou,clean,ce,use,ue,away,ae,withdraw,we,status,count='',dif='',mark=''):
      return(id,prop,snap,v,kind,u,total,ref,op,os,ov,ok,ou,clean,ce,use,ue,away,ae,withdraw,we,status,count,dif,mark)
    rows=[
     row('R1','P1','S1','V1','Kind A','piece',10,'REQ1','P1','S1','V1','Kind A','piece',4,'E1',3,'E2',2,'E3',1,'E4',good,10,0,1),
     row('R2','P1','S1','V1','Kind B','piece',8,'REQ2','P1','S1','V1','Kind B','piece',2,'E5',2,'E6',3,'E7',0,'E8','Count mismatch',7,-1,1),
     row('R3','P2','S1','V1','Kind A','set',0,'REQ3','P2','S1','V1','Kind A','set',0,'E9',0,'E10',0,'E11',0,'E12',good,0,0,1),
     row('R4','P3','S1','V1','Kind A','piece',6,'REQ4','P3','S1','V1','Kind A','piece',3,'E13',2,'E14','','',1,'E16','Held missing bucket evidence','','',1),
     row('R5','P4','S1','V1','Kind A','piece',6,'REQ5','P4','S1','V1','Kind A','piece',3,'E17',2,'E18',0,'E19',1,'E20','Held duplicate snapshot key','','',1),
     row('R6','P4','S1','V1','Kind A','piece',6,'REQ5','P4','S1','V1','Kind A','piece',3,'E21',2,'E22',0,'E23',1,'E24','Held duplicate snapshot key','','',0),
     row('R7','P5','S1','V1','Kind A','piece',6,'REQ6','P5','S1','V0','Kind A','piece',3,'E25',2,'E26',0,'E27',1,'E28','Held observed snapshot mismatch','','',1),
     row('','P6','S1','V1','Kind A','piece',6,'REQ7','P6','S1','V1','Kind A','piece',3,'E29',2,'E30',0,'E31',1,'E32','Held missing record ID','','',1),
     row('R9','P7','S1','V1','Kind A','set',4,'REQ8','P7','S1','V1','Kind A','set',1,'E33',1,'E33',1,'E34',1,'E35','Held repeated bucket evidence','','',1),
     row('R10','P8','S1','V1','','set',4,'REQ9','P8','S1','V1','','set',1,'E36',1,'E37',1,'E38',1,'E39','Held missing snapshot key','','','')]
    def key(r):return [(c,crit(f'{c}{r}')) for c in 'BCDEF']
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOPQRSTU']
      du=group_count(key(r))
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,E,F,H),'Held missing snapshot key'),(du+'>1','Held duplicate snapshot key'),(neg(valid_choice(F,groups)),'Held unit'),(neg(nonnegative(G)),'Held invalid declared quantity'),(missing(I,J,K,L,M),'Held missing observed snapshot'),(anyx(neg(exact(B,I)),neg(exact(C,J)),neg(exact(D,K)),neg(exact(E,L)),neg(exact(F,M))),'Held observed snapshot mismatch'),(missing(O,Q,S,U),'Held missing bucket evidence'),(anyx(*(neg(nonnegative(v)) for v in (N,P,R,T))),'Held missing/invalid bucket quantity'),(anyx(*(refs_unique(v,['O','Q','S','U'])+'>1' for v in (O,Q,S,U))),'Held repeated bucket evidence'),(f'SUM(N{r},P{r},R{r},T{r})<>G{r}','Count mismatch')],good)
    def marker(r):
      z='COUNTIFS('+','.join(f'${c}$6:{c}{r},{crit(f"{c}{r}")}' for c in 'BCDEF')+')'
      return f'IF({missing(*(f"{c}{r}" for c in "BCDEF"))},"",IF({z}=1,1,0))'
    n=f'SUM({rng("Y")})';c=f'COUNTIFS({rng("Y")},1,{rng("V")},"{good}")'
    k=[metric('Known distinct snapshot keys','='+n,8,'i'),metric('Matched snapshot keys','='+c,2,'i'),metric('Comparable count mismatch keys','='+row_count('V','Count mismatch'),1,'i'),metric('Known snapshots held','='+n+'-'+c+'-'+row_count('V','Count mismatch'),5,'i'),metric('Held review rows','='+held_count('V'),7,'i')]
    def gs(r,j):
      n=f'COUNTIFS({rng("F")},B{r},{rng("V")},"{good}")+COUNTIFS({rng("F")},B{r},{rng("V")},"Count mismatch")';col=['N','P','R','T'][j]
      v=f'SUMIFS({rng(col)},{rng("F")},B{r},{rng("V")},"{good}")+SUMIFS({rng(col)},{rng("F")},B{r},{rng("V")},"Count mismatch")'
      return f'=IF(({n})=0,"",{v})'
    gv=lambda g,j:[[6,0,''],[5,0,''],[5,0,''],[1,0,'']][j][groups.index(g)]
    eligible=lambda r:f'OR(V{r}="{good}",V{r}="Count mismatch")'
    return make('Rental Linen State Count Reconcile','rental-linen-state-count-reconcile','Compare declared linen snapshot totals against explicitly recorded four mutually exclusive count buckets with exact snapshot key.', ['Row ID','Property alias','Snapshot alias','Snapshot revision','Linen kind alias','Count unit','Declared total quantity','Declared evidence','Observed property','Observed snapshot','Observed revision','Observed linen kind','Observed unit','Available clean qty','Clean evidence','In-use qty','In-use evidence','Away laundry qty','Away evidence','Withdrawn qty','Withdrawn evidence','Review outcome','Recorded bucket sum','Observed minus declared qty','Known snapshot key marker'],rows,{21:(review_guard(expr,'U'),cached(21)),22:(guard(lambda r:f'IF({eligible(r)},SUM(N{r},P{r},R{r},T{r}),"")'),cached(22)),23:(guard(lambda r:f'IF({eligible(r)},W{r}-G{r},"")'),cached(23)),24:(checked_guard(marker,'V'),cached(24))},{5:options(groups),6:integer(100000000),12:options(groups),13:integer(100000000),15:integer(100000000),17:integer(100000000),19:integer(100000000)},{6:'i',13:'i',15:'i',17:'i',19:'i',22:'i',23:'i',24:'i'},k,groups,['Available clean','In use','Away laundry','Withdrawn'],gs,gv,['One property/snapshot/revision/kind/unit key with declared total and separate observed same tuple. Enter all FOUR independently evidenced mutually exclusive bucket counts (whole nonnegative integers incl explicit zero): available clean = recorded available category; in use = allocated/in-use record; away laundry = recorded away category; withdrawn = excluded from other categories but still in declared stock snapshot. Each unit recorded once in one bucket, no implied physical assessment. Unique evidence per bucket.','Compare complete bucket totals only; missing/invalid evidence/count, duplicate snapshot, observation mismatch held. Known valid logical snapshot key retained on missing admin ID. Chart sums comparable buckets by same declared count unit only, unknown group blank; no procurement, laundering instructions, safety, guest readiness, real address or actual inventory action.'],chart_title='Comparable Linen State Bucket Counts by Unit')
def price():
    groups=['USD','EUR','INR','Other'];good='Price matched';t=T(2027,1,10,12);obs=T(2027,1,11,12)
    # A ID B product C variant D channel E market F rev G type H currency I expected amount J declared timestamp K expected evidence L observed product M variant N channel O market P revision Q type R currency S observed amount T observed UTC U evidence V status W diff X marker
    rows=[
     ('R1','P1','V1','Channel A','Market A','REV1','Base','USD',1000,t,'REQ1','P1','V1','Channel A','Market A','REV1','Base','USD',1000,obs,'EV1',good,0,1),
     ('R2','P1','V1','Channel A','Market A','REV1','Sale','USD',0,t,'REQ2','P1','V1','Channel A','Market A','REV1','Sale','USD',0,obs,'EV2',good,0,1),
     ('R3','P2','V1','Channel B','Market B','REV1','Base','EUR',500,t,'REQ3','P2','V1','Channel B','Market B','REV1','Base','EUR',400,obs,'EV3','Amount mismatch',-100,1),
     ('R4','P3','V1','Channel B','Market B','REV1','Sale','EUR',200,t,'REQ4','P3','V1','Channel B','Market B','REV1','Sale','EUR',200,T(2027,1,9,12),'EV4','Held stale/after-cutoff snapshot','',1),
     ('R5','P4','V1','Channel C','Market C','REV2','Base','INR',100,t,'REQ5','P4','V1','Channel C','Market C','REV1','Base','INR',100,obs,'EV5','Held observed key/basis mismatch','',1),
     ('R6','P5','V1','Channel C','Market C','REV2','Base','INR',100,t,'REQ6','P5','V1','Channel C','Market C','REV2','Base','USD',100,obs,'EV6','Held observed key/basis mismatch','',1),
     ('R7','P6','V1','Channel A','Market A','REV1','Base','USD',100,t,'REQ7','P6','V1','Channel A','Market A','REV1','Base','USD',100,obs,'EV7','Held duplicate expected price key','',1),
     ('R8','P6','V1','Channel A','Market A','REV1','Base','USD',100,t,'REQ7','P6','V1','Channel A','Market A','REV1','Base','USD',100,obs,'EV8','Held duplicate expected price key','',0),
     ('','P7','V1','Channel A','Market A','REV1','Base','USD',100,t,'REQ8','P7','V1','Channel A','Market A','REV1','Base','USD',100,obs,'EV9','Held missing record ID','',1),
     ('R10','P8','','Channel B','Market B','REV1','Base','EUR',100,t,'REQ9','','','','','','','','',None,'','Held missing expected key','','')]
    def key(r):return [(c,crit(f'{c}{r}')) for c in 'BCDEFG']
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K=[f'{c}{r}' for c in 'ABCDEFGHIJK'];L,M,N,O,P,Q,R,S,Tt,U=[f'{c}{r}' for c in 'LMNOPQRSTU']
      dup=group_count(key(r));pairs=list(zip([B,C,D,E,F,G,H],[L,M,N,O,P,Q,R]))
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,E,F,G,H,K),'Held missing expected key'),(dup+'>1','Held duplicate expected price key'),(anyx(neg(valid_choice(G,['Base','Sale'])),neg(valid_choice(H,groups[:-1])),neg(nonnegative(I)),neg(tsvalid(J)),neg(tsvalid('Dashboard!$C$3')),J+'>Dashboard!$C$3'),'Held invalid declared price snapshot'),(missing(L,M,N,O,P,Q,R,S,Tt,U),'Held missing observed price'),(anyx(*(neg(exact(a,b)) for a,b in pairs)),'Held observed key/basis mismatch'),(neg(nonnegative(S)),'Held invalid observed amount'),(anyx(neg(tsvalid(Tt)),Tt+'<'+J,Tt+'>Dashboard!$C$3'),'Held stale/after-cutoff snapshot'),(countid('U',U)+'>1','Held repeated observation evidence'),(I+'<>'+S,'Amount mismatch')],good)
    def mark(r):
      z='COUNTIFS('+','.join(f'${c}$6:{c}{r},{crit(f"{c}{r}")}' for c in 'BCDEFG')+')'
      return f'IF({missing(*(f"{c}{r}" for c in "BCDEFG"))},"",IF({z}=1,1,0))'
    n=f'SUM({rng("X")})';c=f'COUNTIFS({rng("X")},1,{rng("V")},"{good}")'
    k=[metric('Known distinct expected price keys','='+n,8,'i'),metric('Matched price keys','='+c,2,'i'),metric('Comparable mismatched keys','='+row_count('V','Amount mismatch'),1,'i'),metric('Other known price keys','='+n+'-'+c+'-'+row_count('V','Amount mismatch'),5,'i'),metric('Held review rows','='+held_count('V'),7,'i')]
    def gs(r,j):
      den=f'COUNTIFS({rng("H")},B{r},{rng("X")},1)';c=f'COUNTIFS({rng("H")},B{r},{rng("X")},1,{rng("V")},"{good}")';m=f'COUNTIFS({rng("H")},B{r},{rng("X")},1,{rng("V")},"Amount mismatch")'
      return '='+[c,m,den+'-'+c+'-'+m][j]
    gv=lambda g,j:[[2,0,0,0],[0,1,0,0],[2,1,2,0]][j][groups.index(g)]
    return make('Catalog Channel Price Snapshot Reconcile','catalog-channel-price-snapshot-reconcile','Compare versioned declared master variant/channel/market price-basis metadata with exact separately recorded price snapshot evidence.', ['Row ID','Expected product alias','Expected variant alias','Expected channel','Expected market','Expected master revision','Expected price type','Declared currency','Declared minor units','Declared snapshot UTC','Expected evidence','Observed product','Observed variant','Observed channel','Observed market','Observed revision','Observed price type','Observed currency','Observed minor units','Observed UTC','Observed evidence','Review outcome','Observed minus declared minor units','Known expected price key marker'],rows,{21:(review_guard(expr,'U'),cached(21)),22:(guard(lambda r:f'IF(OR(V{r}="{good}",V{r}="Amount mismatch"),S{r}-I{r},"")'),cached(22)),23:(checked_guard(mark,'V'),cached(23))},{6:options(['Base','Sale']),7:options(groups[:-1]),8:integer(100000000),9:tsopt(),16:options(['Base','Sale']),17:options(groups[:-1]),18:integer(100000000),19:tsopt()},{8:'i',9:'ts',18:'i',19:'ts',22:'i',23:'i'},k,groups,['Matched price keys','Comparable mismatched keys','Other known price keys'],gs,gv,['One exact expected product/variant/channel/market/master revision/price type key (Base or Sale). Declared currency and explicit nonnegative integer minor units, evidence and timestamp. Observation same exact key/currency/basis, timestamp at/after declaration and at/before cutoff, unique evidence. Numeric zero valid, missing held. Duplicate logical key (even conflicting currency) held.','Difference observed minus declared only for comparable records; known logical key survives missing administrative ID. Chart counts records by currency, no pooled amounts, FX, fees, taxes, discount inference or price-setting recommendations. No scraping, actual brands, catalog update, account action or publication.'],asof=CUT,chart_title='Recorded Price Snapshot Review Keys by Currency')
def crosswalk():
    groups=['Channel A','Channel B','Channel C','Channel D'];good='Mapping matched';decl=T(2027,1,10,12);obs=T(2027,1,11,12)
    # A ID B product C variant D revision E channel F market G role H inventory UTC I evidence J observed product K variant L revision M channel N market O listing P external variant Q observed UTC R evidence S status T marker
    rows=[
     ('R1','P1','V1','REV1','Channel A','Market A','Required',decl,'REQ1','P1','V1','REV1','Channel A','Market A','LIST1','EXT1',obs,'EV1',good,1),
     ('R2','P1','V2','REV1','Channel A','Market A','Required',decl,'REQ2','P1','V2','REV1','Channel A','Market A','LIST1','EXT2',obs,'EV2',good,1),
     ('R3','P1','V1','REV1','Channel B','Market A','Required',decl,'REQ3','P1','V1','REV1','Channel B','Market A','LIST1','EXT1',obs,'EV3',good,1),
     ('R4','P2','V1','REV1','Channel A','Market A','Required',decl,'REQ4','P2','V1','REV1','Channel A','Market A','LIST2','EXT3',obs,'EV4','Held competing external variant',1),
     ('R5','P3','V1','REV1','Channel A','Market A','Required',decl,'REQ5','P3','V1','REV1','Channel A','Market A','LIST2','EXT3',obs,'EV5','Held competing external variant',1),
     ('R6','P4','V1','REV2','Channel B','Market B','Required',decl,'REQ6','P4','V1','REV1','Channel B','Market B','LIST3','EXT1',obs,'EV6','Held observed key/revision mismatch',1),
     ('R7','P5','V1','REV1','Channel C','Market C','Required',decl,'REQ7','P5','V1','REV1','Channel C','Market C','LIST4','EXT1',T(2027,1,9,12),'EV7','Held stale/after-cutoff evidence',1),
     ('R8','P6','V1','REV1','Channel C','Market C','Required',decl,'REQ8','','','','','','','',None,'','Held missing observation',1),
     ('','P7','V1','REV1','Channel B','Market A','Required',decl,'REQ9','P7','V1','REV1','Channel B','Market A','LIST5','EXT1',obs,'EV9','Held missing record ID',1),
     ('R10','P8','V1','REV1','Channel D','Market A','Unexpected',decl,'REQ10','P8','V1','REV1','Channel D','Market A','LIST6','EXT1',obs,'EV10','Held unexpected channel key',''),
     ('R11','P9','V1','REV1','Channel D','Market A','Unknown',decl,'REQ11','P9','V1','REV1','Channel D','Market A','LIST7','EXT1',obs,'EV11','Held unclassified role',''),
     ('R12','P10','','REV1','Channel A','Market A','Required',decl,'REQ12','','','','','','','',None,'','Held missing expected key','')]
    def key(r):return [(c,crit(f'{c}{r}')) for c in 'BCDEF']
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOPQR']
      dup=group_count(key(r));comp=group_count([('M',crit(M)),('N',crit(N)),('O',crit(O)),('P',crit(P))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,E,F,I),'Held missing expected key'),(neg(valid_choice(G,['Required','Unexpected'])),'Held unclassified role'),(dup+'>1','Held duplicate expected mapping'),(anyx(neg(tsvalid(H)),neg(tsvalid('Dashboard!$C$3')),H+'>Dashboard!$C$3'),'Held invalid inventory timestamp'),(missing(J,K,L,M,N,O,P,Q,R),'Held missing observation'),(anyx(neg(exact(B,J)),neg(exact(C,K)),neg(exact(D,L)),neg(exact(E,M)),neg(exact(F,N))),'Held observed key/revision mismatch'),(comp+'>1','Held competing external variant'),(anyx(neg(tsvalid(Q)),Q+'<'+H,Q+'>Dashboard!$C$3'),'Held stale/after-cutoff evidence'),(countid('R',R)+'>1','Held repeated observation evidence'),(exact(G,q('Unexpected')),'Held unexpected channel key')],good)
    def mark(r):
      z='COUNTIFS('+','.join(f'${c}$6:{c}{r},{crit(f"{c}{r}")}' for c in 'BCDEF')+f',$G$6:G{r},"Required")'
      return f'IF(OR(G{r}<>"Required",{missing(*(f"{c}{r}" for c in "BCDEF"))}),"",IF({z}=1,1,0))'
    n=f'SUM({rng("T")})';c=f'COUNTIFS({rng("T")},1,{rng("S")},"{good}")'
    k=[metric('Known required destination keys','='+n,9,'i'),metric('Matched destination keys','='+c,3,'i'),metric('Unmatched known keys','='+n+'-'+c,6,'i'),metric('Held review rows','='+held_count('S'),9,'i'),metric('Held unclassified role rows','='+row_count('S','Held unclassified role'),1,'i'),metric('Held unexpected destination rows','='+row_count('S','Held unexpected channel key'),1,'i')]
    def gs(r,j):
      den=f'SUMIF({rng("E")},B{r},{rng("T")})';c=f'COUNTIFS({rng("E")},B{r},{rng("T")},1,{rng("S")},"{good}")'
      return '='+c if j==0 else '='+den+'-'+c
    gv=lambda g,j:[[2,1,0,0],[2,2,2,0]][j][groups.index(g)]
    return make('Catalog Channel Variant Key Crosswalk','catalog-channel-variant-key-crosswalk','Audit authoritative versioned master variant destination keys against separately recorded channel/market external listing and variant identifiers.', ['Row ID','Master product alias','Master variant alias','Master revision','Required channel alias','Required market alias','Inventory role','Declared inventory UTC','Inventory evidence','Observed master product','Observed master variant','Observed revision','Observed channel','Observed market','External listing alias','External variant alias','Observation UTC','Observation evidence','Review outcome','Known required key marker'],rows,{18:(review_guard(expr,'R'),cached(18)),19:(checked_guard(mark,'S'),cached(19))},{6:options(['Required','Unexpected','Unknown']),7:tsopt(),16:tsopt()},{7:'ts',16:'ts',19:'i'},k,groups,['Matched required keys','Other known required keys'],gs,gv,['One exact master product/variant/revision plus destination channel/market key. Declare every required destination, even absent observation; unexpected separate. Observed same exact master/destination tuple, external listing and variant alias, timestamp at/after inventory and at/before cutoff, evidence unique. External listing may contain multiple distinct variant aliases; one external listing+variant within a channel/market maps once only. Competing claims held.','Known required key counts once even missing admin ID; unidentified/unclassified and unexpected held separately. Chart counts known keys by editable channel label. No external lookup, brands, barcode generation, scraping, inventory changes, product publication, account action or actual mapping verification.'],asof=CUT,chart_title='Recorded Required Cross-channel Mapping Keys')
def blocks():
    groups=['Issue A','Issue B','Issue C','Issue D'];good='Block matched'
    rows=[
     ('R1','Issue A','V1','B1','Required','Role A',1,'REQ1','Issue A','V1','B1','Role A',1,'Present','EV1',good,1),
     ('R2','Issue A','V1','B2','Required','Role B',2,'REQ2','Issue A','V1','B2','Role B',2,'Present','EV2',good,1),
     ('R3','Issue A','V1','B3','Required','Role C',3,'REQ3','Issue A','V1','B3','Role C',4,'Present','EV3','Held observed role/order mismatch',1),
     ('R4','Issue A','V1','B4','Optional','Role D',5,'REQ4','','','','',None,'Not present','EV4','Optional absent recorded',''),
     ('R5','Issue B','V1','B1','Required','Role A',1,'REQ5','Issue B','V0','B1','Role A',1,'Present','EV5','Held observed key/revision mismatch',1),
     ('R6','Issue B','V1','B2','Required','Role B',2,'REQ6','Issue B','V1','B2','Role B',2,'Present','EV6','Held duplicate expected block',1),
     ('R7','Issue B','V1','B2','Required','Role B',2,'REQ6','Issue B','V1','B2','Role B',2,'Present','EV7','Held duplicate expected block',0),
     ('R8','Issue C','V2','B1','Excluded','Role A',0,'REQ8','','','','',None,'Not present','EV8','Excluded absent recorded',''),
     ('','Issue C','V2','B2','Required','Role B',1,'REQ9','Issue C','V2','B2','Role B',1,'Present','EV9','Held missing record ID',1),
     ('R10','Issue C','V2','B3','Required','Role C',2,'REQ10','','','','',None,'Unknown','','Held unknown block evidence',1),
     ('R11','Issue D','V1','BX','Unexpected','Role X',0,'REQ11','Issue D','V1','BX','Role X',1,'Present','EV11','Held unexpected block',''),
     ('R12','Issue D','V1','BU','Unknown','Role X',0,'REQ12','Issue D','V1','BU','Role X',2,'Present','EV12','Held unclassified role','')]
    def key(r):return [('B',crit(f'B{r}')),('C',crit(f'C{r}'))]
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N,O=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNO']
      dup=group_count(key(r)+[('D',crit(D))])
      pos=group_count(key(r)+[('G',G)])
      obspos=group_count([('I',crit(I)),('J',crit(J)),('M',M),('N',q('Present'))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,F,H),'Held missing expected key'),(neg(valid_choice(E,['Required','Optional','Excluded','Unexpected'])),'Held unclassified role'),(dup+'>1','Held duplicate expected block'),(allx(valid_choice(E,['Required','Optional']),anyx(neg(positiveint(G,'200')),pos+'>1')),'Held invalid/duplicate expected ordinal'),(allx(valid_choice(E,['Excluded','Unexpected']),neg(allx(nonnegative(G,'200'),G+'=0'))),'Held invalid non-required ordinal'),(neg(valid_choice(N,['Present','Not present'])),'Held unknown block evidence'),(blank(O),'Held missing block evidence'),(countid('O',O)+'>1','Held repeated block evidence'),(allx(exact(N,q('Not present')),f'COUNTA(I{r}:M{r})>0'),'Held contradictory absent block'),(allx(exact(N,q('Not present')),exact(E,q('Optional'))),'Optional absent recorded'),(allx(exact(N,q('Not present')),exact(E,q('Excluded'))),'Excluded absent recorded'),(exact(N,q('Not present')),'Held required block absent'),(missing(I,J,K,L,M),'Held missing observed block'),(anyx(neg(exact(B,I)),neg(exact(C,J)),neg(exact(D,K))),'Held observed key/revision mismatch'),(exact(E,q('Unexpected')),'Held unexpected block'),(exact(E,q('Excluded')),'Held excluded block present'),(anyx(neg(positiveint(M,'200')),G+'<>'+M,neg(exact(F,L))),'Held observed role/order mismatch'),(obspos+'>1','Held duplicate observed ordinal')],good)
    def mark(r):
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$C$6:C{r},{crit(f"C{r}")},$D$6:D{r},{crit(f"D{r}")},$E$6:E{r},"Required")'
      return f'IF(OR(E{r}<>"Required",{missing(f"B{r}",f"C{r}",f"D{r}")}),"",IF({z}=1,1,0))'
    n=f'SUM({rng("Q")})';c=f'COUNTIFS({rng("Q")},1,{rng("P")},"{good}")'
    k=[metric('Known required block keys','='+n,7,'i'),metric('Matched required block keys','='+c,2,'i'),metric('Unmatched known block keys','='+n+'-'+c,5,'i'),metric('Optional/excluded absent records','='+row_count('P','Optional absent recorded')+'+'+row_count('P','Excluded absent recorded'),2,'i'),metric('Held review rows','='+held_count('P'),8,'i'),metric('Held unclassified role rows','='+row_count('P','Held unclassified role'),1,'i')]
    def gs(r,j):
      den=f'SUMIF({rng("B")},B{r},{rng("Q")})';c=f'COUNTIFS({rng("B")},B{r},{rng("Q")},1,{rng("P")},"{good}")'
      return '='+c if j==0 else '='+den+'-'+c
    gv=lambda g,j:[[2,0,0,0],[1,2,2,0]][j][groups.index(g)]
    return make('Newsletter Issue Block Order Evidence','newsletter-issue-block-order-evidence','Compare explicit versioned editorial block inventory and ordinal/role to separately recorded layout metadata.', ['Row ID','Issue alias','Expected revision','Block alias','Inventory role','Expected editorial role alias','Expected ordinal','Inventory evidence','Observed issue','Observed revision','Observed block','Observed role','Observed ordinal','Observation state','Observation evidence','Review outcome','Known required block marker'],rows,{15:(review_guard(expr,'O'),cached(15)),16:(checked_guard(mark,'P'),cached(16))},{4:options(['Required','Optional','Excluded','Unexpected','Unknown']),6:integer(200),12:integer(200),13:options(['Present','Not present','Unknown'])},{6:'i',12:'i',16:'i'},k,groups,['Matched required block keys','Other known required keys'],gs,gv,['One exact issue/revision/block key, explicit Required/Optional/Excluded/Unexpected role and declared editorial role alias. Required/optional positive unique expected ordinal 1..200, excluded/unexpected baseline ordinal zero. Observed Present exact issue/revision/block/role/ordinal with unique evidence; explicit Not present blank observed tuple but independent evidence. Optional/excluded absent separate; required absent and unexpected/excluded present held. Duplicate expected keys or observed positions held.','Known required key retained if admin ID missing; absent logical key/unclassified role held. Chart counts known required keys, not actual content completeness beyond supplied inventory. No email text, recipients, addresses, tracking, sending, scheduling, spam, compliance or account action.'],chart_title='Recorded Required Editorial Block Review by Issue')
def links():
    groups=['Issue A','Issue B','Issue C','Issue D'];good='Link matched'
    rows=[
     ('R1','Issue A','V1','S1','Required link','TARGET-A','Purpose A','REQ1','Issue A','V1','S1','TARGET-A','Purpose A','Linked','EV1',good,1),
     ('R2','Issue A','V1','S2','Required link','TARGET-B','Purpose B','REQ2','Issue A','V1','S2','TARGET-X','Purpose B','Linked','EV2','Held target/purpose mismatch',1),
     ('R3','Issue A','V1','S3','No link','','Purpose C','REQ3','Issue A','V1','S3','','Purpose C','No link','EV3','No-link state matched',''),
     ('R4','Issue B','V1','S1','Required link','TARGET-A','Purpose A','REQ4','Issue B','V0','S1','TARGET-A','Purpose A','Linked','EV4','Held observed key/revision mismatch',1),
     ('R5','Issue B','V1','S2','Required link','TARGET-B','Purpose B','REQ5','Issue B','V1','S2','TARGET-B','Purpose B','Linked','EV5','Held duplicate slot key',1),
     ('R6','Issue B','V1','S2','Required link','TARGET-B','Purpose B','REQ5','Issue B','V1','S2','TARGET-B','Purpose B','Linked','EV6','Held duplicate slot key',0),
     ('R7','Issue C','V2','S1','Optional link','TARGET-A','Purpose A','REQ7','Issue C','V2','S1','','Purpose A','No link','EV7','Optional link absent',''),
     ('','Issue C','V2','S2','Required link','TARGET-B','Purpose B','REQ8','Issue C','V2','S2','TARGET-B','Purpose B','Linked','EV8','Held missing record ID',1),
     ('R9','Issue C','V2','S3','Required link','TARGET-C','Purpose C','REQ9','','','','','','Unknown','','Held unknown link evidence',1),
     ('R10','Issue C','V2','S4','Required link','TARGET-D','Purpose D','REQ10','Issue C','V2','S4','TARGET-D','Purpose D','Linked','EV10',good,1),
     ('R11','Issue D','V1','SX','Unexpected','TARGET-X','Purpose X','REQ11','Issue D','V1','SX','TARGET-X','Purpose X','Linked','EV11','Held unexpected link slot',''),
     ('R12','Issue D','V1','SU','Unknown','','Purpose X','REQ12','Issue D','V1','SU','','Purpose X','No link','EV12','Held unclassified role','')]
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N,O=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNO']
      dup=group_count([('B',crit(B)),('C',crit(C)),('D',crit(D))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,G,H),'Held missing expected key'),(neg(valid_choice(E,['Required link','Optional link','No link','Unexpected'])),'Held unclassified role'),(dup+'>1','Held duplicate slot key'),(allx(valid_choice(E,['Required link','Optional link','Unexpected']),blank(F)),'Held missing target alias'),(allx(exact(E,q('No link')),neg(blank(F))),'Held contradictory no-link baseline'),(neg(valid_choice(N,['Linked','No link'])),'Held unknown link evidence'),(missing(I,J,K,M,O),'Held missing observed slot evidence'),(anyx(neg(exact(B,I)),neg(exact(C,J)),neg(exact(D,K))),'Held observed key/revision mismatch'),(countid('O',O)+'>1','Held repeated link evidence'),(exact(E,q('Unexpected')),'Held unexpected link slot'),(neg(exact(G,M)),'Held target/purpose mismatch'),(allx(exact(N,q('No link')),neg(blank(L))),'Held contradictory no-link observation'),(allx(exact(E,q('No link')),exact(N,q('No link'))),'No-link state matched'),(allx(exact(E,q('Optional link')),exact(N,q('No link'))),'Optional link absent'),(allx(exact(E,q('No link')),exact(N,q('Linked'))),'Held link in excluded slot'),(exact(N,q('No link')),'Held required link absent'),(anyx(blank(L),neg(exact(F,L))),'Held target/purpose mismatch')],good)
    def mark(r):
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$C$6:C{r},{crit(f"C{r}")},$D$6:D{r},{crit(f"D{r}")},$E$6:E{r},"Required link")'
      return f'IF(OR(E{r}<>"Required link",{missing(f"B{r}",f"C{r}",f"D{r}")}),"",IF({z}=1,1,0))'
    n=f'SUM({rng("Q")})';c=f'COUNTIFS({rng("Q")},1,{rng("P")},"{good}")'
    k=[metric('Known required link keys','='+n,7,'i'),metric('Matched exact target keys','='+c,2,'i'),metric('Unmatched known target keys','='+n+'-'+c,5,'i'),metric('Exact required match fraction',f'=IF({n}=0,"",{c}/{n})',2/7,'p'),metric('Explicit no/optional-link absent rows','='+row_count('P','No-link state matched')+'+'+row_count('P','Optional link absent'),2,'i'),metric('Held review rows','='+held_count('P'),8,'i'),metric('Held unclassified role rows','='+row_count('P','Held unclassified role'),1,'i')]
    def gs(r,j):
      den=f'SUMIF({rng("B")},B{r},{rng("Q")})';c=f'COUNTIFS({rng("B")},B{r},{rng("Q")},1,{rng("P")},"{good}")'
      return f'=IF({den}=0,"",{c}/{den})'
    gv=lambda g,j:[.5,0,1/3,''][groups.index(g)]
    return make('Newsletter Link Slot Destination Reconcile','newsletter-link-slot-destination-reconcile','Compare approved synthetic issue/version link-slot and exact target/purpose aliases against separately recorded destination evidence.', ['Row ID','Issue alias','Expected revision','Slot alias','Inventory role','Expected target alias','Expected purpose alias','Inventory evidence','Observed issue','Observed revision','Observed slot','Observed target alias','Observed purpose alias','Observed state','Observation evidence','Review outcome','Known required link marker'],rows,{15:(review_guard(expr,'O'),cached(15)),16:(checked_guard(mark,'P'),cached(16))},{4:options(['Required link','Optional link','No link','Unexpected','Unknown']),13:options(['Linked','No link','Unknown'])},{16:'i'},k,groups,['Exact required target fraction'],gs,gv,['One explicit issue/revision/slot key, Required link/Optional link/No link/Unexpected role, purpose alias and target alias when link intended. Observed same exact slot/version/purpose, exact target when Linked, or explicit No link with target blank. Unique evidence. Duplicate slots, wrong revision, missing, unknown/unclassified, unexpected and link in excluded slot held. Optional and explicit no-link separate, not required denominator.','Known required link key retained if admin ID missing; zero required denominator blank. Exact aliases only: not URL normalization, HTTP status, link testing or destination verification. No actual URLs, email bodies, recipients, sending, tracking, spam or account actions.'],chart_title='Recorded Exact Link Slot Coverage by Issue',chart_pct=True)
if __name__=='__main__':
    funcs=[crosswalk,price,turnover,linen,blocks,links]
    refs=['https://www.qallix.com/resources/sku-mapping-template','https://dottechsol.gumroad.com/l/egivvd','https://plainsheetstudio.com/short-term-rentals/templates/str-operations-kit/','https://www.etsy.com/in-en/listing/4540892183/airbnb-turnover-checklist-and-restock','https://payhip.com/b/SuDHA','https://runbook.metastic.ch/templates/newsletter-send-checklist']
    entries=[]
    for f,ref in zip(funcs,refs):
      e=f();e.update(workflow_family=e['slug'],demand_reference=ref,dedup_note='Other formats of this workflow are not separate independent workflow families.');entries.append(e)
    (OUT/'manifest.json').write_text(json.dumps(entries,indent=2)+'\n')
