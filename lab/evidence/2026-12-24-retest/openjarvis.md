# OpenJarvis re-test, December 24, 2026

- **Tested:** runtime, CLI and web UI at `a0b64b0bcf1986d20133c65fa3b7a4b57904e27d`; official desktop 1.0.5 (`OpenJarvis_1.0.5_universal.dmg`, SHA-256 `13f3c363...47829a9`, matches GitHub's published digest; signed and notarized).
- **Round 1, macOS guest (26.6.2 arm64):** desktop app launch, oversight, schedules, analytics. Desktop 1.0.5 was attached to an a0b64b0 server that was already running; its own backend install was not exercised.
- **Round 2, live voice: Linux, built from source, NOT the desktop app.** A container (Ubuntu, arm64, Python 3.13): `jarvis chat --voice` and the web UI in Chromium, with a virtual microphone and speaker. No live voice test has been completed on the desktop app or on macOS.
- **Model:** lab Ollama, `qwen4-35b-a3b-uncensored:mtp`. No source patches. Speech was local: Kokoro (`bm_george`) and faster-whisper.

## Final scores

| Hallmark | Score | Basis |
|---|---|---|
| Voice | **1** | Live on Linux: speech in and spoken replies work. Every turn needs a click or Enter, there is no wake word, and talking over a reply does nothing |
| Hands-free | **0** | Live on Linux: spoken yes, no and cancel had no effect |
| Visual | **2** | Dashboard shows several agents and their states (round 1); chat shows recording, transcribing and generating states (round 2) |
| Oversight | **1** | Round 1: parallel dispatch, schedules and CLI approvals pass; Pause and Delete do not stop running work |

**README description:** Local-first agent runtime from Stanford that takes click-to-talk questions, can read its replies aloud, and runs and schedules several persistent agents from a dashboard (Apache-2.0).

**Watch out:** Pause leaves work running; agents can write files unasked

## Does it meet a bar?

**Neither.** Mission Control needs full oversight, and Pause fails. Jarvis Agents needs full marks on two of voice, visual and oversight, including voice or oversight; only visual is full. **Recommendation: keep under Agent Frameworks.**

## Live voice (Linux from source)

Evidence is in `linux-voice/`; scripts are `harness/linux_*`. The audio control passed first (`selftest/`: microphone loop, speaker capture, isolation).

| Check | CLI, `jarvis chat --voice` | Web UI |
|---|---|---|
| Live microphone | **PASS.** Press Enter, speak; it stops on silence | **PASS, click to start and click to stop.** Off until enabled in Settings. It kept recording through 4 s of silence. The transcript goes into the text box and still needs Send |
| Hold to talk | Not offered | **Not supported.** Holding the button for 3 s recorded nothing; recording began on release |
| Spoken replies | **PASS.** Recording transcribes as "The capital of France is Paris." | **PASS**, with "Speak replies automatically" turned on. Same sentence captured |
| Wake word | **FAIL.** "Hey Jarvis, what is the capital of France?" with nothing pressed: no terminal change, no sound | **Absent (code only).** Recording starts only from the button |
| Interrupt by talking | **FAIL.** It kept reading the same reply for over 100 s after "Stop. Stop talking." | **FAIL.** Still speaking 5 s later |
| Interrupt by hand | **PASS.** Ctrl-C silenced it in about half a second | **PASS** with the message's Stop button. Clicking the mic does not stop the reply |
| Spoken approve | **FAIL.** "Yes" and "Yes, approve it" left the prompt waiting and wrote no file | Not applicable: shell is refused with no approval prompt (round 1) |
| Spoken deny | **FAIL.** "No" and "No, deny it" left the prompt waiting; typing `y` then ran the command | Same |
| Spoken cancel | **FAIL.** A counter went from 4 to 8 to 16 and finished all 25 after "Stop. Cancel that." | **No voice path.** The mic is replaced by a "Stop generating" button while a reply streams |

**How voice reaches a running agent: it does not.** Voice feeds only the chat box or the CLI prompt. With a managed agent running, none of the four tabs checked (Overview, Interact, Tasks, Logs) had a microphone, and Interact's text box was disabled (`web3.log`, `web/14-agent-interact.png`). The CLI agent commands, managed-agent routes and executor contain no speech code.

**Delay** (one run each on a shared 4-CPU VM; treat as rough):

- CLI, short question: about 15 s from the end of the question to the first sound.
- Web, short question: about 10 s from Send.
- Web, long replies: about 90 s and 114 s from Send, though the text took 3-4 s. The web UI synthesizes the whole reply before playing it; the CLI goes sentence by sentence and started a long reply after about 27 s.

**Desktop-only parts: BLOCKED on Linux, code only.** Not failures.

- Native microphone permission: #1491 adds the macOS declaration but is not in 1.0.5.
- Global shortcut and overlay (`lib.rs:3329, 3383, 3442-3446`).
- The desktop shell uses the same React chat, so the click-to-talk behavior should match, but this was not run.

Code basis: approvals read typed `input()` (`cli/chat_cmd.py:284-293`); playback blocks and nothing listens during it (`cli/_voice_chat.py`); `hotwords` is only a transcription hint.

**Screenshots (all viewed), `linux-voice/web/`:** `01` mic off, `02` speech settings, `03` idle, `04` recording, `05` transcribing, `06` transcript waiting for Send, `09` mic recording during a spoken reply, `11` reply being spoken, `12` agents page, `13` generating, `14` running agent. `07-thinking` is misnamed: the reply had already arrived.

## What changed since 13706f2

157 commits, many of them traffic-data or dependency updates. Relevant: desktop microphone permission declared (#1491, **not in 1.0.5**), sentence-by-sentence speech and model warm-up (#1195), optional transcription hotwords (#1351; only a hint, not a wake word), confirmation for gated tools in `jarvis ask` (#1415), filesystem allowlists (#1334), and `max_tokens` no longer treated as a lifetime budget (#1298). `agents/manager.py` and `agents/scheduler.py` are **unchanged**, so Pause is the same code as in November.

## Oversight detail

- **Pause, background run (`t3`, `t8`): FAIL.** Paused agent `beta` kept its process and then wrote a new file about 26-31 s after Pause. Clicking Pause in the web UI gave the same result.
- **Pause, CLI-started run (`t4`): FAIL.** Heartbeat went from 3 to 11 in 8 s and finished all 30 beats.
- **Pause, while a chat reply streams (`t1`, `t2`): FAIL.** The tool runs on the server's event loop, so the whole API, Pause and `/health` included, did not answer for 39-44 s.
- **Pause and Delete, OpenCode worker (`t7`): FAIL.** The worker survived both. Its `opencode serve` process was still alive about a minute after Pause.
- **Cause:** `pause_agent` only updates a status column (`agents/manager.py:289`).
- **Approvals, CLI (`t4`): PASS** with `--no-yes`: deny left no file, approve wrote it. The default is `--yes` (auto-approve).
- **Approvals, dashboard (`t11`, `t12`): PARTIAL.** Shell is refused outright with no way to approve. `file_write` runs with no approval (`t3`).
- **Approval bell (`t10`): PASS** for its own queue. It has executors only for email, SMS and calendar actions; tested with harmless SMS drafts.
- **Several at once (`t3`, `t8`): PASS.** Four, then three, agents ran together with live status and results verified on disk.
- **Schedules (`t5`): PASS.** Interval and cron agents both fired. One more run was counted in the 53 seconds after Pause, possibly already in progress, and runs continued after Resume. Scheduled runs share one thread, so they run one after another (from code).
- **Sub-agents:** `agent_spawn` was not available to a managed agent, and the model invented a success (`t7`). In code it only records metadata.

## Defects

1. Pause and Delete do not stop running work (above).
2. Speech setup: in round 1 the official install plus the `speech`/`voice` extras reported speech as available, but every synthesis returned 500. With the lockfile's versions and `en_core_web_sm` it worked on both macOS and Linux.
3. The CLI voice approval prompt hides its `[y/N]` hint, so it is not clear that it wants a typed answer.
4. After a denied command the model said the file "should now contain OK". No file existed.
5. A short spoken "Stop talking." was transcribed as "Uptalk" (one occurrence).
6. The consent/giveaway dialog appears in each new browser profile and blocks the page.

## Safety

- **Analytics:** off by default. Unattended install: 0 beacons. Prompt: N = off, 0 beacons; **Enter = on, 2 beacons** (`t6`). Server: 0 while off, 1 after opt-in without the chat text, 0 after opt-out (`t9`). Observed with a local sink set as the destination; the default is `https://34.231.106.201.sslip.io`.
- **Permissions:** `agents ask` auto-approves by default; OpenCode workers get edit and bash set to `allow`; `file_write` needs no approval.
- **Exposure:** listened on 127.0.0.1 only.
- **Supply chain:** `curl | bash` installer, which also pipes the uv and Ollama installers; dependencies are not locked by that installer.

## Still untested

1. Any live voice on the desktop app or macOS, including the 1.0.5 native microphone (denied in November), the global shortcut and overlay, and a desktop build containing #1491.
2. Desktop 1.0.5 installing its own backend.
3. Real microphones and speakers, room noise and echo; all audio here was virtual, with one synthetic voice.
4. Cloud speech backends (BLOCKED: need keys).
5. Claude Code worker (BLOCKED: needs an account); real email, SMS and calendar approvals (BLOCKED: need accounts).
6. Memory features on Linux: the Rust extension was not built.

## Test notes

- **Linux install differs from the official one:** lockfile versions, but torch 2.13.0 as the CPU build from PyTorch's own index, without the NVIDIA packages. The optional Rust extension was skipped, so the server logged that its memory backend was unavailable.
- Round 2 audio ran only while holding the shared audio claim, with host load under 14 at the start of each run. The first CLI attempt stopped at a setup prompt before any voice test and was rerun with `--skip-runtime-panel`.
- In the Ctrl-C check the reply that was stopped was the earlier long one, still playing from the talk-over test.
- Round 1 oversight tests ran at host load of roughly 20-50. They rest on processes and files, not timing; treat the exact seconds as approximate. `shots/01`-`04` also show the N.E.K.O tester's windows.
- `harness/voice_cli.py` and `voice_gate.sh` are the unfinished Mac versions; the Mac guest is gone.
