import {readFileSync as read,writeFileSync as write} from 'node:fs'
import {pathToFileURL,fileURLToPath} from 'node:url'
import assert from 'node:assert/strict'
const src=f=>import(pathToFileURL(process.cwd()+'/src/'+f+'.ts'))
const {SessionReading:S,directPrompt}=await src('direct'),{lines,digest}=await src('experiment')
const dir=fileURLToPath(new URL('.',import.meta.url)),cfg=JSON.parse(read(dir+'config.json')),base='runs/research-context-pilot-v2-01/'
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
const prior=new Audit(base,960)
assert.deepEqual(cfg.plan,JSON.parse(read(dir+'plan.json')))
const old=JSON.parse(read(base+'config.json'))
assert.deepEqual([cfg.assessment.A1,cfg.assessment.A2,cfg.history],[old.assessment.D1,old.assessment.D2,old.history])
const sym={present:'+',not_seen:'-',uncertain:'?',not_assessable:'x'},to=Object.fromEntries(Object.entries(sym).map(([k,v])=>[v,k]))
if(process.argv.includes('--check')){console.log('Prior run validated');process.exit()}
const cur=new Audit(dir,960)
assert(cur.cost<=10)
const result={}
for(const [c,group] of Object.entries(cfg.plan.group)){
 const p=cfg.pairs.find(p=>p.code===c),h=cfg.plan.history[c]
 const row=result[c]={group,h}
 function readPair(a,i,previous=false){
 const source=previous?prior:cur
 const pair=p.views.map((v,j)=>{
 const id=[c,previous?h+'D'+a.at(-1):a,i,j].join('/')
 const prompt=[cfg.history[h],cfg.assessment[a],directPrompt,'Image order: '+v].filter(Boolean).join('\n')
 const start=source.start.get(id).start
 return {view:v,start,...source.get(id,prompt)}
 })
 return {state:sym[S.merge(...pair.map(x=>to[x.state]))],pair}
 }
 row.old=['A1','A2'].map(a=>readPair(a,1,true).state).join('')
 assert.equal(row.old[0]!==row.old[1],group==='index')
 for(const a of cfg.arms){
 const reads=[1,2,3].map(i=>readPair(a,i))
 const vote=S.vote(reads.map(x=>to[x.state]))
 row[a]={reads,majority:sym[vote.majority],states:reads.map(x=>x.state).join(''),stable:vote.stable}
 }
 for(const f of ['A','B']){
 row[f]=[0,1,2].map(i=>{
 const times=n=>row[f+n].reads[i].pair.map(x=>x.start)
 const x=times(1),y=times(2)
 assert(Math.max(...x)<Math.min(...y)||Math.max(...y)<Math.min(...x))
 return x[0]<y[0]?1:2
 })
 }
}
for(const f of ['A','B'])for(const i of [0,1,2])assert.equal(Object.values(result).filter(x=>x[f][i]===1).length,16)
write(dir+'results.json',JSON.stringify(result,null,2))
console.log('verified',cur.done.size,cur.cost)
