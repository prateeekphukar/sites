#!/usr/bin/env python3
"""Six original photography, subtitle metadata and print measurement records spreadsheet templates by Peedeefff; requires XlsxWriter."""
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
            for word in ('Capture matched','Export matched','No overlap recorded','Mapping matched','Density threshold met','Trim and bleed matched'):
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
def shots():
    groups=['Front','Back','Detail','Other'];good='Capture matched'
    # Row alias, SKU, variant, shot angle, role, version, mandatory, inventory evidence, captured matching facts, evidence, outcome, unique marker.
    rows=[
      ('S1','SKU-A','VAR-A','Front','Primary','V1','Required','INV1','SKU-A','VAR-A','Front','Primary','V1','AS1','Captured','E1',good,1),
      ('S2','SKU-A','VAR-A','Back','Secondary','V1','Required','INV2','','','','','','','Missing','','Missing capture',1),
      ('S3','SKU-A','VAR-A','Detail','Secondary','V1','Required','INV3','SKU-A','VAR-A','Detail','Secondary','V0','AS3','Captured','E3','Held capture version or key mismatch',1),
      ('S4','SKU-B','VAR-B','Front','Primary','V1','Required','INV4','SKU-B','VAR-B','Front','Primary','V1','AS4','Captured','E4','Held duplicate shot key',1),
      ('S5','SKU-B','VAR-B','Front','Primary','V1','Required','INV4','SKU-B','VAR-B','Front','Primary','V1','AS5','Captured','E5','Held duplicate shot key',0),
      ('S6','SKU-C','VAR-C','Detail','Secondary','V1','Required','INV6','SKU-C','VAR-C','Detail','Secondary','V1','AS6','Captured','E6','Held reused asset alias',1),
      ('S7','SKU-C','VAR-C','Back','Secondary','V1','Required','INV7','SKU-C','VAR-C','Back','Secondary','V1','AS6','Captured','E7','Held reused asset alias',1),
      ('S8','SKU-D','VAR-D','Other','Secondary','V2','Optional','INV8','SKU-D','VAR-D','Other','Secondary','V2','AS8','Captured','E8',good,''),
      ('S9','SKU-D','VAR-D','Front','Primary','V2','Required','INV9','SKU-D','VAR-D','Front','Primary','V2','AS9','Unknown','E9','Held unknown capture state',1),
      ('S10','SKU-E','VAR-E','Detail','Secondary','V1','Required','INV10','SKU-E','VAR-E','Detail','Secondary','V1','AS10','Captured','E10',good,1),
      ('S11','SKU-F','','Other','Secondary','V1','Required','INV11','','','','','','','Missing','','Held incomplete shot inventory',''),
      ('','SKU-G','VAR-G','Front','Primary','V1','Required','INV12','','','','','','','Missing','','Held missing record ID',1)]
    def expr(r):
      A,B,C,Dd,E,F,G,H,I,J,K,L,M,N,O,P=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOP']
      dup=group_count([('B',crit(B)),('C',crit(C)),('D',crit(Dd)),('E',crit(E)),('F',crit(F))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,Dd,E,F,H),'Held incomplete shot inventory'),(neg(valid_choice(G,['Required','Optional'])),'Held requirement role'),(dup+'>1','Held duplicate shot key'),(allx(exact(O,q('Missing')),anyx(f'COUNTA(I{r}:N{r})>0',neg(blank(P)))),'Held contradictory missing evidence'),(exact(O,q('Missing')),'Missing capture'),(neg(exact(O,q('Captured'))),'Held unknown capture state'),(missing(I,J,K,L,M,N,P),'Held incomplete capture evidence'),(anyx(neg(exact(B,I)),neg(exact(C,J)),neg(exact(Dd,K)),neg(exact(E,L)),neg(exact(F,M))),'Held capture version or key mismatch'),(countid('N',N)+'>1','Held reused asset alias'),(countid('P',P)+'>1','Held reused capture evidence')],good)
    def mark(r):
      keys=['B','C','D','E','F'];z='COUNTIFS('+','.join(f'${i}$6:{i}{r},'+crit(f'{i}{r}') for i in keys)+',$G$6:G'+str(r)+',"Required")'
      return f'IF(OR(G{r}<>"Required",{missing(*[f"{i}{r}" for i in keys])}),"",IF({z}=1,1,0))'
    n=f'SUM({rng("R")})';ok=f'COUNTIFS({rng("G")},"Required",{rng("Q")},"{good}",{rng("R")},1)'
    k=[metric('Distinct required shot keys','='+n,9,'i'),metric('Matched required keys','='+ok,2,'i'),metric('Not matched required keys','='+n+'-'+ok,7,'i'),metric('Recorded required shot coverage',f'=IF({n}=0,"",{ok}/{n})',2/9,'p'),metric('Invalid required inventory rows',f'=COUNTIFS({rng("G")},"Required",{rng("Q")},"Held incomplete shot inventory")',1,'i')]
    def gs(r,j):
      den=f'SUMIF({rng("D")},B{r},{rng("R")})';num=f'COUNTIFS({rng("D")},B{r},{rng("Q")},"{good}",{rng("G")},"Required",{rng("R")},1)'
      return f'=IF({den}=0,"",{num}/{den})'
    def gv(g,j):
      denom=sum(x[17] for x in rows if x[3]==g and isinstance(x[17],int));num=sum(x[3]==g and x[6]=='Required' and x[16]==good and x[17]==1 for x in rows);return num/denom if denom else ''
    return make('Product Photo Shot Variant Coverage','product-photo-shot-variant-coverage','Review a declared mandatory/optional shot inventory against explicitly captured asset metadata with same SKU, variant, angle, role and version.', ['Inventory row ID','SKU alias','Variant alias','Angle','Shot role alias','Requirement version','Requirement role','Inventory evidence alias','Captured SKU alias','Captured variant alias','Captured angle','Captured role alias','Capture version','Asset alias','Capture state','Capture evidence alias','Review outcome','Unique required shot marker'],rows,{16:(review_guard(expr,'P'),cached(16)),17:(checked_guard(mark,'Q'),cached(17))},{3:options(groups),6:options(['Required','Optional']),10:options(groups),14:options(['Missing','Captured','Unknown'])},{17:'i'},k,groups,['Required shot coverage'],gs,gv,['Create a complete versioned inventory: one SKU/variant/angle/role/version per row, explicit Required or Optional; no actual photos, contact data or filenames/URLs needed. Distinct capture metadata must match all keys; asset alias cannot be reused across distinct shot rows in this v1 format. Unknown or duplicate evidence held.','Denominator counts valid distinct Required keys, duplicate keys counted once unverified; invalid keys separately held and must be corrected. Optional captures do not increase mandatory coverage. Omitted inventory not discoverable; do not infer photo quality, actual capture, rights/approval or file existence.'],chart_title='Recorded Required Shot Coverage (blank = no required keys)',chart_pct=True)
def exports():
    groups=['JPEG','PNG','WEBP','TIFF'];good='Export matched'
    # one variant requirement + one observed rendition per row, explicit unexpected row.
    rows=[
     ('R1','AS1','V1','AP1','DEL1','Required','JPEG',1200,800,'AS1','V1','DEL1','EX1','JPEG',1200,800,'EV1',good,1),
     ('R2','AS1','V1','AP1','DEL2','Required','PNG',800,600,'','','','','',None,None,'','Missing export',1),
     ('R3','AS2','V2','AP2','DEL1','Required','PNG',1000,1000,'AS2','V1','DEL1','EX3','PNG',1000,1000,'EV3','Held source/version or key mismatch',1),
     ('R4','AS3','V1','AP3','DEL1','Required','WEBP',500,500,'AS3','V1','DEL1','EX4','WEBP',500,499,'EV4','Dimension mismatch',1),
     ('R5','AS4','V1','AP4','DEL1','Required','JPEG',100,100,'AS4','V1','DEL1','EX5','PNG',100,100,'EV5','Format mismatch',1),
     ('R6','AS5','V1','AP5','DEL1','Required','JPEG',100,100,'AS5','V1','DEL1','EX6','JPEG',100,100,'EV6','Held duplicate rendition key',1),
     ('R7','AS5','V1','AP5','DEL1','Required','JPEG',100,100,'AS5','V1','DEL1','EX7','JPEG',100,100,'EV7','Held duplicate rendition key',0),
     ('R8','AS6','V1','AP6','EXTRA','Unexpected','PNG',None,None,'AS6','V1','EXTRA','EX8','PNG',200,200,'EV8','Unexpected export',''),
     ('R9','AS7','V1','AP7','DEL1','Required','TIFF',1200,900,'AS7','V1','DEL1','EX9','TIFF',1200,900,'EV9',good,1),
     ('R10','AS8','V1','AP8','DEL1','Required','JPEG',100,100,'AS8','V1','DEL1','EX10','JPEG',100,100,'EV10','Held reused export ID',1),
     ('R11','AS9','V1','AP9','DEL1','Required','JPEG',100,100,'AS9','V1','DEL1','EX10','JPEG',100,100,'EV11','Held reused export ID',1),
     ('','AS10','V1','AP10','DEL1','Required','JPEG',100,100,'','','','','',None,None,'','Held missing record ID',1)]
    def expr(r):
      A,B,C,Dd,E,F,G,H,I,J,K,L,M,N,O,P,Q=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOPQ']
      dup=group_count([('B',crit(B)),('C',crit(C)),('E',crit(E))])
      same=group_count([('B',crit(B)),('C',crit(C)),('D',crit(Dd))])
      n=group_count([('B',crit(B)),('C',crit(C))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,Dd,E),'Held incomplete approved inventory'),(n+'<>'+same,'Held conflicting approval record'),(dup+'>1','Held duplicate rendition key'),(neg(valid_choice(F,['Required','Unexpected'])),'Held inventory role'),(exact(F,q('Unexpected')),'Unexpected export'),(anyx(neg(valid_choice(G,groups)),neg(valid_num(H,'1','1000000',True)),neg(valid_num(I,'1','1000000',True))),'Held invalid target dimensions/format'),(f'COUNTA(J{r}:Q{r})=0','Missing export'),(missing(J,K,L,M,N,O,P,Q),'Held incomplete observed metadata'),(countid('M',M)+'>1','Held reused export ID'),(countid('Q',Q)+'>1','Held reused export evidence'),(anyx(neg(exact(B,J)),neg(exact(C,K)),neg(exact(E,L))),'Held source/version or key mismatch'),(neg(exact(G,N)),'Format mismatch'),(anyx(neg(valid_num(O,'1','1000000',True)),neg(valid_num(P,'1','1000000',True))),'Held invalid observed dimensions'),(anyx(H+'<>'+O,I+'<>'+P),'Dimension mismatch')],good)
    def mark(r):
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$C$6:C{r},{crit(f"C{r}")},$E$6:E{r},{crit(f"E{r}")},$F$6:F{r},"Required")'
      return f'IF(OR(F{r}<>"Required",{missing(f"B{r}",f"C{r}",f"E{r}")}),"",IF({z}=1,1,0))'
    n=f'SUM({rng("S")})';ok=f'COUNTIFS({rng("F")},"Required",{rng("R")},"{good}",{rng("S")},1)'
    k=[metric('Distinct required rendition keys','='+n,10,'i'),metric('Matched required keys','='+ok,2,'i'),metric('Not matched required keys','='+n+'-'+ok,8,'i'),metric('Recorded required export coverage',f'=IF({n}=0,"",{ok}/{n})',.2,'p'),metric('Unexpected export rows','='+row_count('R','Unexpected export'),1,'i')]
    def gs(r,j):
      den=f'SUMIF({rng("G")},B{r},{rng("S")})';num=f'COUNTIFS({rng("G")},B{r},{rng("R")},"{good}",{rng("S")},1)'
      return f'=IF({den}=0,"",{num}/{den})'
    def gv(g,j):
      denom=sum(x[18] for x in rows if x[6]==g and isinstance(x[18],int));num=sum(x[6]==g and x[5]=='Required' and x[17]==good and x[18]==1 for x in rows);return num/denom if denom else ''
    return make('Photo Selected Export Variant Reconcile','photo-selected-export-variant-reconcile','Compare delivered rendition record metadata against explicit approved asset version, required export key, format and exact dimensions.', ['Review row ID','Approved asset alias','Approved source version','Approval evidence alias','Rendition key','Inventory role','Expected format','Expected width px','Expected height px','Observed source asset alias','Observed source version','Observed rendition key','Export ID alias','Observed format','Observed width px','Observed height px','Verification evidence alias','Review outcome','Unique required variant marker'],rows,{17:(review_guard(expr,'Q'),cached(17)),18:(checked_guard(mark,'R'),cached(18))},{5:options(['Required','Unexpected']),6:options(groups),7:integer(1000000),8:integer(1000000),13:options(groups),14:integer(1000000),15:integer(1000000)},{7:'i',8:'i',14:'i',15:'i',18:'i'},k,groups,['Required export coverage'],gs,gv,['One row per approved asset/version/rendition key. Required metadata includes exact pixel width/height, declared format and approval alias. Record missing exports as blank observed fields, unexpected exports with inventory role Unexpected, all observed records explicitly referenced. No tolerance is assumed.','Distinct valid required keys form denominator; duplicate keys count once held. Extra records are separate; unknown required inventory must be corrected before relying on coverage. Expected format groups are only metadata labels. No actual file inspection, visual quality, resizing, transmission, copyright or approval claim.'],chart_title='Recorded Required Export Coverage (blank = no required keys)',chart_pct=True)
def cues():
    groups=['Track A','Track B','Track C','Track D'];good='No overlap recorded'
    # duplicate and invalid rows held, valid comparisons within version only
    rows=[
      ('R1','Track A','V1','C1',10000,0,5000,'E1','Interval valid',5000,2,'Overlap recorded'),
      ('R2','Track A','V1','C2',10000,1000,2000,'E2','Interval valid',1000,1,'Overlap recorded'),
      ('R3','Track A','V1','C3',10000,3000,4000,'E3','Interval valid',1000,1,'Overlap recorded'),
      ('R4','Track A','V1','C4',10000,5000,6000,'E4','Interval valid',1000,0,good),
      ('R5','Track A','V2','C1',10000,0,5000,'E5','Interval valid',5000,0,good),
      ('R6','Track B','V1','C1',10000,0,1000,'E6','Interval valid',1000,0,'Held track incomplete'),
      ('R7','Track B','V1','C2',10000,2000,2000,'E7','Held invalid interval','','','Held invalid interval'),
      ('R8','Track C','V1','C1',10000,9000,10001,'E8','Held out of bounds','','','Held out of bounds'),
      ('R9','Track C','V1','C2',10000,0,None,'E9','Held invalid interval','','','Held invalid interval'),
      ('R10','Track C','V1','C3',10000,1,2,'E10','Held duplicate cue key','','','Held duplicate cue key'),
      ('R11','Track C','V1','C3',10000,3,4,'E11','Held duplicate cue key','','','Held duplicate cue key'),
      ('R12','Track D','V1','C1',10000,1000,2000,'E12','Held inconsistent media max','','','Held inconsistent media max'),
      ('R13','Track D','V1','C2',9000,3000,4000,'E13','Held inconsistent media max','','','Held inconsistent media max'),
      ('','Track D','V1','C3',9000,5000,6000,'E14','Held missing record ID','','','Held missing record ID')]
    def base(r):
      A,B,C,Dd,E,F,G,H=[f'{c}{r}' for c in 'ABCDEFGH']
      dup=group_count([('B',crit(B)),('C',crit(C)),('D',crit(Dd))]);group=group_count([('B',crit(B)),('C',crit(C))]);same=group_count([('B',crit(B)),('C',crit(C)),('E',E)])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,Dd,H),'Held missing cue evidence'),(dup+'>1','Held duplicate cue key'),(neg(valid_num(E,'1','1000000000',True)),'Held invalid media max'),(group+'<>'+same,'Held inconsistent media max'),(anyx(neg(valid_num(F,'0','1000000000',True)),neg(valid_num(G,'0','1000000000',True)),F+'>='+G),'Held invalid interval'),(G+'>'+E,'Held out of bounds'),(countid('H',H)+'>1','Held reused cue evidence')],'Interval valid')
    def pairs(r):
      B,C,F,G=[f'{c}{r}' for c in 'BCFG']
      return group_count([('B',crit(B)),('C',crit(C)),('I',q('Interval valid')),('F','"<"&'+G),('G','">"&'+F)])+'-1'
    def status(r):
      B,C=[f'{c}{r}' for c in 'BC']
      withheld=group_count([('B',crit(B)),('C',crit(C)),('I',q('Held*'))])
      return f'IF(I{r}<>"Interval valid",I{r},IF(K{r}>0,"Overlap recorded",IF({withheld}>0,"Held track incomplete","{good}")))'
    k=[metric('Cue rows reviewed','='+all_assessed('L'),14,'i'),metric('Comparable valid interval rows','='+row_count('I','Interval valid'),6,'i'),metric('Rows with known overlaps','='+row_count('L','Overlap recorded'),3,'i'),metric('No overlap recorded rows','='+row_count('L',good),2,'i'),metric('Held or incomplete rows','='+row_count('L','Held*'),9,'i'),metric('Distinct known overlap pairs',f'=SUM({rng("K")})/2',2,'i')]
    gs,gv=grouped(rows,1,11,groups,[good,'Overlap recorded','Held*'],'B','L')
    return make('Subtitle Cue Interval Conflict Audit','subtitle-cue-interval-conflict-audit','Detect all overlapping supplied cue intervals on one track/version using integer milliseconds and half-open intervals. Nested and nonadjacent overlaps counted.', ['Row ID alias','Track alias','Track version','Cue ID alias','Declared media max ms','Cue start ms','Cue end ms','Cue evidence alias','Interval validation','Duration ms','Known overlapping neighbors','Review outcome'],rows,{8:(review_guard(base,'H'),cached(8)),9:(guard(lambda r:f'IF(I{r}="Interval valid",G{r}-F{r},"")'),cached(9)),10:(guard(lambda r:f'IF(I{r}="Interval valid",{pairs(r)},"")'),cached(10)),11:(checked_guard(status,'I'),cached(11))},{1:options(groups),4:integer(1000000000),5:integer(1000000000),6:integer(1000000000)},{4:'i',5:'i',6:'i',9:'i',10:'i'},k,groups,['No overlap rows','Known overlap rows','Held rows'],gs,gv,['Enter only timing metadata: one unique cue alias per declared track/version, same integer positive media duration for all its rows. Intervals are [start,end) milliseconds; end strictly greater than start and at/below media max. Exact adjacency is valid. All pairs checked irrespective of row ordering, including nested and nonadjacent intervals.','Overlap counts only valid same-track/version rows. A valid interval with zero known overlaps in a group that has held inputs is itself Held track incomplete, not falsely cleared. Known overlaps remain flagged even if group incomplete. Distinct known pairs = total neighbor counts / 2. No subtitle text, audio/video, sync claim, editing or timing recommendation; intentional overlap may be permitted by particular workflows.'],chart_title='Known Cue Timing Review Outcomes by Track')
def mapping():
    groups=['Track A','Track B','Track C','Track D'];good='Mapping matched'
    # one row per required/optional source or orphan target. Explicit source and observed mapping versions, target existence checked by entered target inventory ID.
    rows=[
      ('R1','Track A','S1','V1','Required','INV1','T1','V2','INV-T1','S1','V1','T1','V2','M1',good,1),
      ('R2','Track A','S2','V1','Required','INV2','','','','','','','','','Missing mapping',1),
      ('R3','Track A','S3','V1','Required','INV3','T3','V2','INV-T3','S3','V0','T3','V2','M3','Held wrong mapping version or key',1),
      ('R4','Track B','S1','V1','Required','INV4','T1','V2','INV-T4','S1','V1','T1','V2','M4','Held target cue reused',1),
      ('R5','Track B','S2','V1','Required','INV5','T1','V2','INV-T4','S2','V1','T1','V2','M5','Held target cue reused',1),
      ('R6','Track C','S1','V1','Required','INV6','T1','V2','INV-T6','S1','V1','T1','V2','M6','Held duplicate source cue',1),
      ('R7','Track C','S1','V1','Required','INV6','T2','V2','INV-T7','S1','V1','T2','V2','M7','Held duplicate source cue',0),
      ('R8','Track C','','','Orphan target','','T3','V2','INV-T8','','','','','','Orphan target cue',''),
      ('R9','Track D','S1','V2','Optional','INV9','T1','V3','INV-T9','S1','V2','T1','V3','M9',good,''),
      ('R10','Track D','S2','V2','Required','INV10','T2','V3','INV-T10','S2','V2','T2','V3','M10',good,1),
      ('R11','Track D','S3','V2','Required','INV11','T3','V3','INV-T11','S3','V2','T3','V3','','Held missing human mapping evidence',1),
      ('','Track D','S4','V2','Required','INV12','','','','','','','','','Held missing record ID',1)]
    def expr(r):
      A,B,C,Dd,E,F,G,H,I,J,K,L,M,N=[f'{c}{r}' for c in 'ABCDEFGHIJKLMN']
      srcdup=group_count([('B',crit(B)),('C',crit(C)),('D',crit(Dd))]);tgdup=group_count([('B',crit(B)),('G',crit(G)),('H',crit(H))])
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,E),'Held missing inventory group'),(neg(valid_choice(E,['Required','Optional','Orphan target'])),'Held inventory role'),(allx(exact(E,q('Orphan target')),anyx(missing(G,H,I),f'COUNTA(C{r}:D{r})>0',neg(blank(F)),f'COUNTA(J{r}:N{r})>0')),'Held invalid orphan target inventory'),(allx(exact(E,q('Orphan target')),tgdup+'>1'),'Held target cue reused'),(exact(E,q('Orphan target')),'Orphan target cue'),(missing(C,Dd,F),'Held incomplete source inventory'),(srcdup+'>1','Held duplicate source cue'),(f'COUNTA(G{r}:N{r})=0','Missing mapping'),(missing(G,H,I,J,K,L,M,N),'Held missing human mapping evidence'),(tgdup+'>1','Held target cue reused'),(countid('N',N)+'>1','Held duplicate mapping evidence'),(anyx(neg(exact(C,J)),neg(exact(Dd,K)),neg(exact(G,L)),neg(exact(H,M))),'Held wrong mapping version or key')],good)
    def mark(r):
      z=f'COUNTIFS($B$6:B{r},{crit(f"B{r}")},$C$6:C{r},{crit(f"C{r}")},$D$6:D{r},{crit(f"D{r}")},$E$6:E{r},"Required")'
      return f'IF(OR(E{r}<>"Required",{missing(f"B{r}",f"C{r}",f"D{r}")}),"",IF({z}=1,1,0))'
    n=f'SUM({rng("P")})';ok=f'COUNTIFS({rng("E")},"Required",{rng("O")},"{good}",{rng("P")},1)'
    k=[metric('Distinct required source cue keys','='+n,9,'i'),metric('Matched required source keys','='+ok,2,'i'),metric('Required keys not matched','='+n+'-'+ok,7,'i'),metric('Recorded required mapping coverage',f'=IF({n}=0,"",{ok}/{n})',2/9,'p'),metric('Orphan target cue rows','='+row_count('O','Orphan target cue'),1,'i')]
    def gs(r,j):
      den=f'SUMIF({rng("B")},B{r},{rng("P")})';num=f'COUNTIFS({rng("B")},B{r},{rng("O")},"{good}",{rng("E")},"Required",{rng("P")},1)'
      return f'=IF({den}=0,"",{num}/{den})'
    def gv(g,j):
      den=sum(x[15] for x in rows if x[1]==g and isinstance(x[15],int));num=sum(x[1]==g and x[4]=='Required' and x[14]==good and x[15]==1 for x in rows);return num/den if den else ''
    return make('Subtitle Localization Cue Mapping Coverage','subtitle-localization-cue-mapping-coverage','Review supplied source/target cue inventories and explicit same-version human mapping record. Strict one-to-one scope only.', ['Review row ID','Track pairing alias','Source cue alias','Source version','Inventory role','Source inventory evidence','Target cue alias','Target version','Target inventory evidence','Mapped source cue alias','Mapped source version','Mapped target cue alias','Mapped target version','Human mapping evidence alias','Review outcome','Unique required source marker'],rows,{14:(review_guard(expr,'N'),cached(14)),15:(checked_guard(mark,'O'),cached(15))},{1:options(groups),4:options(['Required','Optional','Orphan target'])},{15:'i'},k,groups,['Required source mapping coverage'],gs,gv,['One row per source inventory cue (required/optional) with explicitly recorded mapped target metadata and independent target inventory evidence; list each unpaired target as separate Orphan target row (no source or mapping fields). Enter all source and target cues from independently reviewed inventories. Repeated target key, repeated source key, incorrect version or missing evidence holds. Strict 1:1; split/merge require separate manual reconciliation, never force alignment.','Coverage denominator uses distinct valid required source keys; optional and orphan excluded. Duplicate keys count once held; no required keys yields blank. Omitted cues cannot be detected. Mapping only metadata, not translation, semantic accuracy, subtitle text, audio, timing or broadcast compliance.'],chart_title='Recorded Required Source Cue Coverage by Track',chart_pct=True)
def density():
    groups=['in','mm'];good='Density threshold met'
    # effective pixel dimensions, already rotated/cropped appropriately by user.
    rows=[
      ('R1','AS1','V1','V1',1200,600,4,2,'in',300,300,'EV1',300,300,300,good),
      ('R2','AS2','V1','V1',1000,500,4,2,'in',300,300,'EV2',250,250,250,'Below threshold'),
      ('R3','AS3','V2','V2',1200,600,101.6,50.8,'mm',300,300,'EV3',300,300,300,good),
      ('R4','AS4','V1','V1',1200,300,4,2,'in',250,200,'EV4',300,150,150,'Below threshold'),
      ('R5','AS5','V1','V1',1000,500,0,2,'in',300,300,'EV5','','','','Held invalid placed size'),
      ('R6','AS6','V1','V0',1000,500,4,2,'in',300,300,'EV6','','','','Held version mismatch'),
      ('R7','AS7','V1','V1',None,500,4,2,'in',300,300,'EV7','','','','Held invalid pixel size'),
      ('R8','AS8','V1','V1',1000,500,4,2,'cm',300,300,'EV8','','','','Held unsupported placed unit'),
      ('R9','AS9','V1','V1',1000,500,4,2,'in',0,300,'EV9','','','','Held invalid threshold'),
      ('R10','AS10','V1','V1',1000,500,4,2,'in',300,300,'EV10','','','','Held duplicate placement ID'),
      ('r10','AS11','V1','V1',1000,500,4,2,'in',300,300,'EV11','','','','Held duplicate placement ID')]
    def expr(r):
      A,B,C,Dd,E,F,G,H,I,J,K,L=[f'{c}{r}' for c in 'ABCDEFGHIJKL']
      # directional arithmetic guarded by previous ladder conditions.
      xx=f'ROUND(E{r}*IF(I{r}="mm",25.4,1)/G{r},6)';yy=f'ROUND(F{r}*IF(I{r}="mm",25.4,1)/H{r},6)'
      return ladder([(countid('A',A)+'>1','Held duplicate placement ID'),(missing(B,C,Dd,L),'Held missing measurement evidence'),(neg(exact(C,Dd)),'Held version mismatch'),(neg(valid_choice(I,groups)),'Held unsupported placed unit'),(anyx(neg(valid_num(E,'1','1000000',True)),neg(valid_num(F,'1','1000000',True))),'Held invalid pixel size'),(anyx(neg(valid_num(G,'0.000001','100000')),neg(valid_num(H,'0.000001','100000'))),'Held invalid placed size'),(anyx(neg(valid_num(J,'0.000001','100000')),neg(valid_num(K,'0.000001','100000'))),'Held invalid threshold'),(countid('L',L)+'>1','Held duplicate measurement evidence'),(anyx(xx+'<ROUND('+J+',6)',yy+'<ROUND('+K+',6)'),'Below threshold')],good)
    k=[metric('Placement rows reviewed','='+all_assessed('P'),11,'i'),metric('Comparable placement rows',f'={row_count("P",good)}+{row_count("P","Below threshold")}',4,'i'),metric('Both directional thresholds met','='+row_count('P',good),2,'i'),metric('Below threshold rows','='+row_count('P','Below threshold'),2,'i'),metric('Held placement rows','='+row_count('P','Held*'),7,'i')]
    def gs(r,j):
      n=f'COUNTIFS({rng("I")},B{r},{rng("P")},"{good}")+COUNTIFS({rng("I")},B{r},{rng("P")},"Below threshold")'
      col=['M','N'][j];v=f'SUMIFS({rng(col)},{rng("I")},B{r},{rng("P")},"{good}")+SUMIFS({rng(col)},{rng("I")},B{r},{rng("P")},"Below threshold")'
      return f'=IF(({n})=0,"",({v})/({n}))'
    def gv(g,j):
      rs=[x for x in rows if x[8]==g and x[15] in (good,'Below threshold')];return sum(x[12+j] for x in rs)/len(rs) if rs else ''
    return make('Print Raster Effective Density Check','print-raster-effective-density-check','Calculate directional PPI from explicitly supplied effective pixel dimensions and corresponding placed physical dimensions. Compare with user-supplied directional minimums.', ['Placement ID alias','Asset alias','Required revision','Observed revision','Effective pixel width','Effective pixel height','Placed physical width','Placed physical height','Placed size unit','Minimum horizontal PPI','Minimum vertical PPI','Measurement evidence alias','Horizontal effective PPI','Vertical effective PPI','Lower directional PPI','Review outcome'],rows,{12:(guard(lambda r:f'IF(OR(P{r}="{good}",P{r}="Below threshold"),ROUND(E{r}*IF(I{r}="mm",25.4,1)/G{r},6),"")'),cached(12)),13:(guard(lambda r:f'IF(OR(P{r}="{good}",P{r}="Below threshold"),ROUND(F{r}*IF(I{r}="mm",25.4,1)/H{r},6),"")'),cached(13)),14:(guard(lambda r:f'IF(ISNUMBER(M{r}),MIN(M{r},N{r}),"")'),cached(14)),15:(review_guard(expr,'L'),cached(15))},{4:integer(1000000),5:integer(1000000),6:positive(100000),7:positive(100000),8:options(groups),9:positive(100000),10:positive(100000)},{4:'i',5:'i',6:'n',7:'n',9:'n',10:'n',12:'n',13:'n',14:'n'},k,groups,['Mean horizontal PPI','Mean vertical PPI'],gs,gv,['Enter already-effective pixel bounds and corresponding actual placed physical bounds after any intended crop/rotation (no inferred transform). Same width/height unit in or mm; mm converted exactly at 25.4 mm/in. Positive pixel counts and placed size, supplied positive directional thresholds. Directional calculations rounded to six decimal places, thresholds compared at same precision.','A threshold match only means the entered measurements meet entered criteria, not inferred print quality or readiness. Chart reconstructs mean normalized PPI by submitted unit within comparable rows; blank if no eligible group. Compare individual rows to their own directional thresholds, not a presumed common standard. No actual file inspection, DPI metadata proof, resizing/upscaling, color check or certification.'],chart_title='Mean Effective PPI by Submitted Size Unit')
def bleed():
    groups=['mm','in'];good='Trim and bleed matched'
    # signed x/y coordinates y increases down; requirements + explicit tolerance (dimension only), observed boxes same unit/version.
    def rr(id,page,rv,ov,u,v,rw,rh,tol,l,r,t,b,tx1,ty1,tx2,ty2,bx1,by1,bx2,by2,ref,tw='',th='',al='',ar='',at='',ab='',dl='',dr='',dt='',db='',out=''):
      return (id,page,rv,ov,u,v,rw,rh,tol,l,r,t,b,tx1,ty1,tx2,ty2,bx1,by1,bx2,by2,ref,tw,th,al,ar,at,ab,dl,dr,dt,db,out)
    rows=[
      rr('R1','P1','V1','V1','mm','mm',100,200,0,3,3,3,3,0,0,100,200,-3,-3,103,203,'EV1',100,200,3,3,3,3,0,0,0,0,good),
      rr('R2','P2','V1','V1','mm','mm',100,200,0,3,4,2,5,0,0,100,200,-2,-3,103,204,'EV2',100,200,2,3,3,4,1,1,0,1,'Bleed deficit'),
      rr('R3','P3','V1','V1','in','in',4,6,.01,.125,.125,.125,.125,1,-1,5.005,5,.875,-1.125,5.130,5.125,'EV3',4.005,6,.125,.125,.125,.125,0,0,0,0,good),
      rr('R4','P4','V1','V1','mm','mm',100,200,0,3,3,3,3,0,0,99,200,-3,-3,102,203,'EV4',99,200,3,3,3,3,0,0,0,0,'Trim mismatch'),
      rr('R5','P5','V1','V1','mm','mm',100,200,0,3,3,3,3,0,0,100,200,1,-3,103,203,'EV5',out='Held bleed containment'),
      rr('R6','P6','V1','V1','mm','mm',100,200,0,3,3,3,3,100,0,0,200,-3,-3,103,203,'EV6',out='Held reversed bounds'),
      rr('R7','P7','V1','V0','mm','mm',100,200,0,3,3,3,3,0,0,100,200,-3,-3,103,203,'EV7',out='Held version mismatch'),
      rr('R8','P8','V1','V1','in','mm',4,6,0,.125,.125,.125,.125,0,0,100,200,-3,-3,103,203,'EV8',out='Held unit mismatch'),
      rr('R9','P9','V1','V1','mm','mm',100,200,0,3,3,3,3,0,0,100,200,-3,-3,103,203,'EV9',out='Held duplicate page'),
      rr('R10','P9','V1','V1','mm','mm',100,200,0,3,3,3,3,0,0,100,200,-3,-3,103,203,'EV10',out='Held duplicate page'),
      rr('R11','P10','V1','V1','mm','mm',100,200,0,3,3,3,3,0,0,100,200,None,-3,103,203,'EV11',out='Held missing/invalid bounds')]
    compatible=[good,'Trim mismatch','Bleed deficit','Trim mismatch and bleed deficit']
    def expr(r):
      A,B,C,Dd,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOPQRSTUV']
      dup=group_count([('B',crit(B)),('C',crit(C))])
      coord=[N,O,P,Q,R,S,T,U]
      # comparisons round six decimals; dimension tolerance independent of bleed.
      tw=f'ROUND({P}-{N},6)';th=f'ROUND({Q}-{O},6)'
      trim_bad=anyx('ROUND(ABS('+tw+'-'+G+'),6)>ROUND('+I+',6)','ROUND(ABS('+th+'-'+H+'),6)>ROUND('+I+',6)')
      bleed_bad=anyx(f'ROUND({N}-{R},6)<ROUND({J},6)',f'ROUND({T}-{P},6)<ROUND({K},6)',f'ROUND({O}-{S},6)<ROUND({L},6)',f'ROUND({U}-{Q},6)<ROUND({M},6)')
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,Dd,V),'Held missing page evidence'),(dup+'>1','Held duplicate page'),(neg(exact(C,Dd)),'Held version mismatch'),(anyx(neg(valid_choice(E,groups)),neg(valid_choice(F,groups)),neg(exact(E,F))),'Held unit mismatch'),(anyx(neg(valid_num(G,'0.000001','100000')),neg(valid_num(H,'0.000001','100000')),neg(valid_num(I,'0','100000')),*[neg(valid_num(x,'0','100000')) for x in (J,K,L,M)]),'Held invalid requirements'),(anyx(*[neg(valid_num(x,'-1000000','1000000')) for x in coord]),'Held missing/invalid bounds'),(anyx(N+'>='+P,O+'>='+Q,R+'>='+T,S+'>='+U),'Held reversed bounds'),(anyx(R+'>'+N,S+'>'+O,T+'<'+P,U+'<'+Q),'Held bleed containment'),(countid('V',V)+'>1','Held duplicate box evidence'),(allx(trim_bad,bleed_bad),'Trim mismatch and bleed deficit'),(trim_bad,'Trim mismatch'),(bleed_bad,'Bleed deficit')],good)
    # W:X measured trim, Y:AB actual margins, AC:AF deficits, AG status
    valid=lambda r:f'OR('+','.join(f'AG{r}="{x}"' for x in compatible)+')'
    calc={}
    for idx,form in enumerate(['P{r}-N{r}','Q{r}-O{r}','N{r}-R{r}','T{r}-P{r}','O{r}-S{r}','U{r}-Q{r}','MAX(0,J{r}-Y{r})','MAX(0,K{r}-Z{r})','MAX(0,L{r}-AA{r})','MAX(0,M{r}-AB{r})'],22):
      calc[idx]=(guard(lambda r,form=form:f'IF({valid(r)},ROUND({form.format(r=r)},6),"")'),cached(idx))
    calc[32]=(review_guard(expr,'V'),cached(32))
    k=[metric('Page rows reviewed','='+all_assessed('AG'),11,'i'),metric('Comparable page rows',f'=COUNT({rng("W")})',4,'i'),metric('Both trim & bleed matched','='+row_count('AG',good),2,'i'),metric('Trim and/or bleed exception rows',f'=COUNT({rng("W")})-{row_count("AG",good)}',2,'i'),metric('Held page rows','='+row_count('AG','Held*'),7,'i')]
    sides=['Left','Right','Top','Bottom']
    # Chart counts deficit pages by side separately, never sums units.
    def gs(r,j):
      cols=['AC','AD','AE','AF'];idx=r-12; col=cols[idx]
      # COUNTIFS valid values > 0 avoids blank rows; comparable cohort denominator absent yields blank
      denom=f'COUNT({rng(col)})';n=f'COUNTIF({rng(col)},">0")'
      return f'=IF({denom}=0,"",{n})'
    def gv(g,j):
      col=28+sides.index(g);rs=[x for x in rows if x[32] in compatible]
      return sum(x[col]>0 for x in rs) if rs else ''
    return make('Print Page Trim Bleed Margin Reconcile','print-page-trim-bleed-margin-reconcile','Reconcile observed signed-coordinate trim/bleed boxes against explicit user-supplied trim dimensions, directional minimum bleed and dimension tolerance.', ['Review row ID','Page alias','Required revision','Observed revision','Requirement unit','Observed coordinate unit','Required trim width','Required trim height','Trim dimension tolerance','Min left bleed','Min right bleed','Min top bleed','Min bottom bleed','Trim left x','Trim top y','Trim right x','Trim bottom y','Bleed left x','Bleed top y','Bleed right x','Bleed bottom y','Box measurement evidence alias','Observed trim width','Observed trim height','Actual left bleed','Actual right bleed','Actual top bleed','Actual bottom bleed','Left deficit','Right deficit','Top deficit','Bottom deficit','Review outcome'],rows,calc,{4:options(groups),5:options(groups),6:positive(100000),7:positive(100000),8:positive(100000),9:positive(100000),10:positive(100000),11:positive(100000),12:positive(100000),**{i:{'validate':'decimal','criteria':'between','minimum':-1000000,'maximum':1000000} for i in range(13,21)}},{**{i:'a' for i in range(6,21)},**{i:'n' for i in range(22,32)}},k,sides,['Comparable pages with deficit'],gs,gv,['Enter user/provider-supplied finished trim width/height, trim dimension tolerance and independent minimum left/right/top/bottom bleed. Coordinates share a declared origin, x increases right, y increases down; signed values permitted. Ordered positive trim/bleed boxes, containment required; no implicit conversion (mm or in must match), exact version. No common origin or tolerance inferred.','Actual margins = differences in corresponding signed bounds; deficits = max(0, required-actual). Compare dimensions/tolerance and margins to six decimal precision. Trim tolerance applies only to dimensions, not bleed. Held wrong-side/reversed/missing/duplicate/version boxes not compared. Chart counts comparable page rows with deficit by direction, not physical units added across pages. Blank chart if no comparable page, true zero allowed. No art/file inspection, transformations, export changes, compliance, color, fonts or print-ready claim.'],chart_title='Comparable Pages with Recorded Bleed Deficit by Side')
if __name__=='__main__':
    refs=['https://www.etsy.com/search?q=product+photo+shot+list','https://www.etsy.com/search?q=photo+export+checklist','https://www.n8n.io/workflows/','https://www.n8n.io/workflows/','https://www.creativebloq.com/how-to/prepare-a-file-for-print','https://www.creativebloq.com/how-to/prepare-a-file-for-print']
    results=[]
    for fn,ref in zip((shots,exports,cues,mapping,density,bleed),refs):
      entry=fn();entry.update(workflow_family=entry['slug'],demand_reference=ref,dedup_note='Matching workflows in other formats are format variants, not additional unique families.')
      results.append(entry)
    (OUT/'manifest.json').write_text(json.dumps(results,indent=2)+'\n')
