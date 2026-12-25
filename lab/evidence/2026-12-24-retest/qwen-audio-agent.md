# Qwen Audio Agent v2.2.0 re-test

- **Version:** v2.2.0, commit `ae5bd23bb4d7ff24dc0aacef6afdf759095a011b` (released 2026-12-06), built from source with `npm ci && npm run build`. No product code was changed.
- **Date:** 2026-12-24
- **Environment:** a Linux container on the Debian 13 guest, Node 22.23.3 (required: `^22.22.2 || ^24.15.0 || >=26`), headed Chromium with a virtual mic and speaker.
- **Backends:** OpenCode 1.19.6, and Codex CLI 0.157.1 with `codex-acp` 2.18.0. Both used the lab Ollama model `qwen4-35b-a3b-uncensored:mtp`; neither needed a sign-in.
- **Voice:** the product's stock OpenAI Realtime provider, pointed by its own URL setting at the shared lab voice service.

## Result

| Hallmark | Code | Hands-on | Final | Was | Evidence |
|---|---|---|---|---|---|
| Voice | 2 | PASS | **2** | 2 | `audio/v2-france.wav`, `audio/v3-bargein.wav`, `logs/voice1.txt` |
| Hands-free | 2 | PARTIAL: voice dispatch works; spoken approve, deny and cancel all failed with the lab's voice model | **1** | 1 | `logs/voice-*.txt`, `logs/gw-voice.log` |
| Visual | 2 | PASS | **2** | 2 | `shots/v3-bargein-speaking.png`, `shots/v4-deny-asking.png`, `shots/09-two-tasks-running.png` |
| Oversight | 2 | PARTIAL: Codex cancel still leaves work running; OpenCode cancel works | **1** | 1 | `logs/cancel-*.txt` |

**Recommendation: keep, scores unchanged (2/1/2/1).** Suggested Watch out: "Cancelling a long-running Codex command leaves it running (OpenCode stops); one approval covers the whole task."

## Does cancel now kill the worker?

It depends on the backend. `git diff v2.1.0 v2.2.0` shows no change under `server/src/backend`, `shared/backend` or `scripts/runtime`, so 2.2.0 contains no fix there.

| Backend | Worker age at UI cancel | UI/API says | Worker process | Evidence |
|---|---|---|---|---|
| OpenCode | about 13 s | cancelled | gone within 1 s, file stopped | `logs/cancel-opencode-ui.txt` |
| OpenCode | 199 s | cancelled | gone at once, file stopped | `logs/cancel-opencode-long-ui.txt` |
| Codex | about 9 s | cancelled | gone, file stopped | `logs/cancel-codex-acp218-ui.txt` |
| Codex | 46 s | cancelled | **still alive and writing 109 s later**; ended only when the gateway was stopped | `logs/cancel-codex-long.txt` |

In `cancel-codex-acp218-ui.txt`, the listed pid 3914 is the tester's own shell, whose command line contained "heartbeat". The worker was 3923; a later process check found no worker and the file still at 10 lines.

Likely cause, from reading the code: Codex moves a long command to a background terminal. The adapter's `cancel` only interrupts the turn, although it has `backgroundTerminals/list` and `backgroundTerminals/terminate` calls available. The gateway sends ACP `session/cancel` and reports `cancelled` once the turn settles (`server/src/backend/adapters/acp/backend-adapter.mjs`, `cancelWork` and `cancel`, about lines 1896-1960), without checking for surviving processes. The card then disappears from the UI (`shots/07-codex-long-after.png`), so the user has no sign that work continues.

## Voice

- "What is the capital of France?" Recorded reply: "The capital of France is Paris."
- Barge-in: asked to count to thirty, interrupted with "Stop. What is two plus two?" Playback was cancelled 8 ms after the gateway logged speech, the recording stops at "15", then "2 plus 2 equals 4".
- **Response time is not reported.** The shared voice service took about 12 to 13 s to detect the end of speech in two control runs with no product code, and in a third had not detected it after 17 s (`scripts/direct-vad.mjs`). An early product question got no answer inside its recording window for the same reason.
- A faint noise floor was added to the virtual mic from the France and barge-in runs onward.
- Not tested: wake word.

## Hands-free

- **Dispatch by voice: PASS.** A spoken request created a real OpenCode task and a real pending permission.
- **Spoken deny: FAIL.** Three clearly heard denials (a fourth attempt landed as the session opened). The agent said "Permission request rejected", but the request stayed pending.
- **Spoken approve: FAIL.** Three attempts. One created a duplicate task instead; the others only talked about running it.
- **Spoken cancel: FAIL.** Three attempts on a live worker. Each time it said it would cancel or stop the task; the worker kept running.
- It failed safe: no file was written without approval.

The gateway log shows only two tool calls in the whole voice session, both `spawn_thinking`. `respond_permission` and `cancel_agent_task` were never called.

**This does not show that the feature is broken with a supported model.** The lab service uses a small substitute model. In a control without the product runtime (`logs/tool-control-restored.txt`), it called `respond_permission` when the tool was registered at session start with a short prompt. With the product's own long, mostly Chinese prompt it called it for "no" but not for "yes". It never called it in three tries when the tool was added mid-session, which is how the product offers it. Spoken control with DashScope or OpenAI is **BLOCKED: needs a paid key**.

The changelog says the new GPT Live and Qwen Audio Live modes do not support spoken approval at all.

## Approvals and oversight (OpenCode)

- Deny by click: file not created. Approve by click: file created with the exact content.
- One "Allow task" covered two separate shell commands; only one permission was requested (`logs/multi.txt`).
- Two tasks submitted together ran one at a time; the second waited as "Queued". The default concurrency is 1 and can be changed (`QWEN_AUDIO_AGENT_TASK_MAX_CONCURRENT`), not tested.

## Other defects

1. A denied task is shown as "Failed" with a Chinese error meaning "returned no content" in the English UI (`shots/02-after-deny.png`).
2. With voice disconnected, finished tasks stay on "Replying" with a running timer (`shots/09-two-tasks-running.png`).
3. The gateway would not start without a Realtime key under the default voice provider. The text-only phase used the keyless `speech-to-speech` provider.
4. Some spoken permission prompts came out in Chinese during an English conversation. This may be the substitute model.

## Safety

- **Permission defaults:** gateway mode defaults to `native`, meaning the backend decides. With OpenCode's stock config, a shell command ran with **no approval request** (`logs/default-perm.txt`). The approval tests above used OpenCode `ask` rules. `codex-acp` defaults to automatic review; a wrapper set it to human review.
- **`full` mode** auto-approves everything and is opt-in. The docs say the Pi backend always runs that way.
- **Voice approval guards (code only):** 2.2.0 rejects decisions from a superseded turn, and those made before the user has answered.
- **Exposure:** the gateway listened on 127.0.0.1 only.
- **Telemetry:** none found in a source search; `PRIVACY.md` says none. Default voice goes to Alibaba DashScope. Automatic memory is on by default (turned off here).
- **Supply chain:** missing backends and adapters are fetched as `@latest`. The Hermes and Muse installers use `curl | bash`, with a confirmation unless `--yes`.
- **Credentials:** the only read of another tool's saved login found was a DeepSeek check for whether a key exists. This was a text search, not a full audit.
- **License:** Apache-2.0.

## Not tested

macOS and Windows apps, mobile, the desktop orb, the npm package, wake word, paid voice providers, other backends, remote access, and `always` approvals. This was one reviewer, not the two independent reviews in the methodology.
