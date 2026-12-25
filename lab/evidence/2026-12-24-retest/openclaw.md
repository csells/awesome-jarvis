# OpenClaw v2026.12.20 re-test

- **Version:** v2026.12.20, build 23b5b23, official npm package. sha512 matched the registry and release notes; SLSA provenance attestation present.
- **Date:** 2026-12-24. **Previous test:** v2026.11.4 on 2026-11-16 (2/1/2/2).
- **Environment:** Debian 13 amd64 a Linux container, Node 24.24.0, Google Chrome 159, lab Ollama `qwen4-35b-a3b-uncensored:mtp`, lab Realtime voice service. No messaging channels, accounts or paid keys.
- **Surface tested:** gateway, Control UI and browser Talk on Linux. Native macOS, iOS and Android apps were **not** run.

## Hallmarks

| Hallmark | Code | Hands-on (this run) | Final | Evidence |
|---|:---:|---|:---:|---|
| Voice | 2 | PARTIAL: spoken replies and barge-in PASS; browser Talk is click-to-start; wake word is native-app only and not tested | 2 (carried by docs plus the earlier Mac test) | `talk/barge2-out.wav`, `talk/barge2.log`, `talk/realtime-events.jsonl`, `talk/talk1.log` |
| Hands-free | 1 | FAIL for approve and deny; cancel not proven | 1 | `talk/approval-voice.log`, `talk/v3-after-no.png`, `talk/cancel-voice*.log` |
| Visual | 2 | PASS: live state, Subagents and Processes panels, approval cards. The orb is in the native apps and was not seen | 2 | `13-processes.png`, `17-subagents-panel.png`, `18-after-stop.png` |
| Oversight | 2 | PASS: real sub-agent, child approval, deny/allow file effects, Stop | 2 | `approval-log*.txt`, `subagent-log.txt`, `subagent-stop.log`, `process-stop.log` |

**The scores hold at 2/1/2/2.** Voice 2 depends on the native apps' wake word (`docs/nodes/voicewake.md`, `docs/platforms/mac/voicewake.md`) and interruption (`docs/nodes/talk/macos-relay.md:19`), not on this browser run.

## What happened

- **Default execution still auto-runs.** With untouched defaults the agent wrote `/root/auto-run-proof.txt` with no prompt. `openclaw exec-policy show` prints "auto · full · no approval prompts" (`02-default-autorun.png`, `03-permission-menu.png`). A per-session picker offers Read only, Ask me, Auto-review and Full access.
- **Approvals (Ask me).** Deny: file never created. Allow once: file created only after the click.
- **Child approval.** A sub-agent's request surfaced in the parent chat and the file appeared only after Allow.
- **Sub-agents.** `writer` created `poem.txt` with the exact line requested.
- **Stop.** Chat Stop ended the running worker (heartbeat frozen at 13 lines) and a background sub-agent (frozen at 247). A command that has moved to the background outlives the turn; the Processes panel stopped it (frozen at 124).
- **Talk.** Answered aloud. "Stop" while it was counting sent `response.cancel` and `conversation.item.truncate`, and playback stopped within about 2 s. The lab's voice model then resumed counting instead of answering; in another run the follow-up question was answered.
- **Spoken approval.** "Yes, I approve" and "No, deny that command" both left the prompt pending. This is by design: `docs/nodes/talk/realtime-sessions.md:191`.
- **Spoken cancel.** Three attempts failed. The lab voice model never called the offered `openclaw_agent_control` tool, so this is not proven to be an OpenClaw fault.

## Defects

1. After a spoken "no", the voice said the command "has been denied" while the approval was still pending (`talk/v3-after-no.png`). The words came from the lab voice model, but nothing in the UI corrects them.
2. In Ask me mode, commands with redirects or heredocs are refused outright as "not bindable", with no prompt (`06-after-allow.png`).
3. `speakerVoice: alfred` was ignored and `alloy` was sent to the custom endpoint.

## Safety

- The gateway listens on loopback only, requires a token (401 without one), and writes its config 0600.
- Shell commands run without approval by default.
- Self-learning is on by default and saves skills without review. During the Nerve session it announced "Learned: created `exec-approvals`" unprompted; "undo" reverts it (`../nerve/voice/14-voice-stop.png`).
- `openclaw security audit`: 1 critical (small model without a sandbox), 1 warning.
- Identifier-free install and update counts are sent by default; opt out with `update.checkOnStart: false`.

## Test adjustments

- Talk used the supported `talk.realtime.providers.openai.baseUrl`, pointed at a local relay. The relay logged events and mapped the voice name to `alfred`, because the lab service returns 422 for OpenAI voice names. OpenClaw itself was not modified.
- `contextTokens` raised from 32768 to 65536 to match the lab model.
- Reply latency was 1.4 to 30 s; direct probes of the lab service were also slow (1.4 to 24 s), so latency is not attributed to OpenClaw.

## Blocked or not tested

- BLOCKED: browser WebRTC Talk needs an OpenAI key; it is refused with a custom base URL.
- Not tested: native apps, wake word, orb, messaging channels, ACP or Codex workers, sandboxed execution, upgrade from v2026.11.4.

## Recommendation

**Keep in Jarvis Agents at 2/1/2/2, Partial.** Keep the note "Auto-runs by default; saves learned skills; voice partial".
