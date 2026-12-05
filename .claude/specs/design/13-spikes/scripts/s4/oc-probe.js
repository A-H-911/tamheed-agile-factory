// S4 probe plugin for OpenCode v2 (D-253, spike S4). Test use only: load it from a throwaway
// project folder with a throwaway OpenCode profile, never from a live configuration.
// It records the question tool's execute.before and execute.after payloads and the form and
// permission events, so that analyze-s4.py can check the answer shape, tell how each answer
// was given, and check that a form reply belongs to the question tool call (metadata.tool.id).
// The log goes next to this file, because plugins run inside the OpenCode service process.
import { appendFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const LOG = join(dirname(fileURLToPath(import.meta.url)), ".s4-oc-log.jsonl");
const EVENT_PREFIXES = ["form.", "permission."];

function record(kind, payload) {
  appendFileSync(LOG, JSON.stringify({ t: Date.now(), kind, payload }) + "\n");
}

// ctx.event.subscribe({types}) returns a stream in v2.4.3, not a callback API (S22 recorded nothing
// with a callback). Read it in the background; record why if the shape is something else.
async function readEvents(ctx) {
  try {
    const stream = ctx.event.subscribe({}); // all types; a types filter dropped form.created in a check
    if (stream && typeof stream[Symbol.asyncIterator] === "function") {
      record("event.subscribe.ok", { shape: "async-iterable" });
      for await (const ev of stream) {
        if (EVENT_PREFIXES.some((p) => String(ev?.type).startsWith(p))) record("event", ev);
      }
      return;
    }
    record("event.subscribe.unknown-shape", { type: typeof stream, keys: stream ? Object.keys(stream) : [] });
  } catch (err) {
    record("event.subscribe.failed", { error: String(err).slice(0, 300) });
  }
}

export default {
  id: "taf.spike.s4-probe",
  async setup(ctx) {
    record("plugin.setup", null);
    await ctx.tool.hook("execute.before", (event) => {
      if (event?.tool === "question") record("tool.before", event);
    });
    await ctx.tool.hook("execute.after", (event) => {
      if (event?.tool === "question") record("tool.after", event);
    });
    readEvents(ctx); // not awaited: setup must return
  },
};
