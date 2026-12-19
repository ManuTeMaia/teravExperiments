import {readFileSync as read,writeFileSync as write,appendFileSync as append,readdirSync,existsSync} from 'node:fs';
import {fileURLToPath,pathToFileURL} from 'node:url';
import assert from 'node:assert/strict';
const dir=fileURLToPath(new URL('.',import.meta.url)),root=process.cwd();
const {digest}=await import(pathToFileURL(root+'/src/experiment.ts'));
const cfg=JSON.parse(read('runs/research-direct-technical-01/config.json'));
assert.equal(digest(read('private/technical.audit.jsonl')),cfg.audit);
assert.equal(cfg.audit,'143343c958ca4908a6a8947f77c143511de7afc2f1d3894652ce3f445fd79e70');
const folder='private/expert-technical/';
const frames=new Map(readdirSync(folder).filter(n=>/^frame-\d+\.png$/.test(n)).map(n=>[digest(read(folder+n)),n]));
const load=h=>{const b=read(folder+frames.get(h));assert.equal(digest(b),h);return b};
const pairs=cfg.pairs;
assert.equal(pairs.length,12);
for(const p of pairs){p.hashes.forEach(load);if(['Case-004','Case-010'].includes(p.pair_key)) p.hashes.reverse()}
const protocol=read('prompts/protocol.txt','utf8').trim();
const prompts={Q1:'Assess the pleural space. Describe visible abnormalities, no visible change, unclear or not assessable, with supporting morphology.',Q3:'Give a complete thoracic radiographic report. '+protocol};
const common='Feline thoracic radiograph. Single projection: VIEW. No history. Base your assessment only on this image. Give a concise English report. For each requested region, give one short line with its name, visible evidence, interpretation and uncertainty. Explicitly distinguish no visible change from inability to assess. Nonvisualization does not exclude disease. End with a concise impression.\n';
assert(!/effusion|pleural fluid/i.test(JSON.stringify({prompts,common})));
const spec={GPT:{model:'gpt-6.2-sol',price:2.5},Opus:{model:'claude-opus-5-5',price:4}};
const config={pairs,prompts,common,spec,effort:'medium',limit:3000,budgetPerArmUsd:5,code:digest(read(fileURLToPath(import.meta.url))),researchOnly:true,correction:'Against Q0, reverse 004 and 010 image order. LL, then frontal. DV/VD from source labels.',rubric:'Blind extraction per image: present requires affirmative or favored fluid/effusion; equivocal, possible or competing explanations uncertain; explicit negative or normal pleura not_seen; silence about pleura, uninterpreted signs or inadequate view not_assessable. Generic disclaimer alone does not change explicit negative. SessionReading.merge then vote.'};
const serial=JSON.stringify(config,null,2);
if(!existsSync(dir+'config.json'))write(dir+'config.json',serial,{flag:'wx'});
assert.equal(read(dir+'config.json','utf8'),serial);
const schema={type:'object',properties:{report:{type:'string'}},required:['report'],additionalProperties:false};
class Provider{
 constructor(name){this.name=name;this.model=spec[name].model;this.cl=name==='Opus'}
 async send(text,h){
 const img=load(h).toString('base64'),model=this.model;
 const headers={'content-type':'application/json'};
 const url=this.cl?'https://api.anthropic.com/v1/messages':'https://api.openai.com/v1/responses';
 if(this.cl){headers['x-api-key']=process.env.CLAUDE_API_KEY;headers['anthropic-version']='2023-06-01'}else headers.Authorization='Bearer '+process.env.OPENAI_API_KEY;
 const body=this.cl?{model,max_tokens:3000,output_config:{effort:'medium',format:{type:'json_schema',schema}},messages:[{role:'user',content:[{type:'text',text},{type:'image',source:{type:'base64',media_type:'image/png',data:img}}]}]}:{model,store:false,reasoning:{effort:'medium'},max_output_tokens:3000,input:[{role:'user',content:[{type:'input_text',text},{type:'input_image',detail:'high',image_url:'data:image/png;base64,'+img}]}],text:{format:{type:'json_schema',name:'reading',strict:true,schema}}};
 const r=await fetch(url,{method:'POST',headers,body:JSON.stringify(body),redirect:'error',signal:AbortSignal.timeout(180000)});
 if(!r.ok)throw Error('HTTP '+r.status);
 const b=await r.json();assert.equal(b.model,model);
 const u=b.usage;
 const input=u.input_tokens+(u.cache_read_input_tokens||0)+2*(u.cache_creation_input_tokens||0);
 const usd=(input*spec[this.name].price+u.output_tokens*(this.cl?20:10))/1e6;
 const status=this.cl?b.stop_reason:b.status;
 const raw=this.cl?b.content.find(x=>x.type==='text')?.text:b.output.find(x=>x.type==='message')?.content[0]?.text;
 let report=null;try{report=JSON.parse(raw).report}catch{}
 return {model,usage:u,usd,status,report,valid:!!report?.trim()&&status===(this.cl?'end_turn':'completed')};
 }}
class Run {
 constructor(name){
 this.provider=new Provider(name);this.name=name;this.path=dir+name+'.jsonl';this.cost={Q1:0,Q3:0};this.reserve={Q1:0,Q3:0};this.pending=new Set();this.done=new Set();
 if(existsSync(this.path))for(const x of read(this.path,'utf8').trim().split('\n').map(JSON.parse)){if(x.kind==='start')this.pending.add(x.id);else{this.pending.delete(x.id);this.done.add(x.id);this.cost[x.arm]+=x.usd}}
 assert(!this.pending.size,'unresolved request');
 this.queue=[];
 for(let repeat=1;repeat<=3;repeat++)for(const p of pairs)for(const arm of ['Q1','Q3'])for(let view=0;view<2;view++){
 const id=[p.pair_key,arm,repeat,view].join('/');
 if(!this.done.has(id))this.queue.push({id,arm,h:p.hashes[view],text:common.replace('VIEW',p.views[view])+prompts[arm]})}
 }
 log(x){append(this.path,JSON.stringify(x)+'\n',{flush:true})}
 async worker(){
 while(this.queue.length&&!this.stop){
 const {id,arm,h,text}=this.queue.shift(),reserve=(spec[this.name].price*32768+(this.provider.cl?20:10)*3000)/1e6;
 if(this.cost[arm]+this.reserve[arm]+reserve>5){this.stop=true;throw Error('budget guard')}
 this.reserve[arm]+=reserve;
 const start=Date.now();this.log({kind:'start',id,arm,h,promptHash:digest(text),start});
 try{
 const result=await this.provider.send(text,h);this.log({kind:'done',id,arm,ms:Date.now()-start,...result});
 this.cost[arm]+=result.usd;this.done.add(id);
 if(this.done.size%24===0)console.log(this.name,this.done.size,this.cost);
 if(!result.valid)console.log('incomplete',this.name,id,result.status);
 }catch(e){this.stop=true;throw e}finally{this.reserve[arm]-=reserve}
 }}
}
if(process.argv[2]==='--live'){
assert(process.env.OPENAI_API_KEY&&process.env.CLAUDE_API_KEY);
const runs=['GPT','Opus'].map(n=>new Run(n));
const jobs=await Promise.allSettled(runs.flatMap(r=>Array.from({length:4},()=>r.worker())));
for(const j of jobs)if(j.status==='rejected')console.error(j.reason.message);
for(const r of runs)console.log(r.name,r.done.size,r.cost);
}
