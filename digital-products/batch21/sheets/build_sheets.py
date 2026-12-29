#!/usr/bin/env python3
"""Six original garden, translation and artist evidence records spreadsheet templates by Peedeefff; requires XlsxWriter."""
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

def make(title,slug,description,headers,rows,formulas,validation,types,metrics,groups,series,gs,gv,instructions,asof=None,chart_title="At a glance",chart_pct=False,period=None,chart_only=None,ratio_cols=None,chart_max=None):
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
            for word in ('Net matched','Allocation matched','Word total matched','Approved match recorded','Stage accepted evidenced','Edition state matched'):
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
            dash.write_formula(i,c+2,gs(i+1,c),styles['p' if (c in ratio_cols if ratio_cols is not None else chart_pct) else 'n','calc'],gv(g,c))
    chart=wb.add_chart({'type':'column'})
    for j in (chart_only if chart_only is not None else range(len(series))):
        opts={'name':['Dashboard',gr-1,j+2],'categories':['Dashboard',gr,1,gr+len(groups)-1,1],
            'values':['Dashboard',gr,j+2,gr+len(groups)-1,j+2],'fill':{'color':[teal,'#F3AC58','#617E93','#A078AC'][j]},'border':{'none':True}}
        opts['values_data']=[None if gv(g,j)=='' else gv(g,j) for g in groups]
        chart.show_blanks_as('gap')
        chart.add_series(opts)
    chart.set_title({'name':chart_title,'name_font':{'color':navy,'size':13}});
    chart.set_x_axis({'label_position':'low','num_font':{'color':ink}});chart.set_y_axis({'num_format':'0%' if chart_pct else '0.##','major_gridlines':{'visible':True,'line':{'color':'#D6E9E5'}},'num_font':{'color':ink},'min':0,**({'max':chart_max} if chart_max is not None else {})});chart.set_legend({'position':'bottom'} if (len(chart_only) if chart_only is not None else len(series))>1 else {'none':True})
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
def dec(c,maxval='100000000'):return f'IF(ISNUMBER({c}),AND({c}>=0,{c}<={maxval},ROUND({c},3)={c}),FALSE)'
def held_count(c):return row_count(c,'Held*')
def garden_net():
    groups=['kg','g','lb'];good='Net matched'
    # A record, B type, C batch, D revision, E crop, F unit, G count, H reported net, I container key, J inventory evidence, K obs batch,L rev,M crop,N unit,O container,P gross,Q tare,R ev,S gate,T status,U calc,V diff,W header marker,X container marker,Y per-container net
    def head(id,b,v,c,u,n,total,ev,gate,out,calc='',delta='',mark=1):
      return(id,'Batch',b,v,c,u,n,total,'',ev,'','','','','','','','',gate,out,calc,delta,mark,'','')
    def line(id,b,v,c,u,key,ref,ob,ov,oc,ou,ok,g,t,ev,gate,out,mark=1,net=''):
      return(id,'Container',b,v,c,u,'','',key,ref,ob,ov,oc,ou,ok,g,t,ev,gate,out,'','','',mark,net)
    rows=[
      head('H1','B1','V1','Crop A','kg',2,8,'REQ1','Batch valid',good,8,0),
      line('L1','B1','V1','Crop A','kg','C1','IR1','B1','V1','Crop A','kg','C1',6,1,'EV1','Container valid','Container matched',1,5),
      line('L2','B1','V1','Crop A','kg','C2','IR2','B1','V1','Crop A','kg','C2',4,1,'EV2','Container valid','Container matched',1,3),
      head('H2','B2','V1','Crop B','g',2,500,'REQ2','Batch valid','Net mismatch',450,-50),
      line('L3','B2','V1','Crop B','g','C1','IR3','B2','V1','Crop B','g','C1',100,100,'EV3','Container valid','Container matched',1,0),
      line('L4','B2','V1','Crop B','g','C2','IR4','B2','V1','Crop B','g','C2',500,50,'EV4','Container valid','Container matched',1,450),
      head('H3','B3','V2','Crop C','kg',2,7,'REQ3','Batch valid','Held incomplete container set'),
      line('L5','B3','V2','Crop C','kg','C1','IR5','B3','V2','Crop C','kg','C1',4,1,'EV5','Container valid','Container matched',1,3),
      line('','B3','V2','Crop C','kg','C2','IR6','B3','V2','Crop C','kg','C2',5,1,'EV6','Held missing record ID','Held container'),
      head('','B4','V1','Crop D','lb',1,1,'REQ4','Held missing record ID','Held batch header'),
      line('L7','B4','V1','Crop D','lb','C1','IR7','B4','V1','Crop D','lb','C1',2,1,'EV7','Container valid','Held container',1,1),
      head('H5','B5','V1','Crop E','lb',1,0,'REQ5','Batch valid',good,0,0),
      line('L8','B5','V1','Crop E','lb','C1','IR8','B5','V1','Crop E','lb','C1',0,0,'EV8','Container valid','Container matched',1,0),
      head('H6','B6','V1','Crop F','kg',2,2,'REQ6','Batch valid','Held incomplete container set'),
      line('L9','B6','V1','Crop F','kg','C1','IR9','B6','V1','Crop F','kg','C1',2,1,'EV9','Held duplicate container key','Held container'),
      line('L10','B6','V1','Crop F','kg','C1','IR10','B6','V1','Crop F','kg','C1',2,1,'EV10','Held duplicate container key','Held container',0),
      ('R17','Unknown','B7','V1','Crop G','kg','','','','','','','','','','','','','Held record type','Held unclassified row','','','','','')]
    def key(r):return [(x,crit(f'{x}{r}')) for x in 'CDE']
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R=[f'{x}{r}' for x in 'ABCDEFGHIJKLMNOPQR']
      h=group_count([('B',q('Batch'))]+key(r));l=group_count([('B',q('Container'))]+key(r)+[('I',crit(I))])
      return ladder([(neg(valid_choice(B,['Batch','Container'])),'Held record type'),(countid('A',A)+'>1','Held duplicate row ID'),(missing(C,D,E,F,J),'Held missing inventory facts'),(neg(valid_choice(F,groups)),'Held unsupported unit'),(allx(exact(B,q('Batch')),h+'>1'),'Held duplicate batch header'),(allx(exact(B,q('Batch')),anyx(neg(positiveint(G,'200')),neg(dec(H)),neg(blank(I)),f'COUNTA(K{r}:R{r})>0')),'Held invalid batch header'),(exact(B,q('Batch')),'Batch valid'),(anyx(blank(I),f'COUNTA(G{r}:H{r})>0'),'Held invalid expected container'),(l+'>1','Held duplicate container key'),(missing(K,L,M,N,O,R),'Held missing container evidence'),(anyx(neg(exact(C,K)),neg(exact(D,L)),neg(exact(E,M)),neg(exact(F,N)),neg(exact(I,O))),'Held observed container/unit mismatch'),(anyx(neg(dec(P)),neg(dec(Q)),P+'<'+Q),'Held invalid/reversed weights'),(countid('R',R)+'>1','Held repeated weighing evidence')],'Container valid')
    def hdr(r):return group_count([('B',q('Batch'))]+key(r)+[('F',crit(f'F{r}')),('S',q('Batch valid'))])+'=1'
    def validset(r):
      n=group_count([('B',q('Container'))]+key(r));v=group_count([('B',q('Container'))]+key(r)+[('F',crit(f'F{r}')),('S',q('Container valid'))])
      unknown=group_count(key(r))+'-'+group_count(key(r)+[('B',q('Container'))])+'-'+group_count(key(r)+[('B',q('Batch'))])
      return allx(f'S{r}="Batch valid"',n+f'=G{r}',v+f'=G{r}',f'({unknown})=0')
    def total(r):return 'ROUND(SUMIFS('+rng('Y')+','+','.join(rng(c)+','+v for c,v in key(r)+[('F',crit(f'F{r}')),('B',q('Container')),('S',q('Container valid'))])+'),3)'
    def final(r):return f'IF(B{r}="Batch",IF(S{r}<>"Batch valid","Held batch header",IF({validset(r)},IF(ROUND({total(r)}-H{r},3)=0,"{good}","Net mismatch"),"Held incomplete container set")),IF(B{r}="Container",IF(AND(S{r}="Container valid",{hdr(r)}),"Container matched","Held container"),"Held unclassified row"))'
    def marker(r,kind):
      z='COUNTIFS($B$6:B'+str(r)+','+q(kind)+','+','.join(f'${c}$6:{c}{r},{crit(f"{c}{r}")}' for c in 'CDE')+(f',$I$6:I{r},{crit(f"I{r}")}' if kind=='Container' else '')+')'
      f=[f'{x}{r}' for x in 'CDE']+([f'I{r}'] if kind=='Container' else [])
      return f'IF(OR(B{r}<>{q(kind)},{missing(*f)}),"",IF({z}=1,1,0))'
    n=f'SUM({rng("W")})';c=f'COUNTIFS({rng("W")},1,{rng("T")},"{good}")';mis=f'COUNTIFS({rng("W")},1,{rng("T")},"Net mismatch")'
    k=[metric('Known distinct harvest batch keys','='+n,6,'i'),metric('Matched batch net keys','='+c,2,'i'),metric('Comparable net mismatch keys','='+mis,1,'i'),metric('Held known batch keys','='+n+'-'+c+'-'+mis,3,'i'),metric('Known expected container keys',f'=SUM({rng("X")})',9,'i'),metric('Held container rows','='+row_count('T','Held container'),4,'i'),metric('Held unclassified rows','='+row_count('T','Held unclassified row'),1,'i'),metric('Held unlinked rows',f'=COUNTIFS({rng("B")},"Batch",{rng("T")},"Held*",{rng("W")},"")+COUNTIFS({rng("B")},"Container",{rng("T")},"Held*",{rng("X")},"")',0,'i')]
    def gs(r,j):
      c=f'COUNTIFS({rng("F")},B{r},{rng("W")},1,{rng("T")},"{good}")';m=f'COUNTIFS({rng("F")},B{r},{rng("W")},1,{rng("T")},"Net mismatch")';den=f'COUNTIFS({rng("F")},B{r},{rng("W")},1)'
      return '='+[c,m,den+'-'+c+'-'+m][j]
    gv=lambda g,j:[[1,0,1],[0,1,0],[2,0,1]][j][groups.index(g)]
    return make('Garden Harvest Container Net Weight Reconcile','garden-harvest-container-net-weight-reconcile','Reconcile declared harvest batch net against complete independently recorded gross and tare observations of explicitly inventoried container keys.', ['Record ID','Record type','Harvest batch alias','Batch revision','Crop alias','Mass unit','Required container count','Reported net mass','Expected container key','Inventory evidence','Observed batch','Observed revision','Observed crop','Observed unit','Observed container key','Observed gross mass','Observed tare mass','Weighing evidence','Input review','Final review','Calculated batch net','Calculated minus reported','Known batch marker','Known container marker','Valid container net'],rows,{18:(review_guard(expr,'R'),cached(18)),19:(checked_guard(final,'S'),cached(19)),20:(checked_guard(lambda r:f'IF(AND(B{r}="Batch",{validset(r)}),{total(r)},"")','S'),cached(20)),21:(checked_guard(lambda r:f'IF(ISNUMBER(U{r}),ROUND(U{r}-H{r},3),"")','S'),cached(21)),22:(checked_guard(lambda r:marker(r,'Batch'),'S'),cached(22)),23:(checked_guard(lambda r:marker(r,'Container'),'S'),cached(23)),24:(checked_guard(lambda r:f'IF(S{r}="Container valid",ROUND(P{r}-Q{r},3),"")','S'),cached(24))},{1:options(['Batch','Container']),5:options(groups),6:integer(200),7:positive(100000000),13:options(groups),15:positive(100000000),16:positive(100000000)},{6:'i',7:'n',15:'n',16:'n',20:'n',21:'n',22:'i',23:'i',24:'n'},k,groups,['Matched net batch keys','Comparable mismatches','Held batch keys'],gs,gv,['One Batch header per batch/revision/crop, declared mass unit kg/g/lb, positive count of explicit expected container keys, reported net and evidence. Every expected container as separate Container row with exact observed batch/revision/crop/unit/key, independently recorded gross/tare and unique weighing evidence. Explicit nonnegative mass up to three decimals; gross must be at least tare. Zero net valid. No unit conversion.','Calculate gross minus tare per valid container and sum only when complete unique expected inventory matches count and unit. Duplicate/missing/stale/unlinked/unclassified rows held. Known logical key survives missing admin ID. Chart counts batch outcomes by mass unit, not unlike-unit masses. No food handling, cultivation, valuation, safety or actual harvest claims.'],chart_title='Recorded Batch Net Review Keys by Mass Unit')
def glossary():
    groups=['Pair A','Pair B','Pair C','Pair D'];good='Approved match recorded';d=D(2027,1,10)
    rows=[
     ('R1','Job A','DOC1','GL1','Pair A','TERM1','Required','REQ1','Job A','DOC1','GL1','Pair A','TERM1','Approved match',d,'EV1',good,1),
     ('R2','Job A','DOC1','GL1','Pair A','TERM2','Required','REQ2','Job A','DOC1','GL1','Pair A','TERM2','Mismatch',d,'EV2','Mismatch recorded',1),
     ('R3','Job A','DOC1','GL1','Pair A','TERM3','Required','REQ3','Job A','DOC1','GL1','Pair A','TERM3','Not reviewed',d,'EV3','Not reviewed recorded',1),
     ('R4','Job B','DOC1','GL2','Pair B','TERM1','Required','REQ4','Job B','DOC1','GL1','Pair B','TERM1','Approved match',d,'EV4','Held observed revision/key mismatch',1),
     ('R5','Job B','DOC1','GL2','Pair B','TERM2','Required','REQ5','Job B','DOC1','GL2','Pair B','TERM2','Approved match',d,'EV5','Held duplicate required term key',1),
     ('R6','Job B','DOC1','GL2','Pair B','TERM2','Required','REQ5','Job B','DOC1','GL2','Pair B','TERM2','Approved match',d,'EV6','Held duplicate required term key',0),
     ('R7','Job C','DOC2','GL1','Pair C','TERM1','Optional','REQ7','Job C','DOC2','GL1','Pair C','TERM1','Approved match',d,'EV7',good,''),
     ('','Job C','DOC2','GL1','Pair C','TERM2','Required','REQ8','Job C','DOC2','GL1','Pair C','TERM2','Approved match',d,'EV8','Held missing record ID',1),
     ('R9','Job C','DOC2','GL1','Pair C','TERM3','Required','REQ9','','','','','','Unknown',None,'','Held unknown review',1),
     ('R10','Job C','DOC2','GL1','Pair C','TERM4','Required','REQ10','Job C','DOC2','GL1','Pair C','TERM4','Approved match',D(2027,1,20),'EV10','Held observation date',1),
     ('R11','Job D','DOC1','GL1','Pair D','TERMU','Unknown','REQ11','Job D','DOC1','GL1','Pair D','TERMU','Approved match',d,'EV11','Held unclassified role','')]
    def key(r):return [(c,crit(f'{c}{r}')) for c in 'BCDEF']
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOP']
      du=group_count(key(r))
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,E,F,H),'Held missing term key'),(neg(valid_choice(G,['Required','Optional'])),'Held unclassified role'),(du+'>1','Held duplicate required term key'),(neg(valid_choice(N,['Approved match','Mismatch','Not reviewed'])),'Held unknown review'),(missing(I,J,K,L,M,O,P),'Held missing review evidence'),(anyx(neg(exact(B,I)),neg(exact(C,J)),neg(exact(D,K)),neg(exact(E,L)),neg(exact(F,M))),'Held observed revision/key mismatch'),(anyx(neg(valid_date(O)),neg(valid_date('Dashboard!$C$3')),O+'>Dashboard!$C$3'),'Held observation date'),(countid('P',P)+'>1','Held repeated review evidence'),(exact(N,q('Mismatch')),'Mismatch recorded'),(exact(N,q('Not reviewed')),'Not reviewed recorded')],good)
    def mark(r):
      z='COUNTIFS('+','.join(f'${c}$6:{c}{r},{crit(f"{c}{r}")}' for c in 'BCDEF')+',$G$6:G'+str(r)+',"Required")'
      return f'IF(OR(G{r}<>"Required",{missing(*(f"{c}{r}" for c in "BCDEF"))}),"",IF({z}=1,1,0))'
    n=f'SUM({rng("R")})';c=f'COUNTIFS({rng("R")},1,{rng("Q")},"{good}")';m=f'COUNTIFS({rng("R")},1,{rng("Q")},"Mismatch recorded")';nr=f'COUNTIFS({rng("R")},1,{rng("Q")},"Not reviewed recorded")'
    k=[metric('Known distinct required term keys','='+n,8,'i'),metric('Required approved match records','='+c,1,'i'),metric('Required mismatch records','='+m,1,'i'),metric('Required explicit not-reviewed records','='+nr,1,'i'),metric('Other required held keys','='+n+'-'+c+'-'+m+'-'+nr,5,'i'),metric('Held review rows','='+held_count('Q'),7,'i'),metric('Held unclassified role rows','='+row_count('Q','Held unclassified role'),1,'i')]
    def gs(r,j):
      den=f'SUMIF({rng("E")},B{r},{rng("R")})';c=f'COUNTIFS({rng("E")},B{r},{rng("R")},1,{rng("Q")},"{good}")'
      return f'=IF({den}=0,"",{c}/{den})'
    gv=lambda g,j:[1/3,0,0,''][groups.index(g)]
    return make('Translation Glossary Required Term Review Coverage','translation-glossary-required-term-review-coverage','Compare explicit required synthetic glossary term IDs and declared doc/glossary revision and language-pair metadata to recorded review outcomes.', ['Row ID','Job alias','Document revision','Glossary revision','Language pair alias','Required term ID','Inventory role','Requirement evidence','Observed job','Observed document revision','Observed glossary revision','Observed language pair','Observed term ID','Review outcome recorded','Observation local date','Review evidence','Review status','Known required term marker'],rows,{16:(review_guard(expr,'P'),cached(16)),17:(checked_guard(mark,'Q'),cached(17))},{6:options(['Required','Optional','Unknown']),13:options(['Approved match','Mismatch','Not reviewed','Unknown']),14:dateval()},{14:'d',17:'i'},k,groups,['Required approved-match fraction'],gs,gv,['One exact job/document-revision/glossary-revision/language-pair/term alias key, required or optional. Include all required keys even when no review evidence. Observed exact same tuple, unique evidence and local observation date by explicit reporting date. Approved match, Mismatch and Not reviewed are explicitly recorded outcomes, not actual text judgments. Unknown/missing distinct; duplicates/stale/unclassified held.','Known required logical key retained on missing admin ID; optional excluded. Zero denominator blank. Chart groups by editable language pair alias. No actual source or target words, text, translation, linguistic accuracy certification, pricing or real clients.'],asof=D(2027,1,15),chart_title='Recorded Approved-match Coverage by Language Pair',chart_pct=True)
def edition():
    groups=['Edition A','Edition B','Edition C','Edition D'];good='Edition state matched';d=T(2027,1,10,12)
    rows=[
     ('R1','Edition A','V1',5,1,'Required','Reserved','REQ1','Edition A','V1',1,'Reserved',d,'EV1',good,1),
     ('R2','Edition A','V1',5,2,'Required','Delivered','REQ2','Edition A','V1',2,'Delivered',d,'EV2',good,1),
     ('R3','Edition A','V1',5,3,'Required','Delivered','REQ3','Edition A','V1',3,'Void',d,'EV3','Recorded state mismatch',1),
     ('R4','Edition B','V1',3,1,'Required','Delivered','REQ4','','','','Unknown',None,'','Held unknown issue evidence',1),
     ('R5','Edition B','V1',3,2,'Required','Delivered','REQ5','Edition B','V0',2,'Delivered',d,'EV5','Held observed edition/revision mismatch',1),
     ('R6','Edition C','V1',4,1,'Required','Reserved','REQ6','Edition C','V1',1,'Reserved',d,'EV6','Held repeated expected number',1),
     ('R7','Edition C','V1',4,1,'Required','Delivered','REQ7','Edition C','V1',1,'Delivered',d,'EV7','Held repeated expected number',0),
     ('','Edition C','V1',4,2,'Required','Delivered','REQ8','Edition C','V1',2,'Delivered',d,'EV8','Held missing record ID',1),
     ('R9','Edition D','V1',2,3,'Required','Delivered','REQ9','Edition D','V1',3,'Delivered',d,'EV9','Held number outside edition','',''),
     ('R10','Edition D','V1',2,1,'Unexpected','Reserved','REQ10','Edition D','V1',1,'Reserved',d,'EV10','Held unexpected edition record',''),
     ('R11','Edition D','V1',2,2,'Unknown','Reserved','REQ11','Edition D','V1',2,'Reserved',d,'EV11','Held unclassified role','')]
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N=[f'{x}{r}' for x in 'ABCDEFGHIJKLMN']
      n=countid('B',B);same=group_count([('B',crit(B)),('C',crit(C)),('D',D)])
      dup=group_count([('B',crit(B)),('C',crit(C)),('E',E)])
      obsdu=group_count([('I',crit(I)),('J',crit(J)),('K',K)])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,E,H),'Held missing edition key'),(neg(valid_choice(F,['Required','Unexpected'])),'Held unclassified role'),(anyx(neg(positiveint(D,'1000000')),neg(positiveint(E,'1000000')),E+'>'+D),'Held number outside edition'),(n+'<>'+same,'Held conflicting edition inventory'),(dup+'>1','Held repeated expected number'),(neg(valid_choice(G,['Reserved','Delivered'])),'Held expected state'),(neg(valid_choice(L,['Reserved','Delivered','Void'])),'Held unknown issue evidence'),(missing(I,J,K,M,N),'Held missing issue evidence'),(anyx(neg(exact(B,I)),neg(exact(C,J))),'Held observed edition/revision mismatch'),(anyx(neg(positiveint(K,'1000000')),K+'>'+D,E+'<>'+K),'Held observed number mismatch'),(obsdu+'>1','Held repeated observed issue number'),(anyx(neg(tsvalid(M)),neg(tsvalid('Dashboard!$C$3')),M+'>Dashboard!$C$3'),'Held observation timestamp'),(countid('N',N)+'>1','Held repeated issue evidence'),(exact(F,q('Unexpected')),'Held unexpected edition record'),(neg(exact(G,L)),'Recorded state mismatch')],good)
    def mark(r):
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$C$6:C{r},{crit(f"C{r}")},$E$6:E{r},E{r},$F$6:F{r},"Required")'
      return f'IF(OR(F{r}<>"Required",{missing(f"B{r}",f"C{r}")},NOT({positiveint(f"D{r}","1000000")}),NOT({positiveint(f"E{r}","1000000")}),E{r}>D{r}),"",IF({z}=1,1,0))'
    n=f'SUM({rng("P")})';c=f'COUNTIFS({rng("P")},1,{rng("O")},"{good}")'
    k=[metric('Known valid required edition numbers','='+n,7,'i'),metric('Required edition-state matches','='+c,2,'i'),metric('Other valid required number keys','='+n+'-'+c,5,'i'),metric('Recorded state mismatch rows','='+row_count('O','Recorded state mismatch'),1,'i'),metric('Held review rows','='+held_count('O'),8,'i'),metric('Held unclassified role rows','='+row_count('O','Held unclassified role'),1,'i')]
    def gs(r,j):
      den=f'SUMIF({rng("B")},B{r},{rng("P")})';c=f'COUNTIFS({rng("B")},B{r},{rng("P")},1,{rng("O")},"{good}")'
      return '='+c if j==0 else '='+den+'-'+c
    gv=lambda g,j:[[2,0,0,0],[1,2,2,0]][j][groups.index(g)]
    return make('Art Edition Number Delivery Audit','art-edition-number-delivery-audit','Compare declared fictional edition number/reservation/delivery inventory against separately recorded issue state evidence.', ['Row ID','Edition alias','Expected edition revision','Declared edition size','Expected number','Inventory role','Expected recorded state','Inventory evidence','Observed edition','Observed revision','Observed issue number','Observed state','Observation UTC','Issue evidence','Review outcome','Known required number marker'],rows,{14:(review_guard(expr,'N'),cached(14)),15:(checked_guard(mark,'O'),cached(15))},{3:integer(1000000),4:integer(1000000),5:options(['Required','Unexpected','Unknown']),6:options(['Reserved','Delivered']),10:integer(1000000),11:options(['Reserved','Delivered','Void','Unknown']),12:tsopt()},{3:'i',4:'i',10:'i',12:'ts',15:'i'},k,groups,['Recorded state matches','Other valid required keys'],gs,gv,['One current declared edition revision and positive integer edition size repeated consistently per edition alias. Explicit expected numbered keys in range 1..size and anticipated Reserved/Delivered status, inventory role Required or Unexpected. Include each expected reservation/delivery key; not all edition numbers unless explicitly expected. Observed edition/revision/number/state exact with unique issue evidence and UTC timestamp by cutoff. Void explicit recorded state, not missing; expected/observed difference flagged.','Repeated expected/observed number, stale revision, unknown, out-of-range and missing held; known valid required key remains denominator on missing admin ID. Invalid number not fabricated eligible. Chart counts recorded required keys only. No actual artworks, edition authenticity, rights, sales, valuation, marketplace or external action.'],asof=CUT,chart_title='Recorded Required Edition Number State Review')
def garden_disposition():
    groups=['kg','g','lb','count'];good='Allocation matched';empty=('','','','','','',None,'')
    def rec(id,b,v,c,u,kind,qty,ev):return(id,b,v,c,u,kind,qty,ev)
    def row(id,b,v,c,u,total,att,ref,one,two,gate,qty='',rem='',mark=''):
      return(id,b,v,c,u,total,att,ref,*one,*two,gate,qty,rem,mark)
    rows=[
     row('R1','B1','V1','Crop A','kg',10,'Complete records','REQ1',rec('D1','B1','V1','Crop A','kg','Retained',6,'EV1'),rec('D2','B1','V1','Crop A','kg','Shared',4,'EV2'),good,10,0,1),
     row('R2','B2','V1','Crop B','g',500,'Complete records','REQ2',rec('D3','B2','V1','Crop B','g','Recorded loss',50,'EV3'),empty,'Unexplained quantity',50,450,1),
     row('R3','B3','V1','Crop C','count',0,'Complete no dispositions','REQ3',empty,empty,good,0,0,1),
     row('R4','B4','V1','Crop D','count',5,'Complete no dispositions','REQ4',empty,empty,'Unexplained quantity',0,5,1),
     row('R5','B5','V1','Crop E','lb',5,'Complete records','REQ5',rec('D5','B5','V1','Crop E','lb','Other',6,'EV5'),empty,'Held over-allocation',6,-1,1),
     row('R6','B6','V1','Crop F','kg',5,'Complete records','REQ6',rec('D6','B6','V1','Crop F','g','Shared',2,'EV6'),empty,'Held disposition tuple mismatch','','',1),
     row('R7','B7','V1','Crop G','kg',5,'Complete records','REQ7',rec('D7','B7','V1','Crop G','kg','Shared',2,'EV7'),empty,'Held repeated event/evidence','','',1),
     row('R8','B8','V1','Crop H','kg',5,'Complete records','REQ8',rec('D7','B8','V1','Crop H','kg','Shared',2,'EV8'),empty,'Held repeated event/evidence','','',1),
     row('','B9','V1','Crop I','count',5,'Complete records','REQ9',rec('D9','B9','V1','Crop I','count','Retained',2,'EV9'),empty,'Held missing record ID','','',1),
     row('R10','B10','V1','Crop J','count',5,'Unknown','REQ10',empty,empty,'Held unknown completeness','','',1),
     row('R11','','V1','Crop K','g',5,'Unknown','REQ11',empty,empty,'Held missing batch key','','','')]
    # I:P and Q:X observations; Y review Z recorded allocated AA residual AB marker
    def key(r):return [(c,crit(f'{c}{r}')) for c in 'BCD']
    def amount(v,u):return f'IF({u}="count",{nonnegative(v)},{dec(v)})'
    def expr(r):
      A,B,C,D,E,F,G,H=[f'{c}{r}' for c in 'ABCDEFGH']
      tests=[(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,E,H),'Held missing batch key'),(group_count(key(r))+'>1','Held duplicate batch key'),(neg(valid_choice(E,groups)),'Held unit'),(neg(amount(F,E)),'Held invalid declared amount'),(neg(valid_choice(G,['Complete records','Complete no dispositions'])),'Held unknown completeness'),(allx(exact(G,q('Complete no dispositions')),f'COUNTA(I{r}:X{r})>0'),'Held conflicting no dispositions'),(allx(exact(G,q('Complete records')),f'COUNTA(I{r}:X{r})=0'),'Held unknown completeness')]
      for cs in ('IJKLMNOP','QRSTUVWX'):
        i,b,v,c,u,kind,z,ev=[f'{x}{r}' for x in cs];pr=f'COUNTA({i}:{ev})>0'
        tests +=[(allx(pr,missing(i,b,v,c,u,kind,ev)),'Held missing disposition evidence'),(allx(pr,anyx(neg(exact(B,b)),neg(exact(C,v)),neg(exact(D,c)),neg(exact(E,u)))),'Held disposition tuple mismatch'),(allx(pr,neg(valid_choice(kind,['Retained','Shared','Recorded loss','Other']))),'Held unknown disposition state'),(allx(pr,neg(amount(z,u))),'Held invalid disposition quantity'),(allx(pr,anyx(refs_unique(i,['I','Q'])+'>1',refs_unique(ev,['P','X'])+'>1')),'Held repeated event/evidence')]
      tests +=[(f'ROUND(SUM(O{r},W{r})-F{r},3)>0','Held over-allocation'),(f'ROUND(SUM(O{r},W{r})-F{r},3)<0','Unexplained quantity')]
      return ladder(tests,good)
    def marker(r):
      z='COUNTIFS('+','.join(f'${c}$6:{c}{r},{crit(f"{c}{r}")}' for c in 'BCD')+')'
      return f'IF({missing(*(f"{c}{r}" for c in "BCD"))},"",IF({z}=1,1,0))'
    n=f'SUM({rng("AB")})';c=f'COUNTIFS({rng("AB")},1,{rng("Y")},"{good}")'
    k=[metric('Known distinct batch keys','='+n,10,'i'),metric('Matched allocation keys','='+c,2,'i'),metric('Comparable unexplained quantity rows','='+row_count('Y','Unexplained quantity'),2,'i'),metric('Held over-allocation rows','='+row_count('Y','Held over-allocation'),1,'i'),metric('All held review rows','='+held_count('Y'),7,'i')]
    def gs(r,j):
      den=f'COUNTIFS({rng("E")},B{r},{rng("Y")},"{good}")+COUNTIFS({rng("E")},B{r},{rng("Y")},"Unexplained quantity")'
      def v(col):return f'SUMIFS({rng(col)},{rng("E")},B{r},{rng("Y")},"{good}")+SUMIFS({rng(col)},{rng("E")},B{r},{rng("Y")},"Unexplained quantity")'
      if j==2:return f'=IF(({v("F")})>0,({v("Z")})/({v("F")}),"")'
      return f'=IF(({den})=0,"",{v("F" if j==0 else "Z")})'
    gv=lambda g,j:[[10,500,'',5],[10,50,'',0],[1,.1,'',0]][j][groups.index(g)]
    valid=lambda r:f'OR(Y{r}="{good}",Y{r}="Unexplained quantity",Y{r}="Held over-allocation")'
    heads=['Row ID','Harvest batch alias','Revision','Crop alias','Declared count/mass unit','Declared harvested total','Completeness attestation','Batch evidence']
    for i in [1,2]:heads +=[f'Disposition {i} ID',f'Disposition {i} batch',f'Disposition {i} revision',f'Disposition {i} crop',f'Disposition {i} unit',f'Disposition {i} state',f'Disposition {i} qty',f'Disposition {i} evidence']
    heads+=['Review outcome','Recorded allocated quantity','Declared minus recorded quantity','Known batch key marker']
    return make('Garden Harvest Disposition Quantity Reconcile','garden-harvest-disposition-quantity-reconcile','Compare a declared versioned crop harvest quantity to an explicitly complete set of up to two distinct recorded allocation observations.',heads,rows,{24:(review_guard(expr,'X'),cached(24)),25:(guard(lambda r:f'IF({valid(r)},ROUND(SUM(O{r},W{r}),3),"")'),cached(25)),26:(guard(lambda r:f'IF({valid(r)},ROUND(F{r}-Z{r},3),"")'),cached(26)),27:(checked_guard(marker,'Y'),cached(27))},{4:options(groups),5:positive(100000000),6:options(['Complete records','Complete no dispositions','Unknown']),12:options(groups),13:options(['Retained','Shared','Recorded loss','Other']),14:positive(100000000),20:options(groups),21:options(['Retained','Shared','Recorded loss','Other']),22:positive(100000000)},{5:'n',14:'n',22:'n',25:'n',26:'n',27:'i'},k,groups,['Assessable declared quantity','Assessable recorded allocated quantity','Allocated fraction'],gs,gv,['One batch/revision/crop alias and explicit unit kg/g/lb or count; nonnegative mass up to 3 decimal places, count whole. Complete records = affirmed complete bounded set of up to TWO distinct disposition records, exact tuple/unit, explicit nonnegative quantity, state and unique evidence. Complete no dispositions requires both slots blank; explicitly attests zero events, not necessarily zero harvest. More records require another complete ledger, never omit. Unknown held.','Compare allocated and residual only with complete evidence. Over-allocation held but negative observed residual remains visible separately; breakdown excludes overallocated/other held records and sums only same unit. Chart compares unit-specific allocated/declared fractions only, blank where no positive denominator, not unlike-unit quantities. Known logical batch remains denominator even missing admin. Retained/shared/loss/other are supplied labels; no actual distribution, donor info, cooking/preservation, food safety, cultivation, money or advice.'],chart_title='Assessable Allocation Fraction by Unit',chart_pct=True,chart_only=[2],ratio_cols={2},chart_max=1)
def words():
    groups=['Pair A','Pair B','Pair C','Pair D'];good='Word total matched';categories=['New','Exact','Fuzzy','Repetition','Other']
    # exactly five mutually exclusive declared CAT categories, Header + Category rows.
    def head(id,j,doc,v,lp,rep,att,total,ev,gate,out,calc='',delta='',mark=1):
      return(id,'Report',j,doc,v,lp,rep,att,total,'',ev,'','','','','','','','',gate,out,calc,delta,mark,'')
    def line(id,j,doc,v,lp,rep,cat,ref,oj,od,ov,ol,orr,oc,count,ev,gate,out,mark=1):
      return(id,'Category',j,doc,v,lp,rep,'','',cat,ref,oj,od,ov,ol,orr,oc,count,ev,gate,out,'','','',mark)
    rows=[]
    # report A sum100 equals reported; Report B sum90 vs100; C one category admin missing, hold.
    for i,(j,doc,v,lp,rep,total,counts,out,calc,delta) in enumerate([
      ('Job A','Doc A','V1','Pair A','Rep A',100,[50,25,10,15,0],good,100,0),
      ('Job B','Doc B','V2','Pair B','Rep B',100,[40,20,10,20,0],'Word total mismatch',90,-10),
      ('Job C','Doc C','V1','Pair C','Rep C',100,[50,25,10,15,0],'Held incomplete category set','','')]):
      rows.append(head(f'H{i+1}',j,doc,v,lp,rep,'Complete exclusive',total,f'REQ{i+1}','Report valid',out,calc,delta))
      for ii,cat in enumerate(categories):
        lost=i==2 and ii==4
        rows.append(line('' if lost else f'L{i*5+ii+1}',j,doc,v,lp,rep,cat,f'IR{i*5+ii+1}',j,doc,v,lp,rep,cat,counts[ii],f'EV{i*5+ii+1}','Held missing record ID' if lost else 'Category valid','Held category' if lost else 'Category matched'))
    rows.append(('R19','Unknown','Job D','Doc D','V1','Pair D','Rep D','','','','','','','','','','','','','Held record type','Held unclassified row','','','',''))
    # A ID B type C job D doc E rev F pair G report H attestation I total J category K inventory L obs job M doc N rev O pair P report Q category R words S evidence T gate U final V calc W diff X report key Y category key
    def key(r):return [(c,crit(f'{c}{r}')) for c in 'CDEFG']
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOPQRS']
      h=group_count(key(r)+[('B',q('Report'))]);l=group_count(key(r)+[('B',q('Category')),('J',crit(J))])
      return ladder([(neg(valid_choice(B,['Report','Category'])),'Held record type'),(countid('A',A)+'>1','Held duplicate row ID'),(missing(C,D,E,F,G,K),'Held missing inventory facts'),(allx(exact(B,q('Report')),h+'>1'),'Held duplicate report header'),(allx(exact(B,q('Report')),anyx(neg(exact(H,q('Complete exclusive'))),neg(nonnegative(I)),neg(blank(J)),f'COUNTA(L{r}:S{r})>0')),'Held invalid report header'),(exact(B,q('Report')),'Report valid'),(anyx(neg(valid_choice(J,categories)),f'COUNTA(H{r}:I{r})>0'),'Held invalid category key'),(l+'>1','Held duplicate category key'),(missing(L,M,N,O,P,Q,S),'Held missing category evidence'),(anyx(neg(exact(C,L)),neg(exact(D,M)),neg(exact(E,N)),neg(exact(F,O)),neg(exact(G,P)),neg(exact(J,Q))),'Held observed report/category mismatch'),(neg(nonnegative(R)),'Held missing/invalid word count'),(countid('S',S)+'>1','Held repeated category evidence')],'Category valid')
    def hdr(r):return group_count(key(r)+[('B',q('Report')),('T',q('Report valid'))])+'=1'
    def validset(r):
      entered=group_count(key(r)+[('B',q('Category'))]);valid=group_count(key(r)+[('B',q('Category')),('T',q('Category valid'))]);unknown=group_count(key(r))+'-'+group_count(key(r)+[('B',q('Category'))])+'-'+group_count(key(r)+[('B',q('Report'))])
      return allx(f'T{r}="Report valid"',entered+'=5',valid+'=5',f'({unknown})=0')
    def total(r):return 'SUMIFS('+rng('R')+','+','.join(rng(c)+','+v for c,v in key(r)+[('B',q('Category')),('T',q('Category valid'))])+')'
    def out(r):return f'IF(B{r}="Report",IF(T{r}<>"Report valid","Held report header",IF({validset(r)},IF({total(r)}=I{r},"{good}","Word total mismatch"),"Held incomplete category set")),IF(B{r}="Category",IF(AND(T{r}="Category valid",{hdr(r)}),"Category matched","Held category"),"Held unclassified row"))'
    def mark(r,kind):
      z='COUNTIFS($B$6:B'+str(r)+','+q(kind)+','+','.join(f'${c}$6:{c}{r},{crit(f"{c}{r}")}' for c in 'CDEFG')+(f',$J$6:J{r},{crit(f"J{r}")}' if kind=='Category' else '')+')'
      f=[f'{x}{r}' for x in 'CDEFG']+([f'J{r}'] if kind=='Category' else [])
      # Unknown category isn't a valid declared expected logical key.
      return f'IF(OR(B{r}<>{q(kind)},{missing(*f)}'+(f',NOT({valid_choice(f"J{r}",categories)})' if kind=='Category' else '')+f'),"",IF({z}=1,1,0))'
    n=f'SUM({rng("X")})';c=f'COUNTIFS({rng("X")},1,{rng("U")},"{good}")';mis=f'COUNTIFS({rng("X")},1,{rng("U")},"Word total mismatch")'
    k=[metric('Known distinct report keys','='+n,3,'i'),metric('Matched report totals','='+c,1,'i'),metric('Comparable mismatched totals','='+mis,1,'i'),metric('Held known report keys','='+n+'-'+c+'-'+mis,1,'i'),metric('Known distinct category keys',f'=SUM({rng("Y")})',15,'i'),metric('Held category rows','='+row_count('U','Held category'),1,'i'),metric('Held unclassified rows','='+row_count('U','Held unclassified row'),1,'i'),metric('Held unlinked rows',f'=COUNTIFS({rng("B")},"Report",{rng("U")},"Held*",{rng("X")},"")+COUNTIFS({rng("B")},"Category",{rng("U")},"Held*",{rng("Y")},"")',0,'i')]
    def gs(r,j):
      c=f'COUNTIFS({rng("F")},B{r},{rng("X")},1,{rng("U")},"{good}")';m=f'COUNTIFS({rng("F")},B{r},{rng("X")},1,{rng("U")},"Word total mismatch")';den=f'COUNTIFS({rng("F")},B{r},{rng("X")},1)'
      return '='+[c,m,den+'-'+c+'-'+m][j]
    gv=lambda g,j:[[1,0,0,0],[0,1,0,0],[0,0,1,0]][j][groups.index(g)]
    return make('Translation Word Count Category Total Reconcile','translation-word-count-category-total-reconcile','Compare the user-declared whole source word count against a complete explicit five-category synthetic analysis report inventory.', ['Record ID','Record type','Job alias','Document alias','Document revision','Language pair alias','Analysis report alias','Disjoint-set attestation','Reported source word total','Expected category','Inventory evidence','Observed job','Observed document','Observed revision','Observed language pair','Observed report','Observed category','Observed whole words','Reported category evidence','Input review','Final review','Calculated source word total','Calculated minus reported','Known report marker','Known category marker'],rows,{19:(review_guard(expr,'S'),cached(19)),20:(checked_guard(out,'T'),cached(20)),21:(checked_guard(lambda r:f'IF(AND(B{r}="Report",{validset(r)}),{total(r)},"")','T'),cached(21)),22:(checked_guard(lambda r:f'IF(ISNUMBER(V{r}),V{r}-I{r},"")','T'),cached(22)),23:(checked_guard(lambda r:mark(r,'Report'),'T'),cached(23)),24:(checked_guard(lambda r:mark(r,'Category'),'T'),cached(24))},{1:options(['Report','Category']),7:options(['Complete exclusive','Unknown']),8:integer(100000000),9:options(categories),16:options(categories),17:integer(100000000)},{8:'i',17:'i',21:'i',22:'i',23:'i',24:'i'},k,groups,['Matched report totals','Comparable mismatches','Held report keys'],gs,gv,['One Report header per job/document/version/language-pair/analysis-report ID, reported nonnegative whole source words and user attestation Complete exclusive: five explicitly known mutually exclusive categories New, Exact, Fuzzy, Repetition, Other. One Category row for every category even when zero or missing observation, exact report/key and independent evidence. No mixed reports or converted totals.','Calculate sum and signed difference only if all five distinct, valid matching categories and no unclassified extra records. Known logical required category key retained when admin ID missing; unknown category/unlinked held separately. Chart counts report review outcomes by editable language pair alias, not linguistic quality. No actual text/projects, translation generation, client data, pricing or quality certification.'],chart_title='Recorded Word-total Review Keys by Language Pair')
def stages():
    groups=['Commission A','Commission B','Commission C','Commission D','Commission E'];good='Stage accepted evidenced'
    # A ID B commission C item D revision E expected required count F stage G inventory role H order I expected evidence J obs commission K item L rev M stage N state O local P offset Q ev R canonical UTC seconds S input T immediate chronology U final V marker
    def row(id,c,it,v,n,key,role,order,req,oc,oi,ov,ok,state,ts,off,ev,gate,chrono,out,mark):
      cs='' if ts is None or off=='' else round((ts-T(2000,1,1)).total_seconds()-60*off)
      return(id,c,it,v,n,key,role,order,req,oc,oi,ov,ok,state,ts,off,ev,cs,gate,chrono,out,mark)
    a=T(2027,1,10,10);b=T(2027,1,10,11);c=T(2027,1,10,12)
    rows=[
      row('R1','Commission A','Item A','V1',3,'ST1','Required',1,'REQ1','Commission A','Item A','V1','ST1','Accepted',a,120,'EV1','Input valid','Accepted chronological',good,1),
      row('R2','Commission A','Item A','V1',3,'ST2','Required',2,'REQ2','Commission A','Item A','V1','ST2','Accepted',a,60,'EV2','Input valid','Accepted chronological',good,1),
      row('R3','Commission A','Item A','V1',3,'ST3','Required',3,'REQ3','Commission A','Item A','V1','ST3','Accepted',b,60,'EV3','Input valid','Accepted chronological',good,1),
      row('R4','Commission B','Item B','V1',2,'ST1','Required',1,'REQ4','Commission B','Item B','V1','ST1','Submitted',a,0,'EV4','Input valid','Not accepted recorded','Not accepted recorded',1),
      row('R5','Commission B','Item B','V1',2,'ST2','Required',2,'REQ5','Commission B','Item B','V1','ST2','Accepted',b,0,'EV5','Input valid','Held predecessor not accepted','Held predecessor not accepted',1),
      row('R6','Commission C','Item C','V1',3,'ST1','Required',1,'REQ6','Commission C','Item C','V1','ST1','Accepted',b,0,'EV6','Input valid','Accepted chronological',good,1),
      row('R7','Commission C','Item C','V1',3,'ST2','Required',2,'REQ7','Commission C','Item C','V1','ST2','Accepted',a,0,'EV7','Input valid','Held predecessor timestamp','Held predecessor timestamp',1),
      row('R8','Commission C','Item C','V1',3,'ST3','Required',3,'REQ8','Commission C','Item C','V1','ST3','Accepted',c,0,'EV8','Input valid','Accepted chronological','Held preceding stage chain',1),
      row('','Commission D','Item D','V1',1,'ST1','Required',1,'REQ9','Commission D','Item D','V1','ST1','Accepted',a,0,'EV9','Held missing record ID','Held missing record ID','Held missing record ID',1),
      row('R10','Commission E','Item E','V1',1,'ST1','Required',1,'REQ10','','','','','Missing',None,'','','Held missing stage observation','Held missing stage observation','Held missing stage observation',1),
      row('R11','Commission E','Item E','V1',1,'Opt1','Optional',0,'REQ11','Commission E','Item E','V1','Opt1','Draft',a,0,'EV11','Input valid','Optional state recorded','Optional state recorded',''),
      row('R12','Commission D','Item D','V1',1,'Opt2','Unknown',0,'REQ12','Commission D','Item D','V1','Opt2','Draft',a,0,'EV12','Held unclassified role','Held unclassified role','Held unclassified role','')]
    def key(r):return [(x,crit(f'{x}{r}')) for x in 'BCD']
    def canonical(r):
      return f'=IF(AND({tsvalid(f"O{r}")},{valid_num(f"P{r}","-840","840",True)}),ROUND((O{r}-DATE(2000,1,1))*86400-P{r}*60,0),"")'
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R=[f'{x}{r}' for x in 'ABCDEFGHIJKLMNOPQR']
      n=group_count([('B',crit(B)),('C',crit(C))]);same=group_count(key(r)+[('E',E)])
      dup=group_count(key(r)+[('F',crit(F))]);pos=group_count(key(r)+[('G',q('Required')),('H',H)])
      cutoff='ROUND((Dashboard!$C$3-DATE(2000,1,1))*86400,0)'
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,D,F,I),'Held missing expected stage key'),(neg(valid_choice(G,['Required','Optional'])),'Held unclassified role'),(anyx(neg(positiveint(E,'200')),allx(exact(G,q('Required')),anyx(neg(positiveint(H,'200')),H+'>'+E)),allx(exact(G,q('Optional')),neg(allx(nonnegative(H,'200'),H+'=0')))),'Held invalid required order'),(n+'<>'+same,'Held conflicting commission inventory'),(dup+'>1','Held duplicate stage key'),(allx(exact(G,q('Required')),pos+'>1'),'Held repeated required ordinal'),(exact(N,q('Missing')),'Held missing stage observation'),(neg(valid_choice(N,['Draft','Submitted','Accepted','Rework'])),'Held unknown stage state'),(missing(J,K,L,M,Q),'Held missing stage evidence'),(anyx(neg(exact(B,J)),neg(exact(C,K)),neg(exact(D,L)),neg(exact(F,M))),'Held observed stage/revision mismatch'),(anyx(f'NOT(ISNUMBER({R}))',neg(tsvalid('Dashboard!$C$3')),R+'>'+cutoff),'Held invalid or after-cutoff timestamp'),(countid('Q',Q)+'>1','Held repeated stage evidence')],'Input valid')
    def chrono(r):
      prev=group_count(key(r)+[('G',q('Required')),('H',f'H{r}-1'),('S',q('Input valid')),('N',q('Accepted'))])
      ptime='SUMIFS('+rng('R')+','+','.join(rng(c)+','+v for c,v in key(r)+[('G',q('Required')),('H',f'H{r}-1'),('S',q('Input valid')),('N',q('Accepted'))])+')'
      return f'IF(S{r}<>"Input valid",S{r},IF(G{r}="Optional","Optional state recorded",IF(N{r}<>"Accepted","Not accepted recorded",IF(H{r}=1,"Accepted chronological",IF({prev}<>1,"Held predecessor not accepted",IF(R{r}<={ptime},"Held predecessor timestamp","Accepted chronological"))))))'
    def out(r):
      earlier=group_count(key(r)+[('G',q('Required')),('H',f'"<"&H{r}'),('T',q('Accepted chronological'))])
      return f'IF(T{r}<>"Accepted chronological",T{r},IF({earlier}=H{r}-1,"{good}","Held preceding stage chain"))'
    def marker(r):
      z='COUNTIFS('+','.join(f'${c}$6:{c}{r},{crit(f"{c}{r}")}' for c in 'BCDF')+f',$G$6:G{r},"Required")'
      return f'IF(OR(G{r}<>"Required",{missing(*(f"{c}{r}" for c in "BCDF"))}),"",IF({z}=1,1,0))'
    n=f'SUM({rng("V")})';c=f'COUNTIFS({rng("V")},1,{rng("U")},"{good}")';na=f'COUNTIFS({rng("V")},1,{rng("U")},"Not accepted recorded")'
    k=[metric('Known required stage keys','='+n,10,'i'),metric('Required accepted order evidenced','='+c,4,'i'),metric('Required not accepted recorded','='+na,1,'i'),metric('Other required held keys','='+n+'-'+c+'-'+na,5,'i'),metric('Held review rows','='+held_count('U'),6,'i'),metric('Held unclassified role rows','='+row_count('U','Held unclassified role'),1,'i')]
    def gs(r,j):
      den=f'SUMIF({rng("B")},B{r},{rng("V")})';c=f'COUNTIFS({rng("B")},B{r},{rng("V")},1,{rng("U")},"{good}")';na=f'COUNTIFS({rng("B")},B{r},{rng("V")},1,{rng("U")},"Not accepted recorded")'
      return '='+[c,na,den+'-'+c+'-'+na][j]
    gv=lambda g,j:[[3,0,1,0,0],[0,1,0,0,0],[0,1,2,1,1]][j][groups.index(g)]
    return make('Art Commission Stage Version Sequence Audit','art-commission-stage-version-sequence-audit','Audit explicit synthetic versioned required stage order and observed state/evidence chronology against accepted predecessor chain.', ['Row ID','Commission alias','Item alias','Expected revision','Required stage count','Expected stage key','Inventory role','Required ordinal','Inventory evidence','Observed commission','Observed item','Observed revision','Observed stage key','Observed state','Observed local timestamp','Observed UTC offset minutes','Observation evidence','Normalized UTC seconds','Input review','Immediate predecessor review','Full-chain stage review','Known required stage marker'],rows,{17:((lambda r:canonical(r)),cached(17)),18:(review_guard(expr,'Q'),cached(18)),19:(checked_guard(chrono,'S'),cached(19)),20:(checked_guard(out,'T'),cached(20)),21:(checked_guard(marker,'S'),cached(21))},{4:integer(200),6:options(['Required','Optional','Unknown']),7:integer(200),13:options(['Draft','Submitted','Accepted','Rework','Missing','Unknown']),14:tsopt(),15:{'validate':'integer','criteria':'between','minimum':-840,'maximum':840}},{4:'i',7:'i',14:'ts',15:'i',17:'i',21:'i'},k,groups,['Accepted chain evidenced','Recorded not accepted','Other known required keys'],gs,gv,['One current revision per commission/item; repeat explicit required stage count and distinct ordinal 1..N per required stage alias; optional ordinal zero, not in predecessor chain. Observe exact commission/item/revision/stage, explicit Draft/Submitted/Accepted/Rework state, unique evidence and local timestamp with signed UTC offset minutes (no timezone guessing). Canonical UTC seconds since 2000-01-01; cutoff UTC. Missing/unknown distinct from recorded not accepted.','Each required accepted stage requires preceding required ordinal accepted with earlier UTC timestamp; full-chain review additionally requires every earlier ordinal have accepted chronological evidence. Missing/duplicate/stale/unclassified held. Known required key retained if admin ID missing. No artwork, originals, communications, actual client approval, commission value, quality, legal rights or external action.'],asof=CUT,chart_title='Recorded Required Stage Chain Evidence by Commission')
if __name__=='__main__':
    funcs=[garden_net,garden_disposition,words,glossary,stages,edition]
    refs=['https://www.etsy.com/listing/4474338119/garden-harvest-tracker-spreadsheet-yield','https://rosevinecottagegirls.gumroad.com/l/gardenjournal','https://www.notion.com/templates/translator-business-os-pro-toolsgoat','https://workspace.google.com/marketplace/app/translate_my_sheets_with_adara_translate/308212742536','https://labelshelf.com/p/art-commission-tracker','https://www.etsy.com/listing/4429493341/art-commission-tracker-artist-order']
    entries=[]
    for f,ref in zip(funcs,refs):
      e=f();e.update(workflow_family=e['slug'],demand_reference=ref,dedup_note='Other formats of this workflow are not separate independent workflow families.');entries.append(e)
    (OUT/'manifest.json').write_text(json.dumps(entries,indent=2)+'\n')
