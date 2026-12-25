# QwenPaw v2.3.1: hands-on test

- **Version:** v2.3.1, commit `48ed7eb7d51e12642b46d2e293d85363af9b828b`, Apache-2.0
- **Date:** 2026-12-24, 22:25 to 22:50 UTC
- **Install:** `uv pip install qwenpaw==2.3.1` from PyPI on Python 3.12, then `qwenpaw init --defaults --accept-security`. I did not compare the package hash by hand. The app was not patched; the optional desktop pet plugin was added at the end.
- **Environment:** a Linux container (Ubuntu 24.04 arm64, 4 GB), run as an unprivileged user, headed Chromium with a virtual microphone and speaker.
- **Model:** lab Ollama, `qwen4-35b-a3b-uncensored:mtp`.
- **Speech recognition:** a small local wrapper around the lab's faster-whisper `base.en`, reached through the "LM Studio" provider slot because QwenPaw needs an OpenAI-compatible speech server.
- **Host load:** 3.9 to 5.2.

## Verdict

**Not a Jarvis you converse with by voice.** It is a capable text assistant with a dictation button; it never speaks in the console. **Its oversight is better than the code review said:** Stop ended every worker I tried it on, including a background sub-agent and OpenCode.

**Recommendation:** raise oversight from 1 to 2. At 1/0/1/2 it still misses the Jarvis Agents bar on merit, but by the wording of `methodology.md` (2 on oversight, at least 1 on voice) it would meet the Mission Control bar. That rests on dictation counting as voice, so it is a judgement call.

| Hallmark | Code | Hands-on | Final | Evidence |
|---|---|---|---|---|
| Voice | 1 | **PARTIAL**: dictation works, no spoken reply. Phone channels BLOCKED: need a Twilio or DashScope account | 1 | `voice.txt`, `q1.wav` |
| Hands-free | 0 | **FAIL**: nothing listens until you click; approvals need a click | 0 | `voice.txt`, `16-slash.png` |
| Visual | 1 | **PARTIAL**: steps, running tools, background tasks and sub-agents shown; no voice state beyond a recording icon | 1 | `03-loop.png`, `04-bg.png`, `17-*.png` |
| Oversight | 1 | **PASS**, with external agents approved automatically | 2 | `disk-state.txt`, `17-*.png`, `18-*.png` |

## Voice

- **Dictation:** click, speak, click. "What is the capital of France? Answer in English." came back as text in the message box, and I then pressed Enter to send it.
- **Spoken reply: none.** The answer appeared as text while a 25 s recording of the speaker stayed silent. A control recording made straight afterwards picked up test speech.
- **Always listening: no.** Speaking without clicking did nothing.
- **Interruption** does not apply, since nothing is spoken.
- **Setup:** transcription is off by default. If you turn it on but choose no provider, dictation fails with a server error. My first run failed that way, through my own setup.

## Approvals

The default is "Auto Mode", which asks only when a rule matches.

| Default mode | Result |
|---|---|
| Python one-liner that writes a file | **Ran without asking** |
| Shell loop script | **Ran without asking** |
| `curl` to a website | No card appeared in 14 s |
| `rm` on a file | Asked; file kept after I rejected |
| `sudo`, and reading `~/.ssh/id_rsa` | Asked; I rejected both |
| `rm` by a background sub-agent | Asked in the parent chat, labelled "Sub-Agent"; file kept |

In "Strict Mode", rejecting left no file and approving created it. Typing "yes, approve it" or `/approve` in the console did not answer the card. Spoken approval was not tried separately: dictation only fills the message box.

**OpenCode's requests are approved for you.** I set OpenCode to ask before shell commands and edits. Delegated through QwenPaw it did both, and I saw no prompt. This matches the `trusted=True` default in the code.

## Stop

Each test ran a loop that adds a line to a file every second.

| Work | Result |
|---|---|
| Shell command | **Stopped**, 2 of 2 |
| Command moved to the background | Main Stop button is gone, but its own Cancel button **stopped** it |
| Background sub-agent, Stop in the parent chat during a turn | **Stopped**, 2 of 2. It had run normally for over 45 s first |
| Background sub-agent, Stop in its own chat | **Stopped** |
| OpenCode worker | **Stopped**; still quiet a minute later. The idle OpenCode process stays open by design |

- **This corrects the blind review**, which expected background sub-agents to keep running after Stop in the parent chat.
- **Gap:** once the parent's reply ends, its chat has no Stop button. You must open the sub-agent's chat or start another turn.
- **After a Stop the sub-agent still got a turn:** it reported the cancellation and offered to retry.
- **Quitting leaves commands running.** When I ended QwenPaw with a normal terminate signal, a running loop carried on without it (1 observation).

## Oversight and visual

- **OpenCode did real work:** it wrote `add.py` and `test_add.py` and reported the test passing. I checked that both files exist but did not re-run the test. The delegation tool is off by default; I turned it on.
- **Sub-agents** appear in their own sidebar group with a status dot, and you can open one and watch it work.
- **Desktop pet:** the plugin installs and loads on 2.3.1 despite declaring support only up to 2.1.0. No pet window appeared in one try with a display, so its states are **not settled**.
- With default setup, some replies to English messages came back in Chinese.

## Safety

- **Telemetry is on by default, and setup contacted its server without asking.** `init --defaults` looked up `qwenpawelemetry-sukzkbfzhc.ap-southeast-1.fcapp.run` before the app had ever started, and the app did so again. I captured the lookups, not the contents. `QWENPAW_TELEMETRY_DISABLED=1` is the documented switch; I did not test it.
- **The default model is a third-party cloud service.** A fresh install selects "Kilo Auto (Free Router)" at `api.kilo.ai`, so a first message would go there unless you change it. I changed it before chatting.
- **Login:** off by default. **Bind address:** 127.0.0.1:8088 only.
- **Sandbox:** the log says it was unavailable in this container.

## Not tested

Phone and SIP calls (accounts needed), chat channels, Claude Code and Codex workers (no sign-in), batch sub-agents, Agent Kanban, the desktop app (x86_64 only on Linux), telemetry with the opt-out set, memory and schedules.
