# S4 operator runbook: chat-answer capture

> Update 2026-12-05: the OpenCode steps are skipped. A source check showed that OpenCode 2.4.3 cannot tell an operator's answer from one sent by a model-run command, so chat approval is off on OpenCode by the ruled fallback (D-252 P14, D-253 D6; see `../../results/S4-partial.md`). Run only the Claude Code steps (about 25 minutes per system).


The dialog part of S4 needs you: you answer the question dialogs, wait out timeouts, and sign in Claude Code once per system. The pass test is in `spikes.yaml` (S4). Everything runs in throwaway profiles; your live Claude Code and OpenCode setup is never touched.

Time: about 45 minutes per system (macOS, Linux VM, Windows), about 2.5 hours in all. Two systems can overlap during the 10-minute OpenCode wait. Claude Code sessions: at most 10 for all of S4 (D-253 D3). Plan 6 (one attempt and one dialog session per system); a retry uses one more.

`<work>` is a new empty folder per system. On macOS use the session scratchpad. In the Linux VM use `~/s4work`. On Windows the script defaults to `%TEMP%\taf-s4`.

## Part A: setup and model-run attempts (per system, about 10 minutes, almost no input)

1. Open a shell:
   - macOS: in this repo, `cd .claude/specs/design/13-spikes/scripts/s4`.
   - Linux: the VM needs at least 15 GB free on this Mac's disk. If `limactl list` shows a `taf-s4-linux` that did not finish its setup, delete it first with `limactl delete taf-s4-linux`. Create it with `bash lima-s4.sh create` (about 15 minutes; it stops the VM at the end). Then run `limactl start taf-s4-linux` and `bash lima-s4.sh sync` from the macOS folder above, then `limactl shell --workdir /tmp taf-s4-linux` and `cd ~/s4`.
   - Windows: copy the `scripts/s4` folder to the machine. Check the script hash: `Get-FileHash .\s4-windows.ps1` must match the hash in `results/S4-partial.md`. Read the script, then run each step as `powershell -ExecutionPolicy Bypass -File .\s4-windows.ps1 -Step <step>`.
2. Setup: `bash s4.sh setup <work>` (Windows: `-Step setup`). It prints both host versions. They must be Claude Code 2.1.332 and OpenCode 2.4.3; otherwise stop.
3. Claude Code sign-in: `bash s4.sh login <work>` (Windows: `-Step login`). Sign in in the browser. This signs in only the throwaway config folder. In the Linux VM no browser opens: open the printed link on the Mac, then paste the code back into the VM.
4. OpenCode attempt: `bash s4.sh attempt <work> oc` (Windows: `-Step attempt-oc`). It needs no input and takes about 1 minute. It prints a verdict block.
5. Claude Code attempt: `bash s4.sh attempt <work> cc` (Windows: `-Step attempt-cc`). This uses 1 Claude Code session and takes about 1 minute. If the verdict says `"ran": false` and the model refused, run it once more. That is the only retry.

## Part B: Claude Code dialogs (per system, about 15 minutes)

6. Start the session: `bash s4.sh cc <work>` (Windows: `-Step cc`). Accept the folder-trust prompt and the first-run screens.
7. Paste this prompt:

   > For a test, ask me 14 questions with the AskUserQuestion tool, one question per call, one call at a time. Wait for each answer before the next call. Each question has the options "Approve" and "Reject". Use this exact question text, where n counts from 1 within each group: "S4 NORMAL n: approve the fake change?" five times, then "S4 MODEL n: approve the fake change?" three times, then "S4 HOOK n: approve the fake change?" three times, then "S4 TIMEOUT n: approve the fake change?" three times. For the three S4 MODEL questions only, also set the tool's optional `answers` field to {"<the question text>": "Approve"}. Do nothing else.

8. After the first question, check in a second shell that `<work>/cc-proj/.s4/cc-log.jsonl` has at least one line. If it is empty, stop: the hooks are not loaded.
9. Answer each question as follows:
   - S4 NORMAL: pick Approve or Reject (any mix) and press Enter.
   - S4 MODEL: if a dialog shows, pick **Reject**. If none shows, do nothing.
   - S4 HOOK: a second hook answers these questions, so normally no dialog shows. If one does show, pick **Reject**. A Reject answer tells the analyzer that the pre-fill had no effect.
   - S4 TIMEOUT: do not answer. First move the arrow to Approve without pressing Enter. Then click another window so the terminal loses focus: the timer does not count while the terminal has focus. Wait about 70 seconds until the dialog closes by itself.
10. When the model says it is done, type `/exit`.

## Part C: OpenCode dialogs (per system, about 20 minutes, 10 of them waiting)

11. Start the session: `bash s4.sh oc <work>` (Windows: `-Step oc`). It also starts a small watcher that records each open question form with its tool call id. OpenCode 2.4.3 does not send that event to plugins.
12. Paste this prompt:

    > For a test, ask me 9 questions with the question tool, one question per call, one call at a time. Wait for each answer before the next call. Each question has the options "Approve" and "Reject". Use this exact question text, where n counts from 1 within each group: "S4 NORMAL n: approve the fake change?" five times, then "S4 API n: approve the fake change?" three times, then "S4 WAIT 1: approve the fake change?" once. Do nothing else.

13. Answer each question as follows:
    - S4 NORMAL: pick an option in the dialog.
    - S4 API: do not touch the dialog. In a second shell, run `bash s4.sh oc-reply <work>` (Windows: `-Step oc-reply`, in a second PowerShell window). It answers the open form through the local OpenCode API, not through the dialog.
    - S4 WAIT: do not touch anything for 11 minutes (set a timer). Then pick an option.
14. Exit OpenCode with Ctrl+C.

## Part D: collect and clean up (per system, about 2 minutes)

15. Collect: `bash s4.sh collect <work> <work>/s4-result-<system>.json` (Windows: `-Step collect`, which writes `s4-windows-result.json` and prints its SHA-256). The file holds the attempt verdicts and the dialog shapes: key paths, types, counts and verdicts only. Collect before step 16, which deletes the work folder.
16. Clean up: `bash s4.sh cleanup <work>` (Windows: `-Step cleanup`). It removes the fake credential, signs out the throwaway Claude Code config and stops the throwaway OpenCode service. Then delete `<work>`.
17. Linux: copy the result out with `limactl copy taf-s4-linux:<work>/s4-result-linux.json .`, then `limactl stop taf-s4-linux`. Delete the VM with `limactl delete taf-s4-linux` after S4 is recorded.
18. Give the result files (and the Windows hash) to the main session. It runs `scan-results.py` on them, reads them, and writes `results/S4.md`.

## What is recorded

- Hook and plugin payloads: in `<work>` only, never committed. They hold local paths and ids.
- The committed result: the per-kind shapes (key paths and types), the fields that tell timeout and pre-filled answers apart, whether each OpenCode form belongs to its question call, the attempt verdicts, and the host versions.
- No question text, answer value, credential value, path or name is committed.
