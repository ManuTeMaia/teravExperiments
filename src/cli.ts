import { parseArgs } from "node:util";
import { cohort, execute, plan, variants } from "./experiment.ts";
import { OpenAIReader } from "./model.ts";

async function main() {
  const { values: v } = parseArgs({
    args: process.argv.slice(3),
    options: {
      split: { type: "string", default: "technical" },
      variants: { type: "string", default: variants.join(",") },
      run: { type: "string" },
      live: { type: "boolean" },
      c2: { type: "boolean" },
      "budget-usd": { type: "string" },
      concurrency: { type: "string", default: "1" },
      first: { type: "string" },
    },
  });
  const arms = v.variants!.split(",");
  const workers = Number(v.concurrency);
  if (
    !["pilot", "technical"].includes(v.split!) ||
    arms.some((a) => !variants.includes(a)) ||
    new Set(arms).size !== arms.length ||
    !Number.isInteger(workers) ||
    workers < 1 ||
    workers > 4
  )
    throw Error("Invalid split, variants or concurrency");
  const pairs = cohort(v.split!, !!v.live);
  const n = Number(v.first ?? pairs.length);
  if (!Number.isInteger(n) || n < 1 || n > pairs.length)
    throw Error("Invalid sample size");
  console.log({
    live: !!v.live,
    split: v.split,
    arms,
    ...plan(n, arms, !!v.c2),
  });
  if (!v.live) return;
  const env = process.env;
  if (
    !env.OPENAI_API_KEY ||
    !env.OPENAI_MODEL ||
    !v.run ||
    !/^[a-zA-Z0-9_-]+$/.test(v.run)
  )
    throw Error("Set model, key and --run");
  await execute(
    "runs/" + v.run,
    new OpenAIReader(env.OPENAI_MODEL),
    pairs.slice(0, n),
    arms,
    env.OPENAI_MODEL,
    {
      input: Number(env.INPUT_USD_PER_MILLION),
      output: Number(env.OUTPUT_USD_PER_MILLION),
      ceiling: Number(env.INPUT_TOKEN_CEILING),
    },
    Number(v["budget-usd"]),
    workers,
    !!v.c2,
  );
}
main().catch((e) => {
  console.error(e.message);
  process.exitCode = 1;
});
