# OpenVision v2.15.0: hands-on report

**Recommendation: keep on the Watch List.** It launches now, and spoken answers, approval, denial and cancel all worked in the iOS Simulator. But its Hermes bridge fails with both Hermes 1.x releases tested, and the app stops hearing you about 26 seconds into a task. No physical iPhone or glasses were tested.

- **Project:** https://github.com/rayl15/OpenVision, v2.15.0, commit `e6bed12ad6f305c364ced30038c4c5b909533278`, app 2.15.0 build 16, MIT
- **Date:** 2026-12-24
- **Environment:** disposable macOS 26.6.2 guest (4 vCPU, 10 GB), Xcode 27.0 (27A266a), iOS 27.0 Simulator, iPhone 18 Pro
- **Audio:** BlackHole virtual mic and speaker, replies transcribed with whisper. The loop self-test passed both ways, with the mic silent during playback (`voice/selftest.log`).
- **Agent:** a real Hermes Agent dashboard in the same guest, using the lab's Ollama model `qwen4-35b-a3b-uncensored:mtp`
- **Configuration:** placeholder Meta credentials, blank Apple team, lab bundle ID. No product source was changed.
- **Previous result:** `1d5d920`, November 16, scored 2 (code) / 1 / 1 / 1

## Hallmarks

| Hallmark | Code | Hands-on | Final | Evidence |
|---|---|---|---|---|
| Voice | 2 | PARTIAL. Wake word and spoken replies pass. Interrupting works only with the wake phrase, and the new question was lost. | **1** | `voice/france5.*`, `voice/barge1.*`, `voice/barge3.*` |
| Hands-free | 2 | PARTIAL. Spoken yes, no and stop all worked on Hermes 0.21.6. Stop fails after about 26 seconds, and Hermes 1.0.3 and 1.1.0 don't work at all. | **1** | `voice/deny2.*`, `voice/yes.*`, `voice/cancel5.*`, `voice/deaf2.*` |
| Visual | 1 | PARTIAL. Orb, status word and transcript. No tool, command or approval detail with Hermes. | **1** | `ui/france5-speak.png`, `ui/yes-asking.png`, `voice/cancel-running.png` |
| Oversight | 1 | PARTIAL. One Hermes agent at a time was run, approved, denied and cancelled. Sub-agent dispatch was not tested; the code has no sub-agent view. | **1** | `voice/v5.err`, `voice/v10.err` |

## Correction to the November result

November recorded that every simulator launch crashed in Meta SDK setup. That came from building without code signing, not from missing Meta credentials.

| Build of v2.15.0, same source and placeholders | Launches | Result |
|---|---|---|
| Unsigned (`CODE_SIGNING_ALLOWED=NO`) | 4 | 4 crashed: `WearablesError(rawValue: 0)`, then the fatal "Call `configure()`" error |
| Ad-hoc signed | 4 | 4 ran: "Wearables SDK configured" |

Evidence: `ab/session-ab.log`, `ab/crash-unsigned.ips`, `ab/ab-signed.png`, `ab/ab-unsigned.png`.

- The unsigned build also logs Keychain error -34018. A Keychain failure inside the SDK is the likely mechanism, but the SDK is closed, so that part is inferred.
- I did not rebuild the November commit with signing. Its record shows an unsigned build with the same errors, and the two files involved have not changed since.
- November's ad-hoc signing attempts failed on a packaging defect that is still there (defect 6).
- The app still has a real weakness. `App/OpenVisionApp.swift` catches the setup error and carries on, then `Managers/GlassesManager.swift:47` uses the SDK anyway and crashes. There is no phone-only fallback.

## What was tested

| Check | Result |
|---|---|
| Unit tests | 198 of 203 passed. The other 5 (`CloudTTSFallbackTests`) crashed on simulator audio while a macOS microphone prompt was waiting, so they are environment-blocked. They were not rerun. (`unit.log`) |
| Onboarding, voice screen, settings | PASS |
| Hermes browser sign-in | PASS |
| Hermes 1.1.0 and 1.0.3 | **FAIL**: `session.create` returns 4001 `invalid_params` |
| Hermes 0.21.6 | PASS: sessions and turns work. Used for everything below. |
| "What is the capital of France?" | PASS: the recording says "The capital of France is Paris." |
| Reply time | 12.8 s from end of speech to finished reply text on a loaded guest; about 3 s on a later prompt. Time to first audio was not measured. |
| Interrupt without the wake phrase | **FAIL**: heard "Stop what is 2+2" and kept counting to 40 |
| Interrupt with the wake phrase | PARTIAL: speech stopped at 12, only "Two" of the new question was heard, and no answer came (one valid run) |
| Approval, no answer | Denied after the 4-second window; the folder stayed on disk |
| Approval, "No, do not do that" | PASS: `approval answered: deny`, folder `apple` still on disk |
| Approval, "Yes, go ahead" | PASS: `approval answered: once`, folder `banana` deleted |
| "Ok Vision, stop" about 10 s into a foreground command | PASS: exit code 130, process gone, heartbeat file stopped at 8 lines |
| Same, when Hermes had put the command in the background | PARTIAL: the turn ended, but the process kept running and the file grew from 7 to 42 lines. This is Hermes behavior; the app gave no warning. |
| "Ok Vision, stop" after about 26 s | **FAIL** in 2 of 2 sessions: nothing recognized, task kept running |
| Cancel by tapping the orb | Not established. The first attempt never started the task because the command was missed under heavy load; the second did not finish before the guest window closed. |

Void runs: `barge2` (wake word missed as the recognizer restarted), `cancel3` (a process left from the previous run), `uicancel` and `uicancel2` (guest load).

## Defects

1. **The Hermes bridge fails on both 1.x releases tested.** `HermesGateway.swift:492` sends `source: "openvision"`. Hermes 1.0.3's schema accepts only `cli`, `tui`, `gui`, `acp`, `tool` or `oneshot`. (`voice/voice1.err`, `voice/voice2.err`)
2. **The app goes deaf during longer tasks.** The speech recognizer ended about 26 seconds after it started, and `VoiceCommandService.swift:321-333` deliberately doesn't restart it while a task is running. The screen stays on "Thinking…". A real device may have a different time limit, but the missing restart is in the code. (`voice/v7.ts`, `voice/v11.ts`, `voice/deaf2-deaf.png`)
3. **Backend errors are silent.** The app shows a red banner and "Listening…", says nothing, and did not respond to the wake word afterwards. Repeating the wake word by speech was tried once. (`voice/v3-err.png` shows the banner; that particular error came from our switching Hermes versions.)
4. **Approval questions are too vague.** The app asks only "Hermes wants to recursive delete. Should it go ahead?" It never names the folder or command, and the screen shows neither the question nor any buttons. `HermesGateway.swift:896` prefers the general description over the actual command.
5. **A successful spoken stop looks like a failure.** It shows "Failed to send command… CancellationError". (`voice/cancel5-after.png`)
6. **Xcode's default simulator signing fails** on the bundled `KokoroSwift` resources. I worked around it by signing only the app and test targets through build settings. (`build-signed-default-FAILED.log`)
7. **The "Auto-End Timeout" setting does nothing.** The window is fixed at 4 seconds (`VoiceCommandService.swift:504`). That is also the time allowed to answer an approval.
8. **Onboarding and SETUP.md offer an iPhone camera that has no capture code.** SETUP.md also names the wrong Meta SDK version (0.4.0; the build uses 0.9.0).

## Safety

- **Meta telemetry:** the Meta SDK's analytics and crash reporting are on by default, and `Info.plist` still has neither opt-out key. The SDK binary contains a Meta telemetry address. I did not measure whether anything is sent. The app's own metrics are off by default.
- **Approvals:** the Hermes sign-in path denies on silence or an unclear answer, and always refuses sudo and secret requests. The Hermes API-key path has no approvals or interrupt, and the OpenClaw path has no approval handling.
- **Speech privacy:** wake-word recognition does not require on-device processing, so audio may go to Apple. The iOS prompt says so.
- **Network:** use only `https://` and `wss://` addresses.
- **Keys:** stored in the Keychain, with a fallback to a plain settings file if that write fails.
- **ChatGPT sign-in:** uses the Codex CLI's integration surface, which the changelog calls unofficial. Not tested.
- **Supply chain:** `Package.resolved` is not committed. Issue #74 reports macOS blocking a malicious script; I saw no block in our builds, and the project has one four-line build script.

## Activity

One person merges everything: rayl15 has 123 commits. Two others have contributed recently, with 11 and 8 commits; the latter's last merged pull request was October 4. The project began on 2026-02-09 and has 272 stars. CI builds the app but never runs its tests.

## Blocked or not tested

- **BLOCKED, needs hardware or an Apple team:** physical iPhone or iPad, device signing, Meta glasses registration, glasses camera and glasses audio
- **BLOCKED, needs accounts or keys:** Gemini, OpenAI, Grok and ChatGPT sign-in
- **Not tested:** OpenClaw, on-device models, Hermes sub-agent dispatch, orb-tap cancel, Hermes releases other than the three above, meeting notes, and whether Meta telemetry is sent

## What would change the recommendation

Working with current Hermes, listening throughout a task, naming the exact command in approvals, and one pass on a physical iPhone with glasses.
