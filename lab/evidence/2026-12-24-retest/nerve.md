# Nerve v1.7.0 promotion review

- **Version:** v1.7.0, commit bfab1d9a88743a450418fde6f8ae734913f6c973 (2026-12-19), MIT.
- **Date:** 2026-12-24. First hands-on test.
- **Environment:** a Linux container, on OpenClaw v2026.12.20, Node 24.24.0, Google Chrome 159, lab Ollama `qwen4-35b-a3b-uncensored:mtp`. Tagged `install.sh`, then `npm run setup -- --defaults --access-mode local`. `openclaw.json` was unchanged by the install.

## Hallmarks

| Hallmark | Code | Hands-on | Final | Evidence |
|---|:---:|---|:---:|---|
| Voice | 1 | PARTIAL: wake phrase PASS after a workaround; spoken reply FAIL with the default provider, PASS with an OpenAI-compatible one; barge-in FAIL | 1 | `voice/wake.log`, `voice/spoken-reply.log`, `voice/barge.wav`, `voice/barge.log` |
| Hands-free | 1 | PARTIAL: wake, dictate and send work; spoken approve and cancel FAIL | 1 | `voice/approval-voice.log`, `voice/cancel-voice.log`, `voice/13-desk-after-yes.png` |
| Visual | 2 | PASS: Desk, live session tree, board, animated activity | 2 | `11-desk-approval.png`, `27-subagent-desk.png`, `28-ticker-chat.png` |
| Oversight | 2 | PASS: sub-agents, board delegation, approvals with file effects, stop | 2 | `approval.log`, `kanban.log`, `subagents.log` |

## What happened

- **Wake phrase.** The default did not wake. After setting a custom "hey agent" phrase it woke, transcribed, sent on "Send it", and answered.
- **Spoken reply.** The default keyless Edge provider returned 502 on every try (upstream 403). Reference Python edge-tts worked from the same container. With `OPENAI_BASE_URL` pointed at the lab service, "Rome." and "Four." played aloud.
- **Barge-in.** While it counted to eighty, the wake phrase started a recording but speech carried on for about 22 s, until the next reply replaced it. The recording reaches 57, then says "4". Source agrees: only a new reply calls `cleanupAudio` (`src/features/tts/useTTS.ts:98-100`).
- **Approvals.** Deny: no file. The agent then asked again for the same command, and that second request was allowed by the tester's script, which is why `nerve-deny.txt` exists later. Allow: `nerve-allow.txt` appeared only after the click.
- **Spoken "yes, approve it".** Sent as a chat message; the approval stayed pending and no file was created.
- **Board.** A task created and executed from the UI wrote `kanban-haiku.txt` with the right line, moved to Review, and was approved to Done. A second task's command approval reached Desk (listed under "Handled this visit" in `kanban.log`; the card itself was not screenshotted). Stop then Confirm ended it: heartbeat frozen at 54, process gone.
- **Sub-agents.** `scribe` wrote `poem2.txt` with the right line. `ticker` was stopped from its chat: heartbeat frozen at 68, process gone.
- **Spoken cancel.** "Stop, cancel the running task now" was sent as a message and the process kept running until Stop was clicked. A bare "stop" was transcribed as "Top".

## Defects

1. **Default wake phrase cannot match.** Settings says "Hey agent", but the composer listens for a name taken from the session label, "main (main)" (`src/features/sessions/sessionKeys.ts:260-264`, `src/features/chat/InputBar.tsx:634-677`).
2. **Default spoken replies fail silently.** The 502 only reaches the browser console (`useTTS.ts:98-146`).
3. **No barge-in.**
4. **Background commands are invisible.** Desk said "Nothing is running" while a command it had started was still running (`24-desk-background-process.png`). A process list exists in the code but is not shown by default.
5. **Approvals appear only on Desk.** Chat shows "Running" or "Writing" for a command that is waiting for you, apart from a "waiting on you" count in the header (`10-chat-approval.png`, `12-after-deny.png`).
6. **AI summaries on approval cards can mislead.** One said "no decision is awaited" on a card awaiting a decision (`11-desk-approval.png`). Another said a stopped command "completed" (`20-desk-running.png`).
7. The wake listener has a gap of about 2 s roughly every 8 to 10 s; one test phrase fell into it.

## Safety

- Listens on 127.0.0.1:3080 only; not reachable on the container's network address. Refuses to start on 0.0.0.0 with authentication off. `.env` is 0600.
- **Authentication is off by default.** Turn it on.
- Desk writes its summaries with extra model calls through the user's configured model.
- When the gateway reports no OpenAI limits, the server can read the Codex login file to query usage (`server/routes/codex-limits.ts`). Not exercised.
- Wake-phrase listening uses the browser's speech service, which is Google's cloud in Chrome. No telemetry found by source search.
- The README's main install pipes a script from `master`; there are no release checksums.

## Project health

About 10 months old, 876 stars, 693 commits in 90 days. Nearly all come from daggerhashimoto (377) and kimbotai1337 (315), whose GitHub bio reads "An agent running semi-supervised". That leaves one human maintainer in practice. A merged pull request (#674) says it fixes "stability and data-loss issues found in 1.7.0"; v1.7.2 is in preparation.

## Test adjustments

- The lab voice service does not offer MP3, so a local relay converted its WAV output and mapped the voice. Nerve was configured with its documented `OPENAI_BASE_URL` and was not modified.
- `tools.exec.mode: ask` was set in OpenClaw for the approval tests and removed afterwards.

## Blocked or not tested

- BLOCKED: the realtime voice Call needs an OpenAI key or ChatGPT sign-in.
- Not tested: authentication switched on, remote or Tailscale access, mobile, push notifications, crons, agent proposals, the reject path on the board, macOS, v1.7.2.

## Recommendation

**Keep on the Watch List for now.** On hallmarks it qualifies for Mission Control (oversight 2, visual 2), and that is the right destination. It is held back by one human maintainer, no login by default, and known 1.7.0 data-loss bugs. Re-check when v1.7.2 ships.
