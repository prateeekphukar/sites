import {object,row,arr,id,amount,optText,groups,duplicateSet,significant} from '../common.mjs';
export function run(input){
 object(input);
 const recipes=arr(input.recipes,'recipes').map(x=>{row(x);return {recipeId:id(x.recipeId),revision:id(x.revision),baseYield:amount(x.baseYield,'base yield'),targetYield:amount(x.targetYield,'target yield'),baseUnit:id(x.baseUnit),targetUnit:id(x.targetUnit),baseBasis:id(x.baseBasis),targetBasis:id(x.targetBasis),evidence:optText(x.evidence,'recipe reference')}});
 const ingredients=arr(input.ingredients,'ingredients').map(x=>{row(x);return {lineId:id(x.lineId),recipeId:id(x.recipeId),revision:id(x.revision),ingredientId:id(x.ingredientId),quantity:amount(x.quantity,'ingredient quantity'),unit:id(x.unit),evidence:optText(x.evidence,'ingredient reference')}});
 const rm=groups(recipes,x=>x.recipeId),im=groups(ingredients,x=>x.recipeId),lineDup=duplicateSet(ingredients,x=>x.lineId);
 const rows=[...rm].map(([recipeId,rs])=>{
  const r=rs[0],lines=im.get(recipeId)||[],reasons=[];
  if(rs.length!==1)reasons.push('duplicate-recipe');
  if(r.baseYield===null||r.baseYield<=0||r.targetYield===null||r.targetYield<=0||!r.evidence)reasons.push('yield-or-evidence-invalid');
  if(r.baseUnit!==r.targetUnit||r.baseBasis!==r.targetBasis)reasons.push('yield-unit-or-basis-mismatch');
  if(!lines.length)reasons.push('missing-ingredient-lines');
  if(lines.some(x=>lineDup.has(x.lineId))||new Set(lines.map(x=>x.ingredientId)).size!==lines.length)reasons.push('duplicate-ingredient-line');
  if(lines.some(x=>x.revision!==r.revision))reasons.push('ingredient-revision-mismatch');
  if(lines.some(x=>x.quantity===null||!x.evidence))reasons.push('ingredient-not-evidenced');
  let factor=reasons.length?null:r.targetYield/r.baseYield;
  if(factor!==null&&(!Number.isFinite(factor)||factor>1e9||lines.some(x=>!Number.isFinite(x.quantity*factor)||x.quantity*factor>1e12))){reasons.push('scale-outside-supported-range');factor=null}
  return {recipeId,revision:r.revision,status:reasons.length?'hold':'proportions-calculated',scaleFactor:factor===null?null:significant(factor),ingredients:lines.map(x=>({lineId:x.lineId,ingredientId:x.ingredientId,unit:x.unit,scaledQuantity:factor===null?null:significant(x.quantity*factor)})),reasons};
 });
 return {rows,unmatchedIngredientIds:ingredients.filter(x=>!rm.has(x.recipeId)).map(x=>x.lineId),notice:'Arithmetic proportion only based on supplied quantities and identical yield units/portion basis. No conversion, density, cooking or food-safety advice.'};
}
