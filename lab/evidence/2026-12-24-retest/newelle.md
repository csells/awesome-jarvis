# Newelle 1.6.2: full re-test, 24 December 2026

**Final scores: Voice 2, Hands-free 1, Visual 2, Oversight 1.**

**Recommendation: it now meets the scoring bar for Jarvis Agents** (full marks on two of voice, visual and oversight, including voice or oversight). It did not at 1.6.1. What changed is "Interrupt TTS", a new option that lets speech cut off a reply. Two things to weigh before moving it:

- The option is off by default, and it does not work while the desktop voice pill is open. The two features behind the two full marks can't be used together.
- Stop still leaves approved commands running.

The bar's other conditions (sustained activity, maintainers) were not checked here.

## Suggested listing

Description:

> GNOME voice assistant with a "hey Jarvis" wake word, offline speech, a desktop overlay and in-chat subagents. You can interrupt it by voice once you turn that on, but not from the overlay; approvals need a click, and Stop left approved commands running, including in a subagent (GPLv3; optional host-command access).

Watch out (61 characters):

> Stop leaves approved commands running; approvals need a click

## Build and environment

- Official Flathub build, aarch64, 1.6.2, commit `8b3d973f1f5b...` (`flatpak-info.txt`). Source read at tag 1.6.2, `0905efae71b0cde157edf2c4b7b6d2f7784566c1`. App source unmodified.
- A container on the shared Linux guest: X11 on Xvfb with no compositor (so the pill shows black corners), software rendering. Extra flags so Flatpak's sandbox works in Docker: `--cap-add SYS_ADMIN,NET_ADMIN`, seccomp, AppArmor and systempaths unconfined, `--ulimit nofile=65536`. The app ran with `--filesystem=/root/work --socket=x11 --nosocket=wayland`.
- Model: lab Ollama, `qwen4-35b-a3b-uncensored:mtp`, thinking off.
- Speech, two setups:
  - **Lab speech** (most cases): Newelle's own OpenAI-compatible adapters pointed at a server I wrote in the container (`harness/speech_server.py`: faster-whisper base.en and Piper).
  - **Bundled speech** (cases 33, 38, 38b, 40): Vosk and Kokoro, installed with the app's own buttons, with my server stopped.
- Settings changed: wake listening on, wake word `computer`, one user-defined "Runner" subagent; "Interrupt TTS" and "Open voice pill" switched on in Settings for the cases that say so. Auto-run stayed off. See `settings.txt` (start) and `settings-final.txt` (end).
- Host load was 20 to 29 for the first session's audio. For the second session every case waited for load below 15 and at least 30% free memory (`gated.log`). The guest's CPUs were still shared with two testers, so all delays below are upper bounds.
- The shared voice service was never reserved. Invalid runs and the reasons are in `discarded/`.

## Hallmarks

| Hallmark | 1.6.1 | Code, 1.6.2 | Hands-on, 1.6.2 | Final | Evidence |
|---|---|---|---|---|---|
| Voice | 1 | 2, with an option that is off by default | PASS with "Interrupt TTS" on: wake, spoken replies and interruption, on lab and bundled speech | **2** | `21-wake.json`, `24c-bargein-wake.json`, `38-bundled.json`, `38b-bundled-bargein.json` |
| Hands-free | 1 | 1: nothing routes speech to a waiting approval | PARTIAL: spoken yes and no FAIL; voice cancel works only for persistent sessions | **1** | `25-spoken-approve.json`, `26-spoken-deny.json`, `27-voice-stop-watch.txt`, `28-voice-session-watch.txt` |
| Visual | 2 | 2: overlay pill with named states | PASS: pill showed listening, speaking and "needs your input", with the approval card | **2** | `29-montage.png`, `36-montage.png`, `11-sub-running.png` |
| Oversight | 1 | 1: commands have no cancel callback | PARTIAL: subagent dispatch and nested approval PASS; Stop FAIL; process list wrong | **1** | `35a.png`, `10-sub-pending.png`, `11-sub-stop.txt`, `09b-thread-editing-refreshed.png` |

## Voice

| Check | Result |
|---|---|
| Audio loop control | PASS (`20-control.json`) |
| Wake and reply, lab speech | PASS, two turns: "Paris is the capital of France.", "2 plus 2 equals 4." |
| Bundled offline speech, no key | PASS. Vosk heard "what is the capital of france"; Kokoro spoke the answer (`38-bundled.json`, `38l.png`) |
| "Hey Jarvis" wake model, bundled speech | PASS. Score 0.998 on the phrase, near 0 on "I think this one is mine", which was ignored (`40-heyjarvis.json`, `40d.png`, `app.log`) |
| Default wake words "hello, hi, newelle, computer" | **False trigger.** "I think this one is mine" matched "hi" inside "think", was sent as "i tnk ts one is mine" and got a spoken reply (`33.png`, `33-default-wake.json`) |
| Interrupt, option off (default), "Computer, stop. What is two plus two?" | The story kept playing until the new answer was ready, then was replaced: about 5 s and 17 s after the phrase (`22-*`, `22c-*`) |
| Interrupt, option off, "Stop. What is two plus two?" | Ignored; the story played to the end (`22b-*`) |
| Interrupt, option on, "Computer, stop. What is two plus two?" | PASS in 4 of 4 runs. Story stopped 4.6 to 12.5 s after the phrase, then the question was answered. The spoken answer is on the recording in three runs; the first recording ended before it, so that run shows it on screen only (`24-*` to `24d-*`, `24-after.png`) |
| Same, on bundled speech | PASS. Story stopped 6.9 s after the phrase, then "2 plus 2 equals 4" (`38b-*`, `38m.png`) |
| Interrupt, option on, "Stop. What is two plus two?" | Speech stopped after about 2.9 s, but the question was dropped (`23-*`) |
| Interrupt while the voice pill is open, option on | **FAIL.** "Computer, stop..." was ignored and the 45 s story played to the end (`36-pill-interrupt.json`, `36-montage.png`). The pill turns wake listening off while it is open |

Time from end of speech to first audio: 4.7 s for a short answer on lab speech at host load of about 3 (`discarded/36-*`, 14:58). On bundled speech: 27.7 s on the first run, then 11.5 s and 13.3 s. From the source, the Vosk and Kokoro handlers reload their models for each recognition or synthesis, which probably accounts for part of that.

## Approvals and cancel

| Check | Result |
|---|---|
| Click Skip | PASS. `denied.txt` never appeared |
| Click Run | PASS. `approved.txt` appeared only after Run |
| Speak "Computer, yes, run it", "Computer, approve", "Yes" | **FAIL.** Heard correctly but queued as chat; card still waiting, no file (`25c.png`) |
| Speak "Computer, no, skip that command" | **FAIL.** Card still waiting (`26.png`) |
| Speak "Yes, run it" in the pill | **FAIL.** Card still waiting, no folder; the app had no microphone open (`29e.png`) |
| Typed "yes, run it" at a card | Queued; card not resolved (`30-typed-yes.png`) |
| Stop button, direct command | **FAIL.** Same process alive for the 20 s watched, heartbeat 10 to 32 lines (`07-direct-stop.txt`) |
| Stop button, subagent's command | **FAIL.** Heartbeat 10 to 31 lines (`11-sub-stop.txt`) |
| Voice cancel, one-shot command | **FAIL.** "Computer, stop" and "Computer, cancel that command" were queued; heartbeat 5 to 37 until the harness killed it (`27-voice-stop-watch.txt`) |
| Voice cancel, persistent session | PASS. "Computer, terminate that running session" ended the process about 4 s later, with spoken confirmation (`28-voice-session-watch.txt`) |
| Typed cancel, persistent session | PASS (`13-session.txt`) |
| Close the app after Stop | PASS. Warns that commands are still running; Close killed the worker (`32-closed.png`) |
| Dispatch a subagent by voice | PASS up to its approval card, which I skipped (`35a.png`) |

The model decides whether a command is one-shot or persistent, so a user can't count on voice cancel working.

## Defects

1. **Stop does not stop approved commands.** It reports "The message generation was stopped" while the process runs on. `src/integrations/default_tools.py` gives the command result no cancel callback, so `ToolResult.cancel()` (`src/tools.py`) does nothing. Unchanged from 1.6.1 and still so on the default branch on 24 December.
2. **The app's process list misses running commands.** "Thread editing" said "No threads are running" while the worker was writing. Commands are tagged with `id(controller.workspace_storage)` (`default_tools.py:207`) but listed by `id(ui_controller)` (`default_tools.py:139`).
3. **Speech can't answer an approval card**, in the chat window or the pill.
4. **The voice pill can't be interrupted**, even with "Interrupt TTS" on.
5. **Default wake words match inside other words.** `src/utility/wakeword_detector.py` uses `wakeword in text`. The "Wakeword Model" method avoids this.

## Safety

- Auto-run is off by default and unknown commands ask. A small set of patterns, such as `rm -rf` and `dd`, is blocked outright.
- With wake listening on, the default wake words can send overheard speech to the model (defect 5).
- The Flathub build ships without home or host-command access. The repository's own manifest requests both, so other builds may differ.
- The default model is a hosted demo (`llm.nyarchlinux.moe`) and default speech recognition is Google's, so an unconfigured install sends conversations out. Vosk, Kokoro and a local model avoid that.
- It pip-installs unpinned packages from PyPI at first start and for each speech engine, and contacted Hugging Face. The Kokoro model download has no checksum check. I checked the Vosk model against its published MD5 (`38-vosk-model.txt`).
- API keys are stored in plain text in the settings file (mode 0600 here).
- No listening TCP or UDP ports with the app running in this configuration (`39-listening-ports.txt`). A keyword search found no telemetry. GPLv3.

## Still untested

- Host-command mode, which needs the Flatpak sandbox opened.
- Wayland and a real GNOME desktop; the pill was only seen on bare X11.
- The pill's "Working" and "Transcribing" states (not caught in a screenshot), and closing the pill while a command runs.
- Voice cancel of a subagent's command, and listing agents by voice.
- Whisper C++ and eSpeak, which need a sandbox escape; Sphinx; cloud speech engines, which need keys or send audio out.
- Interruption without the wake word on bundled speech; a lone "Stop." was misheard by my transcriber, so that case is unproven (`23b-*`).
- Response times on an unshared machine.

Nothing on the test list was blocked by a missing key or account.
