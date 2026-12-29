import {object,int,str,array} from '../common.mjs';
/** Integer minute allocation with a fixed reserve and deterministic weighted remainders. */
export function run(input) {
  const { totalMinutes, reserveMinutes = 0, topics } = object(input);
  int(totalMinutes,1,1440,'totalMinutes');
  int(reserveMinutes,0,totalMinutes,'reserveMinutes');
  const seen = new Set();
  const items=array(topics,'topics',100).map((x,i)=>{
    object(x, 'topic '+i);
    const name=str(x.name,'name',120).trim();
    const key=name.normalize('NFC').toLowerCase();
    if (seen.has(key)) throw new Error('duplicate topic name');
    seen.add(key);
    return {name,minimumMinutes:int(x.minimumMinutes,0,1440,'minimumMinutes'),weight:int(x.weight,1,100,'weight')};
  });
  const budget=totalMinutes-reserveMinutes;
  const minimum=items.reduce((a,x)=>a+x.minimumMinutes,0);
  if (minimum>budget) return {feasible:false,totalMinutes,reserveMinutes,minimumMinutes:minimum,shortfallMinutes:minimum-budget,reason:'Reduce minimums or increase available duration.'};
  const extra=budget-minimum, weights=items.reduce((a,x)=>a+x.weight,0);
  const ordered=items.map((x,i)=>({i,bonus:Math.floor(extra*x.weight/weights),remainder:(extra*x.weight)%weights}));
  let left=extra-ordered.reduce((a,x)=>a+x.bonus,0);
  const rank=[...ordered].sort((a,b)=>b.remainder-a.remainder||a.i-b.i);
  for (let i=0;i<left;i++) rank[i].bonus++;
  let start=0;
  const agenda=items.map((x,i)=>{
    const minutes=x.minimumMinutes+ordered[i].bonus;
    const v={name:x.name,minutes,startMinute:start,endMinute:start+minutes};
    start += minutes; return v;
  });
  return {feasible:true,totalMinutes,reserveMinutes,agendaMinutes:start,agenda,reserveStartMinute:start,reserveEndMinute:totalMinutes};
}
