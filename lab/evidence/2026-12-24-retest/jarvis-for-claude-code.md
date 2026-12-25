# JARVIS for Claude Code: hands-on re-test

- **Project:** https://github.com/ethanplusai/jarvis, v2.0.0, commit `16e37bd801eb797798e02540665f8b3804b0fe14` (still the head of the default branch)
- **Date:** 2026-12-25, 00:40 to 01:31 UTC
- **Environment:** disposable macOS 26.6.2 guest, Chrome 159.0.8154.113, Claude Code 2.1.283, BlackHole virtual microphone and speaker. The audio self-test passed first (`selftest/`).
- **Activity:** 1,108 stars, not archived. The last commit was 2026-09-07 and the last push 2026-09-10, so it is past the 90-day line. About 31 issues and pull requests are open.

## Test aids (read before citing a result)

1. **Local model instead of a Claude login.** Claude Code used the lab's Ollama model (`qwen4-35b-a3b-uncensored:mtp`) through the `env` block of Claude Code's managed settings. JARVIS was not changed for this. Wording, tool choice and response times are this model's, not Claude's.
2. **Stand-in voice for some tests.** One line of `tts.py` was pointed at a local server that returned macOS `say` audio (`one-line-standin.diff`). It was needed to test playback and barge-in. It does not count as the product speaking.
3. **Lead-in word.** Most test commands began "Jarvis." and a 1.2 s pause, because short commands after silence were often lost (defect 1). JARVIS itself needs no wake word.

A1, A2, N3, N4 and N5 ran on unmodified code with no key. The other spoken-reply tests used the stand-in.

## Scores

| Hallmark | From code | Hands-on | Final | Evidence |
|---|---|---|---|---|
| Voice | 2 | Always listening: PASS. Spoken replies: **BLOCKED, needs a paid Fish Audio key**. Barge-in: PASS with the stand-in only | **2** (spoken replies scored from code) | `A2-nokey-france.wav` (silent), `A2-nokey-reply.png`, `B1-france.wav`, `B2-bargein.wav` |
| Hands-free | 1 | PARTIAL. Voice approve and deny worked on real sessions, and voice cancel on JARVIS's own runs, but approve and deny fail when JARVIS is started from Terminal as the README says, short commands get lost, and one "Stop" did not stop an approval | **1** | `steers.txt`, `H3-pgrep-from-terminal.txt`, `J1-onset-loss.txt`, `Q1-timeline.txt` |
| Visual | 2 | PASS. The orb differs for listening, thinking and speaking; the dashboard shows runs, transcripts and blocked sessions | **2** | `D1-orb-listening-thinking-speaking.png`, `E3-dashboard-runs.png`, `M2-sessions-blocked.png` |
| Oversight | 2 | PASS with cancel defects. Three concurrent runs started by voice, watched and cancelled; blocked sessions announced | **2** | `E3-dashboard-runs.png`, `G5-run-detail.png`, `M2-two-blocked.wav`, `T3-after-cancel.txt` |

Scores are unchanged from 2026-09-27.

**README description:** Voice butler with always-on listening, barge-in and an audio-reactive orb that starts, watches and cancels Claude Code runs, announces blocked sessions and can press approve or deny for you (spoken replies need a paid Fish Audio key).

**Watch out (59 characters):** `Skips permissions; paid voice; no wake word; non-commercial`

**Recommendation:** keep, with the same scores. It has over 1,000 stars, but mention that there have been no commits since September.

## Answers to the main questions

### 1. Can it speak without a paid key?
No. The Fish Audio address is hardcoded (`tts.py:18`), and there is no macOS or browser voice fallback. Without a key the speaker recording was silent, the reply appeared as text on the page, and the settings panel opened asking for the key (`A2-settings-fish-required.png`). Pull request #27 would add macOS voices, but it is not merged.

With the stand-in, "What is the capital of France?" produced "Paris, sir."; audio started 0.90 s after the transcript was final.

### 2. Barge-in, listening and false activation
- **Barge-in:** "Stop. What is two plus two?" cut off a long story and got "Four, sir." (one run, stand-in voice).
- **False activation:** both ambient sentences, one of them TV-style weather talk, got a reply (2 of 2). There is no wake word.
- **Speaker echo, simulated** by mixing 30% of the output into the microphone: 1 of 2 replies cut itself off. This path has no echo cancellation, so a real room may differ.

### 3. Spoken approve, deny and cancel
These were checked on disk, against ordinary Claude Code sessions waiting at a permission prompt in Terminal.app.

- **JARVIS started from Terminal.app (README method):** deny failed with "Garden isn't in a Terminal window I can reach". JARVIS checks with `pgrep -x Terminal`, which leaves out its own parent processes, so it concludes that Terminal is not running. Approve uses the same check but was not tried this way.
- **JARVIS started outside Terminal (over SSH):** deny pressed Escape and the command did not run (`H4-after-deny.png`). Approve pressed Return and it ran. "Approve the garden one and deny the hammer one" did both correctly.
- **No key, unmodified code:** the first approval request was declined, a reworded one worked, and the answer appeared as text (`N4-nokey-text-reply.png`).
- **"Stop" during the read-back:** held in 2 of 3 tries. In the third, JARVIS said "Understood, nothing pressed" and "Cancelled, sir", then pressed Return about 19 s later and the command ran. Two presses had been queued and Stop cancelled one (`Q1-timeline.txt`; `steers.txt` rows 8 and 9).

### 4. Several runs, and blocked sessions
- Three runs in three projects started by voice, each a real process writing its own file. In a separate test, with three runs already going, a fourth started by voice was queued (limit 3), though JARVIS said it had started.
- A blocked session was announced. Two blocked at once were both announced, and "which sessions are waiting" was answered correctly.
- With the browser closed, a macOS notification appeared (`O1-notification.png`).
- A finished run was announced ("The work in garden is done, sir").

### 5. What Stop and cancel really end
The test script appended a line every second; processes were checked afterwards.

| Action | Result |
|---|---|
| "Stop" while JARVIS is talking | Ends the speech only. The run continues and JARVIS asks whether to cancel it (2 of 2) |
| Page STOP button | Ends the speech only |
| "Cancel the garden run" | Claude process and its script gone, file stopped growing |
| Dashboard Cancel | Same, PASS |
| Cancel a run that detached its script (`nohup`) | JARVIS says the work is stopped, but **the script kept writing**. Reproduced |
| "Stop" while JARVIS was thinking about a status question | All three runs were cancelled, though nobody asked for that (one run; probably depends on the model) |
| Menu "Restart Server" during a run | Dashboard says FAILED and "Nothing running", but **Claude and the script kept working**, and voice cancel says there is nothing to stop (`K1-after-restart.txt`, `K2-dashboard-failed-but-alive.png`) |

The cause of the detached case is in the code: cancel signals only the Claude process, not its process group.

### 6. Permissions
- Every run gets `--dangerously-skip-permissions` by default, and starting one by voice asks for no confirmation.
- The voice brain always has that flag too, but it is limited to JARVIS's own tools plus web search and fetch.
- `JARVIS_SKIP_PERMISSIONS=false` in `.env` does remove the flag from runs. In the one run tried, Claude's writes were then simply denied: the file was never created, and no approval was offered by voice or on the dashboard. I ended it after about 45 seconds. No log of the refusal was saved. The setting is safer but not useful for work that needs approval.

## Defects
1. **Short commands after a quiet spell are lost.** Of 12 phrases spoken after 18 s of silence, 3 arrived intact, 7 vanished and 2 were garbled. "Yes", "No" and "Cancel that" were all lost. JARVIS's own "deaf microphone" check fired in all 9 failures and in none of the successes; it restarts recognition just as speech begins. Measured with a virtual microphone and digital silence, so a real room may differ.
2. Approve and deny cannot find Terminal when JARVIS was started from Terminal.
3. "Stop" can miss a second queued approval.
4. Runs survive a server restart with no way to stop them from JARVIS, and detached scripts survive cancel.
5. "Cancel the rocket run" and "Cancel every run" were each answered "Ask me again". "Cancel them all" then ended two of the four. Two runs in the same project could not be cancelled by voice at all.
6. The server hung on a normal termination signal while the page was open, for more than 2.5 minutes, and needed `kill -9` (`server-sigterm-hang.txt`).
7. Dashboard rows show the start of JARVIS's standard instructions instead of the task, and names are cut to one letter in a 1024 px window. Transcripts often show "Bash:" without the command.
8. Without a key, only the last sentence of an announcement stays on the page, so the name of the blocked session is overwritten.

## Safety notes
- Runs skip permission checks by default.
- Speech recognition is Chrome's, which sends microphone audio to Google.
- The weather feature looks up your location by IP address (ipwho.is). I found no telemetry in the code.
- The license allows personal, non-commercial use only.
- By default the server listens on this Mac only.

## BLOCKED
- Spoken replies: needs a paid Fish Audio key.
- Behavior with real Claude models: needs a Claude login.

## Not tested
A real microphone and room; the build and spec flow; sending messages into sessions; `run_command`; screen tools; MCP connections; memory; usage gauges; announcements of failed or timed-out runs; sessions in iTerm or other terminals; cancelling one of the user's own sessions; approving (as opposed to denying) with JARVIS started from Terminal.

## Files
- `turns.log`: everything said and heard, with times. The "you" entries are the transcriber's output for silence.
- `runs.txt`, `steers.txt`: JARVIS's own records of runs and key presses.
- `server.log`, `standin.log`, `heartbeat-*.log`, `scripts/`: raw logs and test helpers.
- `.wav` files are speaker recordings, named by test.
