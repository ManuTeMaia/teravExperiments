import {readFileSync as read,writeFileSync as write,readdirSync,existsSync} from 'node:fs';
import {pathToFileURL, fileURLToPath} from 'node:url';
import assert from 'node:assert/strict';
const root=process.cwd();const dir=fileURLToPath(new URL('.',import.meta.url));
const {Journal,digest}=await import(pathToFileURL(root+'/src/experiment.ts'));
const {DirectControl,directPrompt}=await import(pathToFileURL(root+'/src/direct.ts'));
const base='runs/research-direct-technical-01/';
const cfg=JSON.parse(read(base+'config.json'));
assert.equal(cfg.directPrompt,directPrompt);assert.equal(cfg.pairs.length,12);
assert.equal(cfg.audit,digest(read('private/technical.audit.jsonl')));
const folder='private/expert-technical/';
const frames=new Map(readdirSync(folder).filter(n=>/^frame-\d+\.png$/.test(n)).map(n=>[digest(read(folder+n)),n]));
const load=h=>{const b=read(folder+frames.get(h));assert.equal(digest(b),h);return b};
for(const p of cfg.pairs)p.hashes.forEach(load);
const model='claude-opus-5-5';const rates={input:4,output:20,ceiling:32768};const budget=5;
const promptHashes=new Map(read(base+'calls.jsonl','utf8').trim().split('\n').map(JSON.parse).filter(x=>x.kind==='start').map(x=>[x.id,x.promptHash]));
assert.equal(promptHashes.size,108);
class ClaudeReader {
 async read(task){
 const r=await fetch('https://api.anthropic.com/v1/messages',{method:'POST',redirect:'error',signal:AbortSignal.timeout(180000),headers:{'content-type':'application/json','anthropic-version':'2023-06-01','x-api-key':process.env.CLAUDE_API_KEY},body:JSON.stringify({model,max_tokens:3000,output_config:{effort:'medium',format:{type:'json_schema',schema:{type:'object',properties:{report:{type:'string'},state:{type:'string',enum:['present','not_seen','uncertain','not_assessable']}},required:['report','state'],additionalProperties:false}}},messages:[{role:'user',content:[{type:'text',text:task.prompt},...task.images.map(b=>({type:'image',source:{type:'base64',media_type:'image/png',data:b.toString('base64')}}))]}]})});
 if(!r.ok){const msg=await r.json();throw Error('HTTP '+r.status+' '+String(msg.error?.message).replace(/sk-[\w-]+/g,'[redacted]').slice(0,220))}
 const body=await r.json();assert.equal(body.model,model);assert.equal(body.stop_reason,'end_turn');
 const answer=JSON.parse(body.content.find(x=>x.type==='text').text);const u=body.usage;
 return {answer,input:u.input_tokens+(u.cache_read_input_tokens||0)+2*(u.cache_creation_input_tokens||0),output:u.output_tokens,usage:u,model}
 }}
class MatchedJournal extends Journal {
 async invoke(reader,id,task){assert.equal(digest(task.prompt),promptHashes.get(id));return super.invoke(reader,id,task)}
}
const config=JSON.stringify({...cfg,model,rates,budget,detail:'provider default',source:base,code:digest(read(fileURLToPath(import.meta.url)))});
if(!existsSync(dir+'config.json'))write(dir+'config.json',config,{flag:'wx'});
assert.equal(read(dir+'config.json','utf8'),config);
const j=new MatchedJournal(dir+'calls.jsonl',rates,budget);
const ctrl=new DirectControl(j,new ClaudeReader(),load);
const queue=cfg.pairs.slice();
async function worker(){
 while(queue.length&&!j.stopped){
 const p=queue.shift();const o={singleViews:await ctrl.run(p,'Q0'),joint:await ctrl.run(p,'Q0-Joint')};
 const file=dir+p.pair_key+'.json';if(!existsSync(file))write(file,JSON.stringify(o),{flag:'wx'});
 console.log(p.pair_key,j.done.size,j.spent.toFixed(4));
 }}
const jobs=await Promise.allSettled(Array.from({length:3},worker));
console.log('completed',j.done.size,'cost',j.spent);
for(const job of jobs)if(job.status==='rejected')throw job.reason;
