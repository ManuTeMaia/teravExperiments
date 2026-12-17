import { Journal, type Pair } from "./experiment.ts";
import { states, type Reader, type State } from "./model.ts";

export const directPrompt =
  "Feline thoracic radiographs. Is pleural effusion visible? Report evidence by view, limitations and conflicts. Do not infer history. A positive observation is not cancelled by a negative view. Use not_seen only for an adequately assessed region; nonvisualization does not rule out disease. Return present, not_seen, uncertain or not_assessable.";

export class SessionReading {
  static merge(a: State, b: State): State {
    if (a === "present" || b === "present") return "present";
    if (a === "uncertain" || b === "uncertain") return "uncertain";
    return a === "not_seen" && b === "not_seen" ? "not_seen" : "not_assessable";
  }

  static vote(results: [State, State, State]) {
    const yes = results.filter(x => x === "present").length;
    const no = results.filter(x => x === "not_seen").length;
    const fallback = (yes && no) || results.includes("uncertain") ? "uncertain" : "not_assessable";
    const count = (threshold: number): State =>
      yes >= threshold ? "present" : no >= threshold ? "not_seen" : fallback;
    return { single: results[0], majority: count(2), unanimous: count(3),
      anyPositive: yes ? "present" : count(3), stable: new Set(results).size === 1 };
  }
}

export class DirectControl {
  private journal: Journal;
  private reader: Reader;
  private load: (hash: string) => Buffer;
  constructor(journal: Journal, reader: Reader, load: (hash: string) => Buffer) {
    this.journal = journal;
    this.reader = reader;
    this.load = load;
  }
  async run(pair: Pair, arm: "Q0" | "Q0-Joint") {
    const images = pair.hashes.map(this.load);
    if (images.length !== 2 || pair.views.length !== 2 || pair.views[0] !== "LL" ||
      !["DV","VD"].includes(pair.views[1])) throw Error("Invalid views");
    const read = async (repeat: number, indices: number[]) => {
      const id = [pair.pair_key, arm, repeat + "-" + indices.join("")].join("/");
      await this.journal.invoke(this.reader, id, {
        prompt: directPrompt + "\nImage order: " + indices.map(i=>pair.views[i]).join(", "),
        images: indices.map(i=>images[i]), final: true
      });
      const value = this.journal.done.get(id)?.answer.state;
      if (!value || !states.includes(value)) throw Error("Missing state");
      return value;
    };
    const once = async (i: number) => arm === "Q0-Joint" ? read(i,[0,1]) :
      SessionReading.merge(await read(i,[0]), await read(i,[1]));
    const repeats: [State,State,State] = [await once(1), await once(2), await once(3)];
    return { repeats, ...SessionReading.vote(repeats) };
  }
}
