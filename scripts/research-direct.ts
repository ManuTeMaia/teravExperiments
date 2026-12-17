import {readFileSync,writeFileSync,mkdirSync,unlinkSync,existsSync,readdirSync} from "node:fs";
import assert from "node:assert/strict";
import {digest,Journal,lines} from "../src/experiment.ts";
import {DirectControl,directPrompt} from "../src/direct.ts";
import {OpenAIReader} from "../src/model.ts";
const dir="runs/research-direct-technical-01";
const path="private/technical.audit.jsonl";
const folder="private/expert-technical/";
const model="gpt-6.2-sol";
const rates={input:2.5,output:10,ceiling:32768};
const budget=5;
const audit=digest(readFileSync(path));
assert.equal(audit,"143343c958ca4908a6a8947f77c143511de7afc2f1d3894652ce3f445fd79e70");
const lookup=new Map(readdirSync(folder).filter(n=>/^frame-\d+\.png$/.test(n)).map(n=>[digest(readFileSync(folder+n)),n]));
function load(h:string){
 const b=readFileSync(folder+lookup.get(h));
 assert.equal(digest(b),h);return b;
}
const pairs=lines(path).map(({code,views,hashes,initial_status,split})=>{
 assert.equal(split,"technical");
 assert.ok(["verified","requires_review"].includes(initial_status));
 hashes.forEach(load);
 if(code==="Case-004") hashes.reverse();
 return {pair_key:code,views,hashes,initial_status};
});
assert.equal(pairs.length,12);
const config=JSON.stringify({audit,pairs,model,budget,rates,directPrompt,effort:"medium",detail:"high",researchOnly:true,
 correction:"Case-004: swap image order for lateral then frontal based on visual inspection, DV from tags unconfirmed",
 code:["src/model.ts","src/experiment.ts","src/direct.ts","scripts/research-direct.ts"].map(f=>digest(readFileSync(f)))});
if(process.argv[2]!=="--live"){ console.log("Local check",pairs.length);process.exit(0) }
assert.ok(process.env.OPENAI_API_KEY && process.env.OPENAI_MODEL===model);
mkdirSync(dir,{recursive:true,mode:0o700});
writeFileSync(dir+"/lock",String(process.pid),{flag:"wx"});
try{
 const file=dir+"/config.json";
 if(!existsSync(file))writeFileSync(file,config,{flag:"wx"});
 assert.ok(readFileSync(file,"utf8")===config,"Run changed");
 const j=new Journal(dir+"/calls.jsonl",rates,budget);
 const c=new DirectControl(j,new OpenAIReader(model),load);
 const queue=pairs.slice();
 const worker=async()=>{
  while(queue.length&&!j.stopped){
   const p=queue.shift()!;
   const result={singleViews:await c.run(p,"Q0"),joint:await c.run(p,"Q0-Joint")};
   const target=dir+"/"+p.pair_key+".json";
   if(!existsSync(target))writeFileSync(target,JSON.stringify(result),{flag:"wx"});
   console.log(p.pair_key,j.done.size,j.spent.toFixed(4));
  }
 };
 const jobs=await Promise.allSettled(Array.from({length:4},worker));
 console.log("completed",j.done.size,"upper estimate",j.spent);
 for(const job of jobs) if(job.status==="rejected")throw job.reason;
}finally{unlinkSync(dir+"/lock")}
