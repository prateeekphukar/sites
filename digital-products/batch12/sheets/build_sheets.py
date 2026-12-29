#!/usr/bin/env python3
"""Six original recipe arithmetic, language evidence and knitting records spreadsheet templates by Peedeefff; requires XlsxWriter."""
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
            for word in ('Scale recorded','Yield compared','Intent verified','Corrected recorded','Gauge compared','Section complete'):
                tracker.conditional_format(START-1,j,END-1,j,{'type':'text','criteria':'containing','value':word,'format':good,'stop_if_true':True})
            for word in ('Held','Missing','Mismatch','Not-yet','Recurrence','Unassessed','Incomplete'):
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
def scaler():
    groups=['g','ml','piece','other-defined']; yields=['piece','portion','ml','g'];good='Scale recorded'
    # One row per ingredient line in one recipe revision, consistent scaling facts repeated.
    def row(id,recipe,rev,base,target,u,v,basis,tbasis,ingredient,qty,unit,evidence,factor='',scaled='',outcome=''):
      return (id,recipe,rev,base,target,u,v,basis,tbasis,ingredient,qty,unit,evidence,factor,scaled,outcome)
    rows=[
      row('R1','REC-A','V1',4,6,'portion','portion','P1','P1','I1',200,'g','E1',1.5,300,good),
      row('R2','REC-A','V1',4,6,'portion','portion','P1','P1','I2',0,'ml','E2',1.5,0,good),
      row('R3','REC-B','V2',10,5,'piece','piece','UNIT1','UNIT1','I1',4,'piece','E3',.5,2,good),
      row('R4','REC-C','V1',0,5,'portion','portion','P1','P1','I1',10,'g','E4',outcome='Held invalid yield'),
      row('R5','REC-D','V1',4,6,'portion','piece','P1','P1','I1',20,'g','E5',outcome='Held yield basis mismatch'),
      row('R6','REC-E','V1',4,6,'portion','portion','P1','P2','I1',20,'g','E6',outcome='Held yield basis mismatch'),
      row('R7','REC-F','V1',4,6,'portion','portion','P1','P1','I1',None,'ml','E7',outcome='Held invalid ingredient quantity'),
      row('R8','REC-G','V1',4,6,'portion','portion','P1','P1','I1',10,'g','E8',outcome='Held duplicate ingredient line'),
      row('R9','REC-G','V1',4,6,'portion','portion','P1','P1','I1',12,'g','E9',outcome='Held duplicate ingredient line'),
      row('R10','REC-H','V1',4,6,'portion','portion','P1','P1','I1',10,'g','E10',outcome='Held conflicting scale facts'),
      row('R11','REC-H','V1',4,8,'portion','portion','P1','P1','I2',10,'g','E11',outcome='Held conflicting scale facts')]
    def expr(r):
      A,B,C,Dd,E,F,G,H,I,J,K,L,M=[f'{c}{r}' for c in 'ABCDEFGHIJKLM']
      dup=group_count([('B',crit(B)),('C',crit(C)),('J',crit(J))])
      group=group_count([('B',crit(B)),('C',crit(C))])
      identical=group_count([('B',crit(B)),('C',crit(C)),('D',Dd),('E',E),('F',crit(F)),('G',crit(G)),('H',crit(H)),('I',crit(I))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,H,I,J,M),'Held missing source evidence'),(dup+'>1','Held duplicate ingredient line'),(group+'<>'+identical,'Held conflicting scale facts'),(anyx(neg(valid_num(Dd,'0.000001','100000')),neg(valid_num(E,'0.000001','100000'))),'Held invalid yield'),(anyx(neg(valid_choice(F,yields)),neg(valid_choice(G,yields)),neg(exact(F,G)),neg(exact(H,I))),'Held yield basis mismatch'),(anyx(neg(valid_choice(L,groups)),neg(valid_num(K,'0','100000000'))),'Held invalid ingredient quantity')],good)
    k=[metric('Ingredient lines reviewed','='+all_assessed('P'),11,'i'),metric('Scaled lines','='+row_count('P',good),3,'i'),metric('Held ingredient lines','='+row_count('P','Held*'),8,'i'),metric('Recorded zero scaled lines',f'=COUNTIFS({rng("P")},"{good}",{rng("O")},0)',1,'i')]
    gs,gv=grouped(rows,11,15,groups,[good,'Held*'],'L','P')
    return make('Recipe Yield Proportion Scale','recipe-yield-proportion-scale','Scale each explicitly measured ingredient by target/base output only for a matching yield unit and portion basis. Retain ingredient unit.', ['Line ID alias','Recipe alias','Recipe revision','Base yield','Target yield','Base yield unit','Target yield unit','Base portion basis alias','Target portion basis alias','Ingredient line alias','Recorded quantity','Ingredient unit','Source evidence alias','Scale factor','Scaled quantity','Review outcome'],rows,{13:(guard(lambda r:f'IF(P{r}="{good}",E{r}/D{r},"")'),cached(13)),14:(guard(lambda r:f'IF(P{r}="{good}",ROUND(K{r}*N{r},6),"")'),cached(14)),15:(review_guard(expr,'M'),cached(15))},{3:positive(100000),4:positive(100000),5:options(yields),6:options(yields),10:positive(1e8),11:options(groups)},{3:'n',4:'n',10:'n',13:'n',14:'n'},k,groups,['Scaled ingredient rows','Held ingredient rows'],gs,gv,['Enter one unique ingredient line per recipe/revision. Repeat identical base/target yield, unit and portion basis across all lines for that recipe/revision. Portion basis aliases must identify the same declared actual basis, not just equal labels for unlike portions. If a different unit or portion basis is used, hold rather than converting.','Positive yield denominators only; explicit ingredient zero is valid; missing/negative invalid. Keep original ingredient unit; other-defined means one consistently documented exact other unit for that line, never aggregate unlike measurements. Factor unrounded, scaled quantity rounded to six decimal places (display two). No recipe, formulation, ingredient substitution, density, cooking time, health/nutrition/safety or yield guarantee. Chart counts reviewed lines, not mixed-unit quantities.'],chart_title='Ingredient Line Review by Declared Unit')
def kitchen():
    groups=['piece','portion','ml','g'];good='Yield compared'
    p=T(2027,1,10,9);a=T(2027,1,11,9)
    rows=[
      ('B1','REC1','V1',p,10,'piece','PLAN1','V1',a,12,'piece','EV1',2,1.2,good),
      ('B2','REC2','V2',p,10,'piece','PLAN2','V2',a,0,'piece','EV2',-10,0,good),
      ('B3','REC3','V1',p,5,'portion','PLAN3','V1',a,4,'portion','EV3',-1,.8,good),
      ('B4','REC4','V1',p,0,'portion','PLAN4','V1',a,0,'portion','EV4','','','Held invalid planned yield'),
      ('B5','REC5','V1',p,5,'ml','PLAN5','V1',a,None,'ml','EV5','','','Held missing actual observation'),
      ('B6','REC6','V1',p,5,'ml','PLAN6','V2',a,5,'ml','EV6','','','Held revision mismatch'),
      ('B7','REC7','V1',p,5,'g','PLAN7','V1',a,5,'ml','EV7','','','Held unit mismatch'),
      ('B8','REC8','V1',p,5,'g','PLAN8','V1',T(2027,1,20,9),5,'g','EV8','','','Future observation'),
      ('B9','REC9','V1',p,5,'g','PLAN9','V1',a,5,'g','EV9','','','Held duplicate batch ID'),
      ('b9','REC9','V1',p,5,'g','PLAN10','V1',a,5,'g','EV10','','','Held duplicate batch ID'),
      ('B11','REC11','V1',p,5,'g','PLAN11','V1',p-timedelta(hours=1),4,'g','EV11','','','Held chronology')]
    def expr(r):
      A,B,C,Dd,E,F,G,H,I,J,K,L=[f'{c}{r}' for c in 'ABCDEFGHIJKL']
      return ladder([(countid('A',A)+'>1','Held duplicate batch ID'),(missing(B,C,Dd,G),'Held missing plan evidence'),(anyx(neg(tsvalid(Dd)),neg(tsvalid('Dashboard!$C$3')),Dd+'>Dashboard!$C$3'),'Held chronology'),(neg(valid_num(E,'0.000001','100000000')),'Held invalid planned yield'),(missing(H,I,J,K,L),'Held missing actual observation'),(neg(exact(C,H)),'Held revision mismatch'),(anyx(neg(valid_choice(F,groups)),neg(valid_choice(K,groups)),neg(exact(F,K))),'Held unit mismatch'),(neg(tsvalid(I)),'Held chronology'),(I+'<'+Dd,'Held chronology'),(neg(valid_num(J,'0','100000000')),'Held invalid actual yield'),(countid('L',L)+'>1','Held duplicate observation evidence'),(I+'>Dashboard!$C$3','Future observation')],good)
    k=[metric('Batch rows reviewed','='+all_assessed('O'),11,'i'),metric('Comparable batch rows','='+row_count('O',good),3,'i'),metric('Held batch rows','='+row_count('O','Held*'),7,'i'),metric('Future observations','='+row_count('O','Future observation'),1,'i'),metric('Comparable actual zero rows',f'=COUNTIFS({rng("O")},"{good}",{rng("J")},0)',1,'i')]
    def gs(r,j):
      planned=f'SUMIFS({rng("E")},{rng("F")},B{r},{rng("O")},"{good}")';actual=f'SUMIFS({rng("J")},{rng("F")},B{r},{rng("O")},"{good}")'
      return f'=IF({planned}=0,"",{actual}/{planned})'
    def gv(g,j):
      matches=[x for x in rows if x[5]==g and x[14]==good];return sum(x[9] for x in matches)/sum(x[4] for x in matches) if matches else ''
    return make('Kitchen Batch Observed Yield Variance','kitchen-batch-observed-yield-variance','Compare explicit planned and observed quantities for one unique batch/revision and same declared unit, at chosen UTC cutoff.', ['Batch ID alias','Recipe alias','Planned revision','Plan record UTC','Planned output','Planned unit','Plan evidence alias','Observed revision','Observed UTC','Actual observed qty','Actual unit','Observation evidence alias','Signed variance (actual-plan)','Actual / planned ratio','Review outcome'],rows,{12:(guard(lambda r:f'IF(O{r}="{good}",ROUND(J{r}-E{r},6),"")'),cached(12)),13:(guard(lambda r:f'IF(O{r}="{good}",J{r}/E{r},"")'),cached(13)),14:(review_guard(expr,'L'),cached(14))},{3:tsopt(),4:positive(1e8),5:options(groups),8:tsopt(),9:positive(1e8),10:options(groups)},{3:'ts',4:'n',8:'ts',9:'n',12:'a',13:'p'},k,groups,['Comparable actual / planned'],gs,gv,['One recorded plan and one explicitly measured observation for each batch/revision. Exact comparable unit and matching revision; plan positive, actual may be zero, negative/missing values held. Use UTC timestamps with observation at/after plan and no later than cutoff. Future measurements separately identified.','Signed variance by batch is in its existing unit, rounded to six decimals. Chart uses total actual / total planned within each same-unit comparable group, no mixed-unit amount sum. No comparable rows yields blank, not zero. No safety, edible count, cooking instructions, nutrition, health, actual quality or outcome guarantee.'],asof=CUT,chart_title='Observed / Planned Ratio (blank = no comparable rows)',chart_pct=True)
def intent():
    groups=['Directions','Cafe','Shopping','Other'];good='Intent verified'
    when=T(2027,1,11,9)
    # one inventory row per scenario/version/attempt/intent, explicit matched attempt proof.
    rows=[
     ('I1','S1','Directions','V1','A1','INT1','Required','INV1','V1','A1','Verified',when,'EV1',good,1),
     ('I2','S1','Directions','V1','A1','INT2','Required','INV2','V1','A1','Attempted',when,'EV2','Attempted recorded',1),
     ('I3','S1','Directions','V1','A1','INT3','Required','INV3','V1','A1','Not-yet',when,'EV3','Not-yet recorded',1),
     ('I4','S1','Directions','V1','A1','INT4','Required','INV4','','','Unknown',None,'','Held missing evidence',1),
     ('I5','S2','Cafe','V2','A2','INT1','Required','INV5','V1','A2','Verified',when,'EV5','Held version or attempt mismatch',1),
     ('I6','S2','Cafe','V2','A2','INT2','Required','INV6','V2','A2','Verified',when,'EV6','Held duplicate intent key',1),
     ('I7','S2','Cafe','V2','A2','INT2','Required','INV6','V2','A2','Not-yet',when,'EV7','Held duplicate intent key',0),
     ('I8','S3','Shopping','V1','A3','INT1','Optional','INV8','V1','A3','Verified',when,'EV8',good,''),
     ('I9','S4','Other','V1','A4','INT1','Required','INV9','V1','A4','Verified',when,'EV9',good,1),
     ('I10','S4','Other','V1','A4','','Required','INV10','V1','A4','Verified',when,'EV10','Held incomplete inventory',''),
     ('I11','S5','Shopping','V1','A5','INT1','Required','INV11','V1','A5','Verified',T(2027,1,20,9),'EV11','Held observation timestamp',1)]
    def expr(r):
      A,B,C,Dd,E,F,G,H,I,J,K,L,M=[f'{c}{r}' for c in 'ABCDEFGHIJKLM']
      dup=group_count([('B',crit(B)),('D',crit(Dd)),('E',crit(E)),('F',crit(F))])
      grp=group_count([('B',crit(B)),('E',crit(E))])
      ver=group_count([('B',crit(B)),('E',crit(E)),('D',crit(Dd))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,Dd,E,F,H),'Held incomplete inventory'),(neg(valid_choice(G,['Required','Optional'])),'Held inventory role'),(dup+'>1','Held duplicate intent key'),(grp+'<>'+ver,'Held conflicting scenario version'),(missing(I,J,L,M),'Held missing evidence'),(anyx(neg(exact(Dd,I)),neg(exact(E,J))),'Held version or attempt mismatch'),(anyx(neg(tsvalid(L)),neg(tsvalid('Dashboard!$C$3')),L+'>Dashboard!$C$3'),'Held observation timestamp'),(countid('M',M)+'>1','Held duplicate observation evidence'),(neg(valid_choice(K,['Verified','Attempted','Not-yet'])),'Held unknown evaluator outcome'),(exact(K,q('Attempted')),'Attempted recorded'),(exact(K,q('Not-yet')),'Not-yet recorded')],good)
    def mark(r):
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$D$6:D{r},{crit(f"D{r}")},$E$6:E{r},{crit(f"E{r}")},$F$6:F{r},{crit(f"F{r}")},$G$6:G{r},"Required")'
      return f'IF(OR(G{r}<>"Required",{missing(f"B{r}",f"D{r}",f"E{r}",f"F{r}")}),"",IF({z}=1,1,0))'
    n=f'SUM({rng("O")})';cov=f'COUNTIFS({rng("G")},"Required",{rng("N")},"{good}",{rng("O")},1)'
    k=[metric('Distinct required intent keys','='+n,8,'i'),metric('Verified required keys','='+cov,2,'i'),metric('Required keys not verified','='+n+'-'+cov,6,'i'),metric('Recorded required intent coverage',f'=IF({n}=0,"",{cov}/{n})',.25,'p'),metric('Invalid required key rows',f'=COUNTIFS({rng("G")},"Required",{rng("N")},"Held incomplete inventory")',1,'i')]
    def gs(r,j):
      num=f'COUNTIFS({rng("C")},B{r},{rng("G")},"Required",{rng("N")},"{good}",{rng("O")},1)'
      den=f'SUMIF({rng("C")},B{r},{rng("O")})'
      return f'=IF({den}=0,"",{num}/{den})'
    def gv(g,j):
      den=sum(x[14] for x in rows if x[2]==g and isinstance(x[14],int));num=sum(x[2]==g and x[6]=='Required' and x[13]==good and x[14]==1 for x in rows)
      return num/den if den else ''
    return make('Language Scenario Intent Evidence','language-scenario-intent-evidence','Review explicit evaluator evidence for a versioned role-play scenario, same attempt and declared intent inventory; not a proficiency score.', ['Row ID alias','Scenario alias','Scenario group','Required scenario version','Attempt alias','Intent alias','Intent inventory role','Inventory evidence alias','Observed scenario version','Observed attempt alias','Evaluator outcome','Observation UTC','Observation evidence alias','Review outcome','Unique required key marker'],rows,{13:(review_guard(expr,'M'),cached(13)),14:(checked_guard(mark,"N"),cached(14))},{2:options(groups),6:options(['Required','Optional']),10:options(['Verified','Attempted','Not-yet','Unknown']),11:tsopt()},{11:'ts',14:'i'},k,groups,['Verified required intent fraction'],gs,gv,['One explicitly inventoried required/optional intent per scenario/version/attempt/intent alias. Use only evaluator-provided evidence and outcome; the workbook does not interpret speech, grammar, transcript or infer capability. Repeated keys, conflicting scenario versions for one attempt, missing evidence and wrong attempt/version held. No learner name/audio/transcript.','Denominator counts distinct valid required inventory key rows, not observed rows or optional intents. Duplicate keys count once as unverified; blank key rows excluded and separately held, correct them before trusting a ratio. Zero denominator is blank. Chart by scenario group uses first key occurrence, so always enter a consistent scenario group. No CEFR, fluency, proficiency, educational assessment claim or generated judgment.'],asof=CUT,chart_title='Recorded Required Intent Coverage (blank = no required keys)',chart_pct=True)
def recurrence():
    groups=['Word choice','Structure','Clarification','Other'];good='Corrected recorded'
    base=T(2027,1,2,9);later=T(2027,1,10,9)
    rows=[
      ('R1','RULE1','V1','Structure','ERR1','BASE1',base,'Verified','FB1','RULE1','V1','ERR1','TRY1','NEW1',later,'Corrected','EV1',good),
      ('R2','RULE2','V1','Word choice','ERR2','BASE2',base,'Verified','FB2','RULE2','V1','ERR2','TRY2','NEW2',later,'Recurs','EV2','Recurrence recorded'),
      ('R3','RULE3','V1','Clarification','ERR3','BASE3',base,'Verified','FB3','RULE3','V1','ERR3','TRY3','NEW3',later,'Unassessed','EV3','Unassessed recorded'),
      ('R4','RULE4','V1','Other','ERR4','BASE4',base,'Verified','FB4','RULE4','V1','ERR4','TRY4','BASE4',later,'Corrected','EV4','Held replayed context'),
      ('R5','RULE5','V1','Other','ERR5','BASE5',base,'Verified','FB5','RULE5','V1','ERR5','TRY5','NEW5',base,'Corrected','EV5','Held chronology'),
      ('R6','RULE6','V1','Structure','ERR6','BASE6',base,'Unknown','FB6','RULE6','V1','ERR6','TRY6','NEW6',later,'Corrected','EV6','Held baseline evidence'),
      ('R7','RULE7','V1','Word choice','ERR7','BASE7',base,'Verified','FB7','RULE7','V2','ERR7','TRY7','NEW7',later,'Corrected','EV7','Held correction key mismatch'),
      ('R8','RULE8','V1','Structure','ERR8','BASE8',base,'Verified','FB8','RULE8','V1','ERR8','TRY8','NEW8',later,'Corrected','EV8','Held duplicate attempt key'),
      ('R9','RULE8','V1','Structure','ERR8','BASE8',base,'Verified','FB8','RULE8','V1','ERR8','TRY8','NEW8',later,'Recurs','EV9','Held duplicate attempt key'),
      ('R10','RULE10','V1','Clarification','ERR10','BASE10',base,'Verified','FB10','RULE10','V1','ERR10','TRY10','NEW10',later,'Unknown','','Held missing later evidence'),
      ('R11','RULE11','V1','Other','ERR11','BASE11',base,'Verified','FB11','RULE11','V1','ERR11','TRY11','NEW11',T(2027,1,20,9),'Recurs','EV11','Held chronology')]
    def expr(r):
      A,B,C,Dd,E,F,G,H,I,J,K,L,M,N,O,P,Q=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOPQ']
      dup=group_count([('B',crit(B)),('C',crit(C)),('E',crit(E)),('M',crit(M))])
      group=group_count([('B',crit(B)),('C',crit(C)),('E',crit(E))])
      baseline=group_count([('B',crit(B)),('C',crit(C)),('E',crit(E)),('F',crit(F)),('G',G),('I',crit(I)),('H',q('Verified'))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,E,F,G,I),'Held baseline evidence'),(neg(exact(H,q('Verified'))),'Held baseline evidence'),(group+'<>'+baseline,'Held conflicting baseline evidence'),(missing(J,K,L,M,N,O,Q),'Held missing later evidence'),(dup+'>1','Held duplicate attempt key'),(anyx(neg(exact(B,J)),neg(exact(C,K)),neg(exact(E,L))),'Held correction key mismatch'),(anyx(exact(F,N),exact(I,Q)),'Held replayed context'),(countid('Q',Q)+'>1','Held duplicate later evidence'),(anyx(neg(tsvalid(G)),neg(tsvalid(O)),neg(tsvalid('Dashboard!$C$3')),O+'<='+G,O+'>Dashboard!$C$3'),'Held chronology'),(neg(valid_choice(P,['Corrected','Recurs','Unassessed'])),'Held unknown evaluator outcome'),(exact(P,q('Recurs')),'Recurrence recorded'),(exact(P,q('Unassessed')),'Unassessed recorded')],good)
    n=row_count('R',good);recur=row_count('R','Recurrence recorded')
    k=[metric('Later attempt rows reviewed','='+all_assessed('R'),11,'i'),metric('Corrected recorded','='+n,1,'i'),metric('Recurrence recorded','='+recur,1,'i'),metric('Unassessed / held rows','='+all_assessed('R')+'-'+n+'-'+recur,9,'i'),metric('Recorded recurrence fraction',f'=IF(({n}+{recur})=0,"",{recur}/({n}+{recur}))',.5,'p')]
    gs,gv=grouped(rows,3,17,groups,[good,'Recurrence recorded','Held*'],'D','R')
    return make('Language Correction Recurrence Check','language-correction-recurrence-check','Check whether explicitly recorded evaluator outcomes in later new context match a verified baseline correction key; no inferred mastery or linguistic correctness.', ['Review row ID','Baseline rule alias','Baseline version','Rule group','Baseline error key','Baseline context alias','Baseline UTC','Baseline feedback state','Baseline feedback evidence alias','Later rule alias','Later version','Later error key','Later attempt alias','Later new context alias','Later UTC','Later evaluator outcome','Later evidence alias','Review outcome'],rows,{17:(review_guard(expr,'Q'),cached(17))},{3:options(groups),6:tsopt(),7:options(['Verified','Unknown']),14:tsopt(),15:options(['Corrected','Recurs','Unassessed','Unknown'])},{6:'ts',14:'ts'},k,groups,['Corrected rows','Recurrence rows','Held rows'],gs,gv,['Use independently recorded evaluator results and alias-only references, no actual recordings, names, text or private URLs. Baseline must be verified, and later rule/version/error key exactly match; later attempt context and evidence must be new, not a replay. Repeat identical baseline facts where comparing several independent attempts. Ambiguous duplicate attempt/evidence or conflicting baseline held.','Later timestamp strictly after baseline and no later than explicit UTC cutoff. Unassessed is separate from corrected; recurrence ratio only includes explicit corrected and recurs outcomes, blank when none. Chart counts reviewed outcomes by group, with unassessed in separate KPI. No proficiency, correctness, educational score or invented evaluation.'],asof=CUT,chart_title='Recorded Correction Outcomes by Rule Group')
def gauge():
    groups=['cm','in'];good='Gauge compared'
    # measured horizontal and vertical counts and spans; independently supplied target counts/reference spans.
    rows=[
      ('S1','P1','V1','V1','cm','cm',20,10,30,10,22,10,28,10,'EV1',20,30,-2,2,good),
      ('S2','P2','V1','V1','in','in',10,2,12,2,20,4,24,4,'EV2',20,24,0,0,good),
      ('S3','P3','V1','V1','cm','cm',0,5,0,5,10,5,12,5,'EV3',0,0,-10,-12,good),
      ('S4','P4','V1','V1','cm','cm',10,0,12,5,10,5,12,5,'EV4','','','','','Held invalid span'),
      ('S5','P5','V1','V2','cm','cm',10,5,12,5,10,5,12,5,'EV5','','','','','Held version mismatch'),
      ('S6','P6','V1','V1','cm','in',10,5,12,5,10,5,12,5,'EV6','','','','','Held unit mismatch'),
      ('S7','P7','V1','V1','cm','cm',None,5,12,5,10,5,12,5,'EV7','','','','','Held invalid measured count'),
      ('S8','P8','V1','V1','in','in',10,2,12,2,20,4,24,4,'EV8','','','','','Held duplicate swatch ID'),
      ('s8','P8','V1','V1','in','in',10,2,12,2,20,4,24,4,'EV9','','','','','Held duplicate swatch ID'),
      ('S10','P9','V1','V1','in','in',10,2,12,2,0,4,24,4,'EV10','','','','','Held invalid target count')]
    def expr(r):
      A,B,C,Dd,E,F,G,H,I,J,K,L,M,N,O=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNO']
      return ladder([(countid('A',A)+'>1','Held duplicate swatch ID'),(missing(B,C,Dd,O),'Held missing evidence'),(neg(exact(C,Dd)),'Held version mismatch'),(anyx(neg(valid_choice(E,groups)),neg(valid_choice(F,groups)),neg(exact(E,F))),'Held unit mismatch'),(anyx(*[neg(valid_num(x,'0.000001','100000')) for x in (H,J,L,N)]),'Held invalid span'),(anyx(neg(valid_num(G,'0','100000',True)),neg(valid_num(I,'0','100000',True))),'Held invalid measured count'),(anyx(neg(valid_num(K,'0.000001','100000')),neg(valid_num(M,'0.000001','100000'))),'Held invalid target count'),(countid('O',O)+'>1','Held duplicate measurement evidence')],good)
    k=[metric('Swatch review rows','='+all_assessed('T'),10,'i'),metric('Comparable swatch rows','='+row_count('T',good),3,'i'),metric('Held swatch rows','='+row_count('T','Held*'),7,'i'),metric('Exact both-direction match rows',f'=COUNTIFS({rng("T")},"{good}",{rng("R")},0,{rng("S")},0)',1,'i')]
    # Relative gauge measures per supplied reference span (normalize independently).
    def gs(r,j):
      count=f'COUNTIFS({rng("E")},B{r},{rng("T")},"{good}")'
      # ratios per comparable row, not ratio of unlike reference spans
      col='U' if j==0 else 'V'; total=f'SUMIFS({rng(col)},{rng("E")},B{r},{rng("T")},"{good}")'
      return f'=IF({count}=0,"",{total}/{count})'
    expanded=[x+((x[15]/x[10],x[16]/x[12]) if x[19]==good else ('','')) for x in rows]
    def gv(g,j):
      rs=[x for x in expanded if x[4]==g and x[19]==good];return sum(x[20+j] for x in rs)/len(rs) if rs else ''
    return make('Knitting Swatch Gauge Comparison','knitting-swatch-gauge-comparison','Normalize explicitly recorded stitch and row counts over separate positive spans to corresponding supplied target reference spans. Separate directional deviations, no fit or needle advice.', ['Swatch ID alias','Project alias','Observed revision','Target revision','Measured span unit','Target span unit','Recorded stitches','Stitch measured span','Recorded rows','Row measured span','Target stitch count','Target stitch ref span','Target row count','Target row ref span','Measurement evidence alias','Normalized stitch count','Normalized row count','Stitch count deviation','Row count deviation','Review outcome','Stitch observed / target','Row observed / target'],expanded,{15:(guard(lambda r:f'IF(T{r}="{good}",ROUND(G{r}/H{r}*L{r},6),"")'),cached(15)),16:(guard(lambda r:f'IF(T{r}="{good}",ROUND(I{r}/J{r}*N{r},6),"")'),cached(16)),17:(guard(lambda r:f'IF(T{r}="{good}",ROUND(P{r}-K{r},6),"")'),cached(17)),18:(guard(lambda r:f'IF(T{r}="{good}",ROUND(Q{r}-M{r},6),"")'),cached(18)),19:(review_guard(expr,'O'),cached(19)),20:(guard(lambda r:f'IF(T{r}="{good}",P{r}/K{r},"")'),cached(20)),21:(guard(lambda r:f'IF(T{r}="{good}",Q{r}/M{r},"")'),cached(21))},{4:options(groups),5:options(groups),6:integer(100000),7:positive(100000),8:integer(100000),9:positive(100000),10:positive(100000),11:positive(100000),12:positive(100000),13:positive(100000)},{6:'i',7:'n',8:'i',9:'n',10:'n',11:'n',12:'n',13:'n',15:'n',16:'n',17:'a',18:'a',20:'p',21:'p'},k,groups,['Mean relative stitch count','Mean relative row count'],gs,gv,['Separate measured stitch and row spans and their respective target reference spans; both must be strictly positive and same explicit cm or in, no conversions. Counts explicitly observed nonnegative whole (zero valid recorded value), target counts positive; missing/invalid held. Version and unique swatch/evidence alias required.','Normalized directional counts and deviations rounded to six decimals; displayed two. Chart averages per-swatch observed/target ratios separately by declared unit; blank if no comparable rows, numeric zero if explicitly measured and assessable. No needles, pattern, fitting/body measurements, safety, predictions or project advice.'],chart_title='Mean Observed / Target Gauge Ratios by Unit',chart_pct=True)
def progress():
    groups=['Panel','Sleeve','Border','Other'];good='Section complete'
    # bounded one row per section with 0-3 non-overlapping independently evidenced ranges.
    def row(id,proj,section,group,rev,required_start,required_end,state,r1=None,r2=None,r3=None,total='',remaining='',outcome=''):
      return (id,proj,section,group,rev,required_start,required_end,state,* (r1 or ('',None,None,'')),*(r2 or ('',None,None,'')),*(r3 or ('',None,None,'')),total,remaining,outcome)
    rows=[
      row('S1','P1','SEC1','Panel','V1',1,10,'Ranges',('V1',1,5,'EV1'),('V1',6,10,'EV2'),total=10,remaining=0,outcome=good),
      row('S2','P1','SEC2','Sleeve','V1',1,10,'Ranges',('V1',1,3,'EV3'),('V1',6,8,'EV4'),total=6,remaining=4,outcome='Incomplete section (gaps/remaining)'),
      row('S3','P2','SEC1','Border','V1',1,10,'Explicit zero',total=0,remaining=10,outcome='Incomplete section (gaps/remaining)'),
      row('S4','P2','SEC2','Other','V1',1,10,'Unknown',outcome='Held unknown progress'),
      row('S5','P3','SEC1','Panel','V1',1,10,'Ranges',('V1',1,5,'EV5'),('V1',5,8,'EV6'),outcome='Held overlapping ranges'),
      row('S6','P3','SEC2','Other','V1',1,10,'Ranges',('V2',1,10,'EV7'),outcome='Held version mismatch'),
      row('S7','P4','SEC1','Sleeve','V2',1,10,'Ranges',('V2',1,11,'EV8'),outcome='Held range outside section'),
      row('S8','P5','SEC1','Other','V1',1,10,'Ranges',('V1',1,5,'EV9'),('V1',6,10,'EV9'),outcome='Held duplicate evidence'),
      row('S9','P6','SEC1','Other','V1',1,10,'Ranges',('V1',1,3,'EV10'),outcome='Held duplicate section key'),
      row('S10','P6','SEC1','Other','V1',1,10,'Ranges',('V1',1,3,'EV11'),outcome='Held duplicate section key'),
      row('S11','P7','SEC1','Other','V1',4,3,'Explicit zero',outcome='Held invalid required interval')]
    good2='Incomplete section (gaps/remaining)'
    def expr(r):
      A,B,C,Dd,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOPQRST']
      dup=group_count([('B',crit(B)),('C',crit(C))])
      ranges=[(I,J,K,L),(M,N,O,P),(Q,R,S,T)]
      def present(x):return f'COUNTA({x[0]}:{x[3]})>0'
      tr=[]
      for v,a,b,ref in ranges:
        yes=present((v,a,b,ref))
        tr += [(allx(yes,missing(v,a,b,ref)),'Held incomplete range evidence'),(allx(yes,neg(exact(E,v))),'Held version mismatch'),(allx(yes,anyx(neg(valid_num(a,'1','100000',True)),neg(valid_num(b,'1','100000',True)),a+'>'+b,a+'<'+F,b+'>'+G)),'Held range outside section'),(allx(yes,refs_unique(ref,['L','P','T'])+'>1'),'Held duplicate evidence')]
      for x,y in ((ranges[0],ranges[1]),(ranges[0],ranges[2]),(ranges[1],ranges[2])):
        tr += [(allx(present(x),present(y),x[1]+'<='+y[2],y[1]+'<='+x[2]),'Held overlapping ranges')]
      total=f'IF(ISNUMBER(J{r}),K{r}-J{r}+1,0)+IF(ISNUMBER(N{r}),O{r}-N{r}+1,0)+IF(ISNUMBER(R{r}),S{r}-R{r}+1,0)'
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,E),'Held missing required section'),(dup+'>1','Held duplicate section key'),(anyx(neg(valid_num(F,'1','100000',True)),neg(valid_num(G,'1','100000',True)),F+'>'+G),'Held invalid required interval'),(neg(valid_choice(H,['Ranges','Explicit zero'])),'Held unknown progress'),(allx(exact(H,q('Explicit zero')),f'COUNTA(I{r}:T{r})>0'),'Held contradictory zero evidence'),(exact(H,q('Explicit zero')),good2),(allx(exact(H,q('Ranges')),f'COUNTA(I{r}:T{r})=0'),'Held missing range evidence')]+tr+[(total+'='+G+'-'+F+'+1',good)],good2)
    k=[metric('Section rows reviewed','='+all_assessed('W'),11,'i'),metric('Complete section rows','='+row_count('W',good),1,'i'),metric('Incomplete comparable rows','='+row_count('W',good2),2,'i'),metric('Held section rows','='+row_count('W','Held*'),8,'i')]
    def gs(r,j):
      n=f'COUNTIFS({rng("D")},B{r},{rng("W")},"{good}")+COUNTIFS({rng("D")},B{r},{rng("W")},"{good2}")'
      col=['U','V'][j];v=f'SUMIFS({rng(col)},{rng("D")},B{r},{rng("W")},"{good}")+SUMIFS({rng(col)},{rng("D")},B{r},{rng("W")},"{good2}")'
      return f'=IF(({n})=0,"",{v})'
    def gv(g,j):
      rs=[x for x in rows if x[3]==g and x[22] in (good,good2)]
      return sum(x[20+j] for x in rs) if rs else ''
    return make('Knitting Section Row Progress Reconcile','knitting-section-row-progress-reconcile','Reconcile up to three separately evidenced inclusive completed row intervals to one authoritative section/revision required row interval.', ['Review row ID','Project alias','Section alias','Section group','Expected version','Required start row','Required end row','Progress evidence state','Range 1 version','Range 1 first row','Range 1 last row','Range 1 evidence alias','Range 2 version','Range 2 first row','Range 2 last row','Range 2 evidence alias','Range 3 version','Range 3 first row','Range 3 last row','Range 3 evidence alias','Confirmed completed rows','Remaining unconfirmed rows','Review outcome'],rows,{20:(guard(lambda r:f'IF(OR(W{r}="{good}",W{r}="{good2}"),IF(H{r}="Explicit zero",0,IF(ISNUMBER(J{r}),K{r}-J{r}+1,0)+IF(ISNUMBER(N{r}),O{r}-N{r}+1,0)+IF(ISNUMBER(R{r}),S{r}-R{r}+1,0)),"")'),cached(20)),21:(guard(lambda r:f'IF(ISNUMBER(U{r}),G{r}-F{r}+1-U{r},"")'),cached(21)),22:(review_guard(expr,'T'),cached(22))},{3:options(groups),5:integer(100000),6:integer(100000),7:options(['Ranges','Explicit zero','Unknown']),9:integer(100000),10:integer(100000),13:integer(100000),14:integer(100000),17:integer(100000),18:integer(100000)},{5:'i',6:'i',9:'i',10:'i',13:'i',14:'i',17:'i',18:'i',20:'i',21:'i'},k,groups,['Confirmed completed rows','Remaining unconfirmed rows'],gs,gv,['One project/section/version required inclusive row interval and up to THREE independently evidenced completed row ranges of that version. If more ranges exist or several versions are in progress, use a separate complete ledger rather than truncating, merging or inventing a range. No overlap, duplicate evidence, out-of-bounds or conflicting section ID. Use Explicit zero only as a known user-provided zero record, with no range records; Unknown is held.','All dates/physical actions outside scope; gaps or remaining rows are unconfirmed, not instructions to knit them. Chart aggregates same-grain row counts by section group across distinct eligible sections. No comparable section means blank, real remaining zero retained. No pattern or stitch instructions, exact finish date, fit/body data or guarantee.'],chart_title='Comparable Confirmed vs Remaining Rows (blank = no evidence)')
if __name__=='__main__':
    refs=['https://www.etsy.com/listing/4581304289/recipe-yield-scaling-calculator-excel','https://stjdigital.gumroad.com/l/home-bakery-pricing','https://www.notion.com/en-US/templates/language-learning-os-107','https://payhip.com/b/brAaH','https://www.knitpicks.com/learning-center/gauge-guide','https://payhip.com/b/MVN7j']
    results=[]
    for fn,ref in zip((scaler,kitchen,intent,recurrence,gauge,progress),refs):
      entry=fn();entry.update(workflow_family=entry['slug'],demand_reference=ref,dedup_note='Matching workflows in other formats are format variants, not additional unique families.')
      results.append(entry)
    (OUT/'manifest.json').write_text(json.dumps(results,indent=2)+'\n')
