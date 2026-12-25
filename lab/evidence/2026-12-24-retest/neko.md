# N.E.K.O v0.9.1: hands-on report

Two builds of the same version were tested. They are not the same product surface:

| Run | What was tested | Where and when |
|---|---|---|
| **Mac** | The packaged desktop app (closed Electron shell plus the open Python backend) | macOS 26 guest, 2026-12-24. Typed input only; no speech. |
| **Linux** | **The open Python backend and its web UI only, run from source** (`uv sync`, `build_frontend.sh`, `launcher.py`) in headed Chromium. **Not the packaged desktop shell.** | A Linux container, Debian 13 amd64 guest, 2026-12-24/25 UTC. All speech tests. |

- Version: v0.9.1, commit f7d274464691cc5fccc3bcf1fae9d82cfa46296e (same commit confirmed in the Linux source archive)
- Mac download: SHA-256 06966c9d3427773c9637b9b9c371a5a8c062c738e39339bbf4d58b2002798b58, matches GitHub's digest; signed, notarized, accepted by Gatekeeper
- Text model: lab Ollama `qwen4-35b-a3b-uncensored:mtp`. Voice: the lab voice service, through the app's own custom realtime slot. "OpenClaw" backend: QwenPaw 2.3.1, whose v2 console API N.E.K.O's docs say it supports.
- Licence: backend Apache-2.0; the desktop shell is closed (its repo returns 404)

## Final scores

| Hallmark | Sept code score | Result | **Final (0-2)** | Why |
|---|---|---|---|---|
| Voice | 2 | PARTIAL | **1** | Spoken questions get spoken answers, with an open mic after one click. Interrupting cancels the reply at the server, but the old speech keeps playing over you. |
| Hands-free | 1 | FAIL on approve, deny and cancel | **1** | Talking and dispatching work by voice. Spoken yes, no and cancel have no real effect on OpenClaw tasks. The wake-word runtime ships for Windows x64 only. |
| Visual | 2 | PASS | **2** | Live2D avatar with speech bubble and moving mouth, lit mic button, and a live task HUD. The HUD is wrong after an OpenClaw cancel. |
| Oversight | 2 | PARTIAL | **1** | Dispatch works and is visible. A second OpenClaw task is refused while one runs, approvals never reach the user, and OpenClaw cancel is false. |

**Tested label:** Partial (speech was tested on the source build, not the packaged app).

**README description:** Desktop companion with two-way voice, Live2D, VRM or MMD avatars, and a task HUD that hands work to browser, computer-use and OpenClaw agents.

**Watch out (59 characters):** `OpenClaw cancel and approvals fail; telemetry on by default`

**Recommendation: keep, with the lower scores.** It no longer meets the two-● rule for Jarvis Agents (only Visual is ●). It stays under the methodology's exception for projects with over 1,000 stars (3,372). Drop "cancels ... OpenClaw tasks" from the current description.

## Speech tests (Linux source build)

| Test | Result | Detail | Evidence (`linux/`) |
|---|---|---|---|
| Spoken question, spoken reply | PASS | "What is the capital of France?" was transcribed exactly; it said "Paris, obviously..." | `france2-app.wav`, `lat3-app.wav`, `voice-runs.txt` |
| First-audio delay | 6.4, 12.8, 5.9 and 6.1 s | Mostly the lab service: the same clip with the same settings and no N.E.K.O took 5.3 s in one run. That leaves roughly 1 s for the app. The app hard-codes `semantic_vad`; the service took 1.6 s with `server_vad`. Do not quote these as N.E.K.O's speed with a hosted provider. | `voice-runs.txt`, `baseline.txt` |
| Barge-in | PARTIAL | See below | `voice-runs.txt`, `relay-events.log` |
| Spoken dispatch | PASS | `/lighthouse.txt` contains `purple lighthouse 42`. Two earlier tries failed with 409 because N.E.K.O had, unasked, also sent my "tell me a story" request to OpenClaw. | `voice-dispatch.txt` |
| Spoken cancel, "Cancel that task now." | **FAIL** | It said "the task to run the heartbeat script is canceled". The script kept writing and the HUD still said Running. | `voice-cancel.txt`, `v5-cancelled.png` |
| Spoken cancel, "Stop the OpenClaw task that is running." | **FAIL** | It said the task was stopped and the HUD said "No active tasks". The script kept writing until I stopped it through QwenPaw's own endpoint, which ended it within 3 s. | `voice-cancel.txt`, `v5-cancelled2.png` |
| Spoken yes | **FAIL** | "Yes, I approve. Go ahead." was heard, then dropped internally. The request stayed pending and no file appeared. | `voice-approval.txt`, `v6-approval-waiting.png` |
| Spoken no | **FAIL** | It said "no file will be created", but the request was still pending in QwenPaw, not denied. No file appeared. | `voice-approval.txt` |
| Avatar states | PASS | Speaking: speech bubble and open mouth. Listening: lit mic button, avatar in its idle pose. Thinking: a "..." bubble that showed for only about 0.1 s with this fast service, so the screenshot catches it faintly. | `av-3-speaking-1.png`, `v1-listening.png`, `av-2-thinking.png` |

### Barge-in in detail

- **The app does not stop its own playback when you start talking.** On `speech_started` it sends `response.cancel` but does not tell the page to stop (`main_logic/omni_realtime_client/_transport.py`, `handle_interruption`). The page is told only when you finish speaking. In the three clean runs where a reply was still being generated, old speech went on for 3.5, 7.0 and 5.1 s after I began. A page trace in the third run showed playback ending only when the buffer ran out.
- The new question was answered ("2 plus 2 is 4") in one of those three runs. In the other two the service heard it, but N.E.K.O started another story.
- **Those clean runs had Chromium's echo canceller switched off as a diagnostic.** With it on, which is what N.E.K.O requests, most interruptions reached the service garbled or not at all. The level N.E.K.O sent fell to near zero while it was speaking. This may be an effect of virtual audio devices, so it is not counted as a product defect. It needs a real microphone and speaker to settle.

## Agent tests (Mac packaged app, typed input)

| Test | Result | Evidence |
|---|---|---|
| Dispatch to OpenClaw, file checked on disk | PASS | `logs/lighthouse.txt` |
| Dispatch to Browser Control | PASS for dispatch; it opened the page but got no further, probably because the lab model rejects images | `16-browser-task.png`, `logs/browser.txt` |
| Cancel Browser Control with the HUD's ✕ | PASS, Chrome gone within 5 s | `17-browser-cancelled.png`, `logs/browser.txt` |
| Cancel OpenClaw with ✕, "Cancel all", or a typed message | **FAIL** for all three; in the ✕ test the script ran 5 more minutes until I stopped it | `11-hud-cancelled.png`, `14-hud-after-cancel-all.png`, `logs/ui-cancel.txt`, `logs/all-cancel.txt`, `logs/msg-cancel.txt` |
| Approval shown to the user; typed yes and `/daemon approve` | **FAIL** | `15-approval-request.png`, `logs/approval.txt` |
| Computer-use | BLOCKED: lab GPU capacity (needs a vision model) | `vision-gpu-check.txt` |

## Main defects

1. **OpenClaw cancel is false, on both builds and by every route tried.** N.E.K.O posts `/stop` as a chat message, which QwenPaw refuses with 409 because the chat is busy, then marks the task cancelled. I found no call to QwenPaw's `POST /api/console/chat/stop`.
2. **OpenClaw approvals never reach the user and cannot be answered from N.E.K.O.** This also happens with QwenPaw's default settings: one task sat at "Running" for over 7 minutes waiting for approval of an `rm` command.
3. **It claims results it does not have.** It said the file was "written" 39 s before the file existed, and said the script "ran successfully" when it had not finished.
4. Playback continues over the user during barge-in.
5. A guided tour with recorded narration started over my test when the date changed.

## Privacy facts for users

- **Telemetry is on by default.** It sends a device ID, version, locale, timezone, hardware tier, usage counters and any Steam ID. I saw no conversation text in the payload fields. The only opt-out I found is `DO_NOT_TRACK=1`. The project documents this. No such traffic appeared in a one-minute first-launch capture on the Mac; later traffic was not captured.
- **`DO_NOT_TRACK` does not stop everything.** With it set, the app still registered a client ID with `community.project-neko.cn` at launch (`linux/network-notes.txt`).
- The default is the project's free cloud service, and its docs say input can be forwarded to service partners. On the Mac, first launch sent it one connectivity check containing only "ok", before any choice was made.
- Browser Control puts the user's public IP and country in the model prompt (code).
- Proactive chat is on by default, and on the Mac it started playing music by itself. Privacy Mode, which stops proactive screen viewing, was on by default on Linux.
- No approval was asked for on any task N.E.K.O dispatched itself. I found no approval step in the computer-use code. Agent switches are off by default.

## Still untested

1. Speech in the packaged desktop app, on any platform
2. Barge-in with a real microphone and speaker; first-audio delay with a hosted provider
3. Voice through N.E.K.O's own cloud or vendor providers (not used, as instructed)
4. Wake word (Windows x64 only)
5. Computer-use; completing a browser task; cancelling a browser task by voice
6. User plugins; VRM and MMD avatars; Windows
7. Setting the custom provider through the settings screen (I wrote the config file)
8. Packet capture of telemetry, screen or audio traffic beyond the first minute

## Test conditions to disclose

- **Voice relay.** The app always sends the voice name `marin` on this route and has no setting for it; the lab service accepts only `alfred`. A small relay (`linux/relay.py`) changed that name. From run `barge2A` on, it also delivered a cancelled response's end events after `speech_started`, because the lab service sends them first, which hides the interruption from N.E.K.O. The product's code was not changed.
- Linux rendering had no GPU. From run `barge3A` on I set the frame rate to 15, quality to low, and used a smaller window. From run `barge6` on Chromium's echo canceller was off, so all agent speech tests and `lat1` to `lat3` ran that way.
- Settings changed: text models to the lab Ollama, separate text-to-speech off, proactive chat off, QwenPaw set to STRICT for the planned approval tests. I deleted QwenPaw's first-run file on Linux so its setup would not interfere.
- The first spoken-yes attempt overlapped with a leftover clip; the later clean run is the one scored. Three latency runs were discarded because the guided tour spoke over them.
- One mistake on Linux: after a failed reservation, the app tried `api.openai.com` with a dummy key and was refused at session setup. The microphone had not started. I then blocked that host. The free-tier hosts were blocked before first launch.
- On the Mac, before I turned text-to-speech off, the app probably sent some synthetic reply text to OpenAI with the dummy key.
