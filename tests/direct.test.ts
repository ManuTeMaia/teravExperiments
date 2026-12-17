import test from "node:test";
import assert from "node:assert/strict";
import { SessionReading as S } from "../src/direct.ts";
import { states } from "../src/model.ts";

test("merge two views before voting; missing evidence never means absence", () => {
  for (const a of states) for (const b of states) {
    assert.equal(S.merge(a,b),S.merge(b,a));
    assert.equal(S.merge(a,b)==="not_seen", a==="not_seen" && b==="not_seen");
    assert.equal(S.merge(a,b)==="present", a==="present" || b==="present");
    for (const c of states) {
      const v=S.vote([a,b,c]);
      assert.equal(v.single,a);
      assert.equal(v.anyPositive==="present",[a,b,c].includes("present"));
      assert.equal(v.stable,a===b && b===c);
    }
  }
  assert.equal(S.vote(["present","not_seen","uncertain"]).majority,"uncertain");
  assert.equal(S.vote(["not_seen","not_seen","present"]).majority,"not_seen");
  assert.equal(S.vote(["not_seen","not_assessable","not_seen"]).unanimous,"not_assessable");
});
