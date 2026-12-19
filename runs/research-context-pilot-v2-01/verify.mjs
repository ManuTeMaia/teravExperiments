import {readFileSync as read,writeFileSync as write} from 'node:fs'
import {pathToFileURL,fileURLToPath} from 'node:url'
import assert from 'node:assert/strict'
const src=f=>import(pathToFileURL(process.cwd()+'/src/'+f+'.ts'))
const {SessionReading:S,directPrompt}=await src('direct'),{lines,digest}=await src('experiment')
const dir=fileURLToPath(new URL('.',import.meta.url)),cfg=JSON.parse(read(dir+'config.json')),base='runs/research-q0-q1-pilot-v2-01/'
assert.deepEqual(cfg.code,[dir+'run.mjs','src/model.ts','src/direct.ts','src/experiment.ts'].map(f=>digest(read(f))))
assert.equal(cfg.control,digest(read(base+'calls.jsonl')))
assert.equal(cfg.manifest,digest(read('private/pilot-v2/research.jsonl')))
assert.equal(directPrompt,cfg.directPrompt)
class Audit {
 constructor(path,count){
 this.start=new Map();this.done=new Map();this.cost=0
 for(const x of lines(path+'calls.jsonl')){
 if(x.kind==='start'){
 assert(!this.start.has(x.id)&&x.vision===1)
 this.start.set(x.id,x)
 }else{
 assert(x.kind==='done'&&this.start.has(x.id)&&!this.done.has(x.id))
 assert.equal(x.result.model,cfg.model)
 assert.equal(x.sha,digest(JSON.stringify(x.result.answer)))
 assert.equal(x.usd,(x.result.input*cfg.rates.input+x.result.output*cfg.rates.output)/1e6)
 this.cost+=x.usd;this.done.set(x.id,x)
 }}
 assert.equal(this.done.size,count);assert.equal(this.start.size,count)
 }
 get(id,prompt){
 assert.equal(this.start.get(id).promptHash,digest(prompt))
 const {result,ms,usd}=this.done.get(id)
 const state={present:'+',not_seen:'-',uncertain:'?',not_assessable:'x'}[result.answer.state]
 assert(state)
 return {state,ms,usd,text:result.answer.report}
 }}
const old=new Audit(base,720)
if(process.argv.includes('--check')){console.log('control verified');process.exit()}
const cur=new Audit(dir,960)
assert(cur.cost<=10)
const out={},sym={present:'+',not_seen:'-',uncertain:'?',not_assessable:'x'},to=Object.fromEntries(Object.entries(sym).map(([k,v])=>[v,k]))
for(const p of cfg.pairs){
 const row=out[p.code]={}
 for(const a of ['H0D0','rep2','rep3',...cfg.arms]){
 const ref=a==='H0D0'||a.startsWith('rep')
 const pair=p.views.map((v,i)=>{
 const prompt=[ref?'':cfg.history[a.slice(0,2)],ref?'':cfg.assessment[a.slice(2)],directPrompt,'Image order: '+v].filter(Boolean).join('\n')
 const id=[p.code,ref?'Q0':a,a.startsWith('rep')?a.at(-1):1,i].join('/')
 return {view:v,...(ref?old:cur).get(id,prompt)}
 })
 row[a]={state:sym[S.merge(...pair.map(x=>to[x.state]))],pair}
 }}
write(dir+'readings.json',JSON.stringify(out,null,2));console.log('verified',cur.done.size,cur.cost)
