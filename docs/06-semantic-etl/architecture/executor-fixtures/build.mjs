// Writes the two contracts with their source digests. Node.js only; no dependencies.
import {readFileSync,writeFileSync} from 'node:fs'; import {createHash} from 'node:crypto';
const sha=f=>createHash('sha256').update(readFileSync(new URL(f,import.meta.url))).digest('hex');
const L=(language,expression)=>({language,expression,confidence:'authoritative'});
const abs=(o={})=>({missing:'no-observation',null:'no-value',emptyString:'no-value',emptyArray:'no-value',...o});
const at=(id,name,kind,loc,x={})=>({id,name,discoveryStatus:'declared',source:{locator:loc},value:{kind,cardinality:{min:x.min??0,max:x.max??1},...(x.value||{})},...(x.norm?{normalization:x.norm}:{}),absence:abs(x.abs)});
const ref=(id,name,loc,target,x={})=>at(id,name,'reference',loc,{...x,value:{targetEntity:target,containment:'referenced',...(x.value||{})}});
// A reference built from other attributes has no source of its own.
const matched=(id,name,target,x)=>{const a=ref(id,name,p(''),target,x); delete a.source; return a;};
const ent=(id,name,identity,attributes)=>({id,name,discoveryStatus:'declared',identity,attributes});
const col=(id,entity,locator,x={})=>({id,entity,locator,discoveryStatus:'declared',...x});
const base=(id,kind,art,unit,collections,entities)=>({contractVersion:'1.1',kind:'normalized-source-contract',profile:'nsc-exec/2',contractId:id,
 source:{system:'invented',extractKind:kind,artifacts:[art]},collections,entities,
 validation:{failOnUnknownEntity:true,failOnUnknownAttribute:false,failOnUnresolvedReference:false,failOnIdentityCollision:false,accounting:{inputUnit:unit,requireCompleteAccounting:true,silentDropAllowed:false,classifications:['observation','rejected']}},
 provenance:{generator:'semantic-etl-fixtures',generatedAt:'2026-12-31T00:00:00Z'}});
const c=n=>L('column',n), p=n=>L('json-pointer',n);
const readings=base('nsc:fixture-readings','csv',{id:'art:readings',role:'instance-snapshot',name:'readings.csv',mediaType:'text/csv',encoding:'utf-8',sha256:sha('readings.csv'),dialect:{delimiter:',',quoteChar:'"',headerRows:1}},'row',
 [col('col:reading','ent:reading',L('rows','*'),{artifact:'art:readings'}),col('col:sensor','ent:sensor',L('rows','*'),{artifact:'art:readings'})],
 [ent('ent:reading','reading',{strategy:'direct',components:['att:reading.id'],collisionPolicy:'report'},[
   at('att:reading.id','reading_id','string',c('reading_id'),{min:1}),ref('att:reading.sensor','sensor',c('sensor'),'ent:sensor'),
   at('att:reading.taken','taken_on','date',c('taken_on')),at('att:reading.value','value','decimal',c('value')),at('att:reading.note','note','string',c('note'),{abs:{emptyString:'preserve'}})]),
  ent('ent:sensor','sensor',{strategy:'direct',components:['att:sensor.code'],collisionPolicy:'error'},[
   at('att:sensor.code','sensor','string',c('sensor'),{min:1}),at('att:sensor.site','site','string',c('site'))])]);
const cut=[{operation:'split',separator:';'},{operation:'trim'}];
const survey=base('nsc:fixture-survey','json',{id:'art:survey',role:'instance-snapshot',name:'survey.json',mediaType:'application/json',encoding:'utf-8',sha256:sha('survey.json')},'object',
 [col('col:visit','ent:visit',L('jsonpath','$.visits[*]'),{artifact:'art:survey'}),col('col:plot','ent:plot',L('jsonpath','$.visits[*].plot'),{artifact:'art:survey'}),
  col('col:observer','ent:observer',L('jsonpath','$.visits[*].by'),{artifact:'art:survey'}),col('col:species','ent:species',p('/species'),{parent:'col:visit',normalization:cut})],
 [ent('ent:visit','visit',{strategy:'direct',components:['att:visit.id'],collisionPolicy:'report'},[
   at('att:visit.id','id','string',p('/id'),{min:1}),at('att:visit.nextGrid','next grid','string',p('/next/grid')),at('att:visit.nextNo','next number','integer',p('/next/no')),
   matched('att:visit.next','next plot','ent:plot',{value:{match:[{targetComponent:'att:plot.grid',attribute:'att:visit.nextGrid'},{targetComponent:'att:plot.no',attribute:'att:visit.nextNo'}]}}),
   ref('att:visit.by','by',p('/by/badge'),'ent:observer'),ref('att:visit.species','species',p('/species'),'ent:species',{max:'*',norm:cut}),
   at('att:visit.depth','depth','decimal',p('/depth')),at('att:visit.tags','tags','string',p('/tags'),{max:'*'})]),
  ent('ent:plot','plot',{strategy:'composite',components:['att:plot.grid','att:plot.no'],collisionPolicy:'report'},[at('att:plot.grid','grid','string',p('/grid'),{min:1}),at('att:plot.no','no','integer',p('/no'),{min:1})]),
  ent('ent:observer','observer',{strategy:'direct',components:['att:observer.badge'],collisionPolicy:'report'},[at('att:observer.badge','badge','string',p('/badge'),{min:1}),at('att:observer.name','name','string',p('/name'))]),
  ent('ent:species','species',{strategy:'observation',components:['att:species.name'],algorithm:'concatenate',assurance:'designation',collisionPolicy:'report'},[at('att:species.name','name','string',p(''),{min:1})])]);
for(const [n,o] of Object.entries({readings,survey})) writeFileSync(new URL(n+'.contract.json',import.meta.url),JSON.stringify(o,null,1)+'\n');
