import { readFileSync, readdirSync, mkdtempSync, rmSync } from "node:fs";
import assert from "node:assert/strict";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { cohort, digest, Journal, lines } from "../src/experiment.ts";
import { DirectControl } from "../src/direct.ts";
import type { Reader, Task } from "../src/model.ts";

class OfflineReader implements Reader {
  calls=0;
  frames=0;
  async read(task:Task) {
    assert.ok(task.final && [1,2].includes(task.images.length));
    assert.doesNotMatch(task.prompt,/Case-|[a-f0-9]{12}|PatientID|\.png/);
    this.calls++;
    this.frames+=task.images.length;
    return {answer:{report:"offline fixture",state:"uncertain" as const},
      input:0,output:0,reasoning:0,model:"fixture"};
  }
}
const dir=mkdtempSync(join(tmpdir(),"rx-local-"));
try {
  const pairs=cohort("technical",false);
  const folder="private/expert-technical/";
  const lookup=new Map(readdirSync(folder).filter(f=>f.endsWith(".png")).map(f=>[digest(readFileSync(folder+f)),f]));
  const audit=lines("private/technical.audit.jsonl");
  const reader=new OfflineReader();
  for (let pass=0;pass<2;pass++) {
    const journal=new Journal(join(dir,"offline.jsonl"),{input:1,output:1,ceiling:1000},1);
    const control=new DirectControl(journal,reader,h=>{
      const b=readFileSync(folder+lookup.get(h));
      assert.equal(digest(b),h);
      return b;
    });
    for(const [i,pair] of pairs.entries()){
      assert.equal(pair.pair_key,audit[i].pair_key);
      assert.deepEqual(pair.views,audit[i].views);
      for(const arm of ["Q0","Q0-Joint"] as const){
        const result=await control.run({...pair,hashes:audit[i].hashes},arm);
        assert.equal(result.majority,"uncertain");
      }
    }
    assert.equal(reader.calls,108);
    assert.equal(reader.frames,144);
    console.log({pass,pairs:pairs.length,mockCalls:reader.calls,images:reader.frames,resume:pass===1});
  }
} finally {rmSync(dir,{recursive:true,force:true})}
