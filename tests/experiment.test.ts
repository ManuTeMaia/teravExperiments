import test from "node:test";
import assert from "node:assert/strict";
import { mkdtempSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { Experiment, Journal, plan, variants } from "../src/experiment.ts";
import type { Reader, Task } from "../src/model.ts";
const rates = { input: 1, output: 1, ceiling: 1000 };
const pair = {
  pair_key: "hidden",
  hashes: ["one", "two"],
  views: ["LL", "DV"],
};
class Fake implements Reader {
  tasks: Task[] = [];
  async read(t: Task) {
    this.tasks.push(t);
    return {
      answer: {
        report: "test",
        ...(t.final ? { state: "uncertain" as const } : {}),
      },
      input: 10,
      output: 10,
      reasoning: 0,
      model: "fake",
    };
  }
}
function file(t: import("node:test").TestContext) {
  const dir = mkdtempSync(join(tmpdir(), "terav-"));
  t.after(() => rmSync(dir, { recursive: true }));
  return join(dir, "log");
}
test("factorial plan, blinding, resume and C2", async (t) => {
  assert.deepEqual(plan(12, variants, false), {
    pairs: 12,
    vision: 72,
    text: 48,
  });
  assert.deepEqual(plan(60, variants, false), {
    pairs: 60,
    vision: 360,
    text: 240,
  });
  const path = file(t);
  const reader = new Fake();
  const make = () =>
    new Experiment(new Journal(path, rates, 2), reader, (h) => Buffer.from(h));
  for (const arm of variants) await make().study(pair, arm);
  assert.deepEqual(
    reader.tasks.map((t) => t.images.length),
    [1, 1, 0, 2, 0, 1, 1, 0, 2, 0],
  );
  for (const task of reader.tasks) {
    assert.doesNotMatch(task.prompt, /hidden/);
    if (!task.final) assert.doesNotMatch(task.prompt, /effusion/i);
  }
  await make().study(pair, "R0", true);
  assert.equal(reader.tasks.length, 11);
  assert.equal(reader.tasks[10].prompt, reader.tasks[2].prompt);
  assert.equal(reader.tasks[10].images.length, 2);
  await make().study(pair, "R0", true);
  assert.equal(reader.tasks.length, 11);
});
test("budget covers concurrent reservations", async (t) => {
  const j = new Journal(file(t), rates, 0.005);
  const reader = new Fake();
  const task = { prompt: "test", images: [], final: false };
  const a = j.invoke(reader, "a", task);
  await assert.rejects(j.invoke(reader, "b", task), /Budget/);
  await a;
  assert.equal(reader.tasks.length, 1);
});
test("ambiguous timeout blocks automatic retries", async (t) => {
  const path = file(t);
  const reader = {
    async read(): Promise<never> {
      throw Error("timeout");
    },
  };
  await assert.rejects(
    new Journal(path, rates, 1).invoke(reader, "a", {
      prompt: "x",
      images: [],
      final: false,
    }),
  );
  assert.throws(() => new Journal(path, rates, 1), /Unresolved/);
});

import { sessionAllowed } from "../src/experiment.ts";
test("expert confirmation and separate approval are both mandatory", () => {
  const decision = {session:"verified", privacy:true, quality:true, views:true,
    author:"expert", reason:"checked", finding:"uncertain", date:"2026-12-17T00:00:00Z"};
  const row = {initial_status:"requires_review", session_status:"verified",
    approved:true, session_verified:true, decision};
  assert.equal(sessionAllowed(row), true);
  for (const change of [{approved:false}, {initial_status:"rejected"}, {decision:null},
    {session_status:"requires_review"}, {decision:{...decision,reason:""}}])
    assert.equal(sessionAllowed({...row,...change}), false);
});
