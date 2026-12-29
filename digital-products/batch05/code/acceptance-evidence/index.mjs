import {object,string,arr} from '../common.mjs';
const statuses=new Set(['pending','pass','fail','waived']);
export function run(input){
  const {items}=object(input),seen=new Set();
  const checklist=arr(items,'items',1,200).map((i,index)=>{
    object(i,'item '+(index+1));
    const id=string(i.id,'id',64).trim(),title=string(i.title,'title',250).trim();
    if(seen.has(id))throw new Error('duplicate item ID');seen.add(id);
    if(typeof i.required!=='boolean')throw new Error('required must be boolean');
    if(!statuses.has(i.status))throw new Error('status must be pending, pass, fail or waived');
    const evidence=arr(i.evidence??[],'evidence',0,50);
    if(evidence.some(x=>typeof x!=='string'||!x.trim()||x.length>500))throw new Error('evidence refs must be nonblank texts up to 500 chars');
    const count=new Set(evidence.map(x=>x.trim())).size;
    const supported=i.status==='pass'&&count>0;
    const flags=[];
    if(i.status!=='pass')flags.push('status-'+i.status);
    if(i.status==='pass'&&!count)flags.push('missing-evidence-reference');
    return {id,title,required:i.required,status:i.status,evidenceReferenceCount:count,passWithAtLeastOneReference:supported,flags};
  });
  const required=checklist.filter(x=>x.required),requiredSupported=required.filter(x=>x.passWithAtLeastOneReference).length;
  const review=checklist.filter(x=>!x.passWithAtLeastOneReference).map(x=>x.id);
  return {totalItems:checklist.length,requiredItems:required.length,requiredSupported,allRequiredChecksHavePassAndReference:required.length>0&&required.length===requiredSupported,reviewItemIds:review,checklist,note:'This checks declared statuses and presence of supplied references only. It does not access evidence, validate truth, issue approval or certify acceptance.'};
}
