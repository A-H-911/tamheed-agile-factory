// S22 probe plugin for OpenCode v2 (D-253, spike S22). Test use only: load it from a throwaway
// project folder with a throwaway OpenCode profile, never from a live configuration.
// It records, per session id, which plugin signals arrive and when, and holds the first
// tool call of each session for HOLD_MS, to show whether OpenCode waits for the hook.
// The log goes next to this file, because plugins run inside the OpenCode service process.
import { appendFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const HOLD_MS = 2000;
const LOG = join(dirname(fileURLToPath(import.meta.url)), ".s22-log.jsonl");
const firstToolSeen = new Set();

function record(kind, sessionID, extra = {}) {
  appendFileSync(LOG, JSON.stringify({ t: Date.now(), kind, sessionID: sessionID ?? null, ...extra }) + "\n");
}

export default {
  id: "taf.spike.s22-probe",
  async setup(ctx) {
    record("plugin.setup", null);
    await ctx.session.hook("prompt", (event) => {
      record("session.prompt", event?.sessionID);
    });
    await ctx.tool.hook("execute.before", async (event) => {
      const sid = event?.sessionID;
      const first = !firstToolSeen.has(sid);
      const tag = (JSON.stringify(event?.input ?? "").match(/RUN[0-9]+/) ?? [null])[0];
      record("tool.before.start", sid, { tool: event?.tool, first, codemode: event?.codemode ?? null, tag });
      if (first) {
        firstToolSeen.add(sid);
        await new Promise((r) => setTimeout(r, HOLD_MS));
      }
      record("tool.before.end", sid, { tool: event?.tool, first });
    });
    await ctx.tool.hook("execute.after", (event) => {
      record("tool.after", event?.sessionID, { tool: event?.tool });
    });
    try {
      await ctx.event.subscribe((event) => {
        const p = event?.properties ?? event?.data ?? {};
        record("event:" + (event?.type ?? "unknown"), p.sessionID ?? p.info?.id ?? null);
      });
    } catch (err) {
      record("event.subscribe.failed", null, { error: String(err).slice(0, 200) });
    }
  },
};
