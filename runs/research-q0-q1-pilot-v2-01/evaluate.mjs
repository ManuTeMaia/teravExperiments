import {readFileSync as read,writeFileSync as write} from 'node:fs'
import {pathToFileURL,fileURLToPath} from 'node:url'
import assert from 'node:assert/strict'
const {SessionReading:S}=await import(pathToFileURL(process.cwd()+'/src/direct.ts'))
const {lines,digest}=await import(pathToFileURL(process.cwd()+'/src/experiment.ts'))
const d=fileURLToPath(new URL('.',import.meta.url)),cfg=JSON.parse(read(d+'config.json')),ev=lines(d+'calls.jsonl')
const by=k=>new Map(ev.filter(x=>x.kind===k).map(x=>[x.id,x]))
const started=by('start'),done=by('done')
assert(ev.length===1440&&started.size===720&&done.size===720)
const q1=JSON.parse(read(d+'scores.json')),states={'+':'present','-':'not_seen','?':'uncertain','x':'not_assessable'}
const sym=Object.fromEntries(Object.entries(states).map(([k,v])=>[v,k]))
const arms=['Q0','Q1'],results=[],reports=[]
for(const p of cfg.pairs){
 const row={code:p.code,session:p.research_session}
 reports.push('### '+p.code,'')
 for(const arm of arms){
 const reps=[],views=[]
 for(let i=1;i<=3;i++){
 const pair=p.views.map((v,j)=>{
 const id=[p.code,arm,i,j].join('/'),x=done.get(id),a=x.result.answer
 assert.equal(x.result.model,cfg.model)
 assert.equal(digest(JSON.stringify(a)),x.sha)
 assert.equal(started.get(id).promptHash,digest(arm==='Q0'?cfg.directPrompt+'\nImage order: '+v:cfg.q1.replace('VIEW',v)))
 const state=arm==='Q0'?a.state:states[q1[digest(id).slice(0,6)]]
 assert(sym[state])
 reports.push('**'+arm+' · '+i+' · '+v+' · '+sym[state]+'**','','> '+a.report.replaceAll('\n','\n> '),'')
 return state})
 views.push(pair.map(s=>sym[s]).join(''));reps.push(S.merge(...pair))
 }
 row[arm]={views,reps:reps.map(s=>sym[s]).join(''),...S.vote(reps)}
 }
 results.push(row)
}
write(d+'readings.json',JSON.stringify(results,null,2))
write(d+'responses.md',['# Ответы по случаям · GPT-6.2 Sol · пилот v2','',...reports].join('\n'))
