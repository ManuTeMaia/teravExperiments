export const states = [
  "present",
  "not_seen",
  "uncertain",
  "not_assessable",
] as const;
export type State = (typeof states)[number];
export type Task = { prompt: string; images: Buffer[]; final: boolean };
export type Answer = { report: string; state?: State };
export type Result = {
  answer: Answer;
  input: number;
  output: number;
  reasoning: number;
  model: string;
};
export interface Reader {
  read(task: Task): Promise<Result>;
}
export const limit = 3000;
export class OpenAIReader implements Reader {
  model: string;
  constructor(model: string) {
    this.model = model;
  }
  async read(task: Task): Promise<Result> {
    const properties = {
      report: { type: "string" },
      ...(task.final ? { state: { type: "string", enum: states } } : {}),
    };
    const response = await fetch("https://api.openai.com/v1/responses", {
      method: "POST",
      signal: AbortSignal.timeout(180000),
      headers: {
        Authorization: "Bearer " + process.env.OPENAI_API_KEY,
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        model: this.model,
        store: false,
        reasoning: { effort: "medium" },
        max_output_tokens: limit,
        input: [
          {
            role: "user",
            content: [
              { type: "input_text", text: task.prompt },
              ...task.images.map((img) => ({
                type: "input_image",
                detail: "high",
                image_url: "data:image/png;base64," + img.toString("base64"),
              })),
            ],
          },
        ],
        text: {
          format: {
            type: "json_schema",
            name: "reading",
            strict: true,
            schema: {
              type: "object",
              properties,
              required: Object.keys(properties),
              additionalProperties: false,
            },
          },
        },
      }),
    });
    if (!response.ok) throw Error("OpenAI HTTP " + response.status);
    const body = (await response.json()) as any;
    if (body.status !== "completed") throw Error("Incomplete response");
    const answer = JSON.parse(
      body.output.find((o: any) => o.type === "message").content[0].text,
    );
    if (
      typeof answer.report !== "string" ||
      !answer.report.trim() ||
      (task.final && !states.includes(answer.state))
    )
      throw Error("Invalid response");
    return {
      answer,
      input: body.usage.input_tokens,
      output: body.usage.output_tokens,
      reasoning: body.usage.output_tokens_details?.reasoning_tokens ?? 0,
      model: body.model,
    };
  }
}
