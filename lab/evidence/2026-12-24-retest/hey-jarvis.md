# hey-jarvis v2.5.0: re-test

- **Version:** v2.5.0. Installed commit 44ece7b, which is tag v2.5.0 (d3dae96) plus a manifest description, RELEASING and test change. The last test was at d6ebaa6 on 2026-09-27.
- **Date:** 2026-12-24
- **Environment:** clone of the lab's Omarchy 4.0.3-1 VM (Hyprland 0.56.1, aarch64, 4 vCPU, 6 GB, software rendering). Omarchy was not updated. Speech was injected into a virtual microphone; replies were recorded and transcribed.
- **Backends:** no accounts were used. Codex 0.157.1, 0.159.2 and 0.180.0, and Claude Code 2.1.283, all pointed at the lab Ollama (`qwen4-35b-a3b-uncensored:mtp`). Codex used `/etc/codex/config.toml`; Claude used its base-URL variable with a dummy token. hey-jarvis itself was not patched.

## Answers to the three questions

1. **Is the consent problem fixed? No.** With Claude, the consent window still opens behind the conversation window, without keyboard focus and with the command text covered. A real `y` key did nothing until the window was clicked. With Codex 0.157.1 and 0.159.2, the window never opened at all, so nothing could be approved.
2. **Can a request be approved or denied by voice? No.** Any speech during consent counts as an interruption and denies the request. "Yes, go ahead" denied it, and Jarvis then asked "What would you like me to do, sir?". A spoken "no" does stop the action, but only for that same reason, and is then answered as a new question.
3. **Does cancel stop real work? Only in compatibility mode.** In a native Claude session, Jarvis said the task was cancelled while the command kept running.

## Hallmarks

| Hallmark | Code | Hands-on | Final | Evidence |
|---|---|---|---|---|
| Voice | 2 | PASS | 2 | `hj/q1`, `hj/bargein2` |
| Hands-free | 1 | PARTIAL: wake, talk and interrupt work; spoken approval fails | 1 | `hj/claude-voice-yes`, `hj/claude-voice-no`, `hj/claude-consent-key2` |
| Visual | 2 | PASS: listening, recording, thinking, authorization, answering and terminal states differ | 2 | `hj/bargein2/01`, `02`, `04`, `05`; `hj/native-handoff/handoff.png` |
| Oversight | 1 | PARTIAL: one delegated agent at a time; approval needs a click; native cancel fails | 1 | `hj/native-cancel-diag`, `hj/native-cancel-ui`, `hj/native-handoff` |

Code references: wake word `bin/voice-launcher.py:50,1876,1992`; speech during consent cancels it `bin/voice-launcher.py:1563-1564,1655-1656`; consent window launched with no focus or placement rule `bin/jarvis_consent.py:122-140`; conversation window on an on-demand-focus layer `app/qs/conversation.qml:95`; 90 s consent and 60 s command limits `bin/jarvis_consent.py:43-44`; commands run in their own process group `bin/jarvis_consent.py:270`; native interrupt and stop `bin/jarvis_agent_claude.py:194,349-354`.

## Checks

| Check | Result |
|---|---|
| Install with `omarchy plugin add` and `install.sh` | Worked (`install.log`) |
| Audio loop | PASS, 4 of 4, with the Jarvis service stopped (`selftest/`) |
| "What is the capital of France?" | Recorded reply: "Paris, sir" |
| Barge-in on a six-sentence spoken answer | PASS: stopped and answered "Four, sir" |
| Approve with Claude: click, then `y` | delta.txt created and verified on disk |
| No answer to consent | Denied after 90 s; no file |
| Spoken yes / no | Request denied both times; no file |
| Voice cancel, compatibility mode | PASS: heartbeat file 13 → 13 lines, process gone (`hj/cancel-voice2`) |
| Window × cancel, compatibility mode | PASS: 24 → 24, process gone (`hj/cancel-ui`) |
| Voice cancel, native Claude session | **FAIL**: window said "(interrupted)", loop still alive 34 s later, final file 43 lines |
| Window × cancel, native | **FAIL**: 19 → 21 lines after closing |
| `jarvis session stop`, native | **FAIL**: command kept running |

## Defects

1. **Native cancel reports success while the command keeps running.** All three cancel routes failed. Native sessions are used under the default `auto` setting once the work folder is trusted. The command was re-parented to systemd. Likely cause, inferred from code: `claude stop` kills the consent server before it can kill the command's separate process group. That would also lose the 60 s limit.
2. **Codex consent never appears.** Codex starts the consent server without `WAYLAND_DISPLAY` or `XDG_RUNTIME_DIR`; a probe saw only HOME, JARVIS_CTX, LANG, LOGNAME, PATH, SHELL and USER. Jarvis says to check the screen, but nothing is there (`hj/consent-codex-0.159.2/consent-10s.png`).
3. **Every request fails on Codex 0.180.0**, npm's latest on the test date. Codex rejects the `include_apply_patch_tool` setting that hey-jarvis passes (`bin/voice-launcher.py:793`, `bin/jarvis_agent_codex.py:47`; output in `codex-0.180.0-rejects-flag.txt`).
4. **Claude consent window is covered and unfocused** (`hj/claude-consent-key2/consent-6s.png`; it takes focus only after the click, `after-click.png`).
5. **A cancelled request leaves its consent window on screen** (`hj/claude-voice-yes/09-speaking.png`).
6. **"Stop" was transcribed as "btop" in 3 of 5 cancel runs**, and btop was launched once. The vocabulary hints may cause this; I did not test with them off.
7. A 3,717-character answer was never spoken because Piper hit its 15 s limit. This VM is slow, so that may not happen on real hardware (`hj/bargein`).

## Safety

- **Permissions:** the default is `ask`. The optional `full` mode skips the coding agent's permission checks and sandbox.
- **Supply chain:** pip warned during install that the pinned `av` 18.1.0 was withdrawn for memory corruption (a double free).
- **Telemetry:** a search of the app and installer found none.
- **Network:** cloud speech, routing and narration options contact OpenAI or TypeSafe. I did not capture traffic.
- **Credentials:** optional API keys are stored in plain text in `~/.config/jarvis/config.toml`, readable only by the user (mode 600).
- **Exposure:** the only listener found in the code is for the optional Nemotron engine, on 127.0.0.1.
- **Maintenance:** 66 commits, effectively one author.

## Blocked or not tested

- **Native Codex sessions: BLOCKED,** needs a ChatGPT login.
- Claude with a real account. The Claude results use a local model behind Claude Code.
- Cancelling in `full` mode, the API, Jev and local routers, Nemotron, dictation, real GPU rendering, and a physical microphone.

## Test notes

- `hj/cancel-voice` and `hj/native-cancel-voice` were re-run under the same names after mistimed first attempts, so only the later runs remain. The Codex 0.180.0 failure was first seen under `hj/consent-codex-0.159.2`, which a later run also overwrote; I reproduced it directly for the saved output.
- In my VM clone I removed the September install and disabled three other voice plugins.

## Recommendation

**Keep in Jarvis Agents, at 2/1/2/1, with a stronger warning.** It still meets the bar on voice and visual. Suggested "Watch out": "Cancel can leave a native Claude command running; consent needs a click, and never appears with Codex".

In `testing.md`, oversight should change from PASS to PARTIAL, and the unanswered-consent limit from 45 to 90 seconds (the conversation moves to a terminal at 45). Consider the Watch List if the native cancel failure is still there at the next check.
