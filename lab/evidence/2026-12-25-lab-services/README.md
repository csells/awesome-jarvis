# December 25: lab voice service, real Codex and real Claude Code

Notes behind the [December 25 section of testing.md](../../../testing.md#december-25-tests-with-real-coding-agents). They were condensed from the testers' reports after an independent check of every claim against the saved files. Claims that no saved file supported are left out or marked. The raw recordings, screenshots and logs aren't published, because they contain private lab addresses.

File times are UTC, December 25, 2026 (the evening of December 24 in the lab).

## How it ran

- **Machines:** disposable Linux, Windows and macOS virtual machines with virtual microphones and speakers. All speech was synthetic. No real microphone, room, phone or headset was used.
- **Coding agents:** the official Claude Code and Codex command-line tools only, on real models. They reached their providers through a relay outside the test machines that added the login, so no login was ever inside one. No app's own model client was allowed to use it.
- **Voice:** the lab's OpenAI-style speech and Realtime service, with a small local model behind it. Wrong tool arguments and slow replies can come from that model rather than the app, so response times weren't scored.
- **Not available:** ElevenLabs, Fish Audio, Gemini, Twilio, a real OpenAI API key, or any interactive sign-in. Steps that need one are BLOCKED.
- **Cancel tests** used a script that writes one line a second to a file. A cancel passed only if the file stopped growing.

## First runs and Watch List re-tests

### Bosun 0.43.2
Apache-2.0. One maintainer made 77 of the last 80 commits. Its supported custom voice address pointed at a small lab adapter; no Bosun source was changed.
- Spoken answer and barge-in passed in two runs; speech stopped about half a second after Bosun detected the interruption.
- Every voice tool failed with the unpinned library the browser loads today. With an older library, starting an agent was refused once for a missing confirmation the tool definition never mentions.
- Stop ended the chosen Codex session at 5 lines while the other went from 14 to 42.
- Five of the eight completed Codex sessions in the log started another turn within about a second.
- One Claude Code chat failed on an undefined function and a second was refused as busy.
- Not tested: the current main branch, the desktop app, GitHub and Telegram.

### Jarvis for Omarchy 0.1.1 (`ce61cd4`)
Omarchy 4.6.3 in a virtual machine, with a real Hyprland desktop and no GPU.
- The plugin is MIT. Its separate Claude Code adapter has no license, so it grants no rights. The "hey jarvis" wake-word model is for non-commercial use.
- The wake word didn't fire in two saved tries, one after a service restart. The same recording scores 0.034 as the app reads it and 0.999 read correctly.
- Started from a key, a question was answered aloud and an interruption worked. A spoken "no" didn't refuse a command in either try. A spoken cancel was only queued; Esc stopped the job.
- Setup stopped on an outdated Piper checksum.

### herdr-voice (`1f0df56`, 1.4.1 plus two commits)
MIT, one author. Herdr itself came from its official release.
- Greeting, spoken answers and one clean barge-in passed. The orb showed listening, speaking and working.
- Claude Code and Codex worked side by side in two panes. A spoken approve and a spoken deny each passed once, checked on disk.
- "Stop" or "cancel" only sent Claude a text message in three tries out of three, and its script kept running. "Press escape" ended Claude's command; with Codex the turn ended but the script went on. That makes oversight partial.
- If Claude opens with a startup question, the first instruction isn't delivered.
- One of the three stop failures used the lab voice service, with a one-line address change. The others used the project's own local model.
- Not tested: OpenAI, Grok and Gemini voices, echo cancellation, a real microphone.

### Jarvis × Codex 0.4.7 (`611b8c2`)
GPLv3, two authors. The app is signed but not notarized by Apple.
- Typed tasks ran in Codex. Deny left no file and Allow once created it. Stop all killed the running script.
- In Safe mode a card appeared for two of three writes outside the project folder; the third was refused without asking.
- Opening Jarvis without an OpenAI login returns 401, so conversation, interruption and spoken stop are BLOCKED.
- The wake word wouldn't start on a US-English Mac, because it needs Apple's Chinese speech model.
- Finished items stayed listed as running.

### Jarvis Vocal (`15f3f87`)
French Windows 11 evaluation virtual machine, no GPU, synthetic French and English voices.
- French replies, all four HUD states and the confirmation banner worked. Spoken yes, no and silence after "Éteins le PC" were checked against Windows events.
- "Annule l'extinction", the phrase it tells you to say, claimed success twice while Windows still had the shutdown scheduled.
- A Hermes job ran all 150 steps after two spoken requests to stop.
- It cut off its own first answer in 20 of 21 turns. "Stop" and "Attends" didn't interrupt in four tries; "Hey Jarvis" did, 6 to 40 seconds late.
- French synthetic voices with normal spelling never set off the wake word at its default setting (0 of 184); English ones did (30 of 30). Nobody tried a human voice.
- The launcher runs `git pull` at every start and hides errors.

### Nerve 1.7.0
The realtime Call failed twice, because OpenClaw's guard refused our voice service's private address. Nerve's own allowlist would refuse it too. Whether Call works with a real OpenAI key is unknown.

### omarchy-voice (`8ef9d60`) and omavoice (`d91962f`)
Same virtual machine as Jarvis for Omarchy, and the same commits as our September test. Each had a one-line address change.
- omarchy-voice, as shipped: of five phrases, three weren't heard and two became nonsense. With `--raw` added to `pw-record` as a diagnosis, six of seven were right.
- omarchy-voice's Codex workers started, were listed, cancelled (stopped at 9 lines) and resumed from the command line. Cancelling a running worker by voice wasn't tested.
- omavoice: Codex and Claude Code both answered typed and spoken questions. `omavoice-ctl cancel` ended the agent's processes. Saying "cancel" left Codex running in both tries. Its interruption, which passed in September, couldn't be re-tested.

### Omarvis (`9a77428`)
No voice session was possible without ElevenLabs. Its 517 tests pass. Through its own tool handler it switched workspace, refused `rm -rf` and `bash -c`, held a package install until confirmed, and prompted, read and stopped a real Claude Code agent in Herdr.

### OpenClicky (`e9eb06a`)
Built from source, with seven changed lines in three files to replace the hardcoded OpenAI address, and the official Codex tool supplied through a wrapper.
- Wake word, spoken answer, dispatch, status and "stop all agents" passed. Both loops froze, at 89 and 78 lines.
- It ignored "Hey Clicky, stop" during a long answer in the one clean run. The source won't listen for the wake word while a reply is playing.
- Typing "cancel the task" started a new agent that said "Cancelled" while both loops kept going.
- Codex started with approvals off and full disk access in all 17 sessions we ran.
- Not tested: OpenAI's own models, a real microphone, the Claude path, browser and computer-use tasks.

### OpenLive 0.5.1 (`c1c59de`)
Apache-2.0, one contributor.
- Spoken answers, barge-in, a spoken "yes", a plain "no" and the live plan passed. Voice cancel with Claude Code stopped the loop at 19 lines.
- Several longer ways of refusing were taken as approval, and the command ran.
- In both tries, asking for status cancelled the Claude Code task. With two approvals waiting, the first was lost.
- A call starts with a click or hotkey and there's no wake word, so voice scores partial.
- Not tested: macOS and Windows, dictation, camera, OpenCode, and refusing a Codex request.

### TapQ 0.6.0-beta.1 (`ada0cbb`)
Built from source and unmodified. It opens two voice connections and the lab allows one, so a local adapter joined them.
- Spoken dispatch, status, yes and no worked with both agents. The files written after "yes" are there.
- "Claude, stop" froze the loop at 57 lines. "Codex, stop" was followed by "Codex stopped" twice, and both loops ran to the end, at 300 and 180 lines.
- It read on for 21 seconds while we talked over it. The source sends silence while TapQ is speaking.
- Not tested: OpenAI's own models, a real microphone, and the older 0.5.0-beta.2 release.

### WakeHermesClaw (`8562cea` and released app 2.4.9.1)
Android emulator.
- Released app: no Hermes option, and current OpenClaw rejects its protocol version.
- Built from source with Hermes 1.1.0: wake word, exact transcript, spoken answer, and interruption by the wake word (one run). Normal pairing fails until the model name is set.
- Built from source with OpenClaw 2026.12.20: no reply in any of three setups.
- Hermes's approval requests never reached the phone.
- Not tested: a real phone, Wear OS, SMS, camera and screen features.

## Blocked steps on listed projects

- **JARVIS for Claude Code (`16e37bd`):** same version as December 24, now with real Claude. "Cancel every run" ended three runs and their scripts, and cancelling one named run worked. "Cancel the rocket run" failed all three times we said it, because the words were lost or misheard. None of eight short phrases spoken after a silence arrived intact. A script started in the background still survives a cancel, though it now warns you. The dashboard wasn't re-tested.

- **Happy (cli-1.2.8):** approve and deny were checked on disk with both agents, and three sessions ran at once. Voice and the native apps weren't tested.
- **hey-jarvis 2.5.0:** ran on Arch Linux with Hyprland, not Omarchy. Its native Codex sessions insist on a ChatGPT sign-in, so they're still BLOCKED. After a spoken cancel in Codex's compatibility mode it said "Stopped, sir", but nobody recorded whether the command had ended.
- **Paseo 0.22.4:** one run per stop method and agent. A Claude Code background task survives `paseo stop`, stays listed, and ends with its own Stop. A Codex worker's requests were approved and denied by voice. In one new session the voice agent tried to approve its own worker, and Claude Code's auto mode blocked it.
- **Hermes Agent 1.1.0:** GPT-Live accepts a custom address but calls a path our service doesn't have. Release 1.1.1 came out the same day and wasn't tested.
- **OpenJarvis (`a0b64b0`):** the loop went from 8 to 23 lines after Pause and from 24 to 44 after the agent was deleted. A deleted worker started again once. Text-to-speech needed a one-line address change.
- **Moltis 20261023.01:** two saved Stop failures each for Codex and for Claude Code through its adapter. The native Claude Code failures weren't saved in full.
- **QwenPaw 2.3.1:** with trust turned off, its own model answered "allow" for the user in one of three runs. After Stop, the Codex loops ran on to 46 and 31 lines, while Claude Code's count stayed at 4.
- **OpenClaw 2026.12.20:** after a one-line change, its guard still refused our private address, and the page's own security policy allows only OpenAI.

## Codex and "stop"

We ran Codex 0.161's own app server with no other product involved. After `turn/interrupt`, the loop went on from 20 to 29 lines and beyond. After `thread/backgroundTerminals/clean`, it stayed at 32.
