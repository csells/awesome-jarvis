# Operit v1.12.2: hands-on test

- **Project:** https://github.com/AAswordman/Operit, tag v1.12.2, commit dbf71916fae9750cfdc9f9a774f5a0fee56633fb. 10,404 stars, last push 2026-12-20, not archived.
- **APK:** app-release.apk, 404,265,417 bytes. The sha256 matches a04d283464b72d5734af22bff77a025c2b56b5679a95cbe5d57b8c31b41c0cb0.
- **Date:** 24-25 December 2026 (times in the logs are guest UTC).
- **Environment:** Linux guest, KVM, Google's Android emulator 37.3.10, Android 15 x86_64 with Google APIs, 6 GB RAM, 6 cores. The APK is arm64 only, so it ran through Android's ARM translation.
- **Brain:** lab Ollama `qwen4-35b-a3b-uncensored:mtp` through the "OpenAI (Generic)" provider. Operit's own connection test passed for chat and tool calls (`06-model.png`).

## Scores

| Hallmark | List today | Hands-on result | Final | Main evidence |
|---|---|---|---|---|
| Voice | 2 | PARTIAL: wake word, live speech in and spoken replies work; talking over it does nothing | **1** | `v3-http-stt.*`, `v5-bargein.*` |
| Hands-free | 1 | PARTIAL: wake and talk work; approve, deny and cancel all need a tap | **1** | `v6-*`, `v8-*`, `v11-*` |
| Visual | 2 | PASS: avatar overlay changes with state and shows tool calls and sub-agent progress | **2** | `v3-*.png`, `v11-*.png`, `s2-*.png` |
| Oversight | 1 | PARTIAL: one sub-agent at a time, with live progress, pause and stop | **1** | `s2-*`, `s3-*`, `s6-*` |

Voice drops from 2 to 1 because the methodology's 2 needs interruption by talking. That failed in the test and the code explains why.

**Recommendation: keep, with voice lowered to 1.** With one full mark it no longer meets the usual two-mark rule for Jarvis Agents, so it stays only under the exception for projects over 1,000 stars.

**README description:** Operit is an Android assistant with a custom wake word, spoken replies, a floating avatar, ask-by-default tool permissions and a sub-agent that operates other apps, though interrupting, approving and cancelling need a tap.

**Watch out (54 characters):** Wakes on "O"; voice can't interrupt, approve or cancel

## What was tested

| Test | Result | What happened | Evidence |
|---|---|---|---|
| Wake word, default "O" | Defect | Four ordinary phrases woke it, including "Good morning everyone, the sun is shining." The phrase is matched as a substring | setting only: `10-wake.png`; log not saved |
| Wake word, "computer" | PASS | Woke it; the four phrases above did not (log of those not saved) | `v3-http-stt.steps` |
| Speech in, spoken reply | PASS | "What is the capital of France?" got "Paris"; a follow-up without the wake word got "Eight" | `v3-http-stt.ogg`, `whisper-heard.log` |
| Interrupt by talking | FAIL | Said "Stop. What is two plus two?" and "Stop talking." mid-story. The story went on for 20 s until I tapped. Neither phrase reached speech recognition | `v5-bargein.*`, `v5-a/b-*.png` |
| Interrupt by tapping the avatar | PASS | Speech stopped within about half a second and it listened again | `v5-bargein.ogg`, `v5-c-after-tap.png` |
| Default tool permissions | PASS | Global setting is "Ask" with no exceptions | `20-toolperm.png` |
| Approve by voice | FAIL | "Yes, approve. Allow it." did nothing; no file written | `v6-approve.steps`, `v6-b-after-voice-yes.png` |
| Approve by tap | PARTIAL | File appeared on disk in one of two tries. In the other there was no file 7 seconds after the tap; cause unknown | `v7-tap-allow.steps`, `v7-after-allow.png` |
| Deny by voice | FAIL | "No. Deny it. Cancel." did nothing; the prompt stayed up | `v8-a-after-voice-no.png` |
| Deny by tap | PASS | Logged as DENIED; no file written | `v8-deny.steps` |
| Cancel running work by voice | FAIL | Said "Stop. Cancel the job." at 2 of 10 files; it went on to 4 | `v11-cancel.steps` |
| Cancel by tapping the avatar | PASS | Stayed at 4 files for the 32 s I watched | `v11-c-after-tap.png` |
| Stop button in the chat | PASS | Stayed at 2 of 10 files for 32 s | `v12-ui-stop.steps`, `v12-b/c-*.png` |
| Sub-agent dispatch, typed | PASS, after setup | It opened Settings and turned on dark theme; Android's night mode changed from off to on. An earlier typed try made no change in about two minutes | `s6-subagent.steps`, `s6-18.png` |
| Sub-agent dispatch, by voice | PARTIAL | It started, but on the wrong screen, because my launch method put Operit's window in front. The spoken reply admitted the mistake | `s4-voice-subagent.steps` |
| Sub-agent stop | PASS, with a catch | The X ended it and its model requests. Three seconds later the parent tried to dispatch it again, then tried shell commands for the same goal | `s3-subagent-stop.steps`, `s3-*.png` |

### Avatar states

- **Listening:** a ring or broken arcs without dots (`v3-a-listening.png`, `v5-c-after-tap.png`).
- **Thinking, running a tool and speaking:** the same orbiting arcs and dots, so these three look alike (`v3-b-thinking.png`, `v11-a-working.png`, `v5-a-speaking.png`). Tool cards below show the work.
- **Waiting for approval:** a prompt covers the avatar (`v6-b-after-voice-yes.png`).
- **Minimised:** a glowing ball that looked the same working and done. A notification announces completion (`b2-*.png`).
- The character is a still picture. A separate animated avatar feature is off and has no models by default (`08-assistant.png`).

## Defects

1. **Crash when the wake word hands over to conversation.** Operit's process died with a native crash five times during wake-word tests; at least one earlier handover worked. I read the crash dumps for the first two: both were null-pointer faults just as it released the wake recogniser. In the code, a second caller can skip waiting for the recording loop and free the recogniser while it is decoding. That cause is my reading, not proven, and ARM translation slows decoding, so a real phone may crash less or not at all. Evidence: `wake-crash-records.txt` (four), `w-1-wake-crash.applog.gz` and `wake-crash-tally.txt` (the fifth).
2. **Long sentences are lost at the default 5 s timeout** when speech recognition runs over HTTP. The timer keeps running while you talk. A 6-second sentence was dropped at 5 s (one saved run) and heard 2 of 2 times at 60 s; a short one was heard every time (`v17-*`).
3. **Always Listening did not start until the app was reopened** after I switched it on (one trial; the code agrees).
4. **Deaf when started cold from the assistant intent.** Voice mode opened but Android silenced its microphone (`v16-timeout60-short.*`). I launched it through adb and did not make it the default assistant, which may behave differently.
5. **The sub-agent stalled for about 100 s in the background** because Android froze the app, despite its battery exemption. It finished when I reopened Operit.
6. **The sub-agent's app lookup rejected "Settings" and `com.android.settings`.** The main model worked round it by dropping that parameter.

## Setup the sub-agent needs

- Its package is off by default (`25-subagent-default.png`).
- It needs a model that accepts images. The lab model does not, so I ran Qwen3-VL-4B on the guest's CPU for this role only (`24-ui-controller.png`).
- It needs a second bundled app with accessibility access. Android blocks that for sideloaded apps until the user allows restricted settings. Operit warns that using it can get accounts banned in other apps (`23-accessibility-warning.png`).

## License, privacy and permissions

- **License of v1.12.2:** LGPL-3.0, an open-source license.
- **License of the main branch** since commit b368dd4a (20 December 2026): "MIT + NO CLAUDE License (MITNC-1.0)". Anyone may use, change and sell it free of charge except Anthropic, its affiliates, people acting for it and automated systems it runs for its own benefit. Copies must carry the same exclusion. It does not change the terms of earlier releases, some contributions stay LGPL, and the logo is not licensed. That makes main source-available, not open source.
- **Telemetry:** I found no analytics SDK in the source, and the manifest turns off ML Kit's. The app contacts `api.operit.app` and `static.operit.app` for its market and sign-in, and showed a remote announcement on first run. I did not capture network traffic.
- **Permissions requested:** SMS read, send and receive, phone calls, camera, microphone, precise location, all files, draw over other apps, list all apps, install apps, change system settings, usage access and start at boot.
- **Bundled:** four APKs (accessibility provider, desktop, Shizuku and a 48 MB Android sub-package whose purpose I did not check), a Windows package and an Ubuntu system image.
- **What needs more access**, from the app's own table (`22-level-*.png`):

| Level | Adds |
|---|---|
| Standard | Basic use; I did not capture its table |
| Accessibility | Screen control on the main display |
| Debugger (Shizuku) | Android/data, system changes, virtual screens (which parallel sub-agents need) |
| Root | data/data |

## Lab changes that affect the results

- Installed with every runtime permission granted. Storage, battery exemption, app-install and restricted-settings access were set through adb.
- Wake phrase set to "computer". Timeout set to 15 s, then 60 s.
- Speech recognition pointed at Whisper base.en on the guest over HTTP. Operit's built-in recogniser worked but caught only the first word or two, because ARM translation made it slower than real time. That is the emulator's limit.
- eSpeak NG used for speech, because the image's Google voice data was incomplete.
- Except in the wake tests, I opened voice mode with Android's assistant intent, to avoid defect 1.
- Tool permission set to "Allowed" for the cancel and sub-agent tests; approval tests used the default "Ask".
- The emulator's microphone sometimes stalled, so a script restarted its audio service. I threw out runs where that happened, including four of the last five wake trials. The sub-agent's screen border crashed the emulator until I changed its graphics renderer.
- Operit itself was not modified.

## Not tested

- BLOCKED by the emulator: the built-in Ubuntu terminal (its shell crashes under ARM translation), and a fair trial of the built-in speech recognition.
- Not attempted: a real phone, Operit as the default assistant, the Shizuku and root levels, virtual screens and parallel sub-agents, the DeepSearching plugin, animated avatars, Google or cloud voices, personal wake-word recordings, workflows, MCP and the market.
- Source was read at v1.12.2 only. Of the main branch I read just the license. Operit 2 RC1, advertised in the app, was not tested.
