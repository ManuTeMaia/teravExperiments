import { createHash } from "node:crypto";
import {
  readFileSync,
  existsSync,
  appendFileSync,
  mkdirSync,
  writeFileSync,
  unlinkSync,
} from "node:fs";
import { limit, type Reader, type Result, type Task } from "./model.ts";

export type Pair = { pair_key: string; views: string[]; hashes: string[] };
export const variants = ["R0", "R1", "R2", "R3"];
export const digest = (b: Buffer | string) =>
  createHash("sha256").update(b).digest("hex");
export const lines = (path: string) =>
  readFileSync(path, "utf8")
    .split(/\r?\n/)
    .filter(Boolean)
    .map((s) => JSON.parse(s));
export const prompts = Object.fromEntries(
  ["protocol", "concise", "synthesis"].map((k) => [
    k,
    readFileSync("prompts/" + k + ".txt", "utf8"),
  ]),
);
export function sessionAllowed(r: Record<string, unknown>) {
  const d = r.decision as Record<string, unknown> | undefined;
  return (
    (r.initial_status === "verified" || r.initial_status === "requires_review") &&
    r.session_status === "verified" &&
    r.session_verified === true &&
    r.approved === true &&
    d?.session === "verified" &&
    d.privacy === true && d.quality === true && d.views === true &&
    [d.author, d.reason, d.finding, d.date].every(
      (v) => typeof v === "string" && v.trim().length > 0,
    ) &&
    Number.isFinite(Date.parse(String(d.date)))
  );
}

export function cohort(split: string, live: boolean): Pair[] {
  const rows = lines(
    "private/" + (live ? split + ".review" : "blind_index") + ".jsonl",
  ).filter((r) => r.split === split);
  if (
    rows.length !== (split === "technical" ? 12 : 60) ||
    new Set(rows.map((r) => r.pair_key)).size !== rows.length
  )
    throw Error("Incomplete or duplicate cohort");
  if (live) {
    const baseline = cohort(split, false);
    const audit = lines("private/" + split + ".audit.jsonl");
    if (
      rows.some(
        (r, i) =>
          r.pair_key !== baseline[i].pair_key ||
          audit[i]?.pair_key !== r.pair_key ||
          audit[i].initial_status !== r.initial_status ||
          audit[i].version !== r.version ||
          audit[i].code !== r.code ||
          JSON.stringify(audit[i].hashes) !== JSON.stringify(r.hashes) ||
          JSON.stringify(r.views) !== JSON.stringify(baseline[i].views),
      )
    )
      throw Error("Review differs from frozen selection");
  }
  const seen = new Set<string>();
  return rows.map((r) => {
    if (
      !/^[a-f0-9]{12}$/.test(r.pair_key) ||
      r.species !== "Cat" ||
      r.views.length !== 2 ||
      r.views[0] !== "LL" ||
      !["DV", "VD"].includes(r.views[1])
    )
      throw Error("Invalid pair");
    if (live) {
      if (
        !sessionAllowed(r) ||
        r.hashes?.length !== 2
      )
        throw Error("Session and expert approval required");
      for (const hash of r.hashes) {
        if (seen.has(hash)) throw Error("Repeated frame");
        frame(hash);
        seen.add(hash);
      }
    }
    return { pair_key: r.pair_key, views: r.views, hashes: r.hashes ?? [] };
  });
}
function frame(hash: string) {
  if (!/^[0-9a-f]{64}$/.test(hash)) throw Error("Invalid digest");
  const b = readFileSync("private/images/" + hash + ".png");
  if (digest(b) !== hash) throw Error("Image changed");
  return b;
}
export type Rates = { input: number; output: number; ceiling: number };
export class Journal {
  file: string;
  rates: Rates;
  budget: number;
  spent = 0;
  reserved = 0;
  stopped = false;
  done = new Map<string, Result>();
  constructor(file: string, rates: Rates, budget: number) {
    this.file = file;
    this.rates = rates;
    this.budget = budget;
    if (
      ![rates.input, rates.output, rates.ceiling, budget].every(
        (n) => Number.isFinite(n) && n > 0,
      )
    )
      throw Error("Set positive prices, token ceiling and budget");
    const pending = new Set<string>();
    for (const entry of existsSync(file) ? lines(file) : []) {
      if (entry.kind === "start") pending.add(entry.id);
      else if (entry.kind === "done" && pending.delete(entry.id)) {
        this.done.set(entry.id, entry.result);
        this.spent += entry.usd;
        this.check(entry.result);
      } else throw Error("Invalid journal");
    }
    if (pending.size)
      throw Error("Unresolved request. Check provider usage before recovery.");
  }
  check(r: Result) {
    if (
      ![r.input, r.output].every((n) => Number.isSafeInteger(n) && n >= 0) ||
      r.input > this.rates.ceiling ||
      r.output > limit
    )
      throw Error("Usage outside configured bounds");
  }
  record(entry: object) {
    appendFileSync(this.file, JSON.stringify(entry) + "\n", { flush: true });
  }
  async invoke(reader: Reader, id: string, task: Task) {
    if (this.stopped) throw Error("Run halted");
    const cached = this.done.get(id);
    if (cached) return cached.answer.report;
    const { input, output, ceiling } = this.rates;
    const reserve = (input * ceiling + output * limit) / 1e6;
    if (this.spent + this.reserved + reserve > this.budget) {
      this.stopped = true;
      throw Error("Budget reserve exhausted");
    }
    this.reserved += reserve;
    const start = Date.now();
    this.record({
      kind: "start",
      id,
      start,
      reserve,
      vision: task.images.length,
      promptHash: digest(task.prompt),
    });
    try {
      const result = await reader.read(task);
      const usd = (result.input * input + result.output * output) / 1e6;
      this.check(result);
      this.record({
        kind: "done",
        id,
        result,
        usd,
        ms: Date.now() - start,
        sha: digest(JSON.stringify(result.answer)),
      });
      this.done.set(id, result);
      this.spent += usd;
      return result.answer.report;
    } catch (error) {
      this.stopped = true;
      throw error;
    } finally {
      this.reserved -= reserve;
    }
  }
}
export class Experiment {
  journal: Journal;
  reader: Reader;
  load: (hash: string) => Buffer;
  constructor(journal: Journal, reader: Reader, load = frame) {
    this.journal = journal;
    this.reader = reader;
    this.load = load;
  }
  async study(pair: Pair, v: string, c2 = false) {
    const id = pair.pair_key + "/" + v + "/";
    const groups = ["R0", "R2"].includes(v) ? [[0], [1]] : [[0, 1]];
    const reports = [];
    for (const group of groups) {
      const views = group.map((i) => pair.views[i]).join(", ");
      const prompt =
        "Feline thoracic radiographs. Image order: " +
        views +
        ". Do not infer history. Attribute each observation to its view. A finding not seen is not excluded.\n" +
        (v === "R0" || v === "R1" ? prompts.protocol : prompts.concise);
      const report = await this.journal.invoke(
        this.reader,
        id + group.join(""),
        {
          prompt,
          images: group.map((i) => this.load(pair.hashes[i])),
          final: false,
        },
      );
      reports.push({ views, report });
    }
    const prompt =
      prompts.synthesis +
      "\nStudy views in order: " +
      pair.views.join(", ") +
      "\n" +
      JSON.stringify(reports);
    await this.journal.invoke(this.reader, id + "text", {
      prompt,
      images: [],
      final: true,
    });
    if (c2)
      await this.journal.invoke(this.reader, id + "images", {
        prompt,
        images: pair.hashes.map((h) => this.load(h)),
        final: true,
      });
  }
}
export function plan(n: number, arms: string[], c2: boolean) {
  return {
    pairs: n,
    vision:
      n *
      arms.reduce(
        (s, v) => s + (["R0", "R2"].includes(v) ? 2 : 1) + Number(c2),
        0,
      ),
    text: n * arms.length,
  };
}
export async function execute(
  dir: string,
  reader: Reader,
  pairs: Pair[],
  arms: string[],
  model: string,
  rates: Rates,
  budget: number,
  workers: number,
  c2: boolean,
) {
  mkdirSync(dir, { recursive: true });
  const lock = dir + "/lock";
  writeFileSync(lock, String(process.pid), { flag: "wx" });
  try {
    const config = JSON.stringify({
      pairs,
      arms,
      model,
      rates,
      prompts,
      limit,
      effort: "medium",
      detail: "high",
      code: ["model", "experiment", "cli"].map((k) =>
        digest(readFileSync("src/" + k + ".ts")),
      ),
    });
    const path = dir + "/config.json";
    if (!existsSync(path)) writeFileSync(path, config, { flag: "wx" });
    if (readFileSync(path, "utf8") !== config)
      throw Error("Run changed. Use a new run name.");
    const journal = new Journal(dir + "/calls.jsonl", rates, budget);
    const experiment = new Experiment(journal, reader);
    const queue = pairs.flatMap((p) => arms.map((v) => ({ p, v })));
    const results = await Promise.allSettled(
      Array.from({ length: workers }, async () => {
        while (queue.length && !journal.stopped) {
          const { p, v } = queue.shift()!;
          await experiment.study(p, v, c2);
        }
      }),
    );
    console.log({ estimatedUsd: journal.spent, completed: journal.done.size });
    const fail = results.find((r) => r.status === "rejected");
    if (fail) throw fail.reason;
  } finally {
    unlinkSync(lock);
  }
}
