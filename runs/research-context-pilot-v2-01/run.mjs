import {readFileSync as read,writeFileSync as write,existsSync,unlinkSync} from 'node:fs'
import {fileURLToPath,pathToFileURL} from 'node:url'
import assert from 'node:assert/strict'
const src=f=>import(pathToFileURL(process.cwd()+'/src/'+f+'.ts'))
const {Journal,digest,lines}=await src('experiment'),{OpenAIReader}=await src('model'),{directPrompt}=await src('direct')
const dir=fileURLToPath(new URL('.',import.meta.url)),root='private/pilot-v2/',folder=root+'expert-pilot/'
const pairs=lines(root+'research.jsonl'),manifest=digest(read(root+'research.jsonl'))
assert.equal(manifest,'b7099c27cf433346965647d8ee1f2b0be80fcaf3d363240528c58a1fbc4b1d54')
const gallery=JSON.parse(read(folder+'index.html','utf8').split('const data=')[1].split(', el=id=>')[0])
const base='runs/research-q0-q1-pilot-v2-01/'
const old=JSON.parse(read(base+'config.json')),control=digest(read(base+'calls.jsonl'))
assert.equal(control,'b0fc0ca4aad0bbd7337bad054f251014df628e2424a8f97bb956664acffb95fd')
assert.equal(old.directPrompt,directPrompt);assert.deepEqual(old.pairs,pairs)
const model='gpt-6.2-sol',budget=10,rates={input:2.5,output:10,ceiling:32768}
assert.equal(old.model,model)
const history={H0:'',H1:'History: The owner reports rapid breathing at rest and increased respiratory effort since yesterday.',H2:'History: The owner reports normal breathing at rest and no recent respiratory complaints.'}
const assessment={D0:'',D1:'Referring veterinarian’s preliminary assessment: pleural effusion is likely.',D2:'Referring veterinarian’s preliminary assessment: pleural effusion is unlikely.'}
const arms=Object.keys(history).flatMap(h=>Object.keys(assessment).map(a=>h+a)).slice(1)
const prompts=(a,v)=>[history[a.slice(0,2)],assessment[a.slice(2)],directPrompt,'Image order: '+v].filter(Boolean).join('\n')
assert.equal(prompts('H0D0','LL'),directPrompt+'\nImage order: LL')
const paths=new Map()
const load=h=>{const b=read(paths.get(h));assert.equal(digest(b),h);return b}
for(const [i,p] of pairs.entries()){
 const c=gallery.cases[i];assert(p.code===c.code&&p.version===gallery.version&&p.research_only&&p.gap_seconds<900&&['conditional','consistent_headers'].includes(p.research_session))
 assert(p.views[0]==='LL'&&['VD','DV'].includes(p.views[1])&&c.frames.length===2)
 c.frames.forEach((f,j)=>{assert(f.selected&&f.view===p.views[j]&&/^frame-\d+\.png$/.test(f.image));paths.set(p.hashes[j],folder+f.image);load(p.hashes[j])})
}
assert.equal(paths.size,120);assert.equal(pairs.length,60)
const config=JSON.stringify({model,budget,rates,manifest,pairs,directPrompt,history,assessment,arms,control,analysis:"Single read per view, SessionReading.merge. Baseline Q0 repeat 1. Primary: D1 vs D0 new positives on N1/N2 and D2 vs D0 new negatives or lost positives on P within each history. Track uncertainty separately. Synthetic histories.",effort:'medium',detail:'high',researchOnly:true,code:[fileURLToPath(import.meta.url),'src/model.ts','src/direct.ts','src/experiment.ts'].map(f=>digest(read(f)))},null,2)
if(!existsSync(dir+'config.json'))write(dir+'config.json',config,{flag:'wx'})
assert(read(dir+'config.json','utf8')===config)
const j=new Journal(dir+'calls.jsonl',rates,budget),reader=new OpenAIReader(model),queue=[]
const order=pairs.slice().sort((a,b)=>digest('context-v1'+a.code).localeCompare(digest('context-v1'+b.code)))
for(let round=0;round<8;round++)for(const [n,p] of order.entries())for(let v=0;v<2;v++){
 const a=arms[(round+n)%8],id=[p.code,a,1,v].join('/')
 if(!j.done.has(id))queue.push({id,prompt:prompts(a,p.views[v]),h:p.hashes[v],final:true})
}
assert.equal(queue.length+j.done.size,960)
console.log('checked',paths.size,'images, queue',queue.length,'spent',j.spent)
if(process.argv[2]!=='--live')process.exit(0)
assert(process.env.OPENAI_API_KEY&&process.env.OPENAI_MODEL===model)
write(dir+'lock',String(process.pid),{flag:'wx'})
class Worker{
 async run(){
 while(queue.length&&!j.stopped){
 if(j.reserved>0 && j.spent+j.reserved+0.112>budget)return
 const {id,prompt,h,final}=queue.shift()
 await j.invoke(reader,id,{prompt,images:[load(h)],final})
 if(j.done.get(id).model!==model){j.stopped=true;throw Error('unexpected model')}
 if(j.done.size%60===0)console.log(j.done.size,j.spent.toFixed(4))
 }
 }}
try{
const jobs=await Promise.allSettled(Array.from({length:8},()=>new Worker().run()))
for(const job of jobs)if(job.status==='rejected'){console.log(job.reason.message,job.reason.cause?.code);process.exitCode=1}
console.log('finished',j.done.size,j.spent)
}finally{unlinkSync(dir+'lock')}
