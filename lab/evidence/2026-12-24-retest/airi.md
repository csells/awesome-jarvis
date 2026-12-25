# AIRI v0.16.2: re-test, 2026-12-24

**Recommendation: keep.** Scores stay at voice 2 / hands-free 1 / visual 2 / oversight 1. The voice score now rests on a real spoken conversation, and "tested Pocket playback incompatible" should be replaced (suggested text at the end).

| | |
|---|---|
| Version | v0.16.2, commit `1dc6837763e784f5a2071eef6a52766c3da33ca0`, released 2026-12-15 |
| Build | Official `AIRI-0.16.2-darwin-arm64.dmg`. SHA-256 `47e3cb16…bac6623` matches GitHub's published digest. Signed "Developer ID Application: MOERU AI LTD (433DLLA855)", notarized and stapled |
| Environment | Disposable macOS 26.6.2 guest (4 vCPU); BlackHole 2ch as microphone, 16ch as speaker |
| Model | Lab Ollama, `qwen4-35b-a3b-uncensored:mtp` (no image input) |
| Speech | AIRI's own keyless providers: Apple Speech for hearing, bundled Kokoro for speaking |
| Product changes | None. Driven through its UI with `--remote-debugging-port` |
| Project health | MIT, not archived, about 960 commits in 90 days |

## Hallmarks

| Hallmark | Code | Hands-on | Final | Evidence |
|---|---|---|---|---|
| Voice | 2 | **PASS** after setup | **2** | `23-bargein.*`, `28-wake.*`, `10-preview-*` |
| Hands-free | 1 | **PARTIAL** | **1** | `24-voice-approval-cancel.txt`, `27-voice-cancel.txt` |
| Visual | 2 | **PARTIAL** on state, PASS on work shown | **2** | `screenshots/20-*`, `21-*`, `15-*` |
| Oversight | 1 | **PARTIAL** | **1** | `32-bg-stop.txt`, `screenshots/20-subagent-card.png` |

### Voice

| Step | Result | What happened |
|---|---|---|
| Audible speech | PASS | Recorded and transcribed in live conversation. New since v0.15.4, which was silent |
| Wake word | PASS | "What is the capital of Spain?" without the wake word: 0 model requests. "Hey Iru. What is the capital of Italy?" (the test voice was given "Hey, Eeroo" to get the sound right): it said "The capital of Italy is Rome…" |
| Barge-in | PASS | It was telling a story. I said "Stop. What is two plus two?" at 49.2-54.8 s. The story broke off at 53.0 s, then it said "2 plus 2 is 4". Also passed in an earlier run |
| Latency | Not a fair measure | About 27 s from end of speech to first audio in one turn, 23 s of it waiting for the shared GPU. A bare "Say hi" sent straight to Ollama took between 0.5 and 27 s. Speech began about 1.3 s after the model's response began |

The scripted "capital of France" question was answered correctly in text. Its recording is garbled because it used the default Kokoro build (defect 3).

### Hands-free

| Step | Result | What happened |
|---|---|---|
| Spoken "Yes, I approve. Run it now." | FAIL | Same chat as the card. No file was written, and the model raised a second card |
| Spoken "No, do not run that command." | PASS | The card closed, the reply stopped, no file was written |
| Spoken "Cancel that. Stop the command." | FAIL | Heard correctly. The loop went from 3 to 45 beats with the same process alive |
| Then the UI Stop button | FAIL | It ended the reply in progress (request aborted at 17:04:17), but the loop reached 60 beats and was still running; I killed it |
| Approve a command, then look for Stop | FAIL | The model had finished its reply, so no Stop button was shown while the approved loop ran from 3 to 39 beats (`33-stop-own-turn.txt`, `screenshots/33-stop-before.png`) |

### Visual

- **Shown:** Live2D avatar, a floating draft of what it is hearing, approval cards, and a live list of background tasks (Working on / Done / Stopped / Not finished).
- **Limit:** in my screenshots, thinking and speaking look the same apart from the avatar's pose, and the chat window covered half her face. I did not capture lip-sync.

### Oversight

- **Works:** a "recipe" set to run in the background is a real sub-agent with its own session. It wrote `heron` to a file, checked on disk, and reported back. Two ran at once, both listed. Their approval requests appeared in the parent chat.
- **Fails:** Stop marked the helper "Stopped" at 4 beats, but its approved command ran on to 27 until I killed it.
- **Limits:** I dispatched these by typing, not by voice. A background recipe has to be created first. I did not test an external coding agent.

## Approvals and computer use

The bundled terminal and desktop tools are off by default. Once on, every command or action asks first.

| Action | Deny | Allow |
|---|---|---|
| Terminal command (click) | No file | File written with the right content |
| Desktop action, open Finder (click) | Front app stayed `airi` | Front app became `Finder` |

Cards show the exact command, folder and an expiry of about a minute. Wider "auto" and "full" modes exist and need consent; I did not test them. Screen observation failed because the lab model takes no images.

## Defects

1. **Cancel does not stop an approved command**, by voice, chat Stop or background-task Stop. Once the reply has finished, the chat shows no Stop button for a command that is still running. The command is tied to the connection's lifetime, not to the request: `apps/stage-tamagotchi/src/main/services/airi/mcp-servers/terminal-approval.ts:149` (`signal: lifetime`). It ends only at its own timeout (about 20 s by default, 120 s maximum) or if killed.
2. **Voice can go to a different chat from the one on screen.** After "New chat" in the chat window, speech still went to the older chat, so a spoken answer missed the card in view (`screenshots/25-sessions.png`).
3. **The default Kokoro build, FP16 (WebGPU), was garbled on this VM.** The test sentence came out as "Hello, this is the twist, the twist…". Q8 (WASM) and FP32 (WebGPU) were word-perfect. This may be specific to the VM's virtual GPU.
4. **Speech can fail silently.** With no voice chosen, or after changing the Kokoro model (which clears the voice), replies are mute and only the console says "Speech requires a model and voice" (`speech.ts:729`).
5. **"Always on" is not hands-free by default.** "Send automatically" is off (`hearing.ts:343`), so speech waits in a draft for a click.
6. **The model misreports approvals**, for example "Done! I ran it for you~" while the card was still waiting. This may be partly the lab model.

## Safety

- **Analytics is still on by default** (`stores/settings/analytics.ts:5`). The app contacted its PostHog host `t.airi.build` on first launch, before the onboarding notice. That notice has no off switch; it points to Settings > System > General. Sentry error reports share the setting.
- **Turning it off works, with a gap.** Event uploads stopped at once, but the running app kept calling PostHog's `/flags/` with a device ID (49 calls by 17:13). After a restart there were none in the 45 s I watched.
- **Other default traffic:** the app polled `cloud.airi.build` for announcements about 157 times during the session. Kokoro's model comes from Hugging Face and runtime code from jsDelivr.
- **Credentials:** provider settings are kept in browser local storage, so API keys would be in plain text (from source; no key was entered). I found no code that reads other tools' logins.
- **Exposure:** its local server listens on 127.0.0.1 only and has a generated token.
- **Certificate:** source can add a root certificate to the login keychain when secure websocket is enabled (`channel-server/index.ts:266`). Not exercised.

## Not tested

- **Shared voice service:** not tested, no time left in the quiet window, and never reserved. From source, AIRI sends no `response_format`, and the lab's service then returns raw PCM without a header. That would explain the silent v0.15.4 result, so that failure may have been the lab's default rather than AIRI's fault.
- Dispatching, listing or cancelling a sub-agent by voice; external coding agents; auto and full approval modes; voice-call mode; paid and signed-in providers; other platforms.

## Test conditions

- `BOOTSTRAP-DONE` never appeared (a harmless pnpm link error). I proved the audio loop with `lab-selftest` instead, after giving SSH the microphone permission it lacked.
- The iOS Simulator overloaded the guest for part of the session. Every voice result above comes from a quiet period, with the simulator off, load under 8 and a self-test just before. Approvals by click, the sub-agent run and the stop tests on background tasks ran under load; their results were checked on disk and by process.
- Discarded runs: `invalid-under-load-or-setup/` (speech went to another chat). In `24-voice-approval-cancel.txt` only the spoken "yes" counts: the "no" step hit a script error, and the cancel step was ended by a 20 s timeout. `26-uistop.txt` is void as a Stop test: one of its two clicks failed, the log does not say which, and the loop then hit the same timeout. `33-stop-own-turn.txt` replaces it. `31-bg-stop.txt` is not a Stop test, because that helper failed on its own; `32-bg-stop.txt` is the clean one.
- `23-bargein-fp16.*` and `11-voice-turn*` used the garbled Kokoro build.

## Suggested scorecard text

- **Watch out:** "Analytics on by default; Stop and spoken cancel leave approved commands running; approvals need a click"
- **Tested:** Hands-on (macOS, v0.16.2, 2026-12-24)
