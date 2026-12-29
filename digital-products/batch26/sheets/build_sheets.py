#!/usr/bin/env python3
"""Six original fictional archive and genealogy records evidence records spreadsheet templates by Peedeefff; requires XlsxWriter."""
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
        if len(headers)>70 and j>=len(headers)-50:continue
        if types.get(j)=='p':
            tracker.conditional_format(START-1,j,END-1,j,{'type':'data_bar','bar_color':'#29B5AA'})
        elif types.get(j,'t')=='t':
            for word in ('Comparable words','Resolved match','Accepted recorded','Assignment matched','Reveal matched','Score recorded'):
                tracker.conditional_format(START-1,j,END-1,j,{'type':'text','criteria':'containing','value':word,'format':good,'stop_if_true':True})
            for word in ('Held','Missing','Mismatch','Overlap','Orphan','Below threshold','Deficit','Unexpected'):
                tracker.conditional_format(START-1,j,END-1,j,{'type':'text','criteria':'containing','value':word,'format':attention})
    dash=wb.add_worksheet('Dashboard');dash.hide_gridlines(2);dash.set_tab_color('#F3AC58')
    dash.set_column('A:A',4);dash.set_column('B:B',42);dash.set_column('C:E',19);dash.set_column('F:L',13);dash.set_row(1,44)
    dash.merge_range('B2:L2',title+'  |  Dashboard',title_style)
    if asof:
        dash.write('B3','Cutoff local date' if slug=='library-physical-copy-loan-interval-audit' else 'Cutoff (UTC)',hint);dash.write_datetime('C3',asof if isinstance(asof,datetime) else datetime.combine(asof,datetime.min.time()),styles['ts' if isinstance(asof,datetime) else 'd','input']);dash.set_column('C:C',23)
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

from xlsxwriter.utility import xl_col_to_name as col
def keys(r,seq):return [(c,crit(f'{c}{r}')) for c in seq]
def marker(r,seq,role):
    d=chr(36);z=','.join(f'{d}{c}{d}6:{c}{r},{crit(f"{c}{r}")}' for c in seq)
    return f'IF(OR({role}{r}<>"Required",{missing(*(f"{c}{r}" for c in seq))}),"",IF(COUNTIFS({z},{d}{role}{d}6:{role}{r},"Required")=1,1,0))'
def simple(slug,title,fields,rows,seq,role,check,states,groups,valid,types,instructions,extra=None):
    i=len(fields);st=col(i);mk=col(i+1);last=col(i-1);success=states[0]
    def expr(r):return ladder([(countid('A',f'A{r}')+'>1','Held duplicate record ID'),(missing(*(f'{c}{r}' for c in seq)),'Held missing key'),(neg(valid_choice(f'{role}{r}',['Required','Optional'])),'Held unclassified role'),(group_count(keys(r,seq))+'>1','Held duplicate logical key')]+check(r),success)
    n=f'SUM({rng(mk)})';cs=[f'COUNTIFS({rng(mk)},1,{rng(st)},{q(x)})' for x in states]
    k=[metric('Known distinct required keys','='+n,sum(row[i+1] or 0 for row in rows),'i')]+[metric(x+' required keys','='+c,sum(row[i+1]==1 and row[i]==x for row in rows),'i') for x,c in zip(states,cs)]
    k += [metric('Other required held keys','='+n+'-'+'-'.join(cs),sum(row[i+1]==1 and row[i] not in states for row in rows),'i'),metric('Held input rows','='+held_count(st),sum(row[i].startswith('Held') for row in rows),'i')]
    def gs(r,j):
        vals=[f'COUNTIFS({rng("B")},B{r},{rng(mk)},1,{rng(st)},{q(x)})' for x in states]
        return '='+ (vals[j] if j<len(vals) else f'COUNTIFS({rng("B")},B{r},{rng(mk)},1)-'+'-'.join(vals))
    def gv(g,j):return sum(row[1]==g and row[i+1]==1 and (row[i]==states[j] if j<len(states) else row[i] not in states) for row in rows)
    fs={i:(review_guard(expr,last),cached(i)),i+1:(checked_guard(lambda r:marker(r,seq,role),st),cached(i+1))}
    headers=fields+['Review state','Known required marker'];ty={**types,i+1:'i'}
    if extra:
        for name,fn,kind in extra:
            j=len(headers);headers.append(name);fs[j]=(checked_guard(fn,st),cached(j));ty[j]=kind
    return make(title,slug,title+' — fictional evidence records only.',headers,rows,fs,valid,ty,k,groups,states+['Other held keys'],gs,gv,instructions,chart_title='Known required keys by recorded outcome')



def intervals(search):
    slug='genealogy-search-window-union-coverage' if search else 'archive-accession-range-disposition-coverage'
    title='Genealogy Search Window Union Coverage' if search else 'Archive Accession Range Disposition Coverage'
    lo,hi=(1800,2100) if search else (1,50)
    stypes=['FOUND','NO_RESULT','INACCESSIBLE'] if search else ['Issued','Reserved','Voided']
    groups=['Group A','Group B','Group C','Group D','Group E','Group F']
    # Explicit common observed scope applies to all three independently supplied interval records.
    h=['Record ID','Question alias' if search else 'Register alias','Collection alias' if search else 'Register revision','Query variant' if search else 'Range alias','Requirement','Required start','Required end','Inventory ref','Observed primary','Observed secondary','Observed variant/range','Interval count','Log affirmation']
    for i in range(1,4):h += [f'Interval {i} ID',f'Interval {i} start',f'Interval {i} end',f'Interval {i} outcome',f'Interval {i} evidence']
    h += ['Scope gate','Interval 1 review','Interval 2 review','Interval 3 review','Known required marker','Covered numbers','Gap / inaccessible-only','Overlap / no-attempt','Final review']+[f'Ordinal offset {i}' for i in range(50)]
    def build(i,g,events,scope='Scope valid',m=1,rev='V1',end=5,mode='Complete',role='Required',full=True,review='Held range'):
        start=1800 if search else 1;last=start+end-1
        s='Collection A' if search else 'V1';data=[]
        for eid,a,b,state,gate in events:data += [eid,start+a-1,start+b-1,state,'EV'+eid]
        data+=['']*(15-len(data))
        gates=[ev[-1] for ev in events]+['']*(3-len(events))
        vals=[];num=[0,0,0]
        for n in range(start,last+1):
            valid=[ev[3] for ev in events if ev[-1]=='Interval valid' and start+ev[1]-1<=n<=start+ev[2]-1]
            if scope!='Scope valid':vals.append('');continue
            if search:
                state='Searched' if any(x in stypes[:2] for x in valid) else ('Inaccessible only' if 'INACCESSIBLE' in valid else 'No valid attempt')
                num[['Searched','Inaccessible only','No valid attempt'].index(state)]+=1
            else:
                state='Overlap' if len(valid)>1 else ('Gap' if not valid else valid[0])
                num[2 if state=='Overlap' else 1 if state=='Gap' else 0]+=1
            vals.append(str(n)+': '+state)
        vals+=['']*(50-len(vals))
        final=('Complete recorded coverage' if num[1]+num[2]==0 and all(g=='Interval valid' for g in gates[:len(events)]) else 'Held range') if scope=='Scope valid' else scope
        return(i,g,s,'Range A',role,start,last,'INV'+g,g,rev if not search else (s if rev=='V1' else rev),'Range A',len(events),mode,*data,scope,*([*gates] if scope=='Scope valid' else ['']*3),m,*((num) if scope=='Scope valid' else ['']*3),final,*vals)
    ev=lambda i,a,b,state,gate='Interval valid':(i,a,b,state,gate)
    if search:
        rows=[build('R1','Group A',[ev('A1',1,3,'FOUND'),ev('A2',3,4,'NO_RESULT'),ev('A3',5,5,'INACCESSIBLE')]),build('R2','Group B',[ev('B1',1,3,'FOUND'),ev('B2',3,5,'NO_RESULT')]),build('R3','Group C',[ev('C1',1,2,'NO_RESULT'),ev('C2',4,5,'NO_RESULT')]),build('R4','Group D',[ev('D1',1,2,'FOUND'),ev('D2',3,6,'FOUND','Held invalid interval')]),build('','Group E',[ev('E1',1,5,'FOUND')],scope='Held missing record ID'),build('R6','Group F',[ev('F1',1,2,'FOUND','Held repeated interval evidence'),ev('F1',3,5,'FOUND','Held repeated interval evidence')])]
    else:
        rows=[build('R1','Group A',[ev('A1',1,3,'Issued'),ev('A2',3,5,'Voided')]),build('R2','Group B',[ev('B1',1,2,'Issued'),ev('B2',4,5,'Reserved')]),build('R3','Group C',[ev('C1',1,2,'Reserved'),ev('C2',3,5,'Voided')]),build('R4','Group D',[ev('D1',1,2,'Issued'),ev('D2',3,6,'Issued','Held invalid interval')]),build('','Group E',[ev('E1',1,5,'Issued')],scope='Held missing record ID'),build('R6','Group F',[ev('F1',1,2,'Issued','Held repeated interval evidence'),ev('F1',3,5,'Reserved','Held repeated interval evidence')])]
    slots=[('N','O','P','Q','R','AD'),('S','T','U','V','W','AE'),('X','Y','Z','AA','AB','AF')]
    def gate(r):
        A,B,C,D,E,F,G,H,I,J,K,L,M=[f'{c}{r}' for c in 'ABCDEFGHIJKLM']
        return ladder([(countid('A',A)+'>1','Held duplicate record ID'),(missing(B,C,D,H),'Held missing required scope'),(neg(valid_choice(E,['Required','Optional'])),'Held unclassified role'),(group_count(keys(r,'BCD'))+'>1','Held duplicate range key'),(anyx(neg(valid_num(F,str(lo),str(hi),True)),neg(valid_num(G,str(lo),str(hi),True)),F+'>'+G,f'{G}-{F}>49'),'Held invalid required window'),(anyx(neg(exact(B,I)),neg(exact(C,J)),neg(exact(D,K))),'Held observed scope mismatch'),(neg(nonnegative(L,'3')),'Held invalid interval count'),(anyx(allx(L+'=0',neg(exact(M,q('Complete no intervals')))),allx(L+'>0',neg(exact(M,q('Complete'))))),'Held incomplete log'),(anyx(*(allx(L+f'<{j+1}',f'COUNTA({slot[0]}{r}:{slot[4]}{r})>0') for j,slot in enumerate(slots))),'Held unexpected interval fields')],'Scope valid')
    def slot_gate(r,k):
        a,b,c,d,e,_=[f'{x}{r}' for x in slots[k]]
        expr=ladder([(missing(a,e),'Held missing interval evidence'),(anyx(neg(valid_num(b,str(lo),str(hi),True)),neg(valid_num(c,str(lo),str(hi),True)),b+f'<F{r}',c+f'>G{r}',b+'>'+c,neg(valid_choice(d,stypes))),'Held invalid interval'),(anyx(refs_unique(a,[x[0] for x in slots])+'>1',refs_unique(e,[x[4] for x in slots])+'>1'),'Held repeated interval evidence')],'Interval valid')
        return f'IF(OR(AC{r}<>"Scope valid",L{r}<{k+1}),"",{expr})'
    def item(r,k):
        n=f'F{r}+{k}'
        covers=[allx(f'{s}{r}="Interval valid"',f'{b}{r}<={n}',f'{c}{r}>={n}') for a,b,c,d,e,s in slots]
        def count(pred):return '+'.join('IF('+allx(x,pred(d))+',1,0)' for x,(_,_,_,d,_,_) in zip(covers,slots))
        if search:
            con=count(lambda d:anyx(f'{d}{r}="FOUND"',f'{d}{r}="NO_RESULT"'));ina=count(lambda d:f'{d}{r}="INACCESSIBLE"')
            status=f'IF({con}>0,"Searched",IF({ina}>0,"Inaccessible only","No valid attempt"))'
        else:
            con='+'.join('IF('+x+',1,0)' for x in covers);state='&'.join(f'IF({x},{d}{r},"")' for x,(_,_,_,d,_,_) in zip(covers,slots))
            status=f'IF({con}>1,"Overlap",IF({con}=0,"Gap",{state}))'
        return f'IF(OR(AC{r}<>"Scope valid",{n}>G{r}),"",TEXT({n},"0")&": "&{status})'
    a,b=col(37),col(86)
    def counts(r,j):
        rr=f'{a}{r}:{b}{r}'
        if search:
            c=[f'COUNTIF({rr},"*: Searched")',f'COUNTIF({rr},"*: Inaccessible only")',f'COUNTIF({rr},"*: No valid attempt")'][j]
        else:
            c=['+'.join(f'COUNTIF({rr},"*: {t}")' for t in stypes),f'COUNTIF({rr},"*: Gap")',f'COUNTIF({rr},"*: Overlap")'][j]
        return f'IF(AC{r}="Scope valid",{c},"")'
    def final(r):return f'IF(AC{r}<>"Scope valid",AC{r},IF(AND(AI{r}=0,AJ{r}=0,COUNTIF(AD{r}:AF{r},"Interval valid")=L{r}),"Complete recorded coverage","Held range"))'
    # indexes: 28 AC, 29..31 AD:AF, 32 AG, 33 AH,34 AI,35 AJ,36 AK,37..86 AL:CI
    fs={28:(review_guard(gate,'AB'),cached(28))}
    for i in range(3):fs[29+i]=(checked_guard(lambda r,k=i:slot_gate(r,k),'AC'),cached(29+i))
    fs[32]=(checked_guard(lambda r:marker(r,'BCD','E'),'AC'),cached(32))
    for i in range(3):fs[33+i]=(checked_guard(lambda r,j=i:counts(r,j),'AC'),cached(33+i))
    fs[36]=(checked_guard(final,'AC'),cached(36))
    for i in range(50):fs[37+i]=(checked_guard(lambda r,k=i:item(r,k),'AC'),cached(37+i))
    labels=['Completed distinct years','Inaccessible-only years','No valid attempt years'] if search else ['Exactly covered numbers','Gap numbers','Overlap numbers']
    k=[metric('Known required range keys',f'=SUM({rng("AG")})',6,'i'),metric('Complete required ranges',f'=COUNTIFS({rng("AG")},1,{rng("AK")},"Complete recorded coverage")',1,'i'),metric('Held required range keys',f'=SUM({rng("AG")})-COUNTIFS({rng("AG")},1,{rng("AK")},"Complete recorded coverage")',5,'i')]+[metric(lbl,f'=SUMIFS({rng(c)},{rng("AG")},1)',sum(x[33+j] or 0 for x in rows),'i') for j,(lbl,c) in enumerate(zip(labels,['AH','AI','AJ']))]
    k.append(metric('Held input rows','='+held_count('AK'),5,'i'))
    def gs(r,j):return f'=IF(COUNTIFS({rng("B")},B{r},{rng("AC")},"Scope valid",{rng("AG")},1)=0,"",SUMIFS({rng(["AH","AI","AJ"][j])},{rng("B")},B{r},{rng("AG")},1))'
    def gv(g,j):return sum(x[33+j] or 0 for x in rows if x[1]==g) if any(x[1]==g and x[28]=='Scope valid' for x in rows) else ''
    dv={4:options(['Required','Optional']),5:integer(hi),6:integer(hi),11:integer(3),12:options(['Complete','Complete no intervals','Unknown'])}
    ty={5:'i',6:'i',11:'i',32:'i',33:'i',34:'i',35:'i'}
    for i in range(3):
        j=13+5*i;dv[j+1]=integer(hi);dv[j+2]=integer(hi);dv[j+3]=options(stypes);ty[j+1]='i';ty[j+2]='i'
    return make(title,slug,'Original interval union evidence; no external actions.',h,rows,fs,dv,ty,k,groups,labels,gs,gv,['One required range per exact declared group/secondary/variant key, explicitly bounded inclusive start/end and common observed scope. v1 maximum three distinct interval records, exact observed scope applies to each. Complete affirmation; zero intervals requires explicit Complete no intervals. Invalid individual intervals held/excluded; unknown scope produces blank counts.','50 calculated ordinal-offset columns display individual number/year and state, beyond range blank. '+('FOUND or NO_RESULT is completed search; inaccessible-only and no-valid-attempt are separate gaps, overlapping completed attempts count each year once.' if search else 'Exactly one valid interval covers each number; gap or overlap distinct; reserved and voided explicit valid dispositions.')+' Totals count supplied records, no actual archive/search actions or proof of identity/absence.'],chart_title='Number/year review counts by group')
def accession():return intervals(False)
def search_union():return intervals(True)

def multipart():
    f='Record ID|Accession alias|Version|Parent alias|Requirement|Required part count|Inventory evidence|Observed accession|Observed version|Observed parent|Observation count|Inventory affirmation|Ordinal 1|Part alias 1|Evidence 1|Ordinal 2|Part alias 2|Evidence 2|Ordinal 3|Part alias 3|Evidence 3|Parent gate|Observation 1 gate|Observation 2 gate|Observation 3 gate|Known required marker|Missing ordinals|Duplicate ordinals|Exactly one observation|Final parent review'.split('|')+[f'Parent ordinal {i}' for i in range(1,51)]
    slots=[('M','N','O','W'),('P','Q','R','X'),('S','T','U','Y')]
    def row(i,g,p,n,items,gate='Parent valid',mark=1,obs=None,affirm='Complete'):
        vals=[]
        for ord,part,ev,st in items:vals += [ord,part,ev]
        vals+=['']*(9-len(vals));gates=[x[-1] for x in items]+['']*(3-len(items))
        sts=[];missingc=dupc=exactc=0
        for ord in range(1,n+1):
            if gate!='Parent valid':sts.append('');continue
            raw=[x for x in items if x[0]==ord and x[-1]=='Observation valid']
            if len(raw)==0:state='Missing';missingc+=1
            elif len(raw)>1:state='Duplicate';dupc+=1
            else:state='One observation';exactc+=1
            sts.append(p+'/'+str(ord)+': '+state)
        sts+=['']*(50-len(sts))
        good=(missingc==dupc==0 and all(x[-1]=='Observation valid' for x in items))
        return(i,g,'V1',p,'Required',n,'INV'+g+p,g,'V1',obs if obs is not None else p,len(items),affirm,*vals,gate,*(gates if gate=='Parent valid' else ['']*3),mark,*( [missingc,dupc,exactc] if gate=='Parent valid' else ['']*3),('Complete parent' if good else 'Held parent') if gate=='Parent valid' else gate,*sts)
    t=lambda n,p,e,s='Observation valid':(n,p,e,s)
    rows=[row('R1','Accession A','Parent A',2,[t(1,'Part1','E1'),t(2,'Part2','E2')]),row('R2','Accession A','Parent B',2,[t(1,'Part3','E3'),t(1,'Part4','E4')]),row('R3','Accession B','Parent C',2,[t(1,'Part5','E5','Held repeated part/evidence'),t(2,'Part6','E6')]),row('R4','Accession B','Parent D',1,[t(1,'Part5','E7','Held repeated part/evidence')]),row('','Accession C','Parent E',1,[t(1,'Part7','E8')],gate='Held missing record ID'),row('R6','Accession C','Parent F',1,[t(1,'Part8','E9')],obs='Wrong',gate='Held observed parent mismatch'),row('R7','Accession D','Parent G',3,[t(1,'Part9','E10'),t(4,'Part10','E11','Held invalid ordinal')])]
    def gate(r):
        A,B,C,D,E,F,G,H,I,J,K,L=[f'{x}{r}' for x in 'ABCDEFGHIJKL']
        return ladder([(countid('A',A)+'>1','Held duplicate record ID'),(missing(B,C,D,G),'Held missing parent scope'),(neg(valid_choice(E,['Required','Optional'])),'Held unclassified role'),(group_count(keys(r,'BCD'))+'>1','Held duplicate parent key'),(anyx(neg(positiveint(F,'50')),neg(nonnegative(K,'3'))),'Held invalid expected count'),(anyx(neg(exact(B,H)),neg(exact(C,I)),neg(exact(D,J))),'Held observed parent mismatch'),(anyx(allx(K+'=0',neg(exact(L,q('Complete no parts')))),allx(K+'>0',neg(exact(L,q('Complete'))))),'Held incomplete inventory'),(anyx(*(allx(K+f'<{j+1}',f'COUNTA({a}{r}:{c}{r})>0') for j,(a,b,c,s) in enumerate(slots))),'Held unexpected part fields')],'Parent valid')
    def slot(r,k):
        a,b,c,s=[f'{x}{r}' for x in slots[k]]
        repeated='+'.join(group_count(keys(r,'BC')+[(x[1],crit(b))]) for x in slots)
        expr=ladder([(missing(b,c),'Held missing part/evidence'),(anyx(neg(positiveint(a,'50')),a+f'>F{r}'),'Held invalid ordinal'),(anyx(repeated+'>1',refs_unique(c,[x[2] for x in slots])+'>1'),'Held repeated part/evidence')],'Observation valid')
        return f'IF(OR(V{r}<>"Parent valid",K{r}<{k+1}),"",{expr})'
    def item(r,n):
        z='+'.join(f'IF(AND({s}{r}="Observation valid",{a}{r}={n}),1,0)' for a,b,c,s in slots)
        return f'IF(OR(V{r}<>"Parent valid",{n}>F{r}),"",D{r}&"/{n}: "&IF({z}=0,"Missing",IF({z}>1,"Duplicate","One observation")))'
    rr=lambda r:f'AE{r}:{col(79)}{r}' # 30+49=79
    fs={21:(review_guard(gate,'U'),cached(21))}
    for i in range(3):fs[22+i]=(checked_guard(lambda r,k=i:slot(r,k),'V'),cached(22+i))
    fs[25]=(checked_guard(lambda r:marker(r,'BCD','E'),'V'),cached(25))
    for j,s in enumerate(['Missing','Duplicate','One observation']):fs[26+j]=(checked_guard(lambda r,s=s:f'IF(V{r}="Parent valid",COUNTIF({rr(r)},"*: {s}"),"")','V'),cached(26+j))
    fs[29]=(checked_guard(lambda r:f'IF(V{r}<>"Parent valid",V{r},IF(AND(AA{r}=0,AB{r}=0,COUNTIF(W{r}:Y{r},"Observation valid")=K{r}),"Complete parent","Held parent"))','V'),cached(29))
    for i in range(50):fs[30+i]=(checked_guard(lambda r,n=i+1:item(r,n),'V'),cached(30+i))
    groups=['Accession A','Accession B','Accession C','Accession D']
    k=[metric('Known distinct required parents',f'=SUM({rng("Z")})',7,'i'),metric('Complete required parents',f'=COUNTIFS({rng("Z")},1,{rng("AD")},"Complete parent")',1,'i'),metric('Held required parents',f'=SUM({rng("Z")})-COUNTIFS({rng("Z")},1,{rng("AD")},"Complete parent")',6,'i')]+[metric(lbl,f'=SUMIFS({rng(c)},{rng("Z")},1)',sum(x[26+j] or 0 for x in rows),'i') for j,(lbl,c) in enumerate(zip(['Missing ordinal count','Duplicate ordinal count','Unique ordinal count'],['AA','AB','AC']))]
    k += [metric('Held input rows','='+held_count('AD'),6,'i')]
    def gs(r,j):return f'=IF(COUNTIFS({rng("B")},B{r},{rng("V")},"Parent valid",{rng("Z")},1)=0,"",SUMIFS({rng(["AA","AB","AC"][j])},{rng("B")},B{r},{rng("Z")},1))'
    def gv(g,j):return sum(x[26+j] or 0 for x in rows if x[1]==g) if any(x[1]==g and x[21]=='Parent valid' for x in rows) else ''
    return make('Archive Multipart Parent Ordinal Coverage','archive-multipart-parent-ordinal-coverage','Explicit required parent/ordinal coverage and independent part evidence.',f,rows,fs,{4:options(['Required','Optional']),5:integer(50),10:integer(3),11:options(['Complete','Complete no parts','Unknown']),12:integer(50),15:integer(50),18:integer(50)},{5:'i',10:'i',12:'i',15:'i',18:'i',25:'i',26:'i',27:'i',28:'i'},k,groups,['Missing','Duplicate','Exactly one'],gs,gv,['One row per accession/version/parent; count 1–50, observed common exact scope; at most three explicit independent part records for v1. Unique physical part alias across parents within accession/version and unique evidence. Explicit complete observation count.','50 ordinal columns show canonical parent/ordinal statuses for each required ordinal. Invalid part rows excluded; duplicates among valid observations and gaps separate. No archive handling, actual records, title or ownership claims.'],chart_title='Required ordinal review by accession')
def crosswalk():
    f='Record ID|Collection alias|Stable folder alias|Old version|New version|Requirement|Old series|Old box|Old slot|New series|New box|New slot|Inventory evidence|Observed collection|Observed folder|Observed new version|Observed new series|Observed new box|Observed new slot|State|Move old version|Move old series|Move old box|Move old slot|Move new version|Move new series|Move new box|Move new slot|Move evidence|Current observation evidence'.split('|')
    def row(i,g,p,a,b,st,m=1,oldbox=1,newbox=1,oldslot=1,newslot=2,moveold=None,moverev='V1',obsrev='V2',state='Moved',role='Required'):
        move=(moverev,'Series A',oldbox if moveold is None else moveold,oldslot,'V2','Series A',newbox,newslot,'MOVE'+p) if state=='Moved' else ('',)*9
        return(i,g,p,'V1','V2',role,'Series A',oldbox,oldslot,'Series A',newbox,newslot,'I'+p,g,p,obsrev,'Series A',newbox,newslot,state,*move,'EV'+p,st,m)
    rows=[row('R1','Collection A','F1',1,2,'Moved evidenced'),row('R2','Collection A','F2',1,1,'Unchanged evidenced',oldslot=1,newslot=1,state='Unchanged'),row('R3','Collection B','F3',1,2,'Held wrong prior move link',moveold=2),row('R4','Collection B','F4',1,2,'Held wrong prior move link',moverev='V0',newslot=3),row('','Collection B','F5',1,4,'Held missing record ID',newslot=4),row('R6','Collection C','F6',1,2,'Held duplicate destination slot'),row('R7','Collection C','F7',1,2,'Held duplicate destination slot'),row('R8','Collection C','F8',1,2,'Moved evidenced',newbox=2),row('R9','Collection D','F9',1,2,'Held observed location mismatch',obsrev='V0'),row('R10','Collection D','F10',1,2,'Held move state mismatch',state='Unchanged',newslot=3)]
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W,X,Y,Z,AA,AB,AC,AD=[f'{x}{r}' for x in ['B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z','AA','AB','AC','AD']]
        same=allx(exact(G,J),H+'='+K,I+'='+L)
        return [(missing(D,E,G,J,M),'Held missing declared location'),(anyx(exact(D,E),*(neg(positiveint(c,'50')) for c in [H,I,K,L])),'Held invalid declared location'),(group_count(keys(r,'BEJKL'))+'>1','Held duplicate destination slot'),(missing(N,O,P,Q,R,S,AD),'Held missing current observation'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,E,J],[N,O,P,Q])),neg(positiveint(R,'50')),neg(positiveint(S,'50')),K+'<>'+R,L+'<>'+S),'Held observed location mismatch'),(countid('AD',AD)+'>1','Held duplicate observation evidence'),(neg(valid_choice(T,['Moved','Unchanged'])),'Held unknown move state'),(anyx(allx(same,neg(exact(T,q('Unchanged')))),allx(neg(same),neg(exact(T,q('Moved'))))),'Held move state mismatch'),(allx(same,f'COUNTA(U{r}:AC{r})>0'),'Held fabricated unchanged move'),(same,'Unchanged evidenced'),(missing(U,V,W,X,Y,Z,AA,AB,AC),'Held missing move evidence'),(anyx(*(neg(positiveint(c,'50')) for c in [W,X,AA,AB])),'Held invalid move ordinal'),(anyx(*(neg(exact(a,b)) for a,b in zip([D,G],[U,V])),H+'<>'+W,I+'<>'+X),'Held wrong prior move link'),(anyx(*(neg(exact(a,b)) for a,b in zip([E,J],[Y,Z])),K+'<>'+AA,L+'<>'+AB),'Held wrong destination move link'),(countid('AC',AC)+'>1','Held repeated move evidence')]
    return simple('archive-finding-aid-folder-version-crosswalk','Archive Finding Aid Folder Version Crosswalk',f,rows,'BCE','F',ck,['Moved evidenced','Unchanged evidenced'],['Collection A','Collection B','Collection C','Collection D'],{5:options(['Required','Optional']),7:integer(50),8:integer(50),10:integer(50),11:integer(50),17:integer(50),18:integer(50),19:options(['Moved','Unchanged','Unknown']),22:integer(50),23:integer(50),26:integer(50),27:integer(50)},{7:'i',8:'i',10:'i',11:'i',17:'i',18:'i',22:'i',23:'i',26:'i',27:'i'},['One stable folder per collection/new version. Explicit distinct old/new versions and old/new series/box/slot, positive integer box and slot 1–50. Independently observed exact final folder/location/version and evidence. Distinct destination slot in collection/new version; separate move link exactly matches both old and new locations, evidence required for moved.','Unchanged explicitly recorded, no move fields; different box/version reuse allowed. No actual movements, access, handling, renumbering or title claims.'])

def lineage():
    f='Record ID|Question alias|Root alias|Required root minimum|Root locator|Root inventory evidence|Requirement|Observed question|Observed root|Citation count|Log affirmation|Citation 1 ID|Citation 1 kind|Citation 1 locator|Citation 1 lineage evidence|Citation 2 ID|Citation 2 kind|Citation 2 locator|Citation 2 lineage evidence|Citation 3 ID|Citation 3 kind|Citation 3 locator|Citation 3 lineage evidence|Root input gate|Citation 1 gate|Citation 2 gate|Citation 3 gate|Known root marker|Valid citation count|Documented root marker|Root review|Question valid citation count|Question documented roots|Question minimum|Question threshold review'.split('|')
    slots=[('L','M','N','O','Y'),('P','Q','R','S','Z'),('T','U','V','W','AA')]
    def row(i,g,root,minn,loc,cits,gate='Root valid',mark=1,obs=None,agg=('', '', '', ''),affirm='Complete'):
        vals=[]
        for a,b,c,d,s in cits:vals += [a,b,c,d]
        vals+=['']*(12-len(vals));gs=[x[-1] for x in cits]+['']*(3-len(cits));n=sum(x[-1]=='Citation valid' for x in cits)
        return(i,g,root,minn,loc,'INV'+root,'Required',g,obs if obs is not None else root,len(cits),affirm,*vals,gate,*(gs if gate=='Root valid' else ['']*3),mark,n if gate=='Root valid' else '',int(n>0) if gate=='Root valid' else '',('Root documented' if n>0 and n==len(cits) else 'Held citation review') if gate=='Root valid' else gate,*agg)
    c=lambda a,b,l,e,s='Citation valid':(a,b,l,e,s)
    rows=[row('R1','Question A','Root1',2,'Loc1',[c('C1','DERIVATIVE','Copy1','LIN1'),c('C2','DERIVATIVE','Copy2','LIN2')],agg=(2,1,2,'Below documented minimum')),row('R2','Question B','Root2',2,'Loc2',[c('C3','ROOT','Loc2','')],agg=(2,2,2,'Minimum documented')),row('R3','Question B','Root3',2,'Loc3',[c('C4','DERIVATIVE','Copy3','LIN4')]),row('R4','Question C','Root4',2,'Loc4',[c('C5','ROOT','Wrong','', 'Held root locator mismatch')],agg=(0,0,2,'Held input or citation review')),row('R5','Question C','Root5',2,'Loc5',[c('C6','DERIVATIVE','Copy5','','Held missing lineage evidence')]),row('','Question D','Root6',1,'Loc6',[c('C7','ROOT','Loc6','')],gate='Held missing record ID',agg=(0,0,1,'Held input or citation review')),row('R7','Question E','Root7',1,'Loc7',[c('DUP','ROOT','Loc7','','Held repeated citation ID')],agg=(0,0,1,'Held input or citation review')),row('R8','Question E','Root8',1,'Loc8',[c('DUP','ROOT','Loc8','','Held repeated citation ID')]),row('R9','Question F','Root9',1,'Loc9',[],agg=(0,0,1,'Below documented minimum'),affirm='Complete no citations')]
    # Explicit zero-citation root record is comparable but undocumented, not held.
    rows[-1]=rows[-1][:30]+('Root not documented',)+rows[-1][31:]
    def gate(r):
        A,B,C,D,E,F,G,H,I,J,K=[f'{x}{r}' for x in 'ABCDEFGHIJK']
        return ladder([(countid('A',A)+'>1','Held duplicate record ID'),(missing(B,C,E,F),'Held missing root inventory'),(neg(valid_choice(G,['Required','Optional'])),'Held unclassified role'),(group_count(keys(r,'BC'))+'>1','Held duplicate root key'),(anyx(neg(positiveint(D,'50')),neg(nonnegative(J,'3'))),'Held invalid declared count'),(anyx(neg(exact(B,H)),neg(exact(C,I))),'Held observed scope mismatch'),(anyx(allx(J+'=0',neg(exact(K,q('Complete no citations')))),allx(J+'>0',neg(exact(K,q('Complete'))))),'Held incomplete citation log'),(anyx(*(allx(J+f'<{j+1}',f'COUNTA({a}{r}:{d}{r})>0') for j,(a,b,c,d,s) in enumerate(slots))),'Held unexpected citation fields')],'Root valid')
    def slot(r,k):
        a,b,c,d,s=[f'{x}{r}' for x in slots[k]]
        expr=ladder([(missing(a,c),'Held missing citation identity'),(neg(valid_choice(b,['ROOT','DERIVATIVE'])),'Held unknown citation kind'),(refs_unique(a,[x[0] for x in slots])+'>1','Held repeated citation ID'),(allx(exact(b,q('ROOT')),neg(exact(c,f'E{r}'))),'Held root locator mismatch'),(allx(exact(b,q('DERIVATIVE')),blank(d)),'Held missing lineage evidence'),(allx(exact(b,q('ROOT')),neg(blank(d))),'Held unexpected root lineage field')],'Citation valid')
        return f'IF(OR(X{r}<>"Root valid",J{r}<{k+1}),"",{expr})'
    def first(r):
        d=chr(36);return f'AND(G{r}="Required",AB{r}=1,COUNTIFS({d}B{d}6:B{r},{crit(f"B{r}")},{d}G{d}6:G{r},"Required")=1)'
    def agg(r,c):return f'IF({first(r)},SUMIFS({rng(c)},{rng("B")},{crit(f"B{r}")},{rng("G")},"Required"),"")'
    def finalgroup(r):
        k=keys(r,'B');n=group_count(k+[('G',q('Required'))]);same=group_count(k+[('G',q('Required')),('D',crit(f'D{r}'))])
        held=group_count(k+[('G',q('Required')),('AE',q('Held*'))]);unknown=group_count(k)+'-'+group_count(k+[('G',q('Required'))])+'-'+group_count(k+[('G',q('Optional'))])
        return f'IF({first(r)},IF(OR(NOT({positiveint(f"D{r}","50")}),{same}<>{n},{held}>0,({unknown})>0),"Held input or citation review",IF(AG{r}>=AH{r},"Minimum documented","Below documented minimum")),"")'
    fs={23:(review_guard(gate,'W'),cached(23))}
    for j in range(3):fs[24+j]=(checked_guard(lambda r,k=j:slot(r,k),'X'),cached(24+j))
    fs[27]=(checked_guard(lambda r:marker(r,'BC','G'),'X'),cached(27))
    fs[28]=(checked_guard(lambda r:f'IF(X{r}="Root valid",COUNTIF(Y{r}:AA{r},"Citation valid"),"")','X'),cached(28))
    fs[29]=(checked_guard(lambda r:f'IF(ISNUMBER(AC{r}),IF(AC{r}>0,1,0),"")','X'),cached(29))
    fs[30]=(checked_guard(lambda r:f'IF(X{r}<>"Root valid",X{r},IF(AC{r}<>J{r},"Held citation review",IF(AC{r}=0,"Root not documented","Root documented")))','X'),cached(30))
    fs[31]=(checked_guard(lambda r:agg(r,'AC'),'X'),cached(31));fs[32]=(checked_guard(lambda r:agg(r,'AD'),'X'),cached(32))
    fs[33]=(checked_guard(lambda r:f'IF(AND({first(r)},{positiveint(f"D{r}","50")}),D{r},"")','X'),cached(33))
    fs[34]=(checked_guard(finalgroup,'X'),cached(34))
    groups=['Question A','Question B','Question C','Question D','Question E','Question F']
    k=[metric('Known distinct required root keys',f'=SUM({rng("AB")})',9,'i'),metric('Valid required citations',f'=SUMIFS({rng("AC")},{rng("AB")},1)',4,'i'),metric('Distinct documented required roots',f'=SUMIFS({rng("AD")},{rng("AB")},1)',3,'i'),metric('Questions meeting documented minimum','='+row_count('AI','Minimum documented'),1,'i'),metric('Questions below documented minimum','='+row_count('AI','Below documented minimum'),2,'i'),metric('Questions held','='+row_count('AI','Held input or citation review'),3,'i'),metric('Held root rows','='+held_count('AE'),5,'i')]
    def gs(r,j):return f'=SUMIFS({rng(["AF","AG"][j])},{rng("B")},B{r})'
    def gv(g,j):return sum(x[31+j] or 0 for x in rows if x[1]==g)
    dv={3:integer(50),6:options(['Required','Optional']),9:integer(3),10:options(['Complete','Complete no citations','Unknown']),12:options(['ROOT','DERIVATIVE']),16:options(['ROOT','DERIVATIVE']),20:options(['ROOT','DERIVATIVE'])}
    ty={3:'i',9:'i',27:'i',28:'i',29:'i',31:'i',32:'i',33:'i'}
    return make('Genealogy Source Root Lineage Audit','genealogy-source-root-lineage-audit','Count distinct user-declared documented root aliases, not citations.',f,rows,fs,dv,ty,k,groups,['Valid citations','Distinct documented roots'],gs,gv,['One root-inventory row per question/root alias with declared question minimum 1–50 repeated on required rows. At most three explicit citation records with exact common observed question/root, citation ID, kind, locator and separate lineage evidence when derivative. ROOT requires exact root locator, no lineage field. Explicit complete log; no citations needs affirmative no-citations.','Each documented root counts once regardless of citations. Question totals on first known required row; invalid scope/citations held even if minimum reached. A documented root is user-supplied evidence, not verified independence or truth. No actual research, person, identity inference or document text.'],chart_title='Recorded citations vs distinct root aliases')
def assertion():
    f='Record ID|Question alias|Field alias|Assertion ID|Requirement|Value alias|Root alias|Source locator|Inventory evidence|Observed question|Observed field|Observed assertion|Observed value|Observed root|Observed locator|Review state|Final review evidence|Review observation evidence'.split('|')
    def row(i,g,p,v,o,st,m=1,loc=None,ev=None,role='Required',varmark=1,count='',reviewed='',conf=''):
        src='LOC'+p
        return(i,g,'Field A',p,role,v,'Root'+p,src,'I'+p,g,'Field A',p,v,'Root'+p,loc if loc is not None else src,o,ev if ev is not None else ('FINAL'+p if o=='Reviewed' else ''),'OBS'+p,st,m,varmark,count,reviewed,conf)
    rows=[row('R1','Question A','A1','Value A','Reviewed','Reviewed recorded',count=2,reviewed=3,conf='Conflict remains'),row('R2','Question A','A2','Value A','Reviewed','Reviewed recorded',varmark=0),row('R3','Question A','A3','Value B','Reviewed','Reviewed recorded'),row('R4','Question B','A4','Value A','Open','Open recorded',count=1,reviewed=0,conf='One recorded variant'),row('','Question B','A5','Value A','Reviewed','Held missing record ID',varmark=0),row('R6','Question C','A6','Value A','Reviewed','Held observed source/value mismatch',loc='Wrong',count=2,reviewed=0,conf='Conflict remains'),row('R7','Question C','A7','Value B','Unknown','Held unknown review'),row('R8','Question D','A8','Value A','Reviewed','Held duplicate logical key',count=1,reviewed=0,conf='One recorded variant'),row('R9','Question D','A8','Value A','Reviewed','Held duplicate logical key',0,varmark=0),row('R10','Question D','A9','Value C','Reviewed','Reviewed recorded','',role='Optional',varmark='')]
    def ck(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R=[f'{x}{r}' for x in 'BCDEFGHIJKLMNOPQR']
        return [(missing(F,G,H,I),'Held missing assertion inventory'),(neg(valid_choice(P,['Reviewed','Open'])),'Held unknown review'),(missing(J,K,L,M,N,O,R),'Held missing review observation'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,D,F,G,H],[J,K,L,M,N,O]))),'Held observed source/value mismatch'),(countid('R',R)+'>1','Held repeated review observation'),(allx(exact(P,q('Open')),neg(blank(Q))),'Held contradictory open evidence'),(exact(P,q('Open')),'Open recorded'),(blank(Q),'Held missing final review evidence'),(countid('Q',Q)+'>1','Held repeated final review evidence')]
    def vm(r):
        d=chr(36);z='COUNTIFS('+','.join(f'{d}{c}{d}6:{c}{r},{crit(f"{c}{r}")}' for c in 'BCF')+f',{d}E{d}6:E{r},"Required")'
        return f'IF(OR(E{r}<>"Required",{missing(*(f"{c}{r}" for c in "BCF"))}),"",IF({z}=1,1,0))'
    def first(r):
        d=chr(36);z='COUNTIFS('+','.join(f'{d}{c}{d}6:{c}{r},{crit(f"{c}{r}")}' for c in 'BC')+f',{d}E{d}6:E{r},"Required")'
        return f'AND(E{r}="Required",T{r}=1,{z}=1)'
    def count(r):return f'IF({first(r)},SUMIFS({rng("U")},{rng("B")},{crit(f"B{r}")},{rng("C")},{crit(f"C{r}")}),"")'
    def reviewed(r):return f'IF({first(r)},{group_count(keys(r,"BC")+[("T","1"),("S",q("Reviewed recorded"))])},"")'
    def conflict(r):return f'IF(ISNUMBER(V{r}),IF(V{r}>1,"Conflict remains",IF(V{r}=1,"One recorded variant","No known variant")),"")'
    return simple('genealogy-assertion-variant-review-evidence','Genealogy Assertion Variant Review Evidence',f,rows,'BCD','E',ck,['Reviewed recorded','Open recorded'],['Question A','Question B','Question C','Question D'],{4:options(['Required','Optional']),15:options(['Reviewed','Open','Unknown'])},{},['One explicit expected assertion ID per question/field, user-described value alias/root/locator and inventory evidence. Independent review repeats exact ID/value/root/locator with observation reference; Reviewed requires distinct final evidence, Open explicitly no final evidence. Required distinct denominator retained on missing admin.','Value marker counts each supplied distinct required value alias once per question/field, even when review held; a declared conflict remains even when every review completed. No truth, identity or evidentiary recommendation; unknown/unlinked inventory not invented.'],[('Known distinct value marker',vm,'i'),('Group recorded variant count',count,'i'),('Group reviewed required count',reviewed,'i'),('Group conflict state',conflict,'t')])
FUNCS=[accession,multipart,crosswalk,lineage,search_union,assertion]
REFS=['https://curatorbook.app/catalogue/','https://museum.wa.gov.au/research/development-service/object-data-sheet/','https://uidaholib.github.io/spec-docs/content/processing/spreadsheet.html','https://familytree.you/blog/genealogy-research-log-template','https://payhip.com/b/tVANe','https://www.newyorkfamilyhistory.org/blog/essential-methods-research-logs']
_original_make=make
EXPECT={}
def make(*args,**kwargs):
    title,slug,desc,headers,rows,formulas,validation,types,metrics,groups,series,gs,gv,instructions=args[:14]
    EXPECT[slug]={'metrics':[x[2] for x in metrics],'rows':{col(j):[row[j] for row in rows] for j in formulas},'groups':groups,'series':[[gv(g,j) for g in groups] for j in range(len(series))]}
    return _original_make(*args,**kwargs)
if __name__=='__main__':
    entries=[]
    for fn,ref in zip(FUNCS,REFS):
        e=fn();e['workflow_family']=e['slug'];e['demand_reference']=ref;e['dedup_note']='Other formats of this workflow are not separate independent workflow families.';entries.append(e)
    (OUT/'manifest.json').write_text(json.dumps(entries,indent=2)+'\n')
    (OUT/'expected.json').write_text(json.dumps(EXPECT,indent=2)+'\n')
