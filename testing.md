# Hands-On Testing

I build the [scorecard](README.md#scorecard) in three passes. The [testing methodology](methodology.md) describes them in full so you can test new entries the same way. AI agents (Claude, through Claude Code) did the reviews and ran the lab tests under my direction.

1. **Code review.** A reviewer scored every agent on each pillar from its source code and docs, not its README.
2. **Blind review.** A second, independent reviewer re-scored every agent without seeing the first review's scores. Where the two disagreed, the blind score won.
3. **Hands-on lab.** The agents ran on a Mac mini (M4, 32 GB) in September 2026. A text-to-speech engine spoke each test phrase into a virtual microphone, a virtual speaker captured what the agent said out loud, and Whisper transcribed it. Screenshots captured each agent's visual state, and a reviewer looked at every one.

The September 2026 lab reached models through a Claude subscription on the official Claude Code CLI, plus free local models through Ollama, and used no other paid API keys. When a feature needed one, the result says **BLOCKED** rather than counting against the project. Later candidate follow-ups explicitly record any authorized credentials and service substitutions.

## Environments

| Environment | Used for |
|---|---|
| Docker (Ubuntu and Arch Linux ARM) | Paseo, OpenClaw's gateway, Hermes Agent, and an Omarchy 4 desktop built by Omarchy Mac's own installer |
| macOS 26 virtual machine (Tart) | OpenClaw's Mac app, TapQ, JARVIS for Claude Code, usejarvis and Hermes Agent's desktop app |
| Omarchy virtual machine (QEMU, Omarchy M's ARM64 image) | hey-jarvis on real Omarchy and real Hyprland (software rendered) |
| Android emulator (arm64) | Operit and Happy's web client |
| Local voice server (see below) | Voice apps that expect OpenAI's Realtime API |

## Results

The table below records the September run and its explicitly dated historical follow-ups. The November assessment below supersedes corresponding current-release claims.

PASS means it worked end to end, PARTIAL means some of the pillar worked, FAIL means it didn't work, and BLOCKED means it needs a paid key or hardware the lab didn't have.

| Agent | Voice | Hands-free | Visual | Oversight | Notes |
|---|---|---|---|---|---|
| OpenClaw (Mac app) | PARTIAL | ◐ | PASS | PASS | The "computer" wake word and spoken commands work on-device. Spoken replies couldn't be captured inside the VM. Launched two sub-agents by voice, approved one and cancelled one. A spoken "allow" or "stop" is treated as chat text. |
| OpenClaw (browser Talk) | PASS | ◐ | PASS | PARTIAL | Pointed at the local voice server by config. Answers aloud and barge-in works. Approvals are buttons only. A spoken cancel was followed by OpenClaw re-sending the request. |
| Hermes Agent | PASS | ◐ | PASS | PASS | Local wake word, speech-to-text and text-to-speech. Barge-in worked in the desktop app but failed in the command-line voice mode. Delegated to Claude Code by voice and showed it live on its kanban board; interrupt worked. Its default "smart" approvals let a local model approve an `rm -rf` of a test folder with no human prompt. |
| usejarvis 0.15.0 | PARTIAL | ◐ | PARTIAL | PARTIAL | October re-test: native wake/transcription/reply and Research Analyst delegation worked, but wake-word interruption failed. Local 7B responses took 71–90 seconds and later turns reused stale tasks. Spoken approval/denial/child cancellation and all visual states are not certified in this run. [Exact coverage](lab/evidence/2026-10-06-retest/README.md). |
| JARVIS for Claude Code | PARTIAL | ◐ | PASS | PASS | Understands speech (no wake word). Speaking back needs a paid Fish Audio key (BLOCKED). Watched a live Claude Code session and cancelled a run by voice. |
| TapQ | PARTIAL | ◐ | FAIL | PARTIAL | The "hey tapq" wake word and spoken approval prompts work on-device, and a Claude Code action was approved and denied by voice. Conversation needs an OpenAI key (BLOCKED). No UI by design. TapQ has since been rebuilt; see [December 25](#december-25-tests-with-real-coding-agents). |
| hey-jarvis | PASS | ◐ | PASS | PASS | On real Omarchy and Hyprland, answered through Claude and spoke the reply, with every conversation phase shown. The consent window opens without keyboard focus and is covered by the conversation window, so approving a command needs a click, and an unattended request turns into a denial after 45 seconds. |
| Paseo 0.10.3 | PASS | ◐ | PASS | PARTIAL | October re-test: real browser speech round trip, barge-in and a Codex child writing verified content passed. Default Codex permissions repeatedly asked for a click to allow speech; spoken approval failed. A separate stop test interrupted the Codex agent but left its subprocess running. [Exact coverage](lab/evidence/2026-10-06-retest/README.md). |
| Happy | BLOCKED | ◐ | PASS | PASS | From a phone, monitored two Claude Code sessions, approved an edit and a command, and cancelled a run. Free voice (20 minutes a month) was confirmed but couldn't be exercised without an emulator microphone. |
| Operit | BLOCKED | ◐ | PASS | FAIL | Ran on a local model as Android's default assistant with its floating avatar. The small local model never made the sub-agent tool call. Its default wake phrase is "O", matched anywhere in a transcript. |
| omavoice | PASS | ◐ | PASS | BLOCKED | Tested with a one-line URL change against the local voice server. Answered aloud with barge-in and a live trace of each step. Delegation wasn't completed because the lab's Claude login had expired in that VM. |
| omarchy-voice | PARTIAL | ◐ | PARTIAL | FAIL | Tested with a one-line URL change. Answered a desktop question aloud. The local 7B model read tool calls aloud instead of making them, which is a limit of the model, not the app. |

Not run hands-on in the September campaign (later November checks are documented below): Qwen Audio Agent, Sutando and OpenClicky, which need paid voice keys; N.E.K.O, AIRI and Newelle. The commercial assistants were scored from vendor documentation.

## Candidate Follow-ups

### Release re-tests and OpenVision review — 2026-10-06

Paseo 0.10.3 and usejarvis brain 0.15.0 were tested in disposable home-lab VMs using the existing shared model/voice services. No new paid API keys were needed. **These are scoped results, not a blanket full-test pass.** Paseo retains full voice but drops to partial oversight after its Codex stop test left a subprocess running; it moves from Mission Control to Jarvis Agents on its voice/visual scores. usejarvis drops to partial voice because the normal wake-word path did not interrupt playback. Full visual/oversight scores retained in the scorecard still include the earlier source and September lab evidence; untested current-release paths are identified in the [release report](lab/evidence/2026-10-06-retest/README.md).

**OpenVision stays on the Watch List.** Two independent reviews found full voice and conditional Hermes Dashboard hands-free controls, but partial visual/agent oversight. The pinned source built successfully after correcting the VM toolchain setup, then crashed on startup with example Meta configuration. Runtime voice, glasses and remote approvals remain blocked; a working phone-only startup was not established. See the same report for the exact commit, startup error and caveats.

The September usejarvis 0.14.0 results covered delegation and sub-agent orbs. The September Paseo 0.9.2 run used Claude Code, including its then-observed skip-permissions behavior and voice-agent approval of child requests. Those observations do not establish how the current Codex configuration handles permissions.

### Hey Jev — 2026-10-04; adapted follow-up 2026-10-05

**Deferred; not added to the curated list.** At commit `24e4b378350d999d2b45ff2549ea039c2bc7863d`, two code reviews found partial voice and hands-free support, a native visual dashboard, and no agent oversight. Initial tests in the disposable macOS 26.6.2 VM verified startup, local recognition, wake matching and timer functions; cloud conversation was blocked by missing keys.

The follow-up used an explicitly authorized existing Jev key for the unchanged TypeSafe classifier, the official Claude CLI with subscription authentication for answers, macOS speech synthesis, and local Whisper dictation. In this **adapted build**, wake-and-question, spoken answers, timer creation/query/cancellation, a supported Safari-plus-timer command, and voice-started/stopped dictation with verified paste and saved text all passed. Interruption during a spoken reply failed. Unsupported Calculator was silently skipped in another compound command. Actual dashboard states and dictation UI were inspected. The original Fish Audio/OpenRouter services remain untested; substitutions do not establish that those integrations work.

The clean install needed two missing build dependencies, `setuptools` and `py2app`. The real wake loop also saved unrelated speech as a WAV even though the Privacy screen says it discards speech not addressed to it. The pinned repository has no declared license. Resolve that retention discrepancy and license uncertainty before recommending it for Voice Assistants. See the [initial report](lab/evidence/hey-jev/README.md) and [adapted test notes, patch and evidence](lab/evidence/hey-jev/adapted/README.md).


### OpenDots — 2026-10-05

**Service/integration audit — 2026-10-06:** our shared voice service and OSS adaptation had defects that invalidated the earlier blame assignment. After fixing capacity recovery, playback events, durable history, compute-result handling, bounded media teardown and call receipts, the direct service passed five live scenarios; OpenDots passed nine continuous-voice checks and six fault scenarios (control loss ends the call safely, without automatic reconnect). A real process restart preserved all seven conversation messages, pages and calls exactly. Final validation: 192 application tests, 16 service tests, typecheck, lint and production build. This evaluates phone-like voice communication; physical-device qualification is outside scope. **Remains on the Watch List because this is a custom adaptation, with spoken approval/cancel still absent.** See [patch, recordings, exact coverage and limitations](lab/evidence/opendots/integration-audit/README.md).

**Historical adapted follow-up (superseded by the audit above):** tested real continuous calls using the existing hosted OSS speech stack, with OpenDots and Chromium running in a disposable Bumble VM. Recorded speech, audible interruption, voice-to-compute page creation, mute/hangup, and same-chat text follow-up passed with the disclosed local-runtime/voice patch. The original page request failed when the local model invented a space ID; a default-destination request succeeded. The adapter uses in-memory agent history, and the generated receipt inaccurately claimed an interrupted count completed. No physical phone or spoken approval/cancel pass is claimed. The final adapted suite passed 184 tests, build, typecheck and lint. **Remains on the Watch List.** See [setup, patch, audio, screenshots and limitations](lab/evidence/opendots/adapted/README.md).

The original stock/partial test follows:

**Added to the Watch List.** At commit `71efd82cd883df7b107d663bd36435a1d8a2d12a`, OpenDots implements continuous browser voice calls with configured interruption, a dashboard, and delegation to a specialist compute agent. A tap to begin a phone-browser call is useful even without a wake word. The existing hallmark rubric gives partial voice/hands-free/oversight and full visual credit from code; this is not a claim that live calling passed.

The unchanged production build ran on Apple silicon macOS with Node 26.8.2 and Chrome for Testing 154.0.8037.92. Desktop page creation/save and a 390 × 844 touch-enabled browser's persisted document view and pause/resume controls **passed**. A separate direct-agent probe using real local Ollama answered a question and invoked the page tool to save exact content in SQLite. That probe bypasses the Intelligence transport and does not establish a working browser conversation. No physical phone, iOS background audio or cellular handoff was tested.

Stock conversations and calls returned HTTP 503 for missing service configuration: **BLOCKED**, not failed. CopilotKit Intelligence is a separate dependency that local model access does not replace; stock speech additionally needs OpenAI Realtime. Spoken approval/cancel tools and automatic multi-Dot coordination are absent. Calls cap at 15 minutes and six compute requests. The upstream fixture suite passed all 182 tests with one worker after two timeouts in the initial parallel run. See the [report, source findings, screenshots and reproducible probes](lab/evidence/opendots/README.md) for exact coverage and service requirements.

## Findings

- **No agent was fully hands-free.** That changed in December, when Hermes Agent [did a whole job by voice](#december-24-popular-project-re-tests). Every agent tested could hear you and talk back, but approving, denying or cancelling the agents it launched still needs a click or keypress somewhere. TapQ comes closest, with spoken approve and deny.
- **Permission defaults are the biggest risk.** Several leading agents turn off or automate approvals by default: OpenClaw runs shell commands without asking, Hermes auto-approves "low-risk" commands, Paseo's voice agent can approve its own sub-agents, and TapQ and JARVIS for Claude Code start Claude Code with permission checks skipped. Claude Code 2.1.283 itself now defaults to an "auto" mode that approves low-risk actions. Tighten these before giving an agent your machine.
- **Hermes Agent can adopt your Claude Code login.** Its `anthropic` provider reads Claude Code's saved credentials and calls Anthropic while presenting itself as Claude Code. Turn off `auth.adopt_external_logins` and use a different provider if you don't want that.
- **Omarchy runs on Apple Silicon.** [Omarchy M](https://omarchy.org/news/2026/09/introducing-omarchy-m/) installs natively on M1 and M2 Macs and ships ARM64 VM images, which is how the Omarchy tests ran.

## Local Voice Instead of Paid Keys

Many voice agents expect OpenAI's Realtime API. A free stack running locally on Apple silicon can stand in for it:

- [Hugging Face speech-to-speech](https://github.com/huggingface/speech-to-speech) as an OpenAI-compatible Realtime server, with Parakeet for speech recognition, a local model through Ollama, and Kokoro for speech. About 1.1 to 1.5 seconds from the end of your speech to the first spoken word, with barge-in and cancel.
- [mlx-audio](https://github.com/Neywa-Labs/mlx-audio) for OpenAI-compatible transcription and speech endpoints.

Whether an agent can use it depends on whether its OpenAI address is configurable:

| Agent | Can it point at a local server? |
|---|---|
| OpenClaw | Yes, by config (server-side relay with a custom endpoint) |
| omavoice, omarchy-voice | Not by config: the address is hardcoded. Changing one line works, and both then ran against the local server. |
| TapQ, OpenClicky | Not by config in September: the address was hardcoded in source. TapQ 0.6 takes a custom address. |
| usejarvis | Local STT supports an OpenAI-compatible endpoint; an authenticated service needs a proxy because the client omits its Authorization header. Generic compatible TTS is not a stock option; this re-test used Edge TTS. |
| JARVIS for Claude Code, Sutando | No. They use Fish Audio and Gemini Live, not OpenAI's protocol. |

A hardcoded address is a small porting job, not a mark against an agent's voice design.


## November13 lab continuation — partial

Continued the November re-verification in disposable Linux/macOS guests using the authorized permanent Pocket and Mac Ollama services plus the authorized Codex login copy. New results include packaged OpenJarvis desktop client chat, native AIRI chat and analytics preference persistence, OpenClaw authenticated Codex chat, and Sutando native menu-bar build/launch. Foreground worker cancellation failed in Paseo with subscription Codex and in Dodaios; the recorded workers were terminated after verification. Newelle's corrected computer wake phrase produced two independently transcribed spoken replies; its spoken-stop behavior remained delayed. Paseo transcribed microphone input but reported its speak tool unavailable, so non-silent interface audio is not counted as a spoken reply or barge-in pass. Dodaios's tested speech adapters were incompatible with Pocket. These are scoped observations, not updated full-release scores. See [versions, evidence, adaptations and limits](lab/evidence/reverification-2026-11-12/README.md) and the [remaining test matrix](specs/plans/archive/0001-november-reverification.md). Phone tests remain separate. DotDial guest ChatGPT sign-in completed November15; native identity and microphone permission verified, but real call attempts failed with HTTP404 during profile lookup before audio connection. See the dated submission evidence; dependent voice/control tests remain blocked.

On November15, Sutando0.13.0's explicitly authorized native Codex core completed real file work and recovered through the menu's restart control. Stop Core CLI stopped the core but left its executing worker writing heartbeats; the harness then terminated that worker. The copied guest Codex credentials were removed afterward. OpenJarvis's actual Bash installer, running backend and official desktop1.0.5 were tested for consent, saved opt-out and native restart behavior with real Mac Ollama replies. Analytics delivery was blocked in the guest throughout; the tests observe attempted connections, not external payloads. See the [case results, setup qualifications and dependency-audit limits](lab/evidence/reverification-2026-11-12/nov15/README.md). No full E2E certification or submission acceptance is implied.

On November16 UTC, Newelle1.6.1's native Run/Skip controls enforced independently checked file effects. Voice Mode cancellation left the real foreground worker running; new manually approved work afterward succeeded. The current official AIRI0.15.4 native build passed local-model chat, saved analytics-off after process restart, and Hearing recognition through Pocket. Both its speech preview and main runtime received Pocket audio but produced silent speaker captures; an independent speaker-route control passed. OpenJarvis desktop1.0.5 also completed its own Linux backend dependency installation/start and visibly answered “Four,” after resolving the guest's Rust and configuration-path prerequisites. See [exact cases, observer qualifications and cleanup](lab/evidence/reverification-2026-11-12/nov16/README.md). These are scoped results; the remaining matrix and full-release score dates are unchanged by a partial result alone.

## November 16 assessment — partial qualification

The six stale releases now have reconciled decisions, using independent source reviews and real lab evidence. Current scorecard records for OpenClaw v2026.11.3, AIRI v0.15.4 and Sutando v0.13.0 carry **Partial** coverage and the assessment date/version. Their full voice scores retain source or earlier provider evidence where current native/paid-provider tests remain blocked or partial; they are not November native voice passes. OpenClaw and Sutando oversight drop to partial.

Newelle1.6.1 moves to Voice Assistants: real manual approvals passed, but native Stop left both direct and managed-subagent workers alive. Paseo0.15.4 and usejarvis0.17.6 move to the Watch List, with their voice/setup and oversight limits preserved. OpenJarvis moves from Mission Control to Agent Frameworks after real Pause failed to stop work. Dodaios and OpenVision remain on the Watch List; Jarvis Vocal's author aliases do not justify promotion.

Paseo's corrected native MCP/turn-detector setup produced an independently transcribed spoken answer in original Auto-review mode without a click. Default permissions required speech approval clicks; current interruption/new answer remained partial. OpenJarvis's packaged desktop also spoke an independently transcribed factual answer with the disclosed one-line TTS URL change; native microphone access remained denied despite a passed independent route control. DotDial's authenticated404 was traced to profile versus conversation-ID handling; a supported configuration workaround connected, but its recorded reply had no speech transcript.

| Current release/configuration | Voice | Hands-free | Visual | Oversight |
|---|---|---|---|---|
| OpenClaw v2026.11.3 | PARTIAL native; full retained from source/prior browser | PARTIAL | PASS UI | PARTIAL; exec safely refused approval binding |
| AIRI v0.15.4 | PARTIAL; Hearing passed, tested Pocket output failed | PARTIAL source | PASS native state/chat | PARTIAL source; no native task pass |
| Sutando v0.13.0 | BLOCKED live: Gemini key | PARTIAL source | PASS native UI | PARTIAL; real core task passed, worker stop failed |
| Newelle1.6.1 | PARTIAL; repeated wake/reply passed, interruption limited | PARTIAL; pending card not resolved by voice | PASS native state/subagent UI | PARTIAL; nested approval worked, worker stop failed |
| Paseo0.15.4/Codex | PARTIAL; original-mode speech passed, barge-in exchange unqualified | PARTIAL; mode-specific speech cards | PASS actual workspace | PARTIAL; file approval effects passed, actual stop failed |
| usejarvis0.17.6/sidecar0.12.1 | BLOCKED current adapter setup; earlier voice partial | PARTIAL source | PARTIAL native onboarding; browser chat passed | PARTIAL source; current runtime not certified |
| OpenJarvis13706f2/desktop1.0.5 | PARTIAL; CLI and native output passed with URL change, native input denied | No wake/full spoken loop established | PASS actual chat/dashboard | PARTIAL; approval effects passed, Pause worker stop failed |

See [decisions, source disagreements, safety/license audit and remaining gaps](lab/evidence/reverification-2026-11-12/assessment.md), [November16 case evidence](lab/evidence/reverification-2026-11-12/nov16/README.md), and [DotDial's sanitized diagnosis](lab/evidence/submissions-2026-11-12/dotdial-nov16-diagnosis.json). PR#3 ibara and PR#4 /call-me remain unaccepted evaluation requests. Supported paired-desktop, ready-phone, physical-device, Windows and enumerated permission/recovery coverage remain visible in the [original test matrix](specs/plans/archive/0001-november-reverification.md); complete cross-repository E2E is still not claimed.

The November 16 no-Tailscale follow-up completed ibara's independent MCP/local-daemon component checks; 573 upstream fixture tests passed across corrective reruns, with 2 platform-assumption failures left unqualified. OpenVision built for the iPad simulator and unsigned iOS devices, but simulator launches and the upstream test host still hit the Meta SDK initialization crash. (Corrected December 24: the crash came from our unsigned builds; signed builds launch.) Physical iPad/voice/glasses coverage is not inferred. See the [component and iPad evidence](lab/evidence/reverification-2026-11-12/nov16/README.md).


## November 16 release follow-up

Qwen Audio Agent 2.1.0 now has two independent source reviews, a verified Linux source build and bounded native testing. Stock WebUI voice through the permanent local Realtime/Pocket service passed France/Paris and acoustic interruption/new answer. Native manual backend approvals enforced deny/approve file effects; a separate task required fresh permission. Native task cancellation nevertheless left the real Codex worker alive while the API reported cancelled. Scores are 2/1/2/1 with Partial coverage; spoken backend approval/cancel and other providers/platforms remain unqualified. An initial silent audio run was discarded after finding Playwright's mute flag, then repeated successfully.

Paseo 0.16.0 fixes the tested native current-turn Codex Stop failure: the actual worker stopped, older intentional background work survived stopping another turn, and dedicated native background stop cleared inventory and killed that worker. The actual0.15.4 baseline failed the same still-running-turn condition. This supersedes the older cancellation finding for the tested0.16 path and supports moving Paseo to Mission Control with Partial coverage (2/1/2/2). Current 0.16 Auto-review voice and barge-in passed with supported MCP injection, permanent Pocket/Alfred and Codex apps disabled; default apps misrouted the voice reply. This does not qualify spoken task approval/cancellation; older 0.15.4 mode evidence remains historical. See [exact release cases and source reviews](lab/evidence/reverification-2026-11-12/nov16/README.md#release-follow-up).


OpenClaw 2026.11.4's native Codex path now passes real manual deny/allow-once file effects, executing-worker Stop, rejection of a stale denied approval and recovery with a new permission. This supersedes the earlier conditional oversight result for this configured path:2/1/2/2, Partial overall coverage. The separate official Codex extension, correct subscription wire adapter, auth-only import and isolated agent home were required setup. Default YOLO/full execution and automatic learned-skill persistence remain safety notes. Native Linux Tauri UI was black in the tested display; browser Control UI worked. Mac11.3 speech and untested11.4 platform/worker/child cases remain separately qualified. See [current cases](lab/evidence/reverification-2026-11-12/nov16/openclaw-114-native-cases.json).

In 0.16 Default permissions, spoken yes/no again became new chat turns and acknowledgement speech waited at a card. Manual Accept produced a verified audible reply; that click is not a hands-free pass. The current configured voice/barge-in result uses Codex apps disabled, while default-apps failure is retained.

## November curation finalized

The [final decisions](specs/research/november-final-dispositions.md) place DotDial on the Watch List, include ibara and /call-me as building blocks with explicit coverage limits, and retain the conservative existing-entry placements above. Tests with failed outcomes are complete observations; unexecuted platform, device and permission variants remain unqualified in the archived matrix. This closes the curation campaign without claiming every project passed complete E2E testing.

Component-placement correction: /call-me is listed under Tools and Protocols as a phone question/answer transport; actual spoken replies passed, and intermittent Android/Bluetooth background failures remain disclosed. ibara is listed under Computer and Browser Use: local build/MCP/daemon checks support the component listing, while its required Omarchy/Tailscale paired-desktop E2E remains unverified. Neither receives a Jarvis scorecard row, and neither entry claims complete spoken action enforcement or cancellation.

DotDial is accepted on the Watch List as an early desktop voice client. Its authenticated call connected after a supported configuration workaround, but the 52.82-second speaker recording yielded no verified spoken reply while the microphone control transcribed the question. The audible-reply test is FAIL for this configuration; cause remains unresolved. Wake/barge-in and a complete voice loop remain unqualified. See the [recorded case and limits](lab/evidence/submissions-2026-11-12/dotdial-nov16-diagnosis.json). No Jarvis scorecard row or full voice pass is added.

## December 24 OpenUltron test

[OpenUltron](https://github.com/codeWithNitish01/OpenUltron) joins the Watch List after two independent source reviews, the second blind, and two hands-on runs at [`a28c507`](https://github.com/codeWithNitish01/OpenUltron/tree/a28c507deaa69efb8bfbfdb9db4301a04af65707): its server and browser HUD on Linux, and its desktop app on Windows 11 Arm64, where it ran under x64 emulation. All of them scored it 2/1/2/1. Both runs used a local model, a virtual microphone and no source changes. The repository dates from November 28, 2026, under the three-month mark for promotion. Its [NOTICE](https://github.com/codeWithNitish01/OpenUltron/blob/a28c507deaa69efb8bfbfdb9db4301a04af65707/NOTICE) credits OpenJarvis as the base and disclaims any Stanford affiliation.

| Hallmark | Result |
|---|---|
| Voice: 2 | PASS. The Windows app heard its wake word offline, answered aloud and stopped for a new request or "Ultron, stop", though a bare "stop" was ignored twice. In the HUD, the default browser speech recognition passed with three of four interruptions; with local Whisper, both interruptions failed. |
| Hands-free: 1 | PARTIAL. In both, a spoken "no" blocked a real file move and a spoken "yes" performed it. In the HUD's Whisper mode, short answers [hung it](https://github.com/codeWithNitish01/OpenUltron/blob/a28c507deaa69efb8bfbfdb9db4301a04af65707/frontend/src/pages/UltronPage.tsx#L1266). A running PC-control job can't be stopped by voice, and agents can't be started by voice. |
| Visual: 2 | PASS. The desktop orb and the HUD showed what the assistant was doing. |
| Oversight: 1 | PARTIAL. An agent wrote the requested file with a live trace, but Pause [only writes a status](https://github.com/codeWithNitish01/OpenUltron/blob/a28c507deaa69efb8bfbfdb9db4301a04af65707/src/ultron/agents/manager.py#L289): a shell loop was still running 78 seconds later and finished on its own. It also outlived the tool's 60-second timeout. |

**PC control (Pilot).** By voice it added two numbers in Calculator, and it asked before pressing Delete, obeying both a spoken no and a spoken yes. Pressing Esc twice stopped it at once in one run. The project's README says moving the mouse stops it too, but it kept going in all three tries while typing or partway through its steps, because the pointer is [only checked between actions](https://github.com/codeWithNitish01/OpenUltron/blob/a28c507deaa69efb8bfbfdb9db4301a04af65707/src/ultron/server/pilot_mode.py#L481). Saying "Ultron, stop" was heard, but it typed on to the end.

Safety: the agents page refused shell commands without offering an approval, and its trace left the refusals out. Agents write files without asking. The Windows app listens locally, but the HUD's default recognition sends audio to Google or Microsoft, and replies are spoken through [Microsoft Edge text-to-speech](https://github.com/codeWithNitish01/OpenUltron/blob/a28c507deaa69efb8bfbfdb9db4301a04af65707/src/ultron/ultron_voice.py#L80) unless you turn on the offline voice, which worked. With no NVIDIA key set, the app still contacted NVIDIA's model service 490 times in 44 minutes. No analytics traffic appeared in about an hour on Linux, and the servers listened on localhost only.

Setup: on a clean Windows install the app can't hear anything until Microsoft's Visual C++ runtime is added, and nothing says so. The documented install failed on Linux with Python 3.12 and worked with 3.11. Not tested: the Android app, Voice ID, Vision mode, Pilot on websites, messaging channels, and native x64 Windows, so response times weren't scored.

## December 24 release re-tests and promotion reviews

Every project here ran in a disposable lab guest, unmodified, with local models and no paid keys. Some needed a small local relay to match the lab's voice service. "Cancel" was checked by watching the real process and the file it was writing, not the interface. Scores are voice, hands-free, visual and oversight. The [testers' reports](lab/evidence/2026-12-24-retest/README.md) have the details.

| Project | Voice | Hands-free | Visual | Oversight | Score and decision |
|---|---|---|---|---|---|
| OpenClaw 2026.12.20 | PARTIAL | FAIL | PASS | PASS | 2/1/2/2, unchanged, Partial. Voice and hands-free keep credit from the Mac app test and the docs. |
| Paseo 0.22.4 | PARTIAL | PARTIAL | PASS | PASS | 1/1/2/2. Voice drops from full to partial. Stays in Mission Control. |
| Nerve 1.7.0 | PARTIAL | PARTIAL | PASS | PASS | 1/1/2/2. Stays on the Watch List until its next release. |
| AIRI 0.16.2 | PASS | PARTIAL | PARTIAL | PARTIAL | 2/1/2/1, unchanged, now Hands-on. |
| Qwen Audio Agent 2.2.0 | PASS | PARTIAL | PASS | PARTIAL | 2/1/2/1, unchanged. |
| hey-jarvis 2.5.0 | PASS | PARTIAL | PASS | PARTIAL | 2/1/2/1, unchanged. This replaces the September PASS for oversight. |
| usejarvis 0.18.1 | PARTIAL | PARTIAL | PASS | PARTIAL | 1/0/2/1. Stays on the Watch List. |
| OpenVision 2.15.0 | PARTIAL | PARTIAL | PARTIAL | PARTIAL | 1/1/1/1. Stays on the Watch List. |
| Infomarchy 1.7.0 | Absent | Absent | PARTIAL | PARTIAL | 0/0/1/1. Stays on the Watch List. |
| Muse-Native-Live [`114b9f4`](https://github.com/jadhavJester/Muse-Native-Live/tree/114b9f478513dc130fa748fdcd81286ea71346d1) | BLOCKED | BLOCKED | PARTIAL | BLOCKED | 2/1/1/1 from code. Joins the Watch List. |

**OpenClaw.** Commands still run without approval by default, and it still saves learned skills without asking. In Ask me mode, deny and allow had the right effect on disk, including for a sub-agent's request. Stop ended the running command and a background sub-agent; a command that had moved to the background needed the Processes panel. Browser Talk answered aloud and stopped when interrupted. Spoken yes and no never resolve an approval, by design, and spoken cancel is unproven because the lab's voice model never called the tool for it. Only the Linux gateway and browser interface ran: the native apps, wake word, orb, messaging channels and ACP coding agents weren't tested, and browser WebRTC Talk is BLOCKED on an OpenAI key.

**Paseo.** Ran with OpenCode, not the Codex setup from November. Stop, background Stop, archive and delete all ended the real process. Both local speech-to-text models we tried failed all eight trials after 40 seconds or more of quiet, which matches an [open upstream bug](https://github.com/getpaseo/paseo/issues/13085), and the default model couldn't be installed that day because its archive had been replaced. Barge-in with a new question passed only with an external speech-to-text service, there's no wake word, and "yes", "no" or "stop" alone were ignored. Spoken yes and no did resolve a sub-agent's request, checked on disk, but not the voice agent's own request. Without being told to ask, the voice agent approved its sub-agent's shell command itself. Spoken cancel worked once; in three other tries it used its kill tool and the process kept running while it said the work had been stopped or terminated. OpenCode 1.x never spoke, so this used 2.6.7. Claude Code, Codex, the desktop and mobile apps and the relay weren't tested. We ran Codex and Claude Code on [December 25](#december-25-tests-with-real-coding-agents).

**Nerve.** Board delegation, sub-agents, approvals and stop all worked, checked on disk, so it meets the Mission Control bar for oversight. The default wake phrase can't match, though a custom one works. Default spoken replies failed silently and worked through an OpenAI-compatible service, and speech ran on for about 22 seconds after an interruption. The Desk page said nothing was running while a background command was. It stays on the Watch List because upstream [fixed data-loss bugs found in 1.7.0](https://github.com/daggerhashimoto/openclaw-nerve/pull/674) but hasn't released the fix, there's no login by default, and it has one human maintainer. The realtime call is BLOCKED on an OpenAI key or ChatGPT login.

**AIRI.** The official macOS app held a real spoken conversation with Apple's speech recognition and its own bundled Kokoro voice: it ignored a question without the wake word, answered one with it, and stopped mid-story for a new question. That takes setup, because by default speech waits for a click to send, replies are silent until you choose a voice, and the default Kokoro build was garbled on this virtual machine. A spoken "no" rejected a command; a spoken "yes" only raised a second card. Background sub-agents ran and were listed, and allow and deny by click worked for terminal and desktop actions. Nothing stopped an approved command: it kept running after spoken cancel, the chat's Stop and the background task's Stop. Analytics is on by default and contacted its server before the notice appeared. November's silent result with the lab's Pocket voice service wasn't repeated; from the source, an audio format mismatch in the lab's service may explain it. External coding agents, the wider approval modes and other platforms weren't tested.

**Qwen Audio Agent.** Cancelling stopped an OpenCode command within a second. A Codex command was stopped at 9 seconds old, but one cancelled at 46 seconds was still writing 109 seconds later while the interface said cancelled. Spoken approve, deny and cancel all failed without running anything unapproved; the lab's small voice model is a likely cause, so that doesn't show the feature is broken on the supported paid models. With OpenCode's own defaults, a shell command ran without an approval request. Wake word, the desktop and mobile apps and the paid voice providers weren't tested.

**hey-jarvis.** With Claude, the consent window opens behind the conversation window and needs a click. With Codex 0.157.1 and 0.159.2 it never appeared, and Codex 0.180.0 rejected every request. Any speech during consent, including "yes", denies the action. Cancelling worked in compatibility mode, but in a native Claude session voice, the window's close button and `jarvis session stop` all left the command running. The pinned `av` 18.1.0 package was withdrawn for memory corruption. Claude Code used a local model here, and native Codex sessions are BLOCKED on a ChatGPT login. Real models gave the same results on [December 25](#december-25-tests-with-real-coding-agents).

**usejarvis.** The project now calls itself Pillow and has removed its wake word and spoken replies on purpose, so the old "wake-word assistant" description no longer fits. Talking needs a click or a held key, which scores 0 for hands-free even though a spoken "yes" or "no" settled some approvals. A running shell command survived the Stop button, spoken "stop", spoken "cancel" and the emergency Kill; after the spoken cancel it said the command hadn't run. Two sub-agents ran at once and could be stopped with a click, but a sub-agent's approval request is refused without reaching the user, and the job is marked completed. On a new install, nothing enforced an approval when a typed request, worded to skip asking, ran a shell command as root. Fifteen seconds after the desktop app started it saved a screenshot and its text and sent one to the vision model; setup asks to watch which app you are in but doesn't mention screenshots. Native setup, which failed in November, now works on Linux and macOS. In the macOS notch, its main interface, the talk keys got a written answer, and yes and Esc settled approvals when it asked. But commands requested there ran without asking even with approval for commands switched on, clicking stop showed "Stopped" while the command kept running, and its cards to start or stop a sub-agent were denied by the system before anyone could answer. Windows, hosted accounts and cloud models weren't tested.

**OpenVision.** This is its first run past the launch screen, and it corrects our earlier results. We blamed the launch crash on the Meta SDK setup, but it came from building without code signing: from the same source, four of four unsigned launches crashed and four of four locally signed ones ran. In the iOS Simulator, with a real Hermes 0.21.6 agent, it answered aloud, a spoken "no" kept a folder, a spoken "yes" deleted one, and "Ok Vision, stop" ended a running command. Its bridge failed with Hermes 1.0.3 and 1.1.0. About 26 seconds into a task it stopped hearing anything in two of two sessions, so spoken stop no longer worked; a real device may differ. Interrupting needs the wake phrase, and the new question was lost. It asks for approval without naming the command or folder. 198 of its 203 unit tests passed, and the other five crashed on simulator audio. The Meta SDK's analytics and crash reporting are left on. A physical iPhone, the glasses and the Gemini, OpenAI, Grok and ChatGPT backends are BLOCKED; its default OpenClaw backend wasn't tested.

**Infomarchy.** It found agents running in terminals, but it said nothing was waiting while OpenCode, Claude and Codex each waited for permission, showed a working OpenCode session as idle and missed background Claude sessions. Stopping interactive Claude and standalone OpenCode worked. Stopping Codex or default OpenCode closed the window but not the command. It can't start or approve work. One OpenCode run used OpenCode's free hosted model instead of the local one. Fleet, Web Mode and Hermes hosts weren't tested.

**Muse-Native-Live.** Two source reviews, the second blind, agreed on everything except the overlay, where the lower blind score stands. Real conversations need a Gemini key and a Muse account, so they're BLOCKED. What could run offline did, on Linux: the project's own 72 tests passed, the "jarvis" wake word accepted two spoken phrases and ignored three others, and the overlay drew each state. Cancelling a turn [abandons the `muse-cli` process](https://github.com/jadhavJester/Muse-Native-Live/blob/114b9f478513dc130fa748fdcd81286ea71346d1/jarvis/muse_bridge.py#L216) instead of ending it (checked with a stand-in command), and nothing tells the remote agent to stop. "Pause" and "Mute" are [taken as stop words](https://github.com/jadhavJester/Muse-Native-Live/blob/114b9f478513dc130fa748fdcd81286ea71346d1/jarvis/daemon.py#L156) and never reach the media controls the README describes. Spoken requests go to an agent with mail and GitHub access without a confirmation step. The repository was four days old with one contributor.

## December 24 popular-project re-tests

These are the Jarvis projects with more than 1,000 stars that the morning's round missed. An overloaded lab machine cut the first runs short, so we finished most of them later the same day. "Not run" below means exactly that, and a score beside it comes from the code or an earlier test. Speech accuracy and response times weren't scored. The [testers' reports](lab/evidence/2026-12-24-retest/README.md) list what's left.

| Project | Voice | Hands-free | Visual | Oversight | Score and decision |
|---|---|---|---|---|---|
| Happy cli-1.2.8 | BLOCKED | BLOCKED | PASS | PARTIAL | 1/1/2/1. Voice and oversight drop to partial. Stays in Mission Control on its stars. |
| Hermes Agent 1.1.0 | PASS | PASS, with two settings changed | PASS | PASS | 2/2/2/2. Hands-free rises to full, the first on the list. |
| N.E.K.O 0.9.1 | PARTIAL (Linux) | FAIL | PASS | PARTIAL | 1/1/2/1. Voice and oversight drop to partial. Stays in Jarvis Agents on its stars. |
| OpenJarvis, desktop 1.0.5 and [`a0b64b0`](https://github.com/open-jarvis/OpenJarvis/tree/a0b64b0bcf1986d20133c65fa3b7a4b57904e27d) | PARTIAL (Linux) | FAIL (Linux) | PASS | PARTIAL | 1/0/2/1, unchanged. Moves to Jarvis Agents on its stars. |
| Newelle 1.6.2 | PASS, with an option turned on | PARTIAL | PASS | PARTIAL | 2/1/2/1. Voice rises to full. Moves up to Jarvis Agents. |
| isair/jarvis 2.10.1 | PARTIAL: only "stop" or "shhh" interrupts | FAIL | PASS | PARTIAL | 2/1/2/1. Visual rises to full. Moves up to Jarvis Agents. |
| QwenPaw 2.3.1 | PARTIAL | FAIL | PARTIAL | PASS, but it approves OpenCode's requests itself | 1/0/1/2. Oversight rises to full. Stays in Mission Control. |
| Moltis 20261023.01 | PARTIAL | PARTIAL | PARTIAL | PARTIAL | 1/1/1/1, unchanged. Stays in Mission Control on its stars. |
| JARVIS for Claude Code 2.0.0 | BLOCKED: spoken replies need a paid key | PARTIAL | PASS | PASS | 2/1/2/2, unchanged, now Partial. Voice is scored from code. |
| Operit 1.12.2 | PARTIAL | PARTIAL | PASS | PARTIAL | 1/1/2/1. Voice drops to partial. Stays in Jarvis Agents on its stars. |

**Happy.** Two agents were watched, approved and denied from Happy's hosted web app in a phone-sized browser window, checked on disk. Aborting a Codex command failed three times out of three: the app showed idle while the command kept running, and archiving the session killed it. Aborting OpenCode stopped the command but crashed the Happy session both times. For OpenCode, the approval card doesn't show the command. The voice assistant needs an ElevenLabs agent or Happy's hosted service, and in the current mobile apps it can't approve, deny or cancel. Analytics are on by default. Claude Code and the native apps weren't tested. The tester suggested full marks for voice and oversight; we scored both partial because no voice ran and Abort failed. Claude Code was tested on [December 25](#december-25-tests-with-real-coding-agents).

**Hermes Agent.** This is the first agent we've seen do a whole job by voice. In one voice chat in the Linux desktop app, with nothing clicked, it woke, answered a question, asked before deleting a folder, kept it on "No", deleted it on "Sure, do it", started a long script, stopped it on "Cancel that" and took a new question in the middle of a story. We checked the approvals and the cancel against Hermes' own log, the files and the processes. That full run was done once. Tried separately as well, spoken approvals and denials worked 5 times out of 5 each, and cancel phrases it recognizes stopped a running command 6 times out of 6, within about 5 seconds. In a seventh try the phrase ended the turn, but the script kept running until Hermes noticed and killed it. We left out seven approval tries where our script answered before Hermes had asked.

It needs two settings changed. The wake word is off by default, and the default "smart" approvals never asked before a delete, so there was nothing to say no to. Set `wake_word.enabled` to `true` and `approvals.mode` to `manual`. Cancel only knows exact phrases: "Cancel that" works, but "Never mind, stop the task" was taken as a note and the work carried on.

Stopping sub-agents is weaker. "Stop the sub agent" worked twice out of twice, "Cancel that" once out of twice, and a plain "Stop" only ended the voice chat. Once Hermes said a sub-agent's script had stopped, but it was still running about 40 seconds after we'd asked. Earlier, the main agent restarted a sub-agent's job both times we pressed Stop on it. Cancelling an OpenCode job by voice worked in one try. In command-line voice mode, interrupting now works, which it didn't in September. Saying "Cancel that" also stopped a running command, once, though it stopped as soon as we started talking. The voice chat stopped hearing us once, until we clicked End. We used a virtual microphone and one local model; the cloud voice engines and the Mac and Windows apps weren't tested.

**N.E.K.O.** We tested the packaged Mac app by typing, and speech on Linux with the open backend and web interface built from source. No speech was tested in the packaged app. On Linux, after one click to open the microphone, it answered questions aloud and handed a spoken task to OpenClaw, which wrote the right file. Voice is partial for two reasons. The wake word ships only for Windows, and we haven't run it. Interrupting was also unreliable. With Chromium's echo cancellation on, as the app ships, five of six interruptions were lost or garbled, possibly because our audio devices are virtual. With it off, all three mid-reply interruptions registered, but the old speech played on for 3.5 to 7 seconds, and in two of the three N.E.K.O told another story instead of answering the new question.

Canceling an OpenClaw task from its card, with Cancel all, by typing or by voice left the script running, though N.E.K.O said it was canceled or stopped. Canceling a browser task did close Chrome. By default nothing asked for approval when N.E.K.O handed over a task. When the worker itself asked, which it did before an `rm` even with its default settings, the HUD showed only "Running". With the worker set to ask every time, neither a typed nor a spoken yes got through. After a spoken no it said no file would be created, but the request was still waiting. In the code, telemetry is on by default, and the only opt-out we found is an environment variable. We didn't capture any being sent. A small relay changed a voice name and the order of some events so it could use the lab's voice service.

**OpenJarvis.** Four agents ran at once, schedules fired, and command-line approve and deny had the right effect on disk. Pause doesn't stop running work, and an OpenCode worker survived both Pause and Delete. The dashboard refuses shell commands without offering an approval, while file writes need none, and `agents ask` approves automatically by default. Analytics are off by default, but pressing Enter at the installer's prompt turns them on. We tested live voice on Linux, built from source, not in the desktop app. Click-to-talk questions and spoken replies worked in the web interface, and in the command line after pressing Enter. "Hey Jarvis" did nothing, talking over a reply didn't stop it, and a spoken yes, no or cancel had no effect in the command line. Voice can't reach a running agent, and long spoken replies in the web interface took about 90 to 114 seconds to start on our shared test machine.

**Newelle.** Version 1.6.2 adds an "Interrupt TTS" option, off by default. With it on, "Computer, stop. What is two plus two?" cut off a story and got the right answer in five runs out of five (spoken in four; in the other our recording ended first and the answer was on screen), about 5 to 13 seconds after the phrase on shared CPUs. It doesn't work while the overlay is open: the story played to the end. Its bundled offline speech and "Hey Jarvis" wake word worked with no key, and the overlay showed listening, speaking and waiting for an approval. Change the default wake words first: "I think this one is mine" woke it, because "think" contains "hi".

Skip left no file and Run created it, but spoken yes and no were queued as chat while the card kept waiting. Stop reported success while the approved command kept running, directly and in a subagent, and the app's own list said nothing was running. Quitting the app did end it. A spoken cancel ended a persistent terminal session but not an ordinary command. We used a virtual X11 desktop, not GNOME.

**isair/jarvis.** We ran it twice, the second time on a quiet machine. It heard "Jarvis" at the start and in the middle of a sentence, answered aloud, took a follow-up, and recalled a fact after a restart. "Stop" and "shhh" cut its speech in about a second, but a new question didn't interrupt it, and a question asked right after "stop" was ignored until we said "Jarvis" again. The face dims when idle, brightens to listen and think (those two look much alike) and moves its mouth to speak. It stays idle during typed or background work; the optional Task Centre shows queued, running and finished work.

Nothing we tried stopped running work. Spoken commands had no effect on a 60-second or a 240-second job. Cancel in the Task Centre said "Cancelled" while the job ran to the end, and after Stop in the chat window the next step still started and wrote its file. There's no approval step: it created and deleted a file without asking, in the app's own folder rather than the home folder it named. With location turned off, a simple question took about 13 seconds to answer and a memory question about 27. Three requests with the default location settings took 37 to 46 seconds, on a model server we share with other work. At startup it looked up a Microsoft telemetry address, probably because of its bundled ONNX Runtime; we didn't inspect what was sent. We used a virtual microphone and a model the project doesn't recommend.

**QwenPaw.** Dictation works through a click, but the console never spoke, and the phone channels need accounts we didn't use. Stop ended every worker we tried: a shell command, a background sub-agent and an OpenCode job. That corrects our code review, which expected background sub-agents to survive. Once the main reply ends, though, you have to open the sub-agent's own chat, or send another message, to get a Stop button, and quitting the app left a command running. By default it asked before `rm`, `sudo` and reading an SSH key, but not before running scripts that wrote files (its sandbox couldn't run in our container). OpenCode edited files and ran commands through QwenPaw without any approval reaching us. Setup looked up its telemetry server before the app had ever started, and a fresh install picks a third-party cloud model.

**Moltis.** After one click it listens, answers aloud and listens again, using local speech. Talking over it failed in our one try: it heard the new question, but the old reply kept playing. It ignored spoken approvals, denials and cancels while it was working. In the default setup without containers, Stop left a shell command and a background sub-agent running; a command did stop with the sandbox setting turned off. An OpenCode job also kept running, and its Stop button disappeared after about 5 seconds. OpenCode's permission requests never appeared, and one chained command, `echo hi; touch file`, ran without asking. That last bug was [fixed on its main branch](https://github.com/moltis-org/moltis/pull/1335) but isn't in a stable release yet. We couldn't test it with a container sandbox.

**JARVIS for Claude Code.** The code hasn't changed since our September test. It hears speech without a wake word, but there's no free voice: without a Fish Audio key, replies appear only as text. We tested interrupting it by pointing one line of its code at a stand-in voice, and it stopped a story and answered the new question in the one try we made. Claude Code ran on a local model, not a Claude login. Real Claude gave better cancels on [December 25](#december-25-tests-with-real-coding-agents).

It ran three Claude Code jobs at once, showed them on its dashboard and announced blocked sessions. Spoken approve and deny worked on real sessions, and spoken cancel worked on runs JARVIS had started, but not dependably. Deny failed when JARVIS was started from Terminal, which is how its README says to start it. In one of three tries, "Stop" was acknowledged but the approval went through anyway. After 18 seconds of silence, 9 of 12 short phrases were lost or garbled, including "Yes", "No" and "Cancel that". It also answered both background sentences we played. Canceling a run ended Claude and its script, but not a script that had been detached, and after Restart Server the dashboard said nothing was running while the work went on. Runs skip permission checks by default. You can turn that off, but in our one try the run hadn't finished when we stopped it after about 45 seconds, and the tester reported that its file writes were refused with no way to approve them.

**Operit.** This is the first time we've been able to talk to it. In an Android 15 emulator it woke on a custom word, heard questions and answered aloud. Talking over it did nothing: a story ran on for 20 seconds until we tapped the avatar, which did stop it. Spoken yes, no and cancel had no effect either. By tap, Allow wrote the file in one of two tries (we don't know why the other failed), Deny didn't, and both the avatar and the stop button really ended running work. Tools ask before they run by default.

Its sub-agent opened Settings and turned on Android's dark theme in one of three tries, when we typed out every step. It shows live progress, and its stop button worked; we didn't try pause. It's off by default and needs a vision model and accessibility access. After we stopped it, the main agent tried to launch it again. The default wake phrase, "O", is matched anywhere in what it hears, so ordinary sentences can wake it. Change it. Operit crashed five times during our wake-word tests, though the emulator's ARM translation may be part of the cause. With speech recognition over HTTP and the default 5-second timeout, it dropped a 6-second sentence that it heard with a 60-second timeout. We used our own speech recognition, because the built-in one was too slow in the emulator, and a substitute voice, and we didn't test a real phone.

**OpenBot.** CopilotKit's successor to OpenDots isn't listed. Version 1.3.3 won't start without a CopilotKit license, and its server source has been removed from the repository.

## December 25 tests with real coding agents

This round filled in steps that earlier rounds had marked BLOCKED or skipped. The lab's own voice service stood in for OpenAI's Realtime API. The official Claude Code and Codex command-line tools ran on real Claude and GPT models, through a temporary relay that kept every login out of the test machines. Nobody had run most of the Watch List before. All speech was synthetic, and an independent check compared every claim with the saved evidence. The [evidence notes](lab/evidence/2026-12-25-lab-services/README.md) have versions, counts and limits.

Scores are voice, hands-free, visual and oversight, from 0 to 2.

### First runs and Watch List re-tests

| Project | Score | Result |
|---|---|---|
| Bosun 0.43.2 | 1/0/1/1 | You can talk to it after a click and interrupt it. Two Codex chats ran at once and Stop ended only the one we picked. Voice couldn't start an agent, and five of eight finished Codex chats started again by themselves. |
| Jarvis for Omarchy 0.1.1 | 1/0/1/0 | On Omarchy 4.6.3 the wake word never fired. Started from a key, it answered aloud and stopped when interrupted, but a spoken "no" didn't refuse. Its Claude Code adapter has no license. |
| herdr-voice `1f0df56` | 2/1/2/1 | The strongest of these. It ran Claude Code and Codex side by side, could be interrupted, and approved or denied by voice with the right effect on disk. "Stop" only sent Claude a message, three times out of three, while the voice said or implied it was stopping. Moves to Jarvis Agents: it has the score, and I made an exception to the more-than-one-maintainer rule. |
| Jarvis × Codex 0.4.7 | 2/1/2/1 | Typed tasks, deny, allow once and stop all worked with real Codex. Its voice needs an OpenAI login, so it's BLOCKED and scored from code. The interface is Chinese only. |
| Jarvis Vocal `15f3f87` | 1/1/2/1 | On French Windows 11, spoken yes, no and silence all had the right effect on a shutdown request. "Annule l'extinction" said the shutdown was cancelled when it wasn't, and a running Hermes job couldn't be stopped. |
| Nerve 1.7.0 | 1/1/2/2 | Its realtime Call is still BLOCKED: it refuses our voice service's address. Nothing else was re-tested. |
| omarchy-voice `8ef9d60` | 0/0/1/1 | It understood none of five phrases on Omarchy 4.6.3. Codex workers do start, list, cancel and resume from the command line. |
| omavoice `d91962f` | 2/1/2/1 | Still works. Handing questions to Codex and Claude Code, blocked in September, now passes. Saying "cancel" left Codex running in both tries; the cancel command works. |
| Omarvis `9a77428` | 1/1/1/1 | Voice needs ElevenLabs, so it's BLOCKED and scored from code. Without voice, it steered and stopped a real Claude Code agent and refused `rm -rf`. |
| OpenClicky `e9eb06a` | 1/1/2/1 | Its first run. It started, reported on and stopped two Codex agents by voice. It can't hear you while it's talking, and its agents had full access and never asked. Moves to the Watch List. |
| OpenLive 0.5.1 | 1/1/2/1 | Spoken answers, barge-in, the live plan and voice cancel with Claude all passed. Several ways of refusing a command approved it instead, and asking for status cancelled the task. |
| TapQ 0.6.0-beta.1 | 1/1/0/1 | Rebuilt since September. Spoken yes, no and status worked with both agents. "Codex, stop" said it had stopped, but the loop ran to the end both times, and you can't interrupt it. Moves to the Watch List. |
| WakeHermesClaw `8562cea` | 2/1/1/0 | Built from source, it woke, answered aloud and could be interrupted with Hermes 1.1.0, after a pairing fix. The released app, 2.4.9.1, doesn't work with current Hermes or OpenClaw. |

**The Omarchy bug.** Omarchy-voice and Jarvis for Omarchy fail for the same reason. They record with `pw-record` without its `--raw` option, and PipeWire 1.6.12 then writes a different audio format from the one they expect. With `--raw` added for a diagnostic run, both understood speech again. Those runs don't count toward the scores.

**OpenClicky and TapQ.** In both, the source stops listening while the app is talking, so this isn't a lab problem. The new TapQ has no AirPods gestures, wake word, Cursor or OpenCode support, and it no longer skips Claude Code's permission checks, so the September notes above don't describe it any more. OpenClicky needed seven changed lines to reach our voice service instead of OpenAI's, more than our usual one.

### Blocked steps on listed projects

No scores changed.

| Project | What we learned |
|---|---|
| JARVIS for Claude Code `16e37bd` | With real Claude, "cancel every run" ended all three runs and their scripts, and one spoken deny and one approve had the right effect on disk. It still lost all eight short phrases spoken after a silence. Spoken replies need a paid Fish Audio key. |
| Happy (cli-1.2.8) | Aborting Claude Code ended its running command in four tries out of four. Aborting Codex left it running twice out of twice. The web app starts Claude Code sessions in Auto mode, where Claude wrote a file without asking. |
| Hermes Agent 1.1.0 | It gave Claude Code a file task, and Ctrl-C ended both a Claude Code and a Codex worker. Its realtime voice engines are still BLOCKED. |
| hey-jarvis 2.5.0 | Real models gave the same results as the local one. The Codex consent window never opened, a spoken "yes" cancelled Claude's request, and cancelling a native Claude session by voice left its command running, twice out of twice. |
| Moltis 20261023.01 | Stop left Codex and Claude Code jobs running, twice each. The page shows no approval card for them, though its API accepts an answer. We still couldn't interrupt a spoken reply. |
| OpenClaw 2026.12.20 | Browser WebRTC Talk is still BLOCKED. It needs more than a one-line change to use another voice service. |
| OpenJarvis | The Claude Code worker runs, but only the API can create one. Its command kept going after Pause and after the agent was deleted. Cloud speech works through our service. |
| Paseo 0.22.4 | Stopping or killing a Codex or Claude Code agent ended its command, whichever way we did it. A Claude Code background task needs its own Stop. The kill that failed on December 24 was specific to OpenCode. Spoken cancel worked with Codex; nobody tried it with Claude Code. |
| QwenPaw | The Codex plugin shows real approve and reject cards. Claude Code is trusted by default, so its actions are approved for you. No speech service makes the console talk. |

**Codex keeps going when interrupted.** Several projects leave a Codex command running after they say it has stopped. We drove Codex's own app server directly and saw the same thing: an interrupt ends the turn, but the command carries on until its background terminals are cleaned up too. An app has to ask for both, and Paseo's Stop shows it can be done.

## December 24 listing rules

The list now takes only projects that anyone can read, run and change for free, at least for non-commercial use. Viral, non-commercial and otherwise restricted licenses are labeled in the entry. The test results above stay as a record of what was run, including results for projects no longer listed. These came off, and nothing here is a judgment of quality:

- **Commercial products and hosted services:** ChatGPT and Codex, Claude, Gemini, Perplexity Comet, Microsoft Copilot, Meta Muse, Siri, Alexa+, Grok in Tesla, the hosted mission-control section, the closed AI devices and glasses, and the hosted speech, voice, automation and computer-use services. The five scorecard rows among them were only ever scored from vendor documentation.
- **Open clients for a closed or paid service:** Porcupine, Composio and /call-me have open-source repositories but need the vendor's service, app or access key. The Claude Agent SDK is MIT-licensed but bundles the closed Claude Code CLI.
- **No license to use the code:** VisionClaw's license file only points to Meta's developer terms for the glasses toolkit, so its authors grant no rights to their own code. Everything Presence One has no license file.
- **Vendor terms:** the Meta Wearables Device Access Toolkit is covered by Meta's developer terms, and LiveKit calls its Turn Detector model proprietary and limits it to LiveKit Agents.

Jarvis projects with more than 1,000 GitHub stars are now listed above the Watch List whatever they score, with the score they earned. That moves OpenUltron (3,819 stars, 2/1/2/1) to Jarvis Agents and keeps Happy (25,191 stars, 1/1/2/1) in Mission Control even though its oversight score dropped.

### Building blocks made for a Jarvis

The building-block sections now keep only parts made for an assistant you talk to, see or put in your home. If we listed every tool that could go into some kind of agent, there'd be no end to it. That took out 86 general-purpose entries. Several are excellent, and the [blueprint](blueprint.md) still links the ones it uses:

- **Model servers and open models:** Ollama, llama.cpp, MLX LM, vLLM, LocalAI, exo, Lemonade, Jetson Containers, Qwen, Gemma, gpt-oss, GLM, DeepSeek and MiniCPM.
- **Agent frameworks:** OpenAI Agents SDK, Google ADK, LangGraph, Deep Agents, Pydantic AI, Mastra, Microsoft Agent Framework, Agno and Strands Agents.
- **Memory layers:** Mem0, Letta, Graphiti, Cognee, Supermemory, LangMem and Basic Memory.
- **Protocols and automation:** Model Context Protocol, its servers, registry and Apps extension, Agent Client Protocol, A2A, AG-UI, Agent Skills, n8n, Langfuse and LangChain's ambient agents.
- **Computer and browser use:** browser-use, Playwright MCP, agent-browser, MagenticLite, Agent S, Cua, UFO, Fara, OpenAdapt and ibara.
- **General speech tools:** Silero VAD, whisper.cpp, faster-whisper, Parakeet TDT, Voxtral Realtime, Qwen3-ASR, FunASR, VibeVoice, pyannote.audio, sherpa-onnx, FluidAudio, Kokoro, Pocket TTS, KittenTTS, VoxCPM, Qwen3-TTS, OmniVoice, Fish Speech, Qwen3-Omni, Speaches and mlx-audio.
- **Screens, home, wearables and robots:** Open WebUI, MediaPipe, MagicMirror², Home Assistant's core and AI Task, openHAB, ESPHome, Frigate, Moondream, FastVLM, Bermuda, Even Hub, LeRobot and XLeRobot. Home Assistant's voice assistant, voice hardware and MCP server stay.

A second pass the same day applied the rule to the rest of the list and removed 54 more entries:

- **Coding-agent dashboards you can't talk to:** Herdr, Orca, Maestro, Agent Orchestrator, Paperclip, Mission Control, Pixel Agents, Clawd on Desk, Claude HUD, peon-ping and Infomarchy. Infomarchy's results above still stand.
- **Clients for a closed service:** DotDial needs ChatGPT and Muse-Native-Live needs a Muse account. The free-and-open rule already ruled them out.
- **Other tools:** TEN Framework, whose license bars use on end-user devices, and Screenpipe, a general screen and audio recorder.
- **Papers:** 19 on agents in general, multi-agent systems, memory and computer use.
- **Benchmarks:** OSWorld, AndroidWorld, TheAgentCompany, MultiAgentBench, SHADE-Arena, τ²-bench, Berkeley Function Calling Leaderboard, GAIA, LongMemEval, LoCoMo, Open ASR Leaderboard and TTS Arena.
- **Guides, videos and communities:** five general guides to building agents, Andrej Karpathy's introduction to language models, r/LocalLLaMA and r/homeassistant.

ZeroClaw (33,903 stars) came off after a code review of 0.9.1 scored it 1/0/1/1. It's a general agent runtime, not a Jarvis: its wake word needs a custom build and never answers, and its phone voice is an unfinished stub. The star exception only covers projects that are a Jarvis in the first place. Nobody ran it.

### Talking back

One more rule, also from December 24: every agent on the list has to answer you out loud somehow. Three projects never do, so they came off: AionUi, a coding-agent dashboard that takes dictation; usejarvis, which removed its spoken replies; and cc-g2, a glasses display for approvals. QwenPaw stays because it can speak on phone calls, though never in its own console.

The [Watch List](watch-list.md) now has its own page. Going quiet doesn't get a project removed, because it might just be finished. We run each one again about every 90 days. If something has broken, the entry says what, and we look again at the next re-test. That's why omarchy-voice and Jarvis for Omarchy are still there.

### What this lab can't show

Everything here ran in containers, virtual machines and emulators with virtual microphones and speakers. That proves the software's logic, but not how it holds up in a room. So treat these as unknown for every project, whatever its score:

- **Real rooms.** Interrupting over open speakers, echo, background noise, several people talking, and microphones across the room.
- **Phones.** Background listening, lock screens, calls and battery life on a phone in someone's hand.
- **Glasses and other hardware.** Nobody here has worn Meta or Even Realities glasses, so OpenVision has only run in the iOS Simulator.
- **Services we don't pay for.** Anything that needs an account with ElevenLabs, Fish Audio, Gemini, Twilio or OpenAI's own Realtime API is marked BLOCKED. Where a project allowed it, our own voice service stood in for OpenAI's.

If you've run one of these on real hardware, [send your results](contributing.md).
