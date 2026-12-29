import {object,records,alias,recordType,logical,duplicateSet,minuteInterval,intersection,bool} from '../common.mjs';
export function run(input){
 const x=object(input),work=alias(x.work),window=minuteInterval(x,'reporting window'),completePair=bool(x.completePair,'completePair'),sessions=records(x.sessions,'sessions'),si=duplicateSet(sessions,s=>s.id),se=duplicateSet(sessions,s=>s.evidence),sp=duplicateSet(sessions,s=>s.project),rows=[],valid=[];
 const unidentified=sessions.filter(s=>!logical(s,['project'])).map(s=>({type:'session',id:s.id??null}));
 for(const s of sessions.filter(s=>logical(s,['project']))){let reason=null;try{recordType(s,'session');if(si.has(alias(s.id))||se.has(alias(s.evidence))||sp.has(s.project))throw Error('duplicate record/evidence/project');if(s.work!==work)throw Error('wrong work scope');const iv=minuteInterval(s,'session');if(iv[0]<window[0]||iv[1]>window[1])throw Error('session outside reporting window');valid.push({project:s.project,iv})}catch(err){reason=err.message}rows.push({project:s.project,status:reason?'held':'verified',reason})}
 const complete=completePair&&sessions.length===2&&valid.length===2&&!unidentified.length;let contested=null,unique=null,exclusive=[],rawTotal=null,reason=null;
 if(complete){const [a,b]=valid,d1=a.iv[1]-a.iv[0],d2=b.iv[1]-b.iv[0];contested=intersection(a.iv,b.iv);rawTotal=d1+d2;unique=rawTotal-contested;exclusive=[{project:a.project,minutes:d1-contested},{project:b.project,minutes:d2-contested}]}else reason='exact complete distinct project pair required';
 return {work,required:2,recorded:valid.length,rawTotal,unique,contested,exclusive,rows,unidentified,extras:[],unclassifiedHeld:unidentified.length,status:complete?'complete':'held',reason};
}
