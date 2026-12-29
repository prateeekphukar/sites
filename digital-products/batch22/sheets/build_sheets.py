#!/usr/bin/env python3
"""Six original decorative print, pottery and backup evidence records spreadsheet templates by Peedeefff; requires XlsxWriter."""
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
            for word in ('Matched','Accepted recorded','Collected recorded','Succeeded recorded','Retrieved match','Usage balance matched'):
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
def coverage(slug,title,desc,fields,rows,logical,role,obschecks,states,groups,gcol,validation,types,instructions,success,extra_metrics=None,extra_formulas=None):
    # expected key fields, role, explicit expected evidence, observed fields as supplied.
    from xlsxwriter.utility import xl_col_to_name as col
    last=col(len(fields)-1);st=col(len(fields));mk=col(len(fields)+1)
    def expr(r):
        A=f'A{r}';key=[(c,crit(f'{c}{r}')) for c in logical]
        return ladder([(countid('A',A)+'>1','Held duplicate record ID'),(missing(*(f'{c}{r}' for c in logical)),'Held missing logical key'),(neg(valid_choice(f'{role}{r}',['Required','Optional'])),'Held unclassified role'),(group_count(key)+'>1','Held duplicate logical key')]+obschecks(r),success)
    def marker(r):
        k=[f'${c}$6:{c}{r},{crit(f"{c}{r}")}' for c in logical]
        return f'IF(OR({role}{r}<>"Required",{missing(*(f"{c}{r}" for c in logical))}),"",IF(COUNTIFS('+','.join(k+[f'${role}$6:{role}{r},"Required"'])+')=1,1,0))'
    n=f'SUM({rng(mk)})'; c=[f'COUNTIFS({rng(mk)},1,{rng(st)},{q(t)})' for t in states]
    k=[metric('Known distinct required keys','='+n,sum(x[len(fields)+1] or 0 for x in rows),'i')]
    for t,ct in zip(states,c):
        k.append(metric(t+' required keys','='+ct,sum(x[len(fields)+1]==1 and x[len(fields)]==t for x in rows),'i'))
    k += [metric('Held known required keys','='+n+'-'+ '-'.join(c),sum(x[len(fields)+1]==1 and x[len(fields)] not in states for x in rows),'i'),
          metric('Held input rows','='+held_count(st),sum(x[len(fields)].startswith('Held') for x in rows),'i')]
    def gs(r,j):
        den=f'COUNTIFS({rng(gcol)},B{r},{rng(mk)},1)'
        vals=[f'COUNTIFS({rng(gcol)},B{r},{rng(mk)},1,{rng(st)},{q(t)})' for t in states]
        return '='+ (vals[j] if j<len(vals) else den+'-'+ '-'.join(vals))
    gi=ord(gcol)-65
    def gv(g,j):
        return sum(x[gi]==g and x[len(fields)+1]==1 and (x[len(fields)]==states[j] if j<len(states) else x[len(fields)] not in states) for x in rows)
    return make(title,slug,desc,fields+['Review state','Known required marker'],rows,{len(fields):(review_guard(expr,last),cached(len(fields))),len(fields)+1:(checked_guard(marker,st),cached(len(fields)+1))},validation,{**types,len(fields)+1:'i'},k,groups,states+['Other held keys'],gs,gv,instructions,chart_title='Required logical keys by recorded outcome')
def pickup():
    fields=['Record ID','Batch alias','Revision','Piece alias','Expected coded owner','Requirement','Inventory ref','Observed batch','Observed revision','Observed piece','Observed coded owner','Recorded pickup','Observation UTC','Pickup evidence']
    d=T(2027,1,10,12)
    def row(i,b,p,owner,obs,st,mark=1,orv='V1',oowner=None,ref=None,dt=d,role='Required'):
        return(i,b,'V1',p,owner,role,'I'+p,b,orv,p,oowner or owner,obs,dt,ref if ref is not None else 'E'+p,st,mark)
    rows=[row('R1','Studio A','P1','Owner A','Collected','Collected recorded'),row('R2','Studio A','P2','Owner A','Waiting','Waiting recorded'),row('R3','Studio A','P3','Owner B','Missing','Missing recorded'),row('R4','Studio B','P4','Owner C','Collected','Held observed key mismatch',oowner='Owner D'),row('R5','Studio B','P5','Owner C','Collected','Held observed key mismatch',orv='V0'),row('','Studio B','P6','Owner C','Collected','Held missing record ID'),row('R7','Studio C','P7','Owner A','Unknown','Held unknown pickup'),row('R8','Studio C','P8','Owner B','Waiting','Held missing observation evidence',ref=''),row('R9','Studio C','P9','Owner B','Collected','Held duplicate logical key'),row('R10','Studio C','P9','Owner B','Collected','Held duplicate logical key',0),row('R11','Studio C','P10','Owner B','Collected','Collected recorded','',role='Optional')]
    def checks(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N=[f'{x}{r}' for x in 'BCDEFGHIJKLMN']
        return [(missing(E,G),'Held missing inventory facts'),(neg(valid_choice(L,['Collected','Waiting','Missing'])),'Held unknown pickup'),(missing(H,I,J,K,M,N),'Held missing observation evidence'),(anyx(neg(exact(B,H)),neg(exact(C,I)),neg(exact(D,J)),neg(exact(E,K))),'Held observed key mismatch'),(neg(tsvalid(M)),'Held invalid observation time'),(countid('N',N)+'>1','Held duplicate evidence'),(exact(L,q('Waiting')),'Waiting recorded'),(exact(L,q('Missing')),'Missing recorded')]
    return coverage('pottery-studio-piece-pickup-evidence','Pottery Studio Piece Pickup Evidence','Compare declared decorative studio piece and coded owner with independent pickup observation.',fields,rows,'BCD','F',checks,['Collected recorded','Waiting recorded','Missing recorded'],['Studio A','Studio B','Studio C'],'B',{5:options(['Required','Optional']),11:options(['Collected','Waiting','Missing','Unknown']),12:tsopt()},{12:'ts'},['Use one declared piece key per batch/revision, coded owner alias (not a person), inventory ref, and independent observed key, owner, explicit state, UTC timestamp and unique evidence. Waiting and explicitly missing are recorded states, not unknown.','Known required marker survives absent row ID. Optional not denominator. Duplicate pieces even different owner are held. This records supplied observations, not pickup, ownership or custody verification. No technical pottery advice.'],'Collected recorded')
def restore_sample():
    fields=['Record ID','Run alias','Run revision','Snapshot alias','Sample object','Requirement','Expected bytes','Expected label','Inventory ref','Observed run','Observed revision','Observed snapshot','Observed object','Outcome','Observed bytes','Observed label','Observation evidence']
    def row(i,g,p,n,m,st,mark=1,role='Required',out='Retrieved',rev='V1',olab='Tag A',ev=None):
        return(i,g,'V1','SN1',p,role,n,'Tag A','I'+p,g,rev,'SN1',p,out,m,olab,ev if ev is not None else 'E'+p,st,mark)
    rows=[row('R1','Run A','P1',100,100,'Retrieved match'),row('R2','Run A','P2',0,0,'Retrieved match'),row('R3','Run A','P3',100,90,'Mismatch recorded'),row('R4','Run A','P4',4,'','Not retrieved recorded',out='Not retrieved',olab=''),row('R5','Run B','P5',0,'','Held missing or invalid observed bytes'),row('R6','Run B','P6',8,8,'Held observed key mismatch',rev='V0'),row('','Run B','P7',8,8,'Held missing record ID'),row('R8','Run C','P8',8,8,'Held duplicate logical key'),row('R9','Run C','P8',8,8,'Held duplicate logical key',0),row('R10','Run C','P9',8,8,'Mismatch recorded',olab='Tag B'),row('R11','Run C','P10',8,8,'Retrieved match','',role='Optional')]
    def checks(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q=[f'{x}{r}' for x in 'BCDEFGHIJKLMNOPQ']
        return [(anyx(neg(nonnegative(G,'1000000000000')),missing(H,I)),'Held missing or invalid expected facts'),(neg(valid_choice(N,['Retrieved','Not retrieved'])),'Held unknown outcome'),(missing(J,K,L,M,Q),'Held missing observation evidence'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,D,E],[J,K,L,M]))),'Held observed key mismatch'),(countid('Q',Q)+'>1','Held duplicate evidence'),(allx(exact(N,q('Not retrieved')),anyx(neg(blank(O)),neg(blank(P)))),'Held contradictory not retrieved'),(exact(N,q('Not retrieved')),'Not retrieved recorded'),(neg(nonnegative(O,'1000000000000')),'Held missing or invalid observed bytes'),(blank(P),'Held missing observed label'),(anyx(G+'<>'+O,neg(exact(H,P))),'Mismatch recorded')]
    return coverage('backup-restore-sample-verification-coverage','Backup Restore Sample Verification Coverage','Compare declared expected bytes and synthetic label with supplied separate test outcome.',fields,rows,'BCDE','F',checks,['Retrieved match','Mismatch recorded','Not retrieved recorded'],['Run A','Run B','Run C'],'B',{5:options(['Required','Optional']),6:integer(1000000000000),13:options(['Retrieved','Not retrieved','Unknown']),14:integer(1000000000000)},{6:'i',14:'i'},['Use declared run/revision/snapshot/object key, expected nonnegative integer bytes, fictional label (not a real hash), inventory reference. Independently enter exact observed key and evidence. Retrieved requires explicit bytes and label; zero bytes valid. Not retrieved must leave both observation fields blank.','No files opened, no actual restore or security/recoverability claim. Unknown or duplicate held. Optional excluded from required denominator.'],'Retrieved match')
def print_batch():
    fields=['Record ID','Batch alias','Revision','Expected piece token','Requirement','Inventory evidence','Observed batch','Observed revision','Observed piece','Outcome','Outcome evidence','Declared attempted','Declared accepted','Declared rejected']
    # v1 groups use consistent independent totals on every expected piece row; no optional pieces.
    def row(i,g,p,o,st,mark=1,rev='V1',ev=None,counts=(2,1,1),role='Required'):
        return(i,g,'V1',p,role,'I'+p,g,rev,p,o,ev if ev is not None else 'E'+p,*counts,st,mark)
    rows=[row('R1','Batch A','P1','Accepted','Accepted recorded'),row('R2','Batch A','P2','Rejected','Rejected recorded'),row('R3','Batch A','P3','Not produced','Not produced recorded'),row('R4','Batch B','P1','Accepted','Held batch totals not reconciled',counts=(1,1,0),ev='B1'),row('','Batch B','P2','Not produced','Held missing record ID',counts=(1,1,0),ev='B2'),row('R6','Batch C','P1','Accepted','Held observed key mismatch',rev='V0',counts=(1,1,0),ev='C1'),row('R7','Batch C','P2','Rejected','Held duplicate logical key',counts=(1,1,0),ev='C2'),row('R8','Batch C','P2','Rejected','Held duplicate logical key',0,counts=(1,1,0),ev='C3'),row('R9','Batch D','P1','Accepted','Held batch totals not reconciled',counts=(2,2,0),ev='D1'),row('R10','Batch D','P2','Unknown','Held unknown outcome',counts=(2,2,0),ev='D2')]
    # independent row gate before complete batch comparison; avoid circular refs by using raw count and gate column O.
    st='P';mk='Q';good=['Accepted recorded','Rejected recorded','Not produced recorded'];groups=['Batch A','Batch B','Batch C','Batch D']
    gates=['Valid outcome','Valid outcome','Valid outcome','Valid outcome','Held missing record ID','Held observed key mismatch','Held duplicate logical key','Held duplicate logical key','Valid outcome','Held unknown outcome']
    rows=[x[:14]+(g,)+x[14:] for x,g in zip(rows,gates)]
    def key(r):return [(c,crit(f'{c}{r}')) for c in 'BC']
    def gate(r):
        A,B,C,D,E,F,G,H,I,J,K,L,M,N=[f'{c}{r}' for c in 'ABCDEFGHIJKLMN']
        return ladder([(countid('A',A)+'>1','Held duplicate record ID'),(missing(B,C,D,F),'Held missing logical key'),(neg(exact(E,q('Required'))),'Held unclassified role'),(group_count(key(r)+[('D',crit(D))])+'>1','Held duplicate logical key'),(neg(valid_choice(J,['Accepted','Rejected','Not produced'])),'Held unknown outcome'),(missing(G,H,I,K),'Held missing outcome evidence'),(anyx(neg(exact(B,G)),neg(exact(C,H)),neg(exact(D,I))),'Held observed key mismatch'),(countid('K',K)+'>1','Held duplicate evidence'),(anyx(*(neg(nonnegative(c,'200')) for c in [L,M,N]),f'{L}<>{M}+{N}'),'Held invalid declared totals')],'Valid outcome')
    def final(r):
        n=group_count(key(r));v=group_count(key(r)+[('O',q('Valid outcome'))]);same=group_count(key(r)+[(c,crit(f'{c}{r}')) for c in 'LMN'])
        ac=group_count(key(r)+[('J',q('Accepted')),('O',q('Valid outcome'))]);re=group_count(key(r)+[('J',q('Rejected')),('O',q('Valid outcome'))])
        return f'IF(O{r}<>"Valid outcome",O{r},IF(AND({n}={v},{same}={n},{ac}=M{r},{re}=N{r}),J{r}&" recorded","Held batch totals not reconciled"))'
    def marker(r):
        z='COUNTIFS('+','.join(f'${c}$6:{c}{r},{crit(f"{c}{r}")}' for c in 'BCD')+f',$E$6:E{r},"Required")'
        return f'IF(OR(E{r}<>"Required",{missing(*(f"{c}{r}" for c in "BCD"))}),"",IF({z}=1,1,0))'
    den=f'SUM({rng(mk)})';cs=[f'COUNTIFS({rng(mk)},1,{rng(st)},{q(s)})' for s in good]
    k=[metric('Known required piece keys','='+den,9,'i')]+[metric(s+' keys','='+c,1,'i') for s,c in zip(good,cs)]+[metric('Held required keys','='+den+'-'+ '-'.join(cs),6,'i'),metric('Held rows','='+held_count(st),7,'i')]
    def gs(r,j):
        c=[f'COUNTIFS({rng("B")},B{r},{rng(mk)},1,{rng(st)},{q(s)})' for s in good]
        return '='+ (c[j] if j<3 else f'COUNTIFS({rng("B")},B{r},{rng(mk)},1)-'+'-'.join(c))
    return make('Decorative Print Batch Piece Outcome Reconcile','decorative-print-batch-piece-outcome-reconcile','Declared ornamental batch piece inventory and independently recorded human outcome, reconciled with explicit batch totals.',fields+['Input review','Final review','Known required marker'],rows,{14:(review_guard(gate,'N'),cached(14)),15:(checked_guard(final,'O'),cached(15)),16:(checked_guard(marker,'O'),cached(16))},{4:options(['Required']),9:options(['Accepted','Rejected','Not produced','Unknown']),11:integer(200),12:integer(200),13:integer(200)},{11:'i',12:'i',13:'i',16:'i'},k,groups,good+['Other held keys'],gs,lambda g,j:([1,1,1,0] if g=='Batch A' else [0,0,0,2])[j],['One required expected piece token per batch revision, all known pieces enumerated. Repeat independently declared complete attempted, accepted, rejected totals on all rows for that batch (including explicit zero). Complete inventory and unique outcome evidence required; not produced is not attempted. Entire batch held if row gate fails or totals disagree; distinct known keys remain in denominator. No optional in v1.','Fictional ornament/display tag only. Records human dispositions, no technical print parameters or files or actual production guidance.'],chart_title='Required piece keys by reconciled outcome')
def tile():
    fields=['Record ID','Studio batch','Record revision','Expected tile alias','Requirement','Expected tag label','Expected appearance code','Expected source alias','Inventory reference','Observed batch','Observed revision','Observed tile','Observed tag','Observed appearance code','Observed source alias','Outcome','Observation evidence']
    def row(i,g,p,st,mark=1,obs='Present',rev='V1',tag=None,appearance='Colour A',source='Source A',ev=None,role='Required'):
        return(i,g,'V1',p,role,'Tag '+p,'Colour A','Source A','I'+p,g,rev,p,tag if tag is not None else 'Tag '+p,appearance,source,obs,ev if ev is not None else 'E'+p,st,mark)
    rows=[row('R1','Studio A','P1','Matched recorded'),row('R2','Studio A','P2','Mismatch recorded',appearance='Colour B'),row('R3','Studio A','P3','Not recorded explicit',obs='Not recorded',appearance=''),row('R4','Studio B','P4','Held observed identity mismatch',rev='V0'),row('R5','Studio B','P5','Held observed identity mismatch',tag='Wrong'),row('','Studio B','P6','Held missing record ID'),row('R7','Studio C','P7','Held unknown outcome',obs='Unknown'),row('R8','Studio C','P8','Held duplicate logical key'),row('R9','Studio C','P8','Held duplicate logical key',0),row('R10','Studio C','P9','Held missing observed appearance',appearance=''),row('R11','Studio C','P10','Matched recorded','',role='Optional')]
    def checks(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q=[f'{x}{r}' for x in 'BCDEFGHIJKLMNOPQ']
        return [(missing(F,G,H,I),'Held missing expected facts'),(neg(valid_choice(P,['Present','Not recorded'])),'Held unknown outcome'),(missing(J,K,L,M,O,Q),'Held missing observed identification'),(anyx(*(neg(exact(a,b)) for a,b in zip([B,C,D,F,H],[J,K,L,M,O]))),'Held observed identity mismatch'),(countid('Q',Q)+'>1','Held duplicate evidence'),(allx(exact(P,q('Not recorded')),neg(blank(N))),'Held contradictory observation'),(exact(P,q('Not recorded')),'Not recorded explicit'),(blank(N),'Held missing observed appearance'),(neg(exact(G,N)),'Mismatch recorded')]
    return coverage('pottery-test-tile-record-identity-reconcile','Pottery Test Tile Record Identity Reconcile','Compare decorative tile identity and abstract color label with independent recorded observation.',fields,rows,'BCD','E',checks,['Matched recorded','Mismatch recorded','Not recorded explicit'],['Studio A','Studio B','Studio C'],'B',{4:options(['Required','Optional']),15:options(['Present','Not recorded','Unknown'])},{},['Use one expected decorative tile per studio batch/revision with explicit tag, abstract appearance code, source alias and inventory evidence. Independent observed identity and source must match. Explicit Not recorded requires blank appearance code; unknown held.','No process parameters, chemistry, recipes, dimensions, equipment operation, suitability or safety claims. Optional not counted.'],'Matched recorded')
def spool():
    # One row per independently observed interval, bounded two usage event slots.
    groups=['Spool A','Spool B','Spool C'];good='Usage balance matched'
    t1=T(2027,1,1);t2=T(2027,1,8);t3=T(2027,1,15);e=T(2027,1,3)
    def row(i,s,a,b,op,cl,n,ev1,g1,state1,ev2,g2,state2,affirm,st,mark=1,calc='',diff='',v='V1',close_rev='V1'):
        return(i,s,v,a,b,op,cl,'OPEN'+s+str(a),'CLOSE'+s+str(a),s,close_rev,n,affirm,ev1,e if ev1 else None,state1,g1,ev2,e if ev2 else None,state2,g2,st,mark,calc,diff)
    rows=[
      row('R1','Spool A',t1,t2,100,70,2,'E1',20,'Completed','E2',10,'Abandoned','Complete',good,1,70,0),
      row('R2','Spool B',t1,t2,100,100,0,'','','','','','','Complete no usage',good,1,100,0),
      row('R3','Spool C',t1,t2,100,65,1,'E3',30,'Completed','','','','Complete','Balance mismatch',1,70,5),
      row('R4','Spool A',t2,t3,70,60,0,'','','','','','','Unknown','Held log affirmation'),
      row('','Spool B',t2,t3,100,100,0,'','','','','','','Complete no usage','Held missing record ID'),
      row('R6','Spool C',t2,t3,65,60,1,'E6',5,'Completed','','','','Complete','Held event time or outcome'),
      row('R7','Spool A',T(2027,1,16),T(2027,1,23),10,0,0,'','','','','','','Complete no usage','Balance mismatch',1,10,10),
      row('R8','Spool B',T(2027,1,16),T(2027,1,23),0,0,0,'','','','','','','Complete no usage','Held observed key mismatch',close_rev='V0'),
      row('R9','Spool C',T(2027,1,16),T(2027,1,23),0,0,0,'','','','','','','Complete no usage',good,1,0,0),
      row('R10','Spool A',T(2027,1,24),T(2027,1,31),10,0,1,'E10',11,'Completed','','','','Complete','Held usage exceeds opening'),
      row('R11','Spool B',T(2027,1,24),T(2027,1,31),10,10,1,'E11',0,'Completed','','','','Complete',good,1,10,0)]
    # Set in-window event dates for rows 10 and 11, preserving prior date failure intentionally.
    rows=[x[:14]+(T(2027,1,25),)+x[15:] if x[0] in ('R10','R11') else x for x in rows]
    def expr(r):
      A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,Tt,U=[f'{c}{r}' for c in 'ABCDEFGHIJKLMNOPQRSTU']
      validwindow=allx(tsvalid(D),tsvalid(E),D+'<'+E)
      overlap=group_count([('B',crit(B)),('D','"<"&'+E),('E','">"&'+D)])
      def evt(a,b,c,d):return allx(neg(blank(a)),tsvalid(b),b+'>='+D,b+'<'+E,valid_choice(c,['Completed','Abandoned']),nonnegative(d))
      def uniq(a):return refs_unique(a,['N','R'])+'=1'
      return ladder([(countid('A',A)+'>1','Held duplicate row ID'),(missing(B,C,H,I,J,K),'Held missing opening/closing evidence'),(neg(validwindow),'Held invalid window'),(overlap+'>1','Held overlapping window'),(anyx(neg(exact(B,J)),neg(exact(C,K))),'Held observed key mismatch'),(anyx(countid('H',H)+'>1',countid('I',I)+'>1'),'Held repeated observation evidence'),(anyx(neg(nonnegative(F)),neg(nonnegative(G)),neg(nonnegative(L,'2'))),'Held invalid mass or event count'),(anyx(allx(L+'=0',neg(exact(M,q('Complete no usage')))),allx(L+'>0',neg(exact(M,q('Complete'))))),'Held log affirmation'),(anyx(allx(L+'=0',f'COUNTA(N{r}:U{r})>0'),allx(L+'=1',f'COUNTA(R{r}:U{r})>0')),'Held unexpected event fields'),(anyx(allx(L+'>0',neg(evt(N,O,P,Q))),allx(L+'=2',neg(evt(R,S,Tt,U)))),'Held event time or outcome'),(anyx(allx(L+'>0',neg(uniq(N))),allx(L+'=2',neg(uniq(R)))),'Held duplicate usage evidence'),(f'SUM(Q{r},U{r})>{F}','Held usage exceeds opening'),(f'{F}-SUM(Q{r},U{r})<>{G}','Balance mismatch')],good)
    def mark(r):
      fields='BCDE';z='COUNTIFS('+','.join(f'${c}$6:{c}{r},{crit(f"{c}{r}")}' for c in fields)+')'
      return f'IF(OR({missing(*(f"{c}{r}" for c in fields))},NOT({tsvalid(f"D{r}")}),NOT({tsvalid(f"E{r}")}),D{r}>=E{r}),"",IF({z}=1,1,0))'
    n=f'SUM({rng("W")})';m=f'COUNTIFS({rng("W")},1,{rng("V")},{q(good)})';mis=f'COUNTIFS({rng("W")},1,{rng("V")},"Balance mismatch")'
    k=[metric('Known distinct spool-window keys','='+n,11,'i'),metric('Matched window keys','='+m,4,'i'),metric('Comparable mismatch keys','='+mis,2,'i'),metric('Held known window keys','='+n+'-'+m+'-'+mis,5,'i'),metric('Held input rows','='+held_count('V'),5,'i')]
    def gs(r,j):
        c=f'COUNTIFS({rng("B")},B{r},{rng("W")},1,{rng("V")},{q(good)})';m=f'COUNTIFS({rng("B")},B{r},{rng("W")},1,{rng("V")},"Balance mismatch")'
        return '='+[c,m,f'COUNTIFS({rng("B")},B{r},{rng("W")},1)-'+c+'-'+m][j]
    return make('Decorative Print Spool Usage Balance Reconcile','decorative-print-spool-usage-balance-reconcile','Compare independently declared opening/closing gram observations with complete decorative job usage log.', ['Record ID','Spool alias','Revision','Window start UTC','Window end UTC','Opening grams','Observed closing grams','Opening evidence','Closing evidence','Observed spool','Observed revision','Usage event count','Log affirmation','Event 1 evidence','Event 1 UTC','Event 1 outcome','Event 1 grams','Event 2 evidence','Event 2 UTC','Event 2 outcome','Event 2 grams','Review state','Known window marker','Calculated closing grams','Calculated minus observed'],rows,{21:(review_guard(expr,'U'),cached(21)),22:(checked_guard(mark,'V'),cached(22)),23:(checked_guard(lambda r:f'IF(OR(V{r}="{good}",V{r}="Balance mismatch"),F{r}-SUM(Q{r},U{r}),"")','V'),cached(23)),24:(checked_guard(lambda r:f'IF(ISNUMBER(X{r}),X{r}-G{r},"")','V'),cached(24))},{3:tsopt(),4:tsopt(),5:integer(100000000),6:integer(100000000),11:integer(2),12:options(['Complete','Complete no usage','Unknown']),14:tsopt(),15:options(['Completed','Abandoned']),16:integer(100000000),18:tsopt(),19:options(['Completed','Abandoned']),20:integer(100000000)},{3:'ts',4:'ts',5:'i',6:'i',11:'i',14:'ts',16:'i',18:'ts',20:'i',22:'i',23:'i',24:'a'},k,groups,['Matched keys','Comparable mismatches','Held known keys'],gs,lambda g,j:[[1,1,2],[2,0,2],[1,1,1]][groups.index(g)][j],['One spool alias/revision per half-open UTC window, explicit nonnegative integer grams. Opening and independent closing evidence with exact observed spool/revision. Windows for same spool may touch, not overlap. v1 maximum two uniquely evidenced in-window events; outcome Completed/Abandoned and grams, explicit complete log affirmation. For zero events explicitly Complete no usage and leave event slots empty.','Opening minus event usage compared to separately recorded closing. Excess usage, unknown completeness, stale facts, overlapping windows held; zero grams valid. No printer operation, production parameters or advice. Scope ordinary decorative objects only.'],chart_title='Recorded window reconciliation counts')
def snapshot():
    fields=['Record ID','Dataset alias','Policy revision','Window ID','Requirement','Start UTC','End UTC','Inventory evidence','Observed dataset','Observed revision','Observed window','Recorded outcome','Observation UTC','Snapshot or outcome evidence']
    t1=T(2027,1,1);t2=T(2027,1,2);t3=T(2027,1,3)
    def row(i,g,p,a,b,o,dt,st,mark=1,rev='V1',role='Required',ev=None):
        return(i,g,'V1',p,role,a,b,'I'+p,g,rev,p,o,dt,ev if ev is not None else 'E'+p,st,mark)
    rows=[row('R1','Data A','W1',t1,t2,'Succeeded',t1,'Succeeded recorded'),row('R2','Data A','W2',t2,t3,'Failed',t2,'Failed recorded'),row('R3','Data A','W3',t3,T(2027,1,4),'Not run',t3,'Not run recorded'),row('R4','Data B','W4',t1,t2,'Succeeded',t2,'Held outside window'),row('R5','Data B','W5',t2,t3,'Succeeded',t2,'Held observed key mismatch',rev='V0'),row('','Data B','W6',t3,T(2027,1,4),'Succeeded',t3,'Held missing record ID'),row('R7','Data C','W7',t1,t3,'Succeeded',t1,'Held overlapping window'),row('R8','Data C','W8',t2,T(2027,1,4),'Succeeded',t2,'Held overlapping window'),row('R9','Data C','W9',T(2027,1,4),T(2027,1,5),'Unknown',T(2027,1,4),'Held unknown outcome'),row('R10','Data C','W10',T(2027,1,5),T(2027,1,6),'Succeeded',T(2027,1,5),'Succeeded recorded','',role='Optional')]
    def checks(r):
        B,C,D,E,F,G,H,I,J,K,L,M,N=[f'{x}{r}' for x in 'BCDEFGHIJKLMN']
        overlap=group_count([('B',crit(B)),('C',crit(C)),('F','"<"&'+G),('G','">"&'+F)])
        return [(missing(H),'Held missing inventory evidence'),(anyx(neg(tsvalid(F)),neg(tsvalid(G)),F+'>='+G),'Held invalid window'),(overlap+'>1','Held overlapping window'),(neg(valid_choice(L,['Succeeded','Failed','Not run'])),'Held unknown outcome'),(missing(I,J,K,M,N),'Held missing observation evidence'),(anyx(neg(exact(B,I)),neg(exact(C,J)),neg(exact(D,K))),'Held observed key mismatch'),(anyx(neg(tsvalid(M)),M+'<'+F,M+'>='+G),'Held outside window'),(countid('N',N)+'>1','Held duplicate evidence'),(exact(L,q('Failed')),'Failed recorded'),(exact(L,q('Not run')),'Not run recorded')]
    return coverage('backup-snapshot-window-evidence-audit','Backup Snapshot Window Evidence Audit','Compare supplied expected dataset windows and explicit recorded outcome/time evidence. UTC timestamps only.',fields,rows,'BCD','E',checks,['Succeeded recorded','Failed recorded','Not run recorded'],['Data A','Data B','Data C'],'B',{4:options(['Required','Optional']),5:tsopt(),6:tsopt(),11:options(['Succeeded','Failed','Not run','Unknown']),12:tsopt()},{5:'ts',6:'ts',12:'ts'},['Use UTC-normalized spreadsheet datetime values (convert any explicit offset to UTC before entry; this workbook does not parse offsets). Half-open [start,end) bounds, explicit dataset/policy/window ID and unique evidence. Overlapping windows within dataset and revision held; adjacent valid. Required windows count known distinct key even when admin ID missing.','For every outcome including Not run, use independent supplied timestamp within expected window and evidence alias. Optional excluded from required denominator. No actual backup scheduling, files, endpoints, credentials, security or compliance inference.'],'Succeeded recorded')
FUNCS=[spool,print_batch,pickup,tile,snapshot,restore_sample]
REFERENCES=['https://www.etsy.com/listing/4428710531/filament-tracker-spreadsheet-excel-or','https://www.notion.com/templates/3d-print-lab','https://www.notion.com/en-gb/templates/kiln-tracker','https://www.etsy.com/listing/4332774136/pottery-inventory-tracker-google-sheet','https://www.referspecs.com/templates/backup-and-restore-test-log/','https://flevy.com/browse/marketplace/sama-itgf-backup-and-restore-test-log-14283']
def build_manifest():
    entries=[]
    for fn,ref in zip(FUNCS,REFERENCES):
        e=fn();e['workflow_family']=e['slug'];e['demand_reference']=ref;e['dedup_note']='Other formats of this workflow are not separate independent workflow families.';entries.append(e)
    return entries
if __name__=='__main__':
    (OUT/'manifest.json').write_text(json.dumps(build_manifest(),indent=2)+'\n')
