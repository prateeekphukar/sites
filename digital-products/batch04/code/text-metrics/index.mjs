import {object,int,str} from '../common.mjs';
export function run(input){
  const {text,locale='en',wordsPerMinute=220}=object(input);
  if(typeof text!=='string'||text.length>250000) throw new Error('text must be a string up to 250000 UTF-16 code units');
  int(wordsPerMinute,50,1000,'wordsPerMinute');
  str(locale,'locale',60);
  let word,graph;
  try{
    if(!Intl.Segmenter.supportedLocalesOf([locale]).length) throw new Error('unsupported locale');
    word=new Intl.Segmenter(locale,{granularity:'word'});graph=new Intl.Segmenter(locale,{granularity:'grapheme'});
  }catch{throw new Error('invalid or unsupported locale')}
  const normalized=text.replace(/\r\n?/g,'\n');
  const lines=normalized===''?[]:normalized.split('\n');
  let words=0,graphemes=0;
  for(const s of word.segment(normalized)) if(s.isWordLike) words++;
  for(const _ of graph.segment(normalized)) graphemes++;
  return {locale,words,graphemes,codePoints:[...normalized].length,lines:lines.length,blankLines:lines.filter(x=>!x.trim()).length,estimateReadingSeconds:Math.ceil(words*60/wordsPerMinute),wordsPerMinute,scope:'Locale-based segmentation; line endings normalized, trailing empty line counted; reading time is only an estimate.'};
}
