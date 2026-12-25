# usejarvis ("Pillow") 0.18.1: hands-on report

- **Version:** v0.18.1, commit `dbd21f6c92c1da313b547d6997e587f44504d440` (tagged 2026-12-23). npm `@usejarvis/brain@0.18.1` (the brain) and desktop app 0.14.0 from the same release (its checksum matched).
- **Date tested:** 2026-12-24
- **Environment:** a Linux container on the Linux guest (Ubuntu 24.04 image, Bun 1.5.0, Chromium on Xvfb, virtual mic and speaker). Model `qwen4-35b-a3b-uncensored:mtp` on the lab Ollama. Speech-to-text came from a small OpenAI-style server I ran over faster-whisper `base.en`. The product was not patched.
- **Mac guest:** desktop app 0.14.0 (signed and notarized) with its own brain 0.18.1 on the same guest, the same lab model, and local whisper.cpp `base.en` for speech-to-text. See "macOS".

The project now calls itself **Pillow**. The command, npm package and app are still named `jarvis`.

## Result

| Hallmark | Code | Hands-on | Final | Main evidence |
|---|---|---|---|---|
| Voice | 1 | PARTIAL: click or hold to talk works. Wake word, spoken replies and interruption all FAIL | **1** | `22-france-b.png`, `22-france-c.png`, `audio/22-france-out.wav`, `audio/wake-out.wav`, `logs/88.log` |
| Hands-free | 1 | PARTIAL: spoken yes and no worked on some actions. No wake word, and spoken cancel didn't stop a running command | **0** | `logs/51.log`, `logs/53.log`, `logs/54.log`, `logs/55.log` |
| Visual | 2 | PASS, with a stale-status defect | **2** | `22-france-b.png`, `68-two.png`, `92.png` |
| Oversight | 1 | PARTIAL: two agents ran live and were stopped. A sub-agent's approvals never reach the user, and a running shell command can't be stopped. On the Mac notch, agents aren't shown and couldn't be started or stopped | **1** | `68-two.png`, `72-notif.png`, `73-done.png`, `logs/61.log`, `logs/76.log`, `mac/d3.png`, `logs/mac-approvals.txt` |

Hands-free is 0 because the rubric's "partial" needs wake and talk to work, and this is push-to-talk only. Spoken approval does partly work, so a more lenient reader could give it 1. That wouldn't change the recommendation.

The later macOS test did not change any score.

## Recommendation: keep on the Watch List, don't promote

Jarvis Agents needs a full score on two of voice, visual and oversight, including voice or oversight. Only visual gets one. The second maintainer is real, but voice has gone backwards: the wake word and spoken replies were removed on purpose. The list's current description ("Wake-word assistant with an orb") is no longer true.

## The six earlier problems

| Problem in 0.17.6 | In 0.18.1 | Evidence |
|---|---|---|
| Native onboarding failed authentication | **Fixed on Linux and macOS.** On Linux, token entry, model discovery, "Test connection" and the whole of setup worked in the native window. On macOS, token entry, model and speech setup, and the 13 first-day steps worked | `101.png`, `108.png`, `117.png`, `logs/99.log`, `mac/n04.png`, `logs/mac-sidecar.log` |
| Local speech has no API key field | **Not fixed.** Server type and address only, "No key needed" | `112.png` |
| Stop was click-only | **Changed, still unreliable.** "Stop" can be spoken and ends the reply, but the command keeps running. The same is true on the Mac notch | `logs/54.log`, `logs/55.log`, `mac/w2.png` |
| Spoken interruption failed | **Still fails.** Replies are also silent now | `logs/88.log` |
| Telemetry on by default | **Unchanged** | `logs/jarvis-daemon.log`, `src/telemetry/config.ts` |
| Source-available license | **Unchanged** | `LICENSE` in the source |

## What was tested

### Voice
- **Wake word: FAIL.** "Hey Jarvis, what is the capital of France?" got no transcript and no turn. The desktop app logs `the brain has the notch on: not listening for the wake word` (`logs/side.log`), yet the older dashboard still tells you to say "Hey Jarvis" (`82.png`).
- **Talk: PASS by click or held key**, but only in the older dashboard at `/?brief=0`. The default dashboard has no microphone control. "What is the capital of France?" got "Paris." in writing.
- **Spoken reply: FAIL.** The 45-second speaker recording was silent (peak 0.000031). This is by design: the README says "It answers in writing; nothing is spoken back", and `src/daemon/usejarvis-ai.ts:335-338` always returns `off`. Setup still asks "Should Pillow speak to you?" and finishes with "voice is on".
- **Interruption: FAIL.** With the talk key held, I spoke "Stop. What is two plus two?" over a long reply. The reply went on for about 24 seconds to its natural end (16,047 characters). Only then was the question answered: "4."
- In click-to-talk turns the page used the browser's own speech recognition, not the local server chosen in setup. I didn't capture traffic, so whether that audio leaves the machine is unproven.

### Approvals, checked on disk
| Action | Answer | Effect |
|---|---|---|
| Shell command | Deny by click | Nothing ran |
| Shell command | Approve by click | Ran |
| Shell command | Spoken "No" | Denied, nothing ran |
| Shell command | Spoken "Yes" | Refused by design, needs a click |
| File write | Spoken "Yes" | File written |
| Start a sub-agent | Spoken "Yes, go ahead" | Started |
| Stop a sub-agent | Spoken "Yes, go ahead" | Not accepted, needed a click |

Several short spoken answers were not picked up at all.

### Stopping work
- **Shell command: FAIL.** Loops writing to a file every second survived the Stop button ("Response stopped", `39-after.png`), the emergency **Kill** (`logs/41-after-kill.log`), spoken "Jarvis, stop." and spoken "Cancel that task." After the spoken cancel it replied that the loop "didn't run" while the file kept growing to its full 240 lines (`logs/55.log`). `src/actions/terminal/executor.ts:36-62` starts the shell with a timeout and no way to abort.
- **Sub-agent: PASS, with a click.** "Stop the research analyst agent right now" raised a card about 80 seconds later, while the model was busy with two agents. After I clicked approve, that agent stopped and the other kept working. Emergency Kill also stopped a sub-agent at once.
- An earlier wording, "Terminate the running research analyst agent", got only a "Did you mean" card.

### Delegation
- A spoken request to a Software Engineer agent created `banana.txt` with the right content (`60-done.png`, `logs/60.log`).
- Two agents ran at once and both showed as active with their tasks (`68-two.png`, `logs/68.log`).
- When a sub-agent's action needs approval, it is refused with "Sub-agents cannot request approvals directly" (`src/agents/sub-agent-runner.ts:600`). Two file-writing jobs produced nothing this way, and the task list marked both "completed".

## macOS

Tested 2026-12-24, 10:17 to 11:21 Pacific, after the other testers had finished. The audio loop self-test failed once at the start, then passed twice. Load was about 2 to 5 during the talk tests. Screenshots are in `mac/`, logs are `logs/mac-*`, and my key and speech helpers are in `tools/mac/`. The guest's clock is UTC.

The notch is a black strip at the top centre of the screen. Hold Ctrl+Option to talk, tap Option+Cmd for yes, and press Esc for no or stop.

| Check | Result |
|---|---|
| First run and token entry | PASS |
| Talk keys, written answer | PASS |
| Listens or speaks without the keys | No |
| Approve and deny by key | PASS, when it asks |
| Approve by voice | PARTIAL |
| Stop a running loop | **FAIL** |
| Sub-agent shown live and stopped from the notch | **FAIL** |

### Setup
- The app first opened Safari at the vendor's sign-in page. Its own window then took my enrollment token and connected at once (`mac/n04.png`).
- Straight after connecting it asked to control the Mac through Accessibility, then to control Safari and System Events (`mac/n04.png`, `mac/n07.png`). I declined all three and the notch still worked.
- Setup then ran on the notch in 13 steps. I chose "AI on this computer" and a local speech server, and declined email and the look through files.

### Talking
- "What is the capital of France?" got "Paris." in the notch about 12 seconds later (`mac/mac-france-1.png`, `mac/mac-france-3.png`). The speaker recording was silent, peak 0.000031 (`audio/mac-france-out.wav`).
- Saying "Hey Jarvis", "Hey Pillow" and a plain question without the keys sent nothing to the speech server (20 requests before and after) and added no messages.
- Some early questions were misheard. A control recording of the same virtual microphone was garbled too, so I blame the lab's audio feed, and I changed how speech was played.

### Approvals, checked on disk
- **Requests made on the notch mostly skip approval.** A file write and shell commands ran at once. I then switched on "Write data" and "Run commands" under Governed actions, which promises to ask first (`mac/l4.png`). A shell command typed on the notch still ran without asking. The log says "asked for by the owner on the notch: saying it is the approval" (`logs/mac-brain.log`). This is documented (`docs/notch/README.md`, rule 44): only deletes and payments always ask.
- **Shell command:** a delete was denied with Esc and the file stayed (`mac/m2.png`, `mac/m4.png`). Another was approved with the yes keys and the file went. Each approved delete needed two yeses, because the assistant asked once in words and again for the command.
- **File write:** requests from the dashboard chat did ask on the notch. Esc blocked one and the yes keys allowed one, `w3.txt` (`mac/B4.png`, `logs/mac-files.txt`). Two earlier writes I approved failed because the app didn't understand the path it had been given (`~/…`, then a relative one), although its approval record says "executed".
- **By voice:** "Yes, go ahead" approved a dashboard file write (`mac/f4.png`, `w5.txt`). For requests made on the notch itself, the talk keys are ignored while it waits for the answer, so spoken yes and no did nothing. I didn't get a clean test of a spoken no, or of a spoken yes to a shell command: that one was misheard and became a new instruction, which hid the approval behind "Waiting for another chat to finish" (`mac/g1.png`).

### Stopping a loop that writes one line a second
- **Esc** did nothing in two runs. The notch kept showing "Running a command. ESC stop" and the file kept growing (`mac/r6.png`, `mac/u4.png`). I sent Esc from a test program. The same key press denied approvals and closed sheets, but I couldn't try a physical keyboard.
- **Clicking "stop"** showed "Stopped. What was already done stays done." while the same process carried on (`mac/w2.png`).
- **Esc twice**, and then typing **"stop everything"**, didn't end it either. The second paused the assistant, but the loop went from 25 to 82 lines before I killed it myself.
- The other two loops ended after about 30 and 60 seconds. That looks like the command's own time limit, not my key presses.

### Sub-agents
- Two requests on the notch to start an agent failed. An approval card appeared and the system itself denied it within about two seconds, while the notch said the card was still waiting for me (`mac/z2.png`, `logs/mac-approvals.txt`, "denied, system").
- An agent requested in the dashboard started after I pressed the yes keys. The notch never showed it running; its Home list only said the request was "approved" (`mac/d3.png`).
- "Stop the research analyst agent right now" waited over three minutes behind the busy lab model. Its card was also denied by the system within about a second (`mac/E8.png`). By then the agent had finished by itself.

### Screen capture and telemetry defaults
- **Monitoring starts before you are asked.** As soon as the app connected it began trying to capture the screen every 15 seconds and to watch the clipboard, processes, and files in the home folder (`logs/mac-sidecar.log`). Without the Screen Recording permission it logged that no picture was taken.
- **With the permission and the default setting, it captures.** It saved three full screenshots in about 45 seconds, stored their text and made one vision-model call (`mac/mac-capture-1.png`, `logs/mac-captures.txt`).
- **Setup asks, but undersells it.** Step 6 says "May I watch which app you are in? Close my eyes any time." (`mac/d8.png`). It doesn't mention screenshots or reading the text on screen.
- **Saying no works for the screen.** With the permission granted and watching declined, nothing was captured in 40 seconds. Process and file records kept being added.
- **Telemetry** is on by default in both the brain and the app. None of the setup steps I saw mention it; the only notice is in the brain's terminal output.

## Defects
1. Stop, spoken cancel and emergency Kill leave a running shell command alive.
2. A sub-agent's approval requests never reach the user, and the blocked job is reported as completed.
3. The "Now" page still showed three agents as "working" more than ten minutes after they had stopped, while the app's own API reported none running (`92.png`, `logs/92.log`).
4. The Agents page shows one card per role, so a second Software Engineer running for 255 seconds appeared as idle (`61-agents.png`, `logs/62.log`; `findLive` in `ui/src/v2/rooms/agents/useAgentsData.ts:207`). I found no stop button for an agent; the page's stop function isn't connected to anything.
5. The assistant twice claimed work it hadn't done: that it had terminated three agents, and later that it had started one. Neither had a tool call in the log (`logs/65.log`, `logs/66.log`, `logs/jarvis-daemon.log`). This may be the lab model rather than the app, but the app didn't flag it.
6. A token for a brain at the wrong address left the native Connect button greyed out for about a minute, until I closed the app, with no error (`98.png`, token blacked out). The address was wrong because `jarvis enroll` used port 3142 while that brain ran on 3143.
7. At 1400x900 the Talk panel covers the emergency Kill and Reset buttons (`logs/76.log`, `logs/77.log`).
8. The native Linux setup window couldn't use the microphone (`112.png`). This may be the container.
9. macOS: the notch says "Stopped" while the command keeps running, and Esc did nothing during a command.
10. macOS: approval cards for starting or stopping an agent from the notch are denied by the system before anyone can answer, and the notch then says they are waiting.
11. macOS: the "Run commands" approval setting has no effect on requests made on the notch.
12. macOS: the assistant three times said a loop had run when no command had been called (`logs/mac-conversation.txt`, `logs/mac-audit.txt`). This may be the lab model.

## Safety
- **Shell commands can run with no approval by default.** On a new, empty install, a typed first request ran `id > file` as root with no card (`86.png`, `logs/86.log`; the audit row says `allowed`). By default only sending email, sending messages and payments always ask. Shell commands asked only after the turn had read outside content, which includes memory.
- **Screen capture is on by default and setup never mentions it.** Fifteen seconds after the Linux desktop app started, it saved a full screenshot, stored its text and made one vision-model call (`logs/118.log`, `logs/side3.log`). I had to install `scrot` and `tesseract` first, which many desktops already have. The project's notes for hosted setup say setup "is not Awareness consent" and turn this off, but self-hosted setup leaves it on. macOS also needs the Screen Recording permission; see "macOS".
- **Telemetry is on by default** and tried to send at first start (I had blocked the address). The brain prints a notice with the opt-out in the terminal; setup itself doesn't mention it. The brain and desktop app have separate opt-outs: `JARVIS_TELEMETRY=0` and `JARVIS_SIDECAR_TELEMETRY=0`.
- **License:** Jarvis Source Available License 2.0, based on RSALv2. You may use, change and share it, but not offer its functionality to third parties as a service or product. It is not open source.
- **Network:** port 3142 listens on all interfaces. Requests without a token got 401.
- **Keys:** the encryption key sits beside the encrypted secrets file. Both are readable only by the owner.
- **Install:** the documented installer is `curl | bash`. I installed from npm instead.
- **First launch** contacts the vendor's hosted sign-in service before you can choose self-hosting (`95.png`).

## Project health
681 stars, created 2026-02-23. Of the latest 100 commits, 61 are by vierisid, 35 by lapociampi and 4 by dependabot.

## Blocked or untested
- Not tested: Windows, hosted accounts, cloud models, Google and Telegram connections, workflows, and listing agents by voice.
- Time to first audio can't be measured, because there is no audio.

## Disclosures
- For the no-approval test I made a second, empty install in the same container and copied in only the model and setup-complete settings. For the native setup test I cleared them again.
- I blocked the telemetry address in the container and on the Mac guest.
- The native setup form preselected a different Ollama model, and I pressed "Test connection" before noticing. That pushed the shared lab model off the GPU for about a minute at 17:12 UTC. I switched to the right model and confirmed it was loaded again.
- On the Mac I edited the app's database twice, with the brain stopped: once to age the conversation so that a new one began, after the model had started copying its own false "done" replies, and once to clear my "don't watch" answer so I could see the default. I granted Screen Recording with the lab's permission tool, not through System Settings.
- Some early Mac screenshots were overwritten by later ones whose names differed only in capital letters. I repeated the France question to replace the most important ones. The logs are complete.
