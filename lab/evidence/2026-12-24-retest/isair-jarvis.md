# isair/jarvis hands-on report

- **Version:** v2.10.1, the latest release checked (2026-12-20). The tag is commit c48c85b, so release and commit are the same code.
- **Date:** 2026-12-24, in two sessions. Session 1 ran on an overloaded host and was cut short. **Session 2 (new) ran on a quiet host (load 2-8)** and finished the open items.
- **Environment:** a Linux container on the arm64 Linux guest, virtual mic and speaker, X11. Run from source with no code changes, because the Linux package is x64 only. Speech is the app's own faster-whisper and Piper.
- **Model:** lab Ollama through its OpenAI-compatible `/v1`, `qwen4-35b-a3b-uncensored:mtp`. The native Ollama provider was avoided because it requests an 8192 context, which could reload the shared model. No embedding model was available.
- **Non-default settings:** Whisper `base.en` (`small.en` in v1; the default is `medium`); Background Tasks on (off by default); one lab MCP server (`lab_mcp.py`); voice debug on; location turned off from m1-recall onward.

## Final scores

| Hallmark | Code | Hands-on | Final | Evidence |
|---|---|---|---|---|
| Voice | 2 | PARTIAL: wake word anywhere, spoken replies, follow-up, and "stop" or "shhh" interrupt speech; a question in the same breath as "stop" is lost | **2** | v1-v5, b1, l1, m1-recall |
| Hands-free | 1 | FAIL: a running tool cannot be cancelled by voice, and there are no approvals to answer | **1** | c1, c2 |
| Visual | 2 | PASS: a face that shows idle, busy and speaking, and a live task list | **2** (was a provisional 1) | 07, face-one-turn.mp4, k1 |
| Oversight | 1 | PARTIAL: queues and shows its own background runs one at a time; Cancel does not stop the work | **1** (was code only) | k1 |

## New in session 2

| Test | Result | Detail |
|---|---|---|
| Task Centre: submit and result (k1) | PASS | A typed task wrote `alpha.txt` with the right text. Queued, Running, Completed and Cancelled showed live. The finished task's saved result was blank. |
| Task Centre: cancel a running task (k1) | FAIL | The list said "Cancelled" within 2 s, but the process ran all 100 beats and exited 0, about 94 s after the click. The next queued task waited for it, then ran correctly. |
| Chat Stop button (k2) | FAIL | Chat went back to "Online", but the 40 s job finished, and **the next step then started and wrote `afterstop.txt` 44 s after Stop**. Chat showed nothing about it. |
| Face in motion (07) | PASS | Idle is dimmed; listening is bright with a faint expanding outline; thinking shifts the pupils and brightens the running lights; speaking animates the mouth. Listening and thinking look similar. |
| Face during background or chat work | Gap | It stayed idle in every screenshot taken while a task or chat request ran. |
| Memory across a restart (m1) | PASS | Told "my sister is called Beatrix and she lives in Oslo", quit from the menu, restarted. It answered "Your sister is Beatrix, and she lives in Oslo, Norway." |
| "Shhh" during speech (b1) | PASS | Speech stopped about 0.4 s after the sound began. The sound was filtered noise, not a person. |
| "Stop.", then a separate question (b1) | PARTIAL | Speech stopped about 1.2 s after the word. "What is two plus two?" was heard but ignored; with "Jarvis" it was answered. |
| `localFiles` write and delete (f1) | PASS on disk, wrong folder | `reminder.txt` was created and later deleted, with no approval. It went to the app's working folder (`/root/jarvis`), while the app said "your home folder". |
| Voice cancel, repeated (c2) | FAIL | "Stop" and "Jarvis, stop the backup now" did nothing to a 60 s job. The second was only processed after the job ended. Host load was not the cause. |
| Reply delay (l1, m1-recall) | Measured | See below. |

**Reply delay, end of speech to start of the reply:**
- Simple question, location off: about 13 s.
- Memory question, location off: about 27 s.
- Default location settings, three requests: about 37-46 s. One of these spent about 15 s in a single model call on the shared GPU, so this is not a clean comparison.
- Fixed parts seen in the logs: a wait of about 4.6 s after each accepted request, and two location lookups of about 4 s each when location is on. Whisper took under 1 s.
- This model may be reasoning on every call; the app cannot turn that off through `/v1`. A recommended model may be faster.

## From session 1

| Test | Result |
|---|---|
| Wake word mid-sentence (v2) | PASS: "I was wondering, Jarvis, ..." was answered aloud |
| Follow-up without the wake word (v3) | PASS, within a 3 s window |
| "Stop. What is two plus two?" (v4) | PARTIAL: speech stopped, question dropped |
| "Jarvis, what is two plus two?" over speech (v5) | FAIL as barge-in: the story played for about another minute, then it answered |
| MCP note (t1) | PASS on disk, no approval. No spoken reply, because the model also called the `stop` tool |
| Voice cancel (c1) | FAIL: the job outlived the app's 120 s tool timeout and finished all 240 beats |

## Oversight and control

- No approval step was found for any tool. `tools/registry.py` `run_tool_with_retries` calls tools directly.
- Background Tasks run the same assistant on a typed prompt, one at a time. No built-in tool lets the voice assistant start one, and it does not launch other agents itself.
- Voice, chat and tasks share one lock, so a long job blocks the others.
- Cause of the Stop failures: `submit_text_query` does not pass its cancel flag to the reply engine, and the MCP call path does not check the flag during a call.

## Other defects

1. The first run failed after the Whisper download finished, because the download process had not exited within 1 s. A restart fixed it. Seen once, under heavy load.
2. After SIGTERM during a long tool call, the app was still running over a minute later. Seen once.

## Safety

- **License (LICENSE file):** free for non-commercial use; commercial use needs a separate license; derivative works must keep the same terms.
- **Telemetry (new):** Jarvis has no telemetry code of its own that I could find. With only Jarvis restarted, the container looked up `mobile.events.data.microsoft.com`. Its bundled ONNX Runtime library contains that address, so that is the likely source. What is sent was not inspected, and the app's source never mentions telemetry, so there is no visible switch.
- **Location:** on by default. It looks up the public IP through OpenDNS on each request and sends UPnP discovery on the local network. With location off, the restart capture showed no OpenDNS lookup.
- **Web:** search, weather and Wikipedia tools use the network when called (code).
- **Storage:** `~/.local/share/jarvis/jarvis.db` holds diary summaries, remembered facts and task prompts. Recent transcripts are kept in memory for 120 s. I found no code saving microphone audio, but did not audit this fully.
- **Ports (new):** none normally. Opening the Memory Viewer starts a server on 127.0.0.1:5050 only.
- **Updates:** packaged builds check GitHub 5 s after start and show a dialog (code). Installer verification was not reviewed.
- **Supply chain:** the MCP catalogue uses unpinned `npx -y`, including `chrome-devtools-mcp@latest`.

## Recommendation

**Move to Jarvis Agents, with a clear warning.** Voice 2 and visual 2 meet the bar. Both are at the low end of a full mark: barge-in is stop-only, and the task list is off by default and shows status without steps. A stricter reading of either keeps it in Voice Assistants. It has one main maintainer (883 commits; the next contributor has 4) but 16 months of history and regular releases.

**Watch out:** no approvals; Stop and Cancel do not stop running work; non-commercial.

**Description:** Local always-listening assistant that hears "Jarvis" anywhere in a sentence, answers aloud and remembers across restarts, with an animated state face, MCP tools and an optional background task list. Tools run without asking, and Stop or Cancel leaves running work going (free for non-commercial use; viral license: changes must keep its terms).

## Still untested

- Real microphone with speaker echo; a human "shhh"
- The recommended models and the default `medium` Whisper model
- The contents of the Microsoft connection
- Memory Viewer page (no browser in the container); dictation; timers; screen reading; local skills
- Update installer
- Out of scope: packaged builds, macOS and Windows
