# Moltis 20261023.01: hands-on test

- **Version:** 20261023.01, commit `177f8f13f4e69cf2042eee1b2c5b115671861840`, MIT
- **Date:** 2026-12-24, 21:53 to 22:25 UTC
- **Install:** official `aarch64-unknown-linux-gnu` tarball; sha256 `8e7dcf60...2b9ce` matches the published file. The app was not patched.
- **Environment:** a Linux container (Ubuntu 24.04 arm64, 4 GB), Moltis run as an unprivileged user, headed Chromium with a virtual microphone and speaker. The guest was restarted just before this run.
- **Model:** lab Ollama, `qwen4-35b-a3b-uncensored:mtp`.
- **Speech, all local:** Piper for the voice. For speech recognition, Moltis's "Whisper (Local)" provider pointed at a small wrapper I wrote around the lab's faster-whisper `base.en` (`whisper-server.py`).
- **Host load:** 2.0 to 6.2.

## Verdict

**You can really converse with it, but only as a turn-taking voice chat.** After one click it listens, answers aloud and listens again. You cannot talk over it, and it ignores "yes", "no" and "cancel" while it is working. **Stop is the main problem: in the default setup it leaves the command running.**

**Recommendation:** keep the code scores at 1/1/1/1. It misses the merit bar and is listed only through the popular-project exception (3,033 stars). The Stop defect belongs in "Watch out".

| Hallmark | Code | Hands-on | Final | Evidence |
|---|---|---|---|---|
| Voice | 1 | **PARTIAL**: real spoken replies and a continuous loop; interruption FAIL | 1 | `v1.*`, `v2.*` |
| Hands-free | 1 | **PARTIAL**: talk needs no hands after one click; spoken approve, deny and cancel FAIL | 1 | `v3.txt`, `v3-approval.png` |
| Visual | 1 | **PARTIAL**: tool and approval cards, listening button; no view of background workers | 1 | `04-approval.png`, `11-*.png`, `16-*.png` |
| Oversight | 1 | **PARTIAL**: delegation works; workers are not shown and Stop fails | 1 | `disk-state.txt`, `16-*.png` |

## Voice

- **Spoken question:** "Jarvis, what is the capital of France?" got a recorded spoken reply, "Paris. It's also the country's largest..." (`v1.wav`; my recording ended there). First sound came about 18 s after I finished speaking. That was the first turn of a session, with a 27,500-token prompt and nothing cached. It is one measurement on a shared GPU, so don't quote it as typical.
- **Next turn, no click:** it heard the next request and started telling a story about 17 s later.
- **Interruption: FAIL, 1 run.** I said "Stop. What is two plus two?" about 17 s into the story. It heard me and wrote "Four." in the chat, but the story went on playing to the end of the recording, about 67 s later (`v2.wav`). I could not hear "four" in the recording.
- **Why, from the code:** the pause and mute handlers look for `<audio>` elements in the page (`voice-input.ts:158-165`), but the player creates its element without attaching it (`helpers.ts:961-967`). The app's "TTS playing, muting" log line never appeared either. So the microphone stays open during replies, which differs from the blind review's reading.
- **No wake word** found; the word "Jarvis" in my question did nothing special.
- **Not tested:** interrupting in the first 3 seconds (my script detected playback late), and whether it hears itself on open speakers. The lab's microphone cannot hear its speaker.

## Approvals

With no container runtime, Moltis uses its `restricted-host` mode, which runs commands on the host.

| Test | Result |
|---|---|
| Python one-liner that writes a file | Asked |
| Deny by click | No file created |
| Allow by click | File created |
| `echo hi; touch ...` | **Ran without asking.** Public, and per the blind review fixed on `main` (#1335) but not in this release |
| Another command that writes a file | **Ran without asking** |
| Typed "yes, approve it" | Queued as a new message; the card stayed open |
| Spoken "Yes. Approve it." and "No. Deny it." | Ignored; the card stayed open and speech recognition never received the audio |

Approval cards also appear in whichever chat is open, without naming the chat that asked. I approved a command from `main` while looking at another session.

## Stop

Each test ran a loop that adds a line to a file every second. I checked the process list and the file.

| Work | After Stop |
|---|---|
| **Command, default setup without containers** | **Still running.** Moltis logged `aborted=true`; the file kept growing. It also survived quitting Moltis (`hb1`) |
| Same command, 5 s time limit | **Still running** 20 s later, while the assistant said it "was killed" (`hbtimeout`) |
| Command with `sandbox.mode = "off"` | **Stopped.** Process gone, file frozen (`hboff`) |
| Background sub-agent | **Still running.** No Stop button once the main reply ends; pressing Stop during a later reply did nothing. Asked in chat to cancel, the assistant said it had stopped the task, but the file kept growing (`hbsub2`) |
| OpenCode worker, Stop within 5 s | **Still running** (`hbacp`). Moltis's log has no record of this Stop |
| OpenCode worker, after 5 s | **No Stop button** |
| Spoken "Cancel that. Stop the running command." | Ignored |

- **This corrects the blind review**, which expected host commands to stop. That is true only with the sandbox set to "off". `restricted-host` starts the command without killing it on abort or time limit (`crates/tools/src/sandbox/platform.rs:258-313`).
- **The OpenCode worker outlived its Stop by ten minutes.** I killed its loop by hand at 22:12:51. At 22:22:33 the same loop started again and ran until I restarted Moltis. The likely cause is OpenCode retrying after its own 10-minute limit.
- **With a container runtime: not tested.** The lab container blocks user namespaces and has no `/dev/fuse`, so rootless Podman cannot run. I chose not to loosen isolation around untrusted software. The blind review's reading that Docker commands also survive Stop remains unproven.

## Oversight and visual

- **OpenCode did real work:** it wrote `add.py` and `test_add.py`, and I re-ran the test (exit 0).
- **Its chat looks broken while it works.** After 5 s the page says "The request timed out. Please try again. (chat.send)" and shows no activity. The answer arrives later (`16-acp-running.png`).
- **Its permission requests are invisible.** Moltis logged one as pending, showed nothing, and ended the turn after 123 s with no output and no file (`15b-acp-perm.png`).
- **Running sub-agents are not shown** (`11-sub-before-stop.png`). In one run the assistant said a sub-agent was still running when it had already failed to start.
- **States you can see:** listening (green ring), speech detected (red), thinking (dots), waiting for approval (orange card). There is no orb or avatar.

## Safety

- **Login:** none until you set one, and setup never made me choose a password. Set one.
- **Telemetry:** none seen. First start contacted only `www.moltis.org`, which matches its update check. Other names in `dns.txt` come from the browser, OpenCode and the lab's speech tools; the Microsoft address is in the lab's onnxruntime, not in the Moltis program.
- **Smaller defects:** the config template's Ollama address lacks `/v1` and gives "Model not found"; `moltis doctor` rejects `voice.tts.piper.binary_path`, which works.

## Not tested

Container sandbox, phone calls and chat channels (need accounts), cloud speech, macOS and iOS apps, Claude Code and Codex workers (no sign-in), voice on open speakers, long-term memory.
