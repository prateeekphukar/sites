#!/usr/bin/env python3
"""Six original music metadata, podcast release records and tabletop evidence spreadsheet templates by Peedeefff; requires XlsxWriter."""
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
            for word in ('Target met','Slot matched','Marker matched','Platform matched','Session matched','Total matched'):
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
    chart.set_x_axis({'label_position':'low','num_font':{'color':ink}});chart.set_y_axis({'num_format':'0%' if chart_pct else '0.##','major_gridlines':{'visible':True,'line':{'color':'#D6E9E5'}},'num_font':{'color':ink},**({'min':0} if slug=='music-recital-running-order-duration-audit' else {})});chart.set_legend({'position':'bottom'} if len(series)>1 else {'none':True})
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
def positiveint(c,hi='100000000'):return valid_num(c,'1',str(hi),True)
def nonnegative(c,hi='100000000'):return valid_num(c,'0',str(hi),True)
def signed(c):return valid_num(c,'-100000000','100000000',True)
def held_count(c):return row_count(c,'Held*')
def chapters():
    groups=['Episode A','Episode B','Episode C','Episode D','Episode E','Episode F','Episode G'];good='Marker matched'
    # A ID B episode C version D duration E count F ordinal G key H first policy I min spacing J expected evidence K observed episode L revision M key N ordinal O start P evidence Q gate R marker review S episode review T chapter key U episode marker
    rows=[
     ('R1','Episode A','V1',10000,2,1,'C1','First zero',1000,'I1','Episode A','V1','C1',1,0,'EV1','Input valid',good,'Episode marker set complete',1,1),
     ('R2','Episode A','V1',10000,2,2,'C2','First zero',1000,'I2','Episode A','V1','C2',2,4000,'EV2','Input valid',good,'Episode marker set complete',1,0),
     ('R3','Episode B','V1',10000,2,1,'C1','First zero',1000,'I3','Episode B','V1','C1',1,0,'EV3','Input valid',good,'Held episode marker set',1,1),
     ('R4','Episode B','V1',10000,2,2,'C2','First zero',1000,'I4','Episode B','V1','C2',2,500,'EV4','Input valid','Held minimum spacing','Held episode marker set',1,0),
     ('R5','Episode C','V1',10000,2,1,'C1','First zero',0,'I5','Episode C','V1','C1',1,0,'EV5','Input valid',good,'Held episode marker set',1,1),
     ('R6','Episode C','V1',10000,2,2,'C2','First zero',0,'I6','Episode C','V1','C2',2,0,'EV6','Input valid','Held non-increasing marker','Held episode marker set',1,0),
     ('R7','Episode D','V1',10000,1,1,'C1','First zero',0,'I7','Episode D','V0','C1',1,0,'EV7','Held observed key/revision mismatch','Held observed key/revision mismatch','Held episode marker set',1,1),
     ('R8','Episode E','V1',10000,1,1,'C1','Any first',0,'I8','Episode E','V1','C1',1,10000,'EV8','Held invalid start marker','Held invalid start marker','Held episode marker set',1,1),
     ('','Episode F','V1',10000,1,1,'C1','First zero',0,'I9','Episode F','V1','C1',1,0,'EV9','Held missing record ID','Held missing record ID','Held episode marker set',1,1),
     ('R10','Episode G','V1',10000,1,1,'C1','First zero',0,'I10','','','','','','','Held missing marker evidence','Held missing marker evidence','Held episode marker set',1,1),
     ('R11','Episode G','V1',10000,1,1,'','First zero',0,'I11','','','','','','','Held missing chapter key','Held missing chapter key','Held episode marker set','',0)]
    def key(r):return [('B',crit(f'B{r}')),('C',crit(f'C{r}'))]
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOP']
      n=countid('B',B);same=group_count(key(r)+[('D',D),('E',E),('H',crit(H)),('I',I)])
      dup=group_count(key(r)+[('G',crit(G))]);pos=group_count(key(r)+[('F',F)])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,G,J),'Held missing chapter key'),(anyx(neg(positiveint(D,'864000000')),neg(positiveint(E,'200')),neg(positiveint(F,'200')),F+'>'+E,neg(valid_choice(H,['First zero','Any first'])),neg(nonnegative(I,'864000000'))),'Held invalid inventory'),(n+'<>'+same,'Held conflicting episode inventory'),(dup+'>1','Held duplicate chapter key'),(pos+'>1','Held duplicate expected ordinal'),(missing(K,L,M,N,O,P),'Held missing marker evidence'),(anyx(neg(exact(B,K)),neg(exact(C,L)),neg(exact(G,M)),F+'<>'+N),'Held observed key/revision mismatch'),(anyx(neg(nonnegative(O,'864000000')),O+'>='+D),'Held invalid start marker'),(countid('P',P)+'>1','Held repeated marker evidence')],'Input valid')
    # For Episode G known chapter C1 shares same ordinal with missing-key row; row must hold duplicate expected ordinal, not missing marker.
    rows[9]=rows[9][:16]+('Held duplicate expected ordinal','Held duplicate expected ordinal','Held episode marker set',1,1)
    def marker(r):
      prev=group_count(key(r)+[('F',f'F{r}-1'),('Q',q('Input valid'))])
      prevval=f'SUMIFS({rng("O")},{rng("B")},{crit(f"B{r}")},{rng("C")},{crit(f"C{r}")},{rng("F")},F{r}-1,{rng("Q")},"Input valid")'
      return f'IF(Q{r}<>"Input valid",Q{r},IF(F{r}=1,IF(AND(H{r}="First zero",O{r}<>0),"Held first marker not zero","{good}"),IF({prev}<>1,"Held preceding marker unavailable",IF(O{r}<={prevval},"Held non-increasing marker",IF(O{r}-{prevval}<I{r},"Held minimum spacing","{good}")))))'
    def ep(r):
      n=countid('B',f'B{r}'); matched=group_count(key(r)+[('R',q(good))])
      return f'IF(OR({missing(f"B{r}",f"C{r}")},NOT({positiveint(f"E{r}","200")}),{n}<>E{r},{matched}<>E{r}),"Held episode marker set","Episode marker set complete")'
    def chaptermark(r):
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$C$6:C{r},{crit(f"C{r}")},$G$6:G{r},{crit(f"G{r}")})'
      return f'IF({missing(f"B{r}",f"C{r}",f"G{r}")},"",IF({z}=1,1,0))'
    def epmark(r):
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$C$6:C{r},{crit(f"C{r}")})'
      return f'IF({missing(f"B{r}",f"C{r}")},"",IF({z}=1,1,0))'
    n=f'SUM({rng("T")})';c=f'COUNTIFS({rng("T")},1,{rng("R")},"{good}")';en=f'SUM({rng("U")})';ec=f'COUNTIFS({rng("U")},1,{rng("S")},"Episode marker set complete")'
    k=[metric('Known expected chapter keys','='+n,10,'i'),metric('Recorded marker keys matched','='+c,4,'i'),metric('Required keys not matched','='+n+'-'+c,6,'i'),metric('Known episode revision keys','='+en,7,'i'),metric('Complete episode marker sets','='+ec,1,'i'),metric('Held marker review rows','='+held_count('R'),7,'i')]
    def gs(r,j):
      den=f'SUMIF({rng("B")},B{r},{rng("T")})';num=f'COUNTIFS({rng("B")},B{r},{rng("T")},1,{rng("R")},"{good}")'
      return '='+num if j==0 else '='+den+'-'+num
    gv=lambda g,j:[[2,1,1,0,0,0,0],[0,1,1,1,1,1,1]][j][groups.index(g)]
    return make('Podcast Chapter Marker Version Audit','podcast-chapter-marker-version-audit','Verify synthetic expected chapter inventory and ordered marker start coordinates against the declared final episode revision.', ['Row ID','Episode alias','Expected revision','Duration milliseconds','Expected chapter count','Expected ordinal','Expected chapter key','First-marker policy','Minimum spacing ms','Inventory evidence','Observed episode','Observed revision','Observed chapter key','Observed ordinal','Observed start ms','Marker evidence','Input review','Marker review','Episode review','Known chapter marker','Known episode marker'],rows,{16:(review_guard(expr,'P'),cached(16)),17:(checked_guard(marker,'Q'),cached(17)),18:(checked_guard(ep,'Q'),cached(18)),19:(checked_guard(chaptermark,'Q'),cached(19)),20:(checked_guard(epmark,'Q'),cached(20))},{3:integer(864000000),4:integer(200),5:integer(200),7:options(['First zero','Any first']),8:integer(864000000),13:integer(200),14:integer(864000000)},{3:'i',4:'i',5:'i',8:'i',13:'i',14:'i',19:'i',20:'i'},k,groups,['Matched chapter keys','Other known chapter keys'],gs,gv,['One final episode revision per alias, positive declared duration integer ms, consistent expected chapter count 1..200, one authoritative key/ordinal per row. Repeat same first-marker policy and minimum spacing (zero means no extra minimum); include every expected chapter even if marker evidence missing. Observed episode/revision/key/ordinal exact, nonnegative start strictly less than duration; first zero where declared. Subsequent starts strictly increase and meet minimum spacing.','Individual marker check requires its preceding input-valid marker; entire episode set complete only when every entered expected ordinal is valid, distinct, and count equals declared total. Missing administrative ID keeps known logical key; missing subject held separately. No actual audio, titles, transcript, playback, upload or platform compliance claim. Chart counts keys by editable episode alias.'],chart_title='Recorded Chapter Marker Review by Episode')
def scores():
    groups=['Session A','Session B','Session C','Session D','Session E'];good='Total matched'
    # header and authoritative Round rows. A record, B type, C session, D game, E revision, F participant, G count, H reported total, I round, J inventory evidence, K observed session,L game,M revision,N participant,O round,P points,Q evidence,R input,S final,T diff,U header marker,V round marker
    def head(id,s,g,v,p,n,total,ev,gate,out,diff='',mark=1):
      return(id,'Total',s,g,v,p,n,total,'',ev,'','','','','','','',gate,out,diff,mark,'')
    def line(id,s,g,v,p,key,ev,os,og,ov,op,ok,pts,obs,gate,out,mark=1):
      return(id,'Round',s,g,v,p,'','',key,ev,os,og,ov,op,ok,pts,obs,gate,out,'','',mark)
    rows=[
      head('H1','Session A','Game A','V1','P1',2,5,'REQ1','Total valid',good,0),
      line('L1','Session A','Game A','V1','P1','Round1','IR1','Session A','Game A','V1','P1','Round1',7,'EV1','Round valid','Round matched'),
      line('L2','Session A','Game A','V1','P1','Round2','IR2','Session A','Game A','V1','P1','Round2',-2,'EV2','Round valid','Round matched'),
      head('H2','Session A','Game A','V1','P2',2,4,'REQ2','Total valid','Total mismatch',-1),
      line('L3','Session A','Game A','V1','P2','Round1','IR3','Session A','Game A','V1','P2','Round1',0,'EV3','Round valid','Round matched'),
      line('L4','Session A','Game A','V1','P2','Round2','IR4','Session A','Game A','V1','P2','Round2',3,'EV4','Round valid','Round matched'),
      head('H3','Session B','Game B','V2','P3',2,3,'REQ3','Total valid','Held incomplete round set'),
      line('L5','Session B','Game B','V2','P3','Round1','IR5','Session B','Game B','V2','P3','Round1',2,'EV5','Round valid','Round matched'),
      line('','Session B','Game B','V2','P3','Round2','IR6','Session B','Game B','V2','P3','Round2',1,'EV6','Held missing record ID','Held round'),
      head('','Session C','Game C','V1','P4',1,1,'REQ4','Held missing record ID','Held total header'),
      line('L7','Session C','Game C','V1','P4','Round1','IR7','Session C','Game C','V1','P4','Round1',1,'EV7','Round valid','Held round'),
      head('H5','Session D','Game D','V1','P5',1,0,'REQ5','Total valid',good,0),
      line('L8','Session D','Game D','V1','P5','Round1','IR8','Session D','Game D','V1','P5','Round1',0,'EV8','Round valid','Round matched'),
      head('H6','Session D','Game D','V1','P6',2,10,'REQ6','Total valid','Held incomplete round set'),
      line('L9','Session D','Game D','V1','P6','Round1','IR9','Session D','Game D','V1','P6','Round1',5,'EV9','Held duplicate round key','Held round'),
      line('L10','Session D','Game D','V1','P6','Round1','IR10','Session D','Game D','V1','P6','Round1',5,'EV10','Held duplicate round key','Held round',0),
      ('R17','Unknown','Session E','Game E','V1','P7','','','','','','','','','','','','Held record type','Held unclassified row','','','')]
    def key(r):return [(c,crit(f'{c}{r}')) for c in 'CDEF']
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOPQ']
      h=group_count([('B',q('Total'))]+key(r));l=group_count([('B',q('Round'))]+key(r)+[('I',crit(I))])
      return ladder([(neg(valid_choice(B,['Total','Round'])),'Held record type'),(countid('A',A)+'>1','Held duplicate row ID'),(missing(C,D,E,F,J),'Held missing inventory facts'),(allx(exact(B,q('Total')),h+'>1'),'Held duplicate total header'),(allx(exact(B,q('Total')),anyx(neg(positiveint(G,'200')),neg(signed(H)),neg(blank(I)),f'COUNTA(K{r}:Q{r})>0')),'Held invalid total header'),(exact(B,q('Total')),'Total valid'),(anyx(blank(I),f'COUNTA(G{r}:H{r})>0'),'Held invalid expected round'),(l+'>1','Held duplicate round key'),(missing(K,L,M,N,O,Q),'Held missing round evidence'),(anyx(neg(exact(C,K)),neg(exact(D,L)),neg(exact(E,M)),neg(exact(F,N)),neg(exact(I,O))),'Held observed round mismatch'),(neg(signed(P)),'Held missing/invalid signed points'),(countid('Q',Q)+'>1','Held repeated round evidence')],'Round valid')
    def hdr(r):return group_count([('B',q('Total'))]+key(r)+[('R',q('Total valid'))])+'=1'
    def validset(r):
      entered=group_count([('B',q('Round'))]+key(r));valid=group_count([('B',q('Round'))]+key(r)+[('R',q('Round valid'))])
      unknown=group_count(key(r))+'-'+group_count(key(r)+[('B',q('Round'))])+'-'+group_count(key(r)+[('B',q('Total'))])
      return allx(f'R{r}="Total valid"',entered+f'=G{r}',valid+f'=G{r}',f'({unknown})=0')
    def total(r):return 'SUMIFS('+rng('P')+','+','.join(rng(c)+','+v for c,v in key(r)+[('B',q('Round')),('R',q('Round valid'))])+')'
    def final(r):return f'IF(B{r}="Total",IF(R{r}<>"Total valid","Held total header",IF({validset(r)},IF({total(r)}=H{r},"{good}","Total mismatch"),"Held incomplete round set")),IF(B{r}="Round",IF(AND(R{r}="Round valid",{hdr(r)}),"Round matched","Held round"),"Held unclassified row"))'
    def mark(r,kind):
      z=f'COUNTIFS($B$6:B{r},{q(kind)},'+','.join(f'${c}$6:{c}{r},{crit(f"{c}{r}")}' for c in 'CDEF')+(f',$I$6:I{r},{crit(f"I{r}")}' if kind=='Round' else '')+')'
      fields=[f'{c}{r}' for c in 'CDEF']+([f'I{r}'] if kind=='Round' else [])
      return f'IF(OR(B{r}<>{q(kind)},{missing(*fields)}),"",IF({z}=1,1,0))'
    n=f'SUM({rng("U")})';c=f'COUNTIFS({rng("U")},1,{rng("S")},"{good}")';mis=f'COUNTIFS({rng("U")},1,{rng("S")},"Total mismatch")'
    k=[metric('Known distinct total keys','='+n,6,'i'),metric('Matched total keys','='+c,2,'i'),metric('Comparable mismatched keys','='+mis,1,'i'),metric('Held known total keys','='+n+'-'+c+'-'+mis,3,'i'),metric('Known distinct round keys',f'=SUM({rng("V")})',9,'i'),metric('Held round rows','='+row_count('S','Held round'),4,'i'),metric('Held unclassified rows','='+row_count('S','Held unclassified row'),1,'i'),metric('Held unlinked rows',f'=COUNTIFS({rng("B")},"Total",{rng("S")},"Held*",{rng("U")},"")+COUNTIFS({rng("B")},"Round",{rng("S")},"Held*",{rng("V")},"")',0,'i')]
    def gs(r,j):
      c=f'COUNTIFS({rng("C")},B{r},{rng("U")},1,{rng("S")},"{good}")';mis=f'COUNTIFS({rng("C")},B{r},{rng("U")},1,{rng("S")},"Total mismatch")';den=f'COUNTIFS({rng("C")},B{r},{rng("U")},1)'
      return '='+[c,mis,den+'-'+c+'-'+mis][j]
    gv=lambda g,j:[[1,0,0,1,0],[1,0,0,0,0],[0,1,1,1,0]][j][groups.index(g)]
    return make('Tabletop Round Score Total Evidence','tabletop-round-score-total-evidence','Compare explicit non-gambling synthetic reported total points against complete independently recorded expected round keys.', ['Record ID','Record type','Session alias','Game alias','Revision','Participant alias','Required round count','Reported signed total','Expected round alias','Inventory evidence','Observed session','Observed game','Observed revision','Observed participant','Observed round alias','Recorded signed points','Observation evidence','Input review','Final review','Signed difference (observed−reported)','Known total marker','Known round marker'],rows,{17:(review_guard(expr,'Q'),cached(17)),18:(checked_guard(final,'R'),cached(18)),19:(checked_guard(lambda r:f'IF(AND(B{r}="Total",{validset(r)}),{total(r)}-H{r},"")','R'),cached(19)),20:(checked_guard(lambda r:mark(r,'Total'),'R'),cached(20)),21:(checked_guard(lambda r:mark(r,'Round'),'R'),cached(21))},{1:options(['Total','Round']),6:integer(200),7:{'validate':'integer','criteria':'between','minimum':-100000000,'maximum':100000000},15:{'validate':'integer','criteria':'between','minimum':-100000000,'maximum':100000000}},{6:'i',7:'i',15:'i',19:'i',20:'i',21:'i'},k,groups,['Matched total keys','Comparable mismatches','Held total keys'],gs,gv,['One Total header per exact synthetic session/game/revision/participant alias with positive declared expected round count and reported signed integer points, evidence. One authoritative Round row per expected round alias with independent inventory evidence and same header tuple; record exact observed tuple/round, signed integer points including valid zero, observation evidence. Include every required key even if evidence missing. Complete unique set only, no invented missing round.','Difference sum recorded points minus reported total only when all exact required rounds/evidence complete and count matches; duplicates, mismatches, extra or missing hold total. Known logical keys retained on missing admin ID; unlinked/unclassified held separately. Chart compares counts of total records by session, not score rankings. No actual people or game titles, rules, betting, gambling, stakes, payouts, win determination or ranking.'],chart_title='Recorded Total Evidence Review by Session')
def tempo():
    groups=['Context A','Context B','Context C','Context D'];good='Target met';t=T(2027,1,10,12)
    rows=[
     ('R1','EX1','V1','Context A','Beat unit A',100,4,'REQ1','EX1','V1','Context A','Beat unit A',105,4,10,t,'EV1',good,5),
     ('R2','EX2','V1','Context A','Beat unit A',100,4,'REQ2','EX2','V1','Context A','Beat unit A',95,4,0,t,'EV2','Target not met',-5),
     ('R3','EX3','V1','Context B','Beat unit B',120,4,'REQ3','EX3','V1','Context B','Beat unit B',125,3,5,t,'EV3','Target not met',5),
     ('R4','EX4','V1','Context B','Beat unit B',120,3,'REQ4','EX4','V1','Context B','Beat unit B',120,3,5,t,'EV4',good,0),
     ('R5','EX5','V1','Context A','Beat unit A',100,4,'REQ5','EX5','V0','Context A','Beat unit A',100,4,10,t,'EV5','Held observed tuple mismatch',''),
     ('R6','EX6','V1','Context C','Beat unit A',100,3,'REQ6','EX6','V1','Context C','Beat unit B',100,3,10,t,'EV6','Held observed tuple mismatch',''),
     ('R7','EX7','V1','Context C','Beat unit A',100,3,'REQ7','EX7','V1','Context C','Beat unit A',0,3,10,t,'EV7','Held invalid tempo/quality/minutes',''),
     ('R8','EX8','V1','Context C','Beat unit A',100,3,'REQ8','EX8','V1','Context C','Beat unit A',100,3,'',t,'EV8','Held invalid tempo/quality/minutes',''),
     ('','EX9','V1','Context B','Beat unit B',120,4,'REQ9','EX9','V1','Context B','Beat unit B',120,4,5,t,'EV9','Held missing record ID',''),
     ('R10','EX10','V1','Context C','Beat unit A',100,3,'REQ10','EX10','V1','Context C','Beat unit A',100,3,10,t,'EV9','Held repeated attempt evidence','')]
    # R9 also shares evidence EV9 and held missing ID; R10 duplicate, both not comparable
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOPQ']
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,E,H),'Held missing declared condition'),(neg(valid_choice(D,groups)),'Held unknown context'),(neg(valid_choice(E,['Beat unit A','Beat unit B'])),'Held beat unit'),(anyx(neg(positiveint(F,'1000')),neg(nonnegative(G,'5'))),'Held invalid declared target'),(missing(I,J,K,L,P,Q),'Held missing attempt evidence'),(anyx(neg(exact(B,I)),neg(exact(C,J)),neg(exact(D,K)),neg(exact(E,L))),'Held observed tuple mismatch'),(anyx(neg(positiveint(M,'1000')),neg(nonnegative(N,'5')),neg(nonnegative(O,'1440'))),'Held invalid tempo/quality/minutes'),(anyx(neg(tsvalid(P)),neg(tsvalid('Dashboard!$C$3')),P+'>Dashboard!$C$3'),'Held observation time'),(countid('Q',Q)+'>1','Held repeated attempt evidence'),(anyx(M+'<'+F,N+'<'+G),'Target not met')],good)
    k=[metric('Attempt rows reviewed','='+all_assessed('R'),10,'i'),metric('Comparable target met','='+row_count('R',good),2,'i'),metric('Comparable target not met','='+row_count('R','Target not met'),2,'i'),metric('Held attempt rows','='+held_count('R'),6,'i')]
    gs,gv=grouped(rows,3,17,groups,[good,'Target not met','Held*'],'D','R')
    return make('Music Practice Tempo Condition Evidence','music-practice-tempo-condition-evidence','Compare recorded numeric tempo and user-defined quality score to explicitly declared synthetic exercise condition metadata.', ['Row ID','Exercise alias','Expected revision','Expected context','Declared beat unit alias','Target BPM','Required quality score (0–5)','Condition evidence','Observed exercise','Observed revision','Observed context','Observed beat unit alias','Observed BPM','Recorded quality score (0–5)','Recorded practice minutes','Observation UTC','Attempt evidence','Review outcome','Observed minus target BPM'],rows,{17:(review_guard(expr,'Q'),cached(17)),18:(guard(lambda r:f'IF(OR(R{r}="{good}",R{r}="Target not met"),M{r}-F{r},"")'),cached(18))},{3:options(groups),4:options(['Beat unit A','Beat unit B']),5:integer(1000),6:integer(5),10:options(groups),11:options(['Beat unit A','Beat unit B']),12:integer(1000),13:integer(5),14:integer(1440),15:tsopt()},{5:'i',6:'i',12:'i',13:'i',14:'i',15:'ts',18:'i'},k,groups,['Comparable met','Comparable not met','Held'],gs,gv,['One independently recorded attempt per row, exact exercise/revision/context and explicitly defined same metronome beat-unit alias. No unit guessing or conversion. Positive integer BPM; user-provided quality rating 0–5 and threshold 0–5 (not an inferred assessment), duration whole minutes incl explicit zero. Evidence unique, observation at/before UTC cutoff. Target met if observed BPM at least target and observed score at least declared threshold.','Chart compares counts of record outcomes by declared context, not average or sum of incompatible BPM conditions. Held rows blank tempo difference; no actual performances, copyrighted music, pitches, rhythms, notation, lyrics, audio, training/health advice or proficiency inference.'],asof=CUT,chart_title='Recorded Tempo Target Review by Context')
def recital():
    groups=['Order A','Order B','Order C','Order D'];good='Slot matched'
    # one row per expected slot; event revision, count, ordinal, explicit durations, optional window repeat.
    rows=[
     ('R1','Order A','V1',2,1,'S1',300,20,600,'REQ1','Order A','V1',1,'S1',300,20,'EV1','Input valid',good,'Comparable complete',1,1),
     ('R2','Order A','V1',2,2,'S2',200,0,600,'REQ2','Order A','V1',2,'S2',210,0,'EV2','Input valid','Slot duration difference','Comparable complete',1,0),
     ('R3','Order B','V1',2,1,'S1',180,0,400,'REQ3','Order B','V1',1,'S1',180,0,'EV3','Input valid',good,'Held incomplete order',1,1),
     ('R4','Order B','V1',2,2,'S2',150,10,400,'REQ4','','','','','','','','Held missing observed slot','Held missing observed slot','Held incomplete order',1,0),
     ('R5','Order C','V1',1,1,'S1',120,0,'','REQ5','Order C','V0',1,'S1',120,0,'EV5','Held observed slot mismatch','Held observed slot mismatch','Held incomplete order',1,1),
     ('R6','Order C','V1',1,1,'S1',120,0,'','REQ6','Order C','V1',1,'S1',120,0,'EV6','Held duplicate slot key','Held duplicate slot key','Held incomplete order',0,0),
     ('','Order D','V1',2,1,'S1',90,0,200,'REQ7','Order D','V1',1,'S1',90,0,'EV7','Held missing record ID','Held missing record ID','Held incomplete order',1,1),
     ('R8','Order D','V1',2,2,'S2',0,0,200,'REQ8','Order D','V1',2,'S2',0,0,'EV8','Input valid',good,'Held incomplete order',1,0)]
    # duplicate Order C rows both primary duplicate prior to stale tuple check
    rows[4]=rows[4][:17]+('Held duplicate slot key','Held duplicate slot key','Held incomplete order',1,1)
    rows=[x+(-70 if x[0]=='R1' else '',) for x in rows]
    def key(r):return [('B',crit(f'B{r}')),('C',crit(f'C{r}'))]
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOPQ']
      n=countid('B',B);same=group_count(key(r)+[('D',D),('I',f'IF({blank(I)},"",I{r})' if False else I)])
      # blank optional window must be equal on all order rows; use blank criteria explicitly.
      sameblank=group_count(key(r)+[('D',D),('I','""')])
      samenon=group_count(key(r)+[('D',D),('I',I)])
      same=f'IF({blank(I)},{sameblank},{samenon})'
      dup=group_count(key(r)+[('F',crit(F))]);pos=group_count(key(r)+[('E',E)])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,F,J),'Held missing slot key'),(anyx(neg(positiveint(D,'200')),neg(positiveint(E,'200')),E+'>'+D,neg(nonnegative(G,'86400')),neg(nonnegative(H,'86400')),allx(neg(blank(I)),neg(nonnegative(I,'86400')))),'Held invalid declared slot'),(n+'<>'+same,'Held conflicting order inventory'),(dup+'>1','Held duplicate slot key'),(pos+'>1','Held duplicate slot ordinal'),(missing(K,L,M,N,O,P,Q),'Held missing observed slot'),(anyx(neg(exact(B,K)),neg(exact(C,L)),neg(exact(F,N)),E+'<>'+M),'Held observed slot mismatch'),(anyx(neg(nonnegative(O,'86400')),neg(nonnegative(P,'86400'))),'Held invalid observed duration'),(countid('Q',Q)+'>1','Held repeated slot evidence')],'Input valid')
    def slot(r):return f'IF(R{r}<>"Input valid",R{r},IF(AND(G{r}=O{r},H{r}=P{r}),"{good}","Slot duration difference"))'
    def order(r):
      n=countid('B',f'B{r}');v=group_count(key(r)+[('R',q('Input valid'))])
      return f'IF(OR({missing(f"B{r}",f"C{r}")},NOT({positiveint(f"D{r}","200")}),{n}<>D{r},{v}<>D{r}),"Held incomplete order","Comparable complete")'
    def mark(r,slot):
      fields=['B','C']+(['F'] if slot else []);z='COUNTIFS('+','.join(f'${c}$6:{c}{r},{crit(f"{c}{r}")}' for c in fields)+')'
      return f'IF({missing(*(f"{c}{r}" for c in fields))},"",IF({z}=1,1,0))'
    n=f'SUM({rng("U")})';c=f'COUNTIFS({rng("U")},1,{rng("S")},"{good}")';en=f'SUM({rng("V")})';ec=f'COUNTIFS({rng("V")},1,{rng("T")},"Comparable complete")'
    k=[metric('Known distinct expected slot keys','='+n,7,'i'),metric('Exact recorded slot keys','='+c,3,'i'),metric('Comparable duration difference rows','='+row_count('S','Slot duration difference'),1,'i'),metric('Held slot review rows','='+held_count('S'),4,'i'),metric('Known distinct order revisions','='+en,4,'i'),metric('Complete comparable orders','='+ec,1,'i')]
    def gs(r,j):
      cnt=f'COUNTIFS({rng("B")},B{r},{rng("T")},"Comparable complete",{rng("V")},1)'
      if j==2:
        w=f'COUNTIFS({rng("B")},B{r},{rng("T")},"Comparable complete",{rng("I")},"<>")'
        return f'=IF(OR({cnt}<>1,{w}=0),"",SUMIFS({rng("I")},{rng("B")},B{r},{rng("T")},"Comparable complete")/{w})'
      ca,cb=('G','H') if j==0 else ('O','P');v=f'SUMIFS({rng(ca)},{rng("B")},B{r},{rng("T")},"Comparable complete")+SUMIFS({rng(cb)},{rng("B")},B{r},{rng("T")},"Comparable complete")'
      return f'=IF({cnt}<>1,"",{v})'
    gv=lambda g,j:[[520,'','',''],[530,'','',''],[600,'','','']][j][groups.index(g)]
    def delta(r):
      total=f'SUMIFS({rng("O")},{rng("B")},{crit(f"B{r}")},{rng("C")},{crit(f"C{r}")})+SUMIFS({rng("P")},{rng("B")},{crit(f"B{r}")},{rng("C")},{crit(f"C{r}")})'
      return f'IF(AND(T{r}="Comparable complete",V{r}=1,ISNUMBER(I{r})),({total})-I{r},"")'
    return make('Music Recital Running Order Duration Audit','music-recital-running-order-duration-audit','Compare a declared synthetic performance-slot order to separately recorded order/duration evidence, using integer seconds.', ['Row ID','Running-order alias','Order revision','Expected slot count','Expected ordinal','Expected slot alias','Planned duration sec','Planned transition sec','Optional declared window sec','Inventory evidence','Observed order alias','Observed revision','Observed ordinal','Observed slot alias','Recorded duration sec','Recorded transition sec','Observation evidence','Input review','Slot review','Order review','Known slot marker','Known order marker','Recorded minus declared window sec'],rows,{17:(review_guard(expr,'Q'),cached(17)),18:(checked_guard(slot,'R'),cached(18)),19:(checked_guard(order,'R'),cached(19)),20:(checked_guard(lambda r:mark(r,True),'R'),cached(20)),21:(checked_guard(lambda r:mark(r,False),'R'),cached(21)),22:(checked_guard(delta,'T'),cached(22))},{3:integer(200),4:integer(200),6:integer(86400),7:integer(86400),8:integer(86400),12:integer(200),14:integer(86400),15:integer(86400)},{3:'i',4:'i',6:'i',7:'i',8:'i',12:'i',14:'i',15:'i',20:'i',21:'i',22:'i'},k,groups,['Declared seconds','Recorded seconds','Declared window seconds'],gs,gv,['One declared order revision per alias, exact required ordinal 1..N, distinct slot alias, explicit nonnegative duration and transition seconds including zero. Repeat count and optional declared event window on every row; window is recorded metadata; difference recorded total minus window shown once per complete order if explicitly supplied, no automatic timing recommendation. Include every planned slot, even if observed metadata missing. Observed revision/ordinal/slot exact and unique evidence.','Only a complete exact-order set receives planned vs recorded aggregate duration (including transitions); duration differences still comparable. Unknown/missing/stale/duplicate held, no guessed timing. Known slot key retained when admin ID missing. Chart per complete order, blanks otherwise. No song names, music, audio, notation, lyrics, performance judgment, scheduling or event publication.'],chart_title='Complete Running Order Seconds (blank = held/incomplete)')
def platform():
    groups=['Platform A','Platform B','Platform C','Platform D'];good='Platform matched'
    rows=[
     ('R1','EP1','V1','Platform A','Required','TTL1',1800,1,'ART1','Published','REQ1','EP1','V1','Platform A','TTL1',1800,1,'ART1','Published','EV1',good,1),
     ('R2','EP1','V1','Platform B','Required','TTL1',1800,1,'ART1','Not published','REQ2','EP1','V1','Platform B','TTL1',1800,1,'ART1','Not published','EV2',good,1),
     ('R3','EP1','V1','Platform C','Required','TTL1',1800,1,'ART1','Scheduled','REQ3','EP1','V1','Platform C','TTL1',1800,1,'ART1','Not published','EV3','Metadata mismatch',1),
     ('R4','EP2','V2','Platform A','Required','TTL2',2000,2,'ART2','Published','REQ4','EP2','V1','Platform A','TTL2',2000,2,'ART2','Published','EV4','Held observed key/revision mismatch',1),
     ('R5','EP2','V2','Platform B','Required','TTL2',2000,2,'ART2','Published','REQ5','','','','','','','','','','Held missing platform observation',1),
     ('R6','EP3','V1','Platform A','Required','TTL3',0,0,'ART3','Not published','REQ6','EP3','V1','Platform A','TTL3',0,0,'ART3','Not published','EV6','Held duplicate platform key',1),
     ('R7','EP3','V1','Platform A','Required','TTL3',0,0,'ART3','Not published','REQ6','EP3','V1','Platform A','TTL3',0,0,'ART3','Not published','EV7','Held duplicate platform key',0),
     ('','EP4','V1','Platform B','Required','TTL4',0,0,'ART4','Not published','REQ8','EP4','V1','Platform B','TTL4',0,0,'ART4','Not published','EV8','Held missing record ID',1),
     ('R9','EP5','V1','Platform C','Required','TTL5',0,0,'ART5','Not published','REQ9','EP5','V1','Platform C','TTL5',0,0,'ART5','Not published','EV9',good,1),
     ('R10','EP6','V1','Platform D','Unexpected','TTL6',100,6,'ART6','Published','REQ10','EP6','V1','Platform D','TTL6',100,6,'ART6','Published','EV10','Unexpected platform record',''),
     ('R11','EP7','V1','Platform D','Unknown','TTL7',100,7,'ART7','Published','REQ11','EP7','V1','Platform D','TTL7',100,7,'ART7','Published','EV11','Held unclassified role',''),
     ('R12','EP8','V1','','Required','TTL8',100,8,'ART8','Published','REQ12','','','','','','','','','','Held missing expected key','')]
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K=[f'{c}{r}' for c in 'ABCDEFGHIJK']
      L,M,N,O,P,Q,R,S,T=[f'{c}{r}' for c in 'LMNOPQRST']
      dup=group_count([('B',crit(B)),('C',crit(C)),('D',crit(D))]);n=countid('B',B);same=group_count([('B',crit(B)),('C',crit(C))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,F,I,K),'Held missing expected key'),(neg(valid_choice(E,['Required','Unexpected'])),'Held unclassified role'),(dup+'>1','Held duplicate platform key'),(n+'<>'+same,'Held conflicting episode revision'),(anyx(neg(nonnegative(G,'864000')),neg(nonnegative(H,'1000000')),neg(valid_choice(J,['Published','Scheduled','Not published']))),'Held invalid declared metadata'),(missing(L,M,N,O,P,Q,R,S,T),'Held missing platform observation'),(anyx(neg(exact(B,L)),neg(exact(C,M)),neg(exact(D,N))),'Held observed key/revision mismatch'),(anyx(neg(nonnegative(P,'864000')),neg(nonnegative(Q,'1000000')),neg(valid_choice(S,['Published','Scheduled','Not published']))),'Held invalid observed metadata'),(countid('T',T)+'>1','Held repeated observation evidence'),(exact(E,q('Unexpected')),'Unexpected platform record'),(anyx(neg(exact(F,O)),G+'<>'+P,H+'<>'+Q,neg(exact(I,R)),neg(exact(J,S))),'Metadata mismatch')],good)
    def mark(r):
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$C$6:C{r},{crit(f"C{r}")},$D$6:D{r},{crit(f"D{r}")},$E$6:E{r},"Required")'
      return f'IF(OR(E{r}<>"Required",{missing(f"B{r}",f"C{r}",f"D{r}")}),"",IF({z}=1,1,0))'
    n=f'SUM({rng("V")})';c=f'COUNTIFS({rng("V")},1,{rng("U")},"{good}")'
    k=[metric('Known distinct required platform keys','='+n,8,'i'),metric('Matched metadata keys','='+c,3,'i'),metric('Unmatched known platform keys','='+n+'-'+c,5,'i'),metric('Recorded match fraction',f'=IF({n}=0,"",{c}/{n})',3/8,'p'),metric('Held review rows','='+held_count('U'),7,'i'),metric('Held unclassified role rows','='+row_count('U','Held unclassified role'),1,'i'),metric('Unexpected platform rows','='+row_count('U','Unexpected platform record'),1,'i')]
    def gs(r,j):
      den=f'SUMIF({rng("D")},B{r},{rng("V")})';num=f'COUNTIFS({rng("D")},B{r},{rng("V")},1,{rng("U")},"{good}")'
      return f'=IF({den}=0,"",{num}/{den})'
    gv=lambda g,j:[1/3,1/3,1/2,''][groups.index(g)]
    return make('Podcast Platform Release Field Reconcile','podcast-platform-release-field-reconcile','Compare manually declared required publication destination metadata with independently recorded matching episode platform evidence.', ['Row ID','Episode alias','Expected revision','Expected platform alias','Inventory role','Expected title alias','Expected seconds','Expected episode number','Expected artwork alias','Expected release state','Inventory evidence','Observed episode','Observed revision','Observed platform','Observed title alias','Observed seconds','Observed episode number','Observed artwork alias','Observed release state','Observation evidence','Review outcome','Known required key marker'],rows,{20:(review_guard(expr,'T'),cached(20)),21:(checked_guard(mark,'U'),cached(21))},{4:options(['Required','Unexpected','Unknown']),6:integer(864000),7:integer(1000000),9:options(['Published','Scheduled','Not published']),15:integer(864000),16:integer(1000000),18:options(['Published','Scheduled','Not published'])},{6:'i',7:'i',15:'i',16:'i',21:'i'},k,groups,['Matched release metadata fraction'],gs,gv,['One expected destination key per episode/final revision/platform alias; explicit Required/Unexpected/Unknown role, expected title and artwork aliases, nonnegative whole seconds and episode number, explicit release state. Record actual observed episode/revision/platform and matching metadata aliases, exact evidence. Published/Scheduled/Not published are user-recorded labels, not external status. Zero numeric values valid; missing evidence held.','Distinct required key remains denominator if admin ID missing; absent platform key and unknown role held separately. Unexpected destinations outside denominator. No logging in, publishing, actual titles, artwork, audio, transcripts, analytics or platform compliance. Chart group labels editable and zero denominator blank.'],chart_title='Recorded Exact Release Metadata Coverage',chart_pct=True)
def play():
    groups=['Edition A','Edition B','Edition C','Edition D'];good='Session matched';dt=D(2027,1,10)
    # A ID B session C game D edition E date F expected duration G expected completion H I J expected participant aliases K expected evidence L observed session M game N edition O date P duration Q completion R S T participant aliases U obs evidence V status W expected count X distinct matched count Y marker
    rows=[
     ('R1','S1','G1','Edition A',dt,60,'Completed','P1','P2','P3','REQ1','S1','G1','Edition A',dt,60,'Completed','P3','P1','P2','EV1',good,3,3,1),
     ('R2','S2','G2','Edition A',dt,0,'Not completed','P1','P2','','REQ2','S2','G2','Edition A',dt,0,'Not completed','P2','P1','','EV2',good,2,2,1),
     ('R3','S3','G3','Edition B',dt,45,'Completed','P1','P2','','REQ3','S3','G3','Edition B',dt,45,'Completed','P1','','','EV3','Participation mismatch',2,1,1),
     ('R4','S4','G4','Edition B',dt,45,'Completed','P1','P2','','REQ4','S4','G4','Edition B',dt,45,'Completed','P1','P3','','EV4','Participation mismatch',2,1,1),
     ('R5','S5','G5','Edition C',dt,90,'Completed','P1','P2','','REQ5','S5','G5','Edition C',dt,90,'Completed','P1','P1','','EV5','Held duplicate participant','','',1),
     ('R6','S6','G6','Edition C',dt,90,'Completed','P1','P2','','REQ6','S6','G6','Edition B',dt,90,'Completed','P1','P2','','EV6','Held observed session tuple mismatch','','',1),
     ('R7','S7','G7','Edition A',dt,30,'Completed','P1','','','REQ7','S7','G7','Edition A',dt,'','Completed','P1','','','EV7','Held invalid recorded duration/date','','',1),
     ('','S8','G8','Edition B',dt,30,'Completed','P1','','','REQ8','S8','G8','Edition B',dt,30,'Completed','P1','','','EV8','Held missing record ID','','',1),
     ('R9','','G9','Edition C',dt,30,'Completed','P1','','','REQ9','','','','','','','','','','','Held missing session key','','',''),
     ('R10','S10','G10','Edition A',dt,60,'Completed','P1','','','REQ10','S10','G10','Edition A',dt,50,'Not completed','P1','','','EV10','Session metadata mismatch',1,1,1)]
    def expectedcount(r):return f'--(LEN(TRIM(H{r}&""))>0)+--(LEN(TRIM(I{r}&""))>0)+--(LEN(TRIM(J{r}&""))>0)'
    def observedcount(r):return f'--(LEN(TRIM(R{r}&""))>0)+--(LEN(TRIM(S{r}&""))>0)+--(LEN(TRIM(T{r}&""))>0)'
    def matches(r):
      return '+'.join(f'IF(AND(LEN(TRIM({c}{r}&""))>0,OR(EXACT({c}{r},R{r}),EXACT({c}{r},S{r}),EXACT({c}{r},T{r}))),1,0)' for c in 'HIJ')
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOPQRSTU']
      dups=anyx(*(allx(neg(blank(c)),neg(blank(d)),exact(c,d)) for c,d in [(H,I),(H,J),(I,J),(R,S),(R,T),(S,T)]))
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,K),'Held missing session key'),(countid('B',B)+'>1','Held duplicate session'),(anyx(neg(valid_date(E)),neg(nonnegative(F,'1440')),neg(valid_choice(G,['Completed','Not completed'])),f'({expectedcount(r)})=0'),'Held invalid expected session'),(missing(L,M,N,U),'Held missing participation evidence'),(anyx(neg(exact(B,L)),neg(exact(C,M)),neg(exact(D,N))),'Held observed session tuple mismatch'),(anyx(neg(valid_date(O)),neg(nonnegative(P,'1440')),neg(valid_choice(Q,['Completed','Not completed']))),'Held invalid recorded duration/date'),(dups,'Held duplicate participant'),(countid('U',U)+'>1','Held repeated session evidence'),(anyx(f'({matches(r)})<>({expectedcount(r)})',f'({matches(r)})<>({observedcount(r)})'),'Participation mismatch'),(anyx(E+'<>'+O,F+'<>'+P,neg(exact(G,Q))),'Session metadata mismatch')],good)
    def mark(r):return f'IF({missing(f"B{r}",f"C{r}",f"D{r}")},"",IF(COUNTIF($B$6:B{r},{crit(f"B{r}")})=1,1,0))'
    eligible=lambda r:anyx(exact(f'V{r}',q(good)),exact(f'V{r}',q('Participation mismatch')),exact(f'V{r}',q('Session metadata mismatch')))
    n=f'SUM({rng("Y")})';c=f'COUNTIFS({rng("Y")},1,{rng("V")},"{good}")'
    k=[metric('Known distinct session keys','='+n,9,'i'),metric('Matched recorded session keys','='+c,2,'i'),metric('Other known session keys','='+n+'-'+c,7,'i'),metric('Comparable participation mismatches','='+row_count('V','Participation mismatch'),2,'i'),metric('Held review rows','='+held_count('V'),5,'i')]
    def gs(r,j):
      den=f'COUNTIFS({rng("D")},B{r},{rng("V")},"{good}")+COUNTIFS({rng("D")},B{r},{rng("V")},"Participation mismatch")+COUNTIFS({rng("D")},B{r},{rng("V")},"Session metadata mismatch")'
      v=f'SUMIF({rng("D")},B{r},{rng("W" if j==0 else "X")})'
      return f'=IF(({den})=0,"",{v})'
    gv=lambda g,j:[[6,4,'',''],[6,2,'','']][j][groups.index(g)]
    return make('Tabletop Play Session Record Reconcile','tabletop-play-session-record-reconcile','Compare one declared synthetic non-gambling session record with separately recorded session metadata and distinct participant aliases.', ['Row ID','Expected session alias','Expected game alias','Expected edition','Expected date','Expected duration minutes','Expected completion state','Expected participant 1','Expected participant 2','Expected participant 3','Session inventory evidence','Observed session alias','Observed game alias','Observed edition','Observed date','Observed duration minutes','Observed completion state','Observed participant 1','Observed participant 2','Observed participant 3','Observation evidence','Review outcome','Comparable expected count','Distinct matched participants','Known session key marker'],rows,{21:(review_guard(expr,'U'),cached(21)),22:(guard(lambda r:f'IF({eligible(r)},{expectedcount(r)},"")'),cached(22)),23:(guard(lambda r:f'IF({eligible(r)},{matches(r)},"")'),cached(23)),24:(checked_guard(mark,'V'),cached(24))},{4:dateval(),5:integer(1440),6:options(['Completed','Not completed']),14:dateval(),15:integer(1440),16:options(['Completed','Not completed'])},{4:'d',5:'i',14:'d',15:'i',22:'i',23:'i',24:'i'},k,groups,['Comparable expected alias count','Distinct matched alias count'],gs,gv,['One unique game session alias with exact synthetic game/edition and date; user-declared duration whole minutes, explicit completion state, and up to THREE unique expected participants. Separately record observed metadata and up to three distinct observed participants (order irrelevant); evidence required. A blank observed participant list means explicit none only when all other observation facts and evidence supplied. Missing duration is held, explicit zero valid. More participants require separate complete ledger, not truncation.','Match exact participant alias set and expected date/duration/state. Unexpected/missing alias mismatches distinct from unknown metadata; duplicate aliases/evidence held. Known logical session survives missing administrative ID. Chart counts participant occurrences in comparable session rows, not unique people or outcomes. No real games/players, rules, art, ranking, gambling, betting, payouts or recommendations.'],chart_title='Comparable Expected vs Matched Participation Counts')

if __name__=='__main__':
    funcs=[tempo,recital,chapters,platform,play,scores]
    refs=['https://payhip.com/b/3lBNR','https://www.teacherspayteachers.com/Product/Music-Practice-Records-made-for-Google-Sheets-7542419','https://support.spotify.com/us/creators/article/episode-chapters/','https://payhip.com/b/OkT15','https://play.google.com/store/apps/details?gl=us&hl=en&id=nl.eerko.boardgamestats','https://www.meepzy.app/board-game-tracker']
    entries=[]
    for f,ref in zip(funcs,refs):
      e=f();e.update(workflow_family=e['slug'],demand_reference=ref,dedup_note='Other formats of this workflow are not separate independent workflow families.');entries.append(e)
    (OUT/'manifest.json').write_text(json.dumps(entries,indent=2)+'\n')
