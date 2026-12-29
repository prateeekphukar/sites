#!/usr/bin/env python3
"""Six original consignment, sewing and vehicle evidence records spreadsheet templates by Peedeefff; requires XlsxWriter."""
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
            for word in ('Custody evidenced','Sale line matched','Reservation covered','Cut count matched','Coverage matched','Interval evidenced'):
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
def signed(c):return valid_num(c,'-100000000','100000000',True)
def held_count(c):return row_count(c,'Held*')
def trips():
    groups=['km','mi'];empty=('','','','','','','')
    def rr(id,v,period,u,opening,closing,ev,state,x,y,gate,dist='',union='',gap='',over='',out='',mark=''):
      return(id,v,period,u,opening,closing,ev,state,*x,*y,gate,dist,union,gap,over,out,mark)
    def rec(id,v,p,u,a,b,e):return(id,v,p,u,a,b,e)
    rows=[
      rr('R1','V1','P1','km',100,150,'B1','Records',rec('T1','V1','P1','km',100,120,'EV1'),rec('T2','V1','P1','km',120,150,'EV2'),'Input valid',50,50,0,0,'Coverage matched',1),
      rr('R2','V2','P1','km',200,250,'B2','Records',rec('T3','V2','P1','km',200,215,'EV3'),rec('T4','V2','P1','km',220,250,'EV4'),'Input valid',50,45,5,0,'Gap recorded',1),
      rr('R3','V3','P1','km',300,350,'B3','Records',rec('T5','V3','P1','km',300,330,'EV5'),rec('T6','V3','P1','km',325,350,'EV6'),'Input valid',50,50,0,5,'Overlap recorded',1),
      rr('R4','V4','P1','km',400,450,'B4','Records',rec('T7','V4','P1','km',400,430,'EV7'),rec('T8','V4','P1','km',425,430,'EV8'),'Input valid',50,30,20,5,'Gap and overlap recorded',1),
      rr('R5','V5','P1','mi',500,520,'B5','No recorded trips',empty,empty,'Input valid',20,0,20,0,'Gap recorded',1),
      rr('R6','V6','P1','mi',600,600,'B6','Records',rec('T9','V6','P1','mi',600,600,'EV9'),empty,'Input valid',0,0,0,0,'Zero distance recorded',1),
      rr('R7','V7','P1','km',700,750,'B7','Records',rec('T10','V7','P1','km',740,730,'EV10'),empty,'Held reversed/outside trip','','','','','Held reversed/outside trip',1),
      rr('R8','V8','P1','km',800,850,'B8','Records',rec('T11','V8','P1','km',790,820,'EV11'),empty,'Held reversed/outside trip','','','','','Held reversed/outside trip',1),
      rr('R9','V9','P1','km',900,950,'B9','Records',rec('T12','V9','P1','km',900,950,'EV12'),empty,'Held duplicate trip/evidence','','','','','Held duplicate trip/evidence',1),
      rr('R10','V10','P1','km',1000,1050,'B10','Records',rec('T12','V10','P1','km',1000,1050,'EV13'),empty,'Held duplicate trip/evidence','','','','','Held duplicate trip/evidence',1),
      rr('','V11','P1','mi',1100,1150,'B11','Records',rec('T13','V11','P1','mi',1100,1150,'EV14'),empty,'Held missing record ID','','','','','Held missing record ID',1),
      rr('R12','','P1','mi',1200,1250,'B12','No recorded trips',empty,empty,'Held missing period key','','','','','Held missing period key','')]
    def expr(r):
      A,B,C,D,E,F,G,H=[f'{c}{r}' for c in 'ABCDEFGH']
      dup=group_count([('B',crit(B)),('C',crit(C))])
      tests=[(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,G),'Held missing period key'),(neg(valid_choice(D,groups)),'Held unit'),(anyx(neg(nzint(E)),neg(nzint(F)),E+'>'+F),'Held invalid period anchors'),(dup+'>1','Held duplicate vehicle period'),(countid('B',B)+'>1','Held competing vehicle interval'),(neg(valid_choice(H,['Records','No recorded trips'])),'Held unknown trip inventory'),(allx(exact(H,q('No recorded trips')),f'COUNTA(I{r}:V{r})>0'),'Held contradictory no trips'),(allx(exact(H,q('Records')),f'COUNTA(I{r}:V{r})=0'),'Held unknown trip inventory')]
      for cs in ('IJKLMNO','PQRSTUV'):
        i,v,p,u,a,b,ev=[f'{c}{r}' for c in cs];present=f'COUNTA({i}:{ev})>0'
        tests += [(allx(present,missing(i,v,p,u,a,b,ev)),'Held missing trip record'),(allx(present,anyx(neg(exact(B,v)),neg(exact(C,p)),neg(exact(D,u)))),'Held trip tuple mismatch'),(allx(present,anyx(neg(nzint(a)),neg(nzint(b)),a+'>'+b,a+'<'+E,b+'>'+F)),'Held reversed/outside trip'),(allx(present,anyx(refs_unique(i,['I','P'])+'>1',refs_unique(ev,['O','V'])+'>1')),'Held duplicate trip/evidence')]
      return ladder(tests,'Input valid')
    def mark(r):
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$C$6:C{r},{crit(f"C{r}")})'
      return f'IF(OR({missing(f"B{r}",f"C{r}")},NOT({nzint(f"E{r}")}),NOT({nzint(f"F{r}")}),E{r}>F{r}),"",IF({z}=1,1,0))'
    def cmp(r,s):return f'IF(W{r}="Input valid",{s},"")'
    def length(r):return f'IF(ISNUMBER(M{r}),N{r}-M{r},0)+IF(ISNUMBER(T{r}),U{r}-T{r},0)'
    def overlap(r):return f'IF(AND(ISNUMBER(M{r}),ISNUMBER(T{r})),MAX(0,MIN(N{r},U{r})-MAX(M{r},T{r})),0)'
    def status(r):
      return f'IF(W{r}<>"Input valid",W{r},IF(X{r}=0,"Zero distance recorded",IF(AND(Z{r}>0,AA{r}>0),"Gap and overlap recorded",IF(Z{r}>0,"Gap recorded",IF(AA{r}>0,"Overlap recorded","Coverage matched")))))'
    n=f'SUM({rng("AC")})'
    k=[metric('Known distinct vehicle periods','='+n,11,'i'),metric('Positive-distance coverage matched','='+row_count('AB','Coverage matched'),1,'i'),metric('Comparable periods with gaps',f'=COUNTIF({rng("Z")},">0")',3,'i'),metric('Comparable periods with overlap',f'=COUNTIF({rng("AA")},">0")',2,'i'),metric('Explicit zero-distance periods','='+row_count('AB','Zero distance recorded'),1,'i'),metric('Held review rows','='+held_count('AB'),6,'i')]
    def gs(r,j):
      c=f'COUNTIFS({rng("D")},B{r},{rng("W")},"Input valid")'
      return f'=IF({c}=0,"",SUMIF({rng("D")},B{r},{rng("Z" if j==0 else "AA")}))'
    gv=lambda g,j:[[25,20],[10,0]][j][groups.index(g)]
    heads=['Row ID','Vehicle alias','Period revision','Odometer unit','Opening odometer','Closing odometer','Anchor evidence','Trip inventory state']
    for i in [1,2]:heads +=[f'Trip {i} ID',f'Trip {i} vehicle',f'Trip {i} period',f'Trip {i} unit',f'Trip {i} start odo',f'Trip {i} end odo',f'Trip {i} evidence']
    heads+=['Input review','Period distance','Distinct covered distance','Uncovered distance','Duplicated overlap distance','Coverage outcome','Known period marker']
    val={3:options(groups),4:integer(100000000),5:integer(100000000),7:options(['Records','No recorded trips']),12:integer(100000000),13:integer(100000000),19:integer(100000000),20:integer(100000000)}
    return make('Vehicle Trip Odometer Coverage Audit','vehicle-trip-odometer-coverage-audit','Audit synthetic odometer interval coverage against explicit opening/closing anchors and up to two independent recorded trips.',heads,rows,{22:(review_guard(expr,'V'),cached(22)),23:(guard(lambda r:cmp(r,f'F{r}-E{r}')),cached(23)),24:(guard(lambda r:cmp(r,f'({length(r)})-({overlap(r)})')),cached(24)),25:(guard(lambda r:cmp(r,f'X{r}-Y{r}')),cached(25)),26:(guard(lambda r:cmp(r,overlap(r))),cached(26)),27:(checked_guard(status,'W'),cached(27)),28:(checked_guard(mark,'W'),cached(28))},val,{4:'i',5:'i',12:'i',13:'i',19:'i',20:'i',23:'i',24:'i',25:'i',26:'i',28:'i'},k,groups,['Uncovered comparable distance','Duplicated comparable distance'],gs,gv,['One declared period per vehicle alias in this workbook; repeated vehicle aliases, even under different period revisions, held as competing intervals. Exact odometer unit; nonnegative whole opening/closing readings, closing at/above opening, no rollover or unit conversion. Up to TWO distinct evidence-backed trip intervals wholly inside anchors. More intervals require separate complete ledger; never omit. Adjacent interval boundaries do not overlap. Explicit no recorded trips with all slots blank yields zero union. Explicit zero-distance period separate, unknown inventory held.','Coverage union subtracts exact interval intersection, not a sum of overlapping distances. Gap and overlap computed separately; held missing admin ID keeps valid known logical period in denominator. Out-of-bounds/reversed/wrong unit/duplicate evidence held. Chart sums distance only within same declared unit. No actual driving, maintenance, reimbursement, road or mileage advice.'],chart_title='Recorded Gap & Duplicated Distance by Unit')
def fuel():
    groups=['km / L','mi / gal','km / gal','mi / L'];t=T(2027,1,10,12);t2=T(2027,1,11,12);t3=T(2027,1,12,12)
    # common unit pair declared for all amounts, observed unit separately for each fuel observation.
    empty=('','','','',None,'')
    def r(id,v,rev,u,fu,oid,oo,ov,ost,ot,oe,ou,cid,co,cv,cst,ct,ce,cu,st,p1,p2,gate,dist='',vol='',ratio='',mark=''):
      return (id,v,rev,u,fu,oid,oo,ov,ost,ot,oe,ou,cid,co,cv,cst,ct,ce,cu,st,*p1,*p2,gate,dist,vol,ratio,mark)
    def p(id,odo,vol,u,ts,ev):return(id,odo,vol,u,ts,ev)
    rows=[
     r('R1','V1','I1','km','L','F1',100,20,'Full',t,'E1','L','F2',300,15,'Full',t3,'E2','L','Records',p('F3',200,5,'L',t2,'E3'),empty,'Interval evidenced',200,20,10,1),
     r('R2','V2','I1','mi','gal','F4',400,10,'Full',t,'E4','gal','F5',500,4,'Full',t3,'E5','gal','No partials',empty,empty,'Interval evidenced',100,4,4,1),
     r('R3','V3','I1','km','L','F6',600,10,'Full',t,'E6','L','F7',600,5,'Full',t3,'E7','L','No partials',empty,empty,'Held invalid/zero anchor distance','','','',1),
     r('R4','V4','I1','km','L','F8',700,10,'Full',t,'E8','L','F9',800,5,'Partial',t3,'E9','L','No partials',empty,empty,'Held non-full anchors','','','',1),
     r('R5','V5','I1','km','L','F10',900,10,'Full',t,'E10','L','F11',1000,5,'Full',t3,'E11','gal','No partials',empty,empty,'Held fuel unit mismatch','','','',1),
     r('R6','V6','I1','mi','gal','F12',1100,10,'Full',t,'E12','gal','F13',1200,5,'Full',t3,'E13','gal','Records',p('F14',1250,2,'gal',t2,'E14'),empty,'Held partial outside anchors','','','',1),
     r('R7','V7','I1','km','L','F15',1300,10,'Full',t,'E15','L','F16',1400,5,'Full',t3,'E16','L','Records',p('F17',1350,0,'L',t2,'E17'),empty,'Held invalid partial volume','','','',1),
     r('R8','V8','I1','km','L','F18',1500,10,'Full',t,'E18','L','F19',1600,5,'Full',t3,'E19','L','Unknown',empty,empty,'Held unknown partial inventory','','','',1),
     r('','V9','I1','mi','gal','F20',1700,10,'Full',t,'E20','gal','F21',1800,5,'Full',t3,'E21','gal','No partials',empty,empty,'Held missing record ID','','','',1),
     r('R10','','I1','km','L','F22',1900,10,'Full',t,'E22','L','F23',2000,5,'Full',t3,'E23','L','No partials',empty,empty,'Held missing interval key','','','',''),
     r('R11','V11','I1','km','L','F24',2100,10,'Full',t,'EV-DUP','L','F25',2200,5,'Full',t3,'E25','L','No partials',empty,empty,'Held repeated fill/evidence','','','',1),
     r('R12','V12','I1','km','L','F26',2300,10,'Full',t,'EV-DUP','L','F27',2400,5,'Full',t3,'E27','L','No partials',empty,empty,'Held repeated fill/evidence','','','',1),
     r('R13','V13','I1','mi','gal','F28',2500,10,'Full',t,'E28','gal','F29',2600,5,'Full',t3,'E29','gal','No partials',empty,empty,'Held competing vehicle interval','','','',1),
     r('R14','V13','I2','mi','gal','F30',2550,10,'Full',t,'E30','gal','F31',2650,5,'Full',t3,'E31','gal','No partials',empty,empty,'Held competing vehicle interval','','','',1)]
    # A:T fixed, U:Z and AA:AF partial entries, AG status AH distance AI volume AJ ratio AK marker
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,Tt=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOPQRST']
      du=group_count([('B',crit(B)),('C',crit(C))])
      idcols=['F','M','U','AA'];evcols=['K','R','Z','AF']
      tests=[(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,E),'Held missing interval key'),(du+'>1','Held duplicate vehicle interval'),(countid('B',B)+'>1','Held competing vehicle interval'),(anyx(neg(valid_choice(D,['km','mi'])),neg(valid_choice(E,['L','gal']))),'Held unsupported unit'),(missing(F,G,H,I,J,K,L,M,N,O,P,Q,R,S),'Held missing anchor evidence'),(anyx(neg(exact(I,q('Full'))),neg(exact(P,q('Full')))),'Held non-full anchors'),(anyx(neg(exact(E,L)),neg(exact(E,S))),'Held fuel unit mismatch'),(anyx(neg(nzint(G)),neg(nzint(N)),G+'>='+N),'Held invalid/zero anchor distance'),(anyx(neg(posint(H)),neg(posint(O))),'Held invalid anchor volume'),(anyx(neg(tsvalid(J)),neg(tsvalid(Q)),J+'>='+Q),'Held anchor chronology'),(anyx(refs_unique(F,idcols)+'>1',refs_unique(M,idcols)+'>1',refs_unique(K,evcols)+'>1',refs_unique(R,evcols)+'>1'),'Held repeated fill/evidence'),(neg(valid_choice(Tt,['Records','No partials'])),'Held unknown partial inventory'),(allx(exact(Tt,q('No partials')),f'COUNTA(U{r}:AF{r})>0'),'Held contradictory partial inventory'),(allx(exact(Tt,q('Records')),f'COUNTA(U{r}:AF{r})=0'),'Held unknown partial inventory')]
      for cs in [['U','V','W','X','Y','Z'],['AA','AB','AC','AD','AE','AF']]:
        i,odo,vol,u,ts,ev=[f'{c}{r}' for c in cs];pr=f'COUNTA({i}:{ev})>0'
        tests += [(allx(pr,missing(i,odo,vol,u,ts,ev)),'Held missing partial evidence'),(allx(pr,neg(exact(E,u))),'Held fuel unit mismatch'),(allx(pr,neg(posint(vol))),'Held invalid partial volume'),(allx(pr,anyx(neg(nzint(odo)),odo+'<'+G,odo+'>'+N,neg(tsvalid(ts)),ts+'<='+J,ts+'>='+Q)),'Held partial outside anchors'),(allx(pr,anyx(refs_unique(i,idcols)+'>1',refs_unique(ev,evcols)+'>1')),'Held repeated fill/evidence')]
      tests += [(allx(f'COUNTA(U{r}:Z{r})>0',f'COUNTA(AA{r}:AF{r})>0',anyx(f'Y{r}>=AE{r}',f'V{r}>AB{r}')),'Held partial chronology')]
      return ladder(tests,'Interval evidenced')
    def mark(r):
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$C$6:C{r},{crit(f"C{r}")})'
      return f'IF({missing(f"B{r}",f"C{r}")},"",IF({z}=1,1,0))'
    good='Interval evidenced';n=f'SUM({rng("AK")})';c=f'COUNTIFS({rng("AK")},1,{rng("AG")},"{good}")'
    k=[metric('Known distinct vehicle intervals','='+n,13,'i'),metric('Complete evidenced intervals','='+c,2,'i'),metric('Known intervals not evidenced','='+n+'-'+c,11,'i'),metric('Held review rows','='+held_count('AG'),12,'i')]
    def gs(r,j):
      # same declared distance/fuel unit pair per chart label, no conversion
      dist=f'LEFT(B{r},FIND(" / ",B{r})-1)';fu=f'MID(B{r},FIND(" / ",B{r})+3,10)'
      den=f'SUMIFS({rng("AH")},{rng("D")},{dist},{rng("E")},{fu},{rng("AG")},"{good}")'
      vol=f'SUMIFS({rng("AI")},{rng("D")},{dist},{rng("E")},{fu},{rng("AG")},"{good}")'
      return f'=IF({den}=0,"",100*{vol}/{den})'
    gv=lambda g,j:[10,4,'',''][groups.index(g)]
    heads=['Row ID','Vehicle alias','Interval revision','Odometer unit','Fuel volume unit','Opening full fill ID','Opening odometer','Opening volume (excluded)','Opening fill state','Opening UTC','Opening evidence','Opening volume unit','Closing full fill ID','Closing odometer','Closing volume','Closing fill state','Closing UTC','Closing evidence','Closing volume unit','Partial inventory']
    for j in [1,2]:heads +=[f'Partial {j} fill ID',f'Partial {j} odometer',f'Partial {j} volume',f'Partial {j} volume unit',f'Partial {j} UTC',f'Partial {j} evidence']
    heads+=['Review outcome','Evidenced distance','Closing + partial volume','Volume per 100 distance units','Known interval marker']
    val={3:options(['km','mi']),4:options(['L','gal']),6:integer(100000000),7:integer(100000000),8:options(['Full','Partial','Unknown']),9:tsopt(),11:options(['L','gal']),13:integer(100000000),14:integer(100000000),15:options(['Full','Partial','Unknown']),16:tsopt(),18:options(['L','gal']),19:options(['Records','No partials','Unknown']),21:integer(100000000),22:integer(100000000),23:options(['L','gal']),24:tsopt(),27:integer(100000000),28:integer(100000000),29:options(['L','gal']),30:tsopt()}
    return make('Vehicle Full-fill Interval Fuel Evidence','vehicle-full-fill-interval-fuel-evidence','Calculate recorded full-to-full interval volume per 100 distance units using closing and intervening partial fills only.',heads,rows,{32:(review_guard(expr,'AF'),cached(32)),33:(guard(lambda r:f'IF(AG{r}="{good}",N{r}-G{r},"")'),cached(33)),34:(guard(lambda r:f'IF(AG{r}="{good}",SUM(O{r},W{r},AC{r}),"")'),cached(34)),35:(guard(lambda r:f'IF(AG{r}="{good}",100*AI{r}/AH{r},"")'),cached(35)),36:(checked_guard(mark,'AG'),cached(36))},val,{6:'i',7:'i',9:'ts',13:'i',14:'i',16:'ts',21:'i',22:'i',24:'ts',27:'i',28:'i',30:'ts',33:'i',34:'i',35:'n',36:'i'},k,groups,['Volume per 100 distance units'],gs,gv,['One declared full-to-full interval per vehicle alias in this workbook; repeated vehicle aliases held as competing intervals even under other revisions; exact whole odometer readings, positive integer quantities in explicitly declared volume unit, unique fill and evidence aliases, anchor UTC strictly increasing. Opening and closing explicitly Full; opening volume is recorded but excluded. Up to two independently evidenced intervening partial fills, volume positive and same unit, timestamps strictly between anchors, readings within anchor bounds and in chronological order; explicit No partials only with slots blank. Records incomplete held; more partials need separate complete ledger.','Distance = closing−opening, positive only. Interval volume = closing + recorded partial amounts, excluding opening. Ratio volume per 100 declared distance units. Chart aggregates same unit pair only, not converted; no valid intervals blank. No actual fuel/vehicle records, operating/maintenance advice, driving or financial claim.'],chart_title='Recorded Fuel Volume per 100 Distance Units')
def custody():
    groups=['Venue A','Venue B','Venue C','Venue D'];good='Custody evidenced';t=T(2027,1,10,12);t2=T(2027,1,11,12)
    empty=('','','','',None,'')
    def ev(id,typ,fr,to,ts,e):return(id,typ,fr,to,ts,e)
    def row(id,it,v,own,ven,alt,expected,ref,x,y,status,observed=''):
      return(id,it,v,own,ven,alt,expected,ref,*x,*y,status,observed)
    rows=[
      row('R1','I1','V1','O1','Venue A','','Venue A','AUTH1',ev('E1','Intake','O1','Venue A',t,'REF1'),empty,good,'Venue A'),
      row('R2','I2','V1','O2','Venue A','Venue B','Venue B','AUTH2',ev('E2','Intake','O2','Venue A',t,'REF2'),ev('E3','Transfer','Venue A','Venue B',t2,'REF3'),good,'Venue B'),
      row('R3','I3','V1','O3','Venue B','','Sold','AUTH3',ev('E4','Intake','O3','Venue B',t,'REF4'),ev('E5','Sold','Venue B','Sold',t2,'REF5'),good,'Sold'),
      row('R4','I4','V1','O4','Venue B','','O4','AUTH4',ev('E6','Intake','O4','Venue B',t,'REF6'),ev('E7','Returned','Venue B','O4',t2,'REF7'),good,'O4'),
      row('R5','I5','V1','O5','Venue A','','Venue A','AUTH5',ev('E8','Intake','O5','Venue A',t,'REF8'),ev('E9','Returned','Venue C','O5',t2,'REF9'),'Held invalid transition'),
      row('R6','I6','V1','O6','Venue C','','Venue C','AUTH6',ev('E10','Intake','O6','Venue C',t,'REF10'),ev('E11','Sold','Venue C','Sold',t,'REF11'),'Held event chronology'),
      row('R7','I7','V1','O7','Venue C','','Venue C','AUTH7',ev('E12','Intake','O7','Venue C',t,'REF12'),empty,'Held duplicate item'),
      row('R8','I7','V2','O7','Venue C','','Venue C','AUTH8',ev('E13','Intake','O7','Venue C',t,'REF13'),empty,'Held duplicate item'),
      row('','I8','V1','O8','Venue B','','Venue B','AUTH9',ev('E14','Intake','O8','Venue B',t,'REF14'),empty,'Held missing record ID'),
      row('R10','I9','V1','O9','Venue A','','Sold','AUTH10',ev('E15','Intake','O9','Venue A',t,'REF15'),empty,'Custody state mismatch','Venue A'),
      row('R11','I10','V1','O10','Venue A','','Venue A','AUTH11',ev('E16','Intake','O10','Venue A',T(2027,1,20,12),'REF16'),empty,'Held event chronology'),
      row('R12','I11','V1','O11','Venue C','','Venue C','AUTH12',ev('E17','Intake','O11','Venue C',t,'REF17'),empty,'Held stale authority revision')]
    rows=[x[:20]+(('V0' if x[0]=='R12' else x[2]),x[2] if x[14] else '')+x[20:] for x in rows]
    def expr(r):
      A,B,C,D,E,F,G,H=[f'{c}{r}' for c in 'ABCDEFGH']
      I,J,K,L,M,N,O,P,Q,R,S,Tt=[f'{c}{r}' for c in 'IJKLMNOPQRST']
      sec=f'COUNTA(O{r}:T{r})>0'; U,V=f'U{r}',f'V{r}'
      valid2=anyx(allx(exact(P,q('Transfer')),neg(blank(F)),exact(R,F),neg(exact(E,F))),allx(exact(P,q('Sold')),exact(R,q('Sold'))),allx(exact(P,q('Returned')),exact(R,D)))
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,E,G,H),'Held incomplete authority'),(countid('B',B)+'>1','Held duplicate item'),(anyx(exact(D,E),exact(D,q('Sold')),exact(E,q('Sold')),allx(neg(blank(F)),anyx(exact(F,D),exact(F,q('Sold'))))),'Held conflicting authority aliases'),(missing(I,J,K,L,M,N,U),'Held missing intake evidence'),(anyx(neg(exact(C,U)),allx(sec,neg(exact(C,V)))),'Held stale authority revision'),(allx(neg(sec),neg(blank(V))),'Held unexpected second revision'),(anyx(neg(exact(J,q('Intake'))),neg(exact(K,D)),neg(exact(L,E))),'Held invalid intake'),(anyx(neg(tsvalid(M)),neg(tsvalid('Dashboard!$C$3')),M+'>Dashboard!$C$3'),'Held event chronology'),(anyx(refs_unique(I,['I','O'])+'>1',refs_unique(N,['N','T'])+'>1'),'Held repeated event/evidence'),(allx(sec,missing(O,P,Q,R,S,Tt)),'Held incomplete second event'),(allx(sec,anyx(neg(tsvalid(S)),S+'<='+M,S+'>Dashboard!$C$3')),'Held event chronology'),(allx(sec,anyx(neg(exact(Q,L)),neg(valid2))),'Held invalid transition'),(allx(sec,anyx(refs_unique(O,['I','O'])+'>1',refs_unique(Tt,['N','T'])+'>1')),'Held repeated event/evidence'),(neg(exact(G,f'IF({sec},R{r},L{r})')),'Custody state mismatch')],good)
    k=[metric('Item review rows','='+all_assessed('W'),12,'i'),metric('Recorded custody matched','='+row_count('W',good),4,'i'),metric('Recorded custody mismatch','='+row_count('W','Custody state mismatch'),1,'i'),metric('Held review rows','='+held_count('W'),7,'i')]
    gs,gv=grouped(rows,4,22,groups,[good,'Custody state mismatch','Held*'],'E','W')
    return make('Consignment Item Custody State Reconcile','consignment-item-custody-state-reconcile','Compare manually declared current custody against a bounded chronological chain of item intake and one subsequent transition.', ['Row ID','Item alias','Authority revision','Owner alias','Initial venue alias','Allowed alternate venue','Declared current custody','Authority evidence','Intake event ID','Event 1 type','Event 1 from','Event 1 to','Event 1 UTC','Event 1 evidence','Second event ID','Event 2 type','Event 2 from','Event 2 to','Event 2 UTC','Event 2 evidence','Observed intake revision','Observed second event revision','Review outcome','Recorded current custody'],rows,{22:(review_guard(expr,'V'),cached(22)),23:(guard(lambda r:f'IF(OR(W{r}="{good}",W{r}="Custody state mismatch"),IF(COUNTA(O{r}:T{r})>0,R{r},L{r}),"")'),cached(23))},{9:options(['Intake']),12:tsopt(),15:options(['Transfer','Sold','Returned']),18:tsopt()},{12:'ts',18:'ts'},k,groups,['Matched custody','State mismatch','Held'],gs,gv,['One item alias with current authoritative owner/initial venue/revision and explicit allowed alternate venue. Record exactly one independently evidenced intake from owner to initial venue, plus at most ONE later event: Transfer to alternate venue, Sold to literal Sold, Returned to owner. Strictly chronological UTC evidence, unique event/evidence; all supplied events refer to declared item (manual prerequisite) and explicitly recorded observed authority revision matches. More transitions need a complete separate ledger.','Expected current custody is exact alias, or Sold. Invalid source/destination, missing/duplicate evidence, future dates and duplicate item across revisions held. This does not prove actual physical custody or perform transfers/sales/returns. No real owner names, contacts, payments or legal interpretation.'],asof=CUT,chart_title='Recorded Custody Review by Initial Venue')
def sale():
    groups=['USD','EUR','INR'];good='Sale line matched'
    rows=[
     ('R1','S1','ST1','V1','2027-01','IT1','O1','VA','USD',1000,'REQ1','S1','ST1','V1','2027-01','IT1','O1','VA','USD',1000,'EV1',good,0,1),
     ('R2','S2','ST1','V1','2027-01','IT2','O2','VA','USD',0,'REQ2','S2','ST1','V1','2027-01','IT2','O2','VA','USD',0,'EV2',good,0,1),
     ('R3','S3','ST2','V1','2027-01','IT3','O3','VB','EUR',500,'REQ3','S3','ST2','V1','2027-01','IT3','O3','VB','EUR',400,'EV3','Amount mismatch',-100,1),
     ('R4','S4','ST2','V1','2027-01','IT4','O4','VB','EUR',200,'REQ4','','','','','','','','','','','Held missing statement line','',1),
     ('R5','S5','ST3','V2','2027-01','IT5','O5','VC','INR',100,'REQ5','S5','ST3','V1','2027-01','IT5','O5','VC','INR',100,'EV5','Held statement tuple mismatch','',1),
     ('R6','S6','ST3','V2','2027-01','IT6','O6','VC','INR',100,'REQ6','S6','ST3','V2','2027-01','IT6','O6','VC','USD',100,'EV6','Held statement tuple mismatch','',1),
     ('R7','S7','ST4','V1','2027-01','IT7','O7','VA','USD',-100,'REQ7','S7','ST4','V1','2027-01','IT7','O7','VA','USD',-100,'EV7','Held duplicate expected sale key','',1),
     ('R8','S7','ST4','V1','2027-01','IT7','O7','VA','USD',-100,'REQ7','S7','ST4','V1','2027-01','IT7','O7','VA','USD',-100,'EV8','Held duplicate expected sale key','',0),
     ('','S8','ST4','V1','2027-01','IT8','O8','VA','USD',100,'REQ8','S8','ST4','V1','2027-01','IT8','O8','VA','USD',100,'EV9','Held missing record ID','',1),
     ('R10','','ST4','V1','2027-01','IT9','O9','VA','USD',100,'REQ9','','','','','','','','','','','Held missing expected key','','')]
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K=[f'{c}{r}' for c in 'ABCDEFGHIJK']
      L,M,N,O,P,Q,R,S,T,U=[f'{c}{r}' for c in 'LMNOPQRSTU']
      dup=group_count([('B',crit(B)),('C',crit(C)),('D',crit(D)),('E',crit(E))])
      pairs=[(B,L),(C,M),(D,N),(E,O),(F,P),(G,Q),(H,R),(I,S)]
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,E,F,G,H,I,K),'Held missing expected key'),(dup+'>1','Held duplicate expected sale key'),(neg(valid_choice(I,groups)),'Held unknown currency'),(neg(signed(J)),'Held invalid expected amount'),(missing(L,M,N,O,P,Q,R,S,T,U),'Held missing statement line'),(anyx(*(neg(exact(a,b)) for a,b in pairs)),'Held statement tuple mismatch'),(countid('U',U)+'>1','Held repeated line evidence'),(neg(signed(T)),'Held invalid observed amount'),(J+'<>'+T,'Amount mismatch')],good)
    def mark(r):
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$C$6:C{r},{crit(f"C{r}")},$D$6:D{r},{crit(f"D{r}")},$E$6:E{r},{crit(f"E{r}")})'
      return f'IF({missing(f"B{r}",f"C{r}",f"D{r}",f"E{r}")},"",IF({z}=1,1,0))'
    n=f'SUM({rng("X")})';c=f'COUNTIFS({rng("X")},1,{rng("V")},"{good}")'
    k=[metric('Known distinct expected sale keys','='+n,8,'i'),metric('Matched required sale keys','='+c,2,'i'),metric('Unmatched known sale keys','='+n+'-'+c,6,'i'),metric('Recorded matched fraction',f'=IF({n}=0,"",{c}/{n})',.25,'p'),metric('Held review rows','='+held_count('V'),7,'i')]
    def gs(r,j):
      den=f'SUMIF({rng("I")},B{r},{rng("X")})';num=f'COUNTIFS({rng("I")},B{r},{rng("X")},1,{rng("V")},"{good}")'
      return f'=IF({den}=0,"",{num}/{den})'
    gv=lambda g,j:[.5,0,0][groups.index(g)]
    return make('Consignment Sale Statement Line Coverage','consignment-sale-statement-line-coverage','Compare declared sale/statement/period/version/item/owner/venue/currency line key and signed amount against explicitly recorded statement line evidence.', ['Row ID','Expected sale alias','Statement alias','Statement revision','Period alias','Item alias','Owner alias','Venue alias','Currency','Signed expected minor units','Expected line evidence','Observed sale alias','Observed statement','Observed revision','Observed period','Observed item','Observed owner','Observed venue','Observed currency','Observed signed minor units','Statement line evidence','Review outcome','Observed minus expected minor units','Known expected key marker'],rows,{21:(review_guard(expr,'U'),cached(21)),22:(guard(lambda r:f'IF(OR(V{r}="{good}",V{r}="Amount mismatch"),T{r}-J{r},"")'),cached(22)),23:(checked_guard(mark,'V'),cached(23))},{8:options(groups),9:{'validate':'integer','criteria':'between','minimum':-100000000,'maximum':100000000},18:options(groups),19:{'validate':'integer','criteria':'between','minimum':-100000000,'maximum':100000000}},{9:'i',19:'i',22:'i',23:'i'},k,groups,['Matched expected key fraction'],gs,gv,['One explicit expected sale key by sale alias, statement ID/revision and period label, authoritative item/owner/venue/currency and signed integer minor units. Separately record exact observed statement tuple and unique evidence. Include all required sale keys even when observed line missing. Explicit zero line valid; negative signed adjustment only if already recorded by user. Duplicate expected key held. Missing admin ID keeps known logical key in denominator; absent logical key separately held.','Difference observed minus expected only for matching metadata and valid amounts. No cross-currency amount sums, payouts, commission, tax, sale/ownership verification or financial guidance. Zero denominator blank.'],chart_title='Recorded Exact Sale-line Coverage by Currency',chart_pct=True)
def fabric():
    groups=['mm','cm'];good='Reservation covered';empty=('','','','','','')
    def r(id,p,u,l,w,e,state,one,two,out,need='',remaining='',width=''):
      return(id,p,u,l,w,e,state,*one,*two,out,need,remaining,width)
    def rec(id,p,u,l,w,e):return(id,p,u,l,w,e)
    rows=[
     r('R1','P1','mm',1000,500,'REQ1','Records',rec('RS1','P1','mm',400,300,'EV1'),rec('RS2','P1','mm',500,500,'EV2'),good,900,100,500),
     r('R2','P2','mm',500,200,'REQ2','Records',rec('RS3','P2','mm',300,300,'EV3'),empty,'Width exceeds available',300,200,300),
     r('R3','P3','cm',100,50,'REQ3','Records',rec('RS4','P3','cm',110,40,'EV4'),empty,'Length exceeds available',110,-10,40),
     r('R4','P4','cm',100,30,'REQ4','Records',rec('RS5','P4','cm',110,40,'EV5'),empty,'Length and width exceed available',110,-10,40),
     r('R5','P5','cm',100,50,'REQ5','No reservations',empty,empty,'Reservation covered',0,100,0),
     r('R6','P6','mm',500,300,'REQ6','Records',rec('RS6','P6','cm',20,10,'EV6'),empty,'Held reservation tuple mismatch'),
     r('R7','P7','mm',500,300,'REQ7','Records',rec('RS7','P7','mm',200,200,'EV7'),empty,'Held repeated reservation/evidence'),
     r('R8','P8','mm',500,300,'REQ8','Records',rec('RS7','P8','mm',200,200,'EV8'),empty,'Held repeated reservation/evidence'),
     r('','P9','cm',50,30,'REQ9','Records',rec('RS8','P9','cm',20,20,'EV9'),empty,'Held missing record ID'),
     r('R10','P10','cm',50,30,'REQ10','Unknown',empty,empty,'Held unknown reservations'),
     r('R11','P11','cm',50,30,'REQ11','Records',rec('RS9','P11','cm',20,20,'EV10'),empty,'Held reservation revision mismatch')]
    rows=[x[:19]+('V1','V0' if x[0]=='R11' else ('V1' if x[7] else ''),'V1' if x[13] else '')+x[19:] for x in rows]
    # H:M and N:S slots, T status U summed length V remaining W max width
    def expr(r):
      A,B,C,D,E,F,G=[f'{c}{r}' for c in 'ABCDEFG']
      tests=[(blank(f'T{r}'),'Held missing piece revision'),(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,E,F),'Held missing piece evidence'),(countid('B',B)+'>1','Held duplicate available piece'),(neg(valid_choice(C,groups)),'Held unit'),(anyx(neg(posint(D)),neg(posint(E))),'Held invalid available dimensions'),(neg(valid_choice(G,['Records','No reservations'])),'Held unknown reservations'),(allx(exact(G,q('No reservations')),f'COUNTA(H{r}:S{r})>0'),'Held contradictory no reservations'),(allx(exact(G,q('Records')),f'COUNTA(H{r}:S{r})=0'),'Held unknown reservations')]
      for cs in ('HIJKLM','NOPQRS'):
        i,p,u,l,w,ev=[f'{c}{r}' for c in cs];pr=f'COUNTA({i}:{ev})>0'
        rev='U' if cs=='HIJKLM' else 'V'
        tests += [(allx(pr,neg(exact(f'T{r}',f'{rev}{r}'))),'Held reservation revision mismatch'),(allx(neg(pr),neg(blank(f'{rev}{r}'))),'Held conflicting reservation revision'),(allx(pr,missing(i,p,u,l,w,ev)),'Held missing reservation'),(allx(pr,anyx(neg(exact(B,p)),neg(exact(C,u)))),'Held reservation tuple mismatch'),(allx(pr,anyx(neg(posint(l)),neg(posint(w)))),'Held invalid reserved dimensions'),(allx(pr,anyx(refs_unique(i,['H','N'])+'>1',refs_unique(ev,['M','S'])+'>1')),'Held repeated reservation/evidence')]
      tests += [(allx(f'SUM(K{r},Q{r})>D{r}',f'MAX(L{r},R{r})>E{r}'),'Length and width exceed available'),(f'SUM(K{r},Q{r})>D{r}','Length exceeds available'),(f'MAX(L{r},R{r})>E{r}','Width exceeds available')]
      return ladder(tests,good)
    states=[good,'Width exceeds available','Length exceeds available','Length and width exceed available']
    eligible=lambda r:anyx(*(exact(f'W{r}',q(s)) for s in states))
    k=[metric('Available piece rows reviewed','='+all_assessed('W'),11,'i'),metric('Comparable reservations covered','='+row_count('W',good),2,'i'),metric('Comparable length exceedance rows','='+row_count('W','Length exceeds available')+'+'+row_count('W','Length and width exceed available'),2,'i'),metric('Comparable width exceedance rows','='+row_count('W','Width exceeds available')+'+'+row_count('W','Length and width exceed available'),2,'i'),metric('Held piece rows','='+held_count('W'),6,'i')]
    def gs(r,j):
      n='+'.join(f'COUNTIFS({rng("C")},B{r},{rng("W")},{q(s)})' for s in states)
      v='+'.join(f'SUMIFS({rng("D")},{rng("C")},B{r},{rng("W")},{q(s)})' for s in states) if j==0 else f'SUMIF({rng("C")},B{r},{rng("X")})'
      return f'=IF(({n})=0,"",{v})'
    gv=lambda g,j:[[1500,300],[1200,220]][j][groups.index(g)]
    heads=['Row ID','Available piece alias','Declared unit','Available length','Available width','Piece evidence','Reservation inventory']
    for j in [1,2]:heads +=[f'Reservation {j} ID',f'Reservation {j} piece',f'Reservation {j} unit',f'Reservation {j} length',f'Reservation {j} width',f'Reservation {j} evidence']
    heads+=['Available piece revision','Reservation 1 revision','Reservation 2 revision','Review outcome','Total reserved length','Available minus reserved length','Maximum requested width']
    return make('Sewing Fabric Piece Reservation Check','sewing-fabric-piece-reservation-check','Compare explicit rectangular fabric piece metadata against up to two independent length/width reservation records.',heads,rows,{22:(review_guard(expr,'V'),cached(22)),23:(guard(lambda r:f'IF({eligible(r)},SUM(K{r},Q{r}),"")'),cached(23)),24:(guard(lambda r:f'IF({eligible(r)},D{r}-X{r},"")'),cached(24)),25:(guard(lambda r:f'IF({eligible(r)},MAX(L{r},R{r}),"")'),cached(25))},{2:options(groups),3:integer(100000000),4:integer(100000000),6:options(['Records','No reservations','Unknown']),9:options(groups),10:integer(100000000),11:integer(100000000),15:options(groups),16:integer(100000000),17:integer(100000000)},{3:'i',4:'i',10:'i',11:'i',16:'i',17:'i',23:'i',24:'i',25:'i'},k,groups,['Comparable available length','Comparable total reserved length'],gs,gv,['One uniquely identified available rectangular fabric piece, positive integer length/width in the same declared mm or cm unit. Up to TWO distinct reservation IDs and evidence, exact piece/unit/revision and positive explicit lengths/widths. No reservations explicit with all slots blank; unknown held. Reservations use a simplified sequential length sum and independent maximum width check; no nesting, orientation, shrinkage, margins or positioning. More reservations require a complete ledger.','Comparison is metadata-only, not a cutting layout, fit, instructions or guarantee. Length exceedance and width exceedance separate, negative remaining length visible, true zero reservations recorded. No real pattern, payment or purchase. Chart sums valid lengths by same unit; unavailable evidence blank.'],chart_title='Comparable Fabric Length vs Reserved Length by Unit')
def cuts():
    groups=['View A','View B','View C','View D'];good='Cut count matched'
    rows=[
     ('R1','PAT1','V1','View A','P1','Required',2,'INV1','PAT1','V1','View A','P1',2,'EV1',good,1,0),
     ('R2','PAT1','V1','View A','P2','Required',2,'INV2','PAT1','V1','View A','P2',0,'EV2','Count mismatch',1,-2),
     ('R3','PAT1','V1','View A','P3','Required',1,'INV3','','','','','','','Held missing cut record',1,''),
     ('R4','PAT1','V1','View B','P1','Required',1,'INV4','PAT1','V0','View B','P1',1,'EV4','Held pattern/view mismatch',1,''),
     ('R5','PAT1','V1','View B','P2','Required',2,'INV5','PAT1','V1','View B','P2',3,'EV5','Held duplicate piece key',1,''),
     ('R6','PAT1','V1','View B','P2','Required',2,'INV5','PAT1','V1','View B','P2',2,'EV6','Held duplicate piece key',0,''),
     ('R7','PAT1','V1','View C','PX','Unexpected',0,'INV7','PAT1','V1','View C','PX',1,'EV7','Unexpected cut record','',''),
     ('','PAT1','V1','View A','P4','Required',1,'INV8','PAT1','V1','View A','P4',1,'EV8','Held missing record ID',1,''),
     ('R9','PAT1','V1','View C','P1','Required',1,'INV9','PAT1','V1','View C','P1',1,'EV9',good,1,0),
     ('R10','PAT1','V1','View C','','Required',1,'INV10','','','','','','','Held missing piece key','','')]
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N=[f'{c}{r}' for c in 'ABCDEFGHIJKLMN']
      dup=group_count([('B',crit(B)),('C',crit(C)),('D',crit(D)),('E',crit(E))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,E,H),'Held missing piece key'),(dup+'>1','Held duplicate piece key'),(neg(valid_choice(F,['Required','Unexpected'])),'Held inventory role'),(allx(exact(F,q('Required')),neg(posint(G))),'Held invalid required count'),(allx(exact(F,q('Unexpected')),neg(allx(nzint(G),G+'=0'))),'Held invalid unexpected baseline'),(missing(I,J,K,L,M,N),'Held missing cut record'),(anyx(neg(exact(B,I)),neg(exact(C,J)),neg(exact(D,K)),neg(exact(E,L))),'Held pattern/view mismatch'),(neg(nzint(M)),'Held invalid cut count'),(countid('N',N)+'>1','Held repeated cut evidence'),(exact(F,q('Unexpected')),'Unexpected cut record'),(G+'<>'+M,'Count mismatch')],good)
    def mark(r):
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$C$6:C{r},{crit(f"C{r}")},$D$6:D{r},{crit(f"D{r}")},$E$6:E{r},{crit(f"E{r}")},$F$6:F{r},"Required")'
      return f'IF(OR(F{r}<>"Required",{missing(f"B{r}",f"C{r}",f"D{r}",f"E{r}")}),"",IF({z}=1,1,0))'
    n=f'SUM({rng("P")})';c=f'COUNTIFS({rng("P")},1,{rng("O")},"{good}")'
    k=[metric('Known required piece keys','='+n,7,'i'),metric('Matching required keys','='+c,2,'i'),metric('Unmatched required keys','='+n+'-'+c,5,'i'),metric('Matching required fraction',f'=IF({n}=0,"",{c}/{n})',2/7,'p'),metric('Held rows','='+held_count('O'),6,'i'),metric('Unexpected cut rows','='+row_count('O','Unexpected cut record'),1,'i')]
    def gs(r,j):
      den=f'SUMIF({rng("D")},B{r},{rng("P")})';num=f'COUNTIFS({rng("D")},B{r},{rng("P")},1,{rng("O")},"{good}")'
      return f'=IF({den}=0,"",{num}/{den})'
    gv=lambda g,j:[.25,0,1,''][groups.index(g)]
    return make('Sewing Pattern Piece Cut Count Reconcile','sewing-pattern-piece-cut-count-reconcile','Compare explicitly inventoried synthetic pattern/version/view/piece keys and required counts to separately recorded observed cut count evidence.', ['Row ID','Pattern alias','Expected version','Expected view','Required piece key','Inventory role','Required count','Inventory evidence','Observed pattern','Observed version','Observed view','Observed piece key','Observed cut count','Cut evidence','Review outcome','Known required key marker','Observed minus required count'],rows,{14:(review_guard(expr,'N'),cached(14)),15:(checked_guard(mark,'O'),cached(15)),16:(guard(lambda r:f'IF(OR(O{r}="{good}",O{r}="Count mismatch"),M{r}-G{r},"")'),cached(16))},{5:options(['Required','Unexpected']),6:integer(100000000),12:integer(100000000)},{6:'i',12:'i',15:'i',16:'i'},k,groups,['Matched required piece key fraction'],gs,gv,['One authoritative pattern/version/view/piece alias key and explicit required positive integer count. Enter all required keys even without observations. Unexpected records clearly marked with baseline zero, observed count/evidence explicit. Same exact observed tuple and unique evidence; observed zero valid. Duplicate/conflicting keys or absent records held.','Known required logical key remains denominator if administrative ID missing; unknown logical key separately held. Chart groups editable; no required keys means blank. Synthetic identifiers only, no protected patterns, cutting, fit, sizing, sewing technique, purchase or actual completion claim.'],chart_title='Recorded Required Piece Count Coverage',chart_pct=True)
if __name__=='__main__':
    funcs=[custody,sale,fabric,cuts,trips,fuel]
    # Public adjacent references are recorded in the separate batch demand note.
    refs=['https://www.etsy.com/listing/176677839/simple-consignment-tracking-worksheet','https://payhip.com/b/xq2jF','https://analystbuilt.com/templates/sewing-project-planner/','https://www.notion.com/templates/sew-smart-planner','https://shopmat.gumroad.com/l/pesvh','https://safee.com/templates/fleet-fuel-log-template/']
    results=[]
    for f,ref in zip(funcs,refs):
      e=f();e.update(workflow_family=e['slug'],demand_reference=ref,dedup_note='Other formats of this workflow are not separate independent workflow families.');results.append(e)
    (OUT/'manifest.json').write_text(json.dumps(results,indent=2)+'\n')
