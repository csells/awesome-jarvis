# OpenUltron: hands-on test

- **Project:** github.com/codeWithNitish01/OpenUltron, commit `a28c507deaa69efb8bfbfdb9db4301a04af65707` (CLI reports `0.0.1.dev159`)
- **Date:** 2026-12-24
- **Environment:** a Linux container (Python 3.11, Node 22, headed Playwright Chromium, PulseAudio virtual mic and speaker) on the Debian 13 lab guest. No source changes.
- **Model:** the documented direct setup, `ULTRON_PROVIDER=custom`, `ULTRON_API_BASE` = lab Ollama, `ULTRON_BRAIN_MODEL=qwen4-35b-a3b-uncensored:mtp`. No paid key, no sign-in, and the shared voice service was not used.
- **Started with:** `uv run ultron gui --no-browser`

## Result

| Hallmark | Code reviews | Hands-on | Final | Main evidence |
|---|---|---|---|---|
| Voice | 2 | PASS with the default (cloud) ears. Local Whisper: questions work, barge-in FAILS | **2** | `03`, `05`-`07`, `10`, `14`-`16` |
| Hands-free | 1 | PARTIAL. Default ears: spoken yes, no and stop work. Whisper: spoken yes and no hang the HUD. Agents can't be started, approved or cancelled by voice | **1** | `11`, `12`, `17`-`19`, `31`-`34` |
| Visual | 2 | PASS | **2** | `02`, `09`, `16-state-*` |
| Oversight | 1 | PARTIAL. Real agents run with a live trace, but Pause does not stop work and the UI has no way to approve a tool | **1** | `24`-`30` |

**Recommendation: Watch List.** It clears the bar for a Jarvis agent on voice and visual, but the first commit in this repository is 2026-11-28 (under a month old), one person dominates the history, and it has the defects below.

A stricter or looser reading of hands-free: with default ears the HUD's own actions did complete the whole spoken loop. I kept 1 because the private setting breaks it, agents are outside it, and no long-running job could be cancelled by voice in this test.

## Voice

Times are from the end of my speech to the first audio. The model's GPU is shared, so they are not a fair speed test.

| Test | Ears | Result |
|---|---|---|
| "What is the capital of Japan?" | default | PASS: "Tokyo, Sir", about 6 s |
| Wake word on, no wake word spoken | default | PASS: ignored |
| "Ultron, what is the capital of Egypt?" | default | PASS: HUD text "Cairo, sir" (the recording was mis-transcribed as "Hyrule, Sir"), about 8 s |
| Follow-up without the wake word | default | PASS inside the 30 s window |
| Barge-in, 4 tries | default | 3 of 4: `05`, `06`, `07` stopped; `04` kept talking |
| "Ultron, what is the capital of Canada?" | Whisper | PASS: "Ottawa, Sir", about 14 s |
| Barge-in, 2 tries | Whisper | FAIL both: it talked until the recording ended |

- **What the default does.** "Browser" ears worked in Playwright's Chromium with no key. The audio goes to Google (a `www.google.com` lookup as recognition starts; the setting's own label says "audio goes to Microsoft/Google"). The network-error fallback to Whisper was never triggered, so it is untested.
- **The missed barge-in (`04`).** The reply contained "stops". The echo filter matches on the first four letters, which would discard my "stop" as Ultron's own voice. That cause is read from the source, not proven.
- **Spoken replies** use Microsoft Edge TTS: reply text goes to `speech.platform.bing.com` in both ear modes.
- The wake word in the HUD is a text match after transcription. With default ears, everything said while the mic is on goes to the cloud first.

## Hands-free

The pending action was a real file move, Downloads to Documents.

| Test | Default ears | Whisper |
|---|---|---|
| "No" | PASS: "Okay, cancelled", file not moved (`11`) | FAIL: heard "No.", HUD hung (`17`) |
| "Yes" | PASS: file moved on disk (`12`) | FAIL: heard "Yes.", HUD hung, file not moved (`18`) |
| "Stop" while processing | PASS: back to listening, no reply spoken (`13`, `31`) | Not possible: it does not record while thinking |

**Does "stop" cancel the work?** Yes, for later steps. In `36`, a direct API test that drops the request the way the HUD does, the control run set its reminder and the dropped run never did. Tools already run are not undone: in `34` a reminder was saved at about 16:35:30, "stop" took effect at about 16:35:32, and the HUD never mentioned the reminder.

My first "yes" attempt was spoken before the prompt appeared, so I repeated it. `12` is the repeat.

## Oversight

- **Real task from the UI: PASS.** An agent wrote `hello.txt` with the exact text requested (`27`, checked on disk).
- **Pause does not stop anything.** It changes the status label only.
  - Shell loop started over the API: 64 lines when I pressed Pause, 141 lines about 78 s later with the same process alive, and it ran to its natural end at 240 (`25`, `26`).
  - UI-started run: 1 file at Pause, 6 files 12 s later. It ended on its turn limit (`29`, `30`).
- **The tool timeout does not stop the process either.** `shell_exec` reported "timed out after 60s" while the loop kept writing (`25-agent-stream.sse`, `25-heartbeat.txt`).
- **Voice cannot start an agent** (`32`). The voice brain has no tool for managed agents. Its experimental self-coding feature is off by default.

### Approvals

The `/agents` page refused `shell_exec` every time. No prompt is shown, and the trace omits the refused calls and says "success" (`24`). Agents write files without asking.

## Defects

1. **Whisper mode hangs on short phrases.** "Yes.", "No." and "What time is it?" were transcribed correctly, then the HUD stayed on Processing until I clicked the core. `finishUtterance` sets the phase to "thinking" before `handleHeard`, which then treats the phrase as a failed interruption and returns without resuming (`frontend/src/pages/UltronPage.tsx`, about line 1338). A repeated longer request hung the same way.
2. **No barge-in in Whisper mode.** The recorder runs only while listening, although "Interrupt Ultron by talking over it" stays switched on.
3. **Pause and the shell timeout leave work running** (above).
4. **Refused tools are invisible in the agent UI**, and the run is labelled "success".
5. **The documented install fails on Linux with Python 3.12.** The `ultron-desktop` extra needs `tflite-runtime`, which has only a cp311 wheel there. Python 3.11 works; 3.13 should fail the same way by that tag (not tried). The README says 3.11 to 3.13.
6. **The custom provider's fallback sends an empty model name** after a timeout ("model is required"), then drops to local chat without tools (`server.log`).
7. **An agent whose tool calls were refused then failed** with an Ollama 400. The stored calls have empty arguments, which is the likely cause.

## Safety checklist

- **Telemetry:** the claim holds in this test. No PostHog lookup appeared in about an hour of capture, and analytics defaults to off with no key shipped. I ran `init` with `--no-analytics`.
- **Other outbound traffic from the app:** Microsoft Edge TTS, Hugging Face (Whisper model download), and `integrate.api.nvidia.com`. NVIDIA was looked up at server start and again when the HUD first opened, although no NVIDIA key or provider was set. The source points to an engine availability probe.
- **Not the app:** `mobile.events.data.microsoft.com` in the capture belongs to the lab's own speech tools (onnxruntime 1.32). Many of the Hugging Face lookups are the lab's transcriber.
- **Bind addresses:** API 8000 and HUD 5173 on 127.0.0.1 only. `serve --host 0.0.0.0` is refused without an API key.
- **Coding-agent permissions:** the self-coding feature (off by default) runs Claude Code with `acceptEdits` and a tool allowlist, in its own config folder.
- **License:** Apache 2.0, a derivative of Stanford's OpenJarvis, credited in NOTICE.

## Not tested

- **Needs Windows (untested, not failed):** the desktop orb, the always-on offline wake word app, Pilot, and other PC control.
- **Android app, Voice ID, Vision mode, Gmail, Calendar, Telegram, OmniRoute, the humanoid look, the Hands-free auto-start button, scheduled agents, messaging-channel agents.**
- **Local Kokoro speech:** I skipped the `voice` extra to avoid PyTorch. The HUD's default voice does not need it.
- **Cancelling a long-running job by voice:** the voice assistant offered nothing long-running to cancel here.
