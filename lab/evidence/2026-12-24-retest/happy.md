# Happy: hands-on re-test, 2026-12-24

**Versions.** CLI `happy@1.2.8` from npm (tag `cli-1.2.8`, commit `5005f122e`, 2026-12-07; npm signatures verified). Relay server: `packages/happy-server` run from the same tag. Web client: see below. Also read: `main` at `ec72c10f5` (2026-12-24).
npm's `latest` is now **1.2.9** (2026-12-21, no GitHub release seen). Its source diff from 1.2.8 doesn't touch the files behind the defects below. They are also unchanged on `main`. 1.2.9 was not run.

**Environment.** Debian 13 arm64 guest, a Linux container; headed Chromium at 412x915 with touch. Agents: OpenCode 1.19.6 through `happy acp opencode`, and Codex CLI 0.157.1 through `happy codex`, both on the lab's Ollama `qwen4-35b-a3b-uncensored:mtp`. The host was heavily loaded (load 21 to 56), so no latency is reported.

## Which web client was tested

- The web client's source is **not in the repository at `cli-1.2.8`**. Commit `e46a907d2` (2026-11-05, "Remove legacy React Native packages") deleted `packages/happy-app`. The repo now has native iOS and Android apps only, though its README still says "web".
- What still ships is the hosted bundle at `https://app.happy.engineering`, last modified **2026-10-17** (`index-4798713e….js`). **That is the build I tested.** I read its source at `b5acacffc`, the last commit that contains it, which is slightly newer than the bundle.
- It has a Server setting. I pointed it at my own server on `127.0.0.1:3005`, where the anonymous local keypair was created. No hosted account was made.
- **The native iOS and Android apps, which are the current clients, were not run.** Statements about them come from code.

## Disclosed setup

- Self-hosted server: PGlite, bound to 127.0.0.1, random master secret, no ElevenLabs key (`drivers/srv.sh`).
- The browser was allowed to reach only loopback and the static files on app.happy.engineering. Everything else was blocked and logged (`blocked-outbound-requests.txt`). Chromium's local-network check was turned off.
- Codex needed a small model-name proxy (`drivers/modelproxy.mjs`). The client always sends a GPT model ID, overriding both `--model` and Codex's own config. This changes the model endpoint, not Happy.
- OpenCode was configured to ask for bash and edit.
- Codex's sandbox can't start in this container, so an approved command asks a second time to run unsandboxed.

## Results

| Hallmark | Code | Hands-on | Final | Evidence |
|---|---|---|---|---|
| Voice | 2 | BLOCKED: needs an ElevenLabs key/agent or a Happy hosted account | **2, from code only** | `voice-attempt.txt`, `28-voice-default.png` |
| Hands-free | 1 | BLOCKED (same reason) | **1, from code only** | source references below |
| Visual | 2 | PASS for session state; voice states not seen | **2** | `05`, `08`, `14`, `24`, `25` |
| Oversight | 2 | PARTIAL: dispatch, monitoring, approve and deny pass; abort is defective | **2, marginal** | `codex-approve-deny.txt`, `abort-*.txt`, `archive-and-dispatch.txt`, `35-dispatch-done.png` |

### Oversight steps

| Step | Result |
|---|---|
| Two live agents on one phone screen (OpenCode and Codex) | PASS |
| Approve, OpenCode and Codex | PASS: the file appeared only after "Yes" |
| Deny, OpenCode and Codex | PASS: the file was never created |
| Start a new Codex agent from the phone | PASS: fixed `calc.py`, `add(2,3)` prints 5; both unsandboxed requests came to the phone first |
| Abort a running command, OpenCode | Command stopped within 1 s (2 of 2), **but the Happy CLI crashed both times** |
| Abort a running command, Codex | **FAIL, 3 of 3**: the app shows "online" (idle), the process lives and the heartbeat keeps growing |
| Archive the Codex session | PASS: this killed the leftover process, so it is a workaround |

Claude Code, the main agent Happy is used with, was not tested (needs a login). September's Claude cancel stopped text generation, not a running command.

## The voice assistant: approve, deny, cancel?

| Client | Tools the assistant has | Approve/deny | Cancel a task |
|---|---|---|---|
| Native iOS and Android, at `cli-1.2.8` and on `main` | `listConversations`, `readConversation`, `message`, `navigate` | **No** | **No** |
| Hosted web client (October build) | `sendMessageToSession`, `processPermissionRequest` | Yes in code, never exercised | **No** |

- Native: `packages/happy-ios/Sources/HappyCore/Call/CallTools.swift:8-15` says there is "no tool for permissions or questions". The prompt the app sends says "You can't approve permissions or answer an agent's questions… tell the person to answer it in the app" (`CallTools.swift:107`; Android `CallTools.kt:118`).
- Web: `realtimeClientTools.ts:49` calls the real `sessionAllow` and `sessionDeny`; the tool name is also in the deployed bundle.
- `docs/voice-architecture.md` (last changed 2026-03-26) describes the old assistant and is out of date.

**The list's current description, "approves or denies permissions", is wrong for the current apps.**

What voice needs:

- **Native:** connects straight to a public ElevenLabs agent whose ID is built into the app. 20 free minutes per 30 days, counted on the phone; the docs describe a $20/month subscription with 2 hours.
- **Web:** Happy's hosted server, or your own server with `ELEVENLABS_API_KEY`, or your own ElevenLabs agent ID. There is no local speech path.
- **Tried:** with the default setting the web client tried to reach Happy's hosted server (blocked). With "Use Custom Server for Voice" on, my server answered HTTP 500; the route returns that when no ElevenLabs key is set (`voiceRoutes.ts:110-112`).

The 2 for voice rests on code: open microphone during a call, spoken replies, and interruption allowed. A call starts with a tap; there is no wake word. A strict reading of the rubric could give 1.

## Defects

1. **Abort leaves Codex commands running while the app shows idle.** Happy sends only `turn/interrupt`. A control run of Codex without Happy shows the interrupt alone leaves the process alive, and Codex's `thread/backgroundTerminals/clean` then kills it (`control-codex-without-happy.txt`). Happy never calls that. It also records the turn as "completed", not aborted (`codexAppServerClient.ts`, `thread/status/changed` handler).
2. **Abort crashes the CLI for ACP agents.** `AcpBackend.ts:1247` reports a user cancel as `stopped`; `runAcp.ts:820` treats that as the agent dying, and the process exits 1 with an unhandled error. The app still showed "online" about 20 s later.
3. **Blind approvals for ACP agents.** The card shows "execute / Ran", never the command, even in the detail view (`08`, `09`). `AcpBackend.ts:580` reads `input`, `arguments` or `content`, and the log shows `input= {}`. ACP's field is `rawInput`.
4. **Codex's request to run outside the sandbox looks the same as a normal one** (`21`). `runCodex.ts:652` forwards only the command and folder.
5. Minor: finished tool rows keep a running spinner; `happy --version` opens the sign-in prompt.

## Safety checklist

- **Permission defaults:** Codex starts in `auto` (asks when unsure, workspace sandbox), not yolo (`runCodex.ts:92`). Claude's own setting is left alone. ACP agents follow their own config.
- **Telemetry: on by default.** The web client posted to PostHog on first load, before any account or consent. The switch is in Settings > Account (`31`). `analyticsOptOut` defaults to false in the web and iOS source. No PostHog code in the CLI bundle.
- **Self-hosting is not fully private with the hosted web client.** It still tried PostHog, RevenueCat (including the account ID), Stripe and Cloudflare. By default its voice button signs your account key in to Happy's hosted server; the Server screen does say voice contacts Happy Cloud.
- **Credentials:** the key file is mode 0600. `happy connect` uploads Claude, Codex or Gemini OAuth tokens to the Happy server; it is optional and was not used.
- **Exposure:** `happy server` binds to 127.0.0.1; the standalone server and Dockerfile default to 0.0.0.0.
- **Supply chain:** npm provenance is present for the CLI. The package bundles prebuilt ripgrep and difftastic binaries.
- **License:** MIT.

## Not tested

Any voice audio, barge-in or spoken approval; the native apps; Claude Code; push notifications; the desktop app; CLI 1.2.9; the published `happy-server-self-host` 1.1.11 package (June 2026).

## Recommendation

**Keep in Mission Control, still Partial, scores 2 / 1 / 2 / 2.** Change the text:

- Remove the claim that voice approves or denies permissions; the current apps can't.
- Say the web client is a legacy hosted build whose source has left the repository.
- Watch out: "Abort can leave Codex commands running; voice needs ElevenLabs, paid after 20 minutes; analytics on".

If the list requires cancel to stop the process for a 2 in oversight, Happy drops to 1 for Codex and would no longer meet the Mission Control bar. I kept 2 because dispatch, live monitoring and approvals all worked, and archiving a session does stop its process.
