# Infomarchy v1.7.0: promotion review

- **Version:** v1.7.0, commit 9d014a17f4e0f70710e42a5c69588617afbccea4. MIT license. 268 commits; Fred Nix wrote 182, with about 20 names in total.
- **Date:** 2026-12-24
- **Environment:** clone of the lab's Omarchy 4.0.3-1 VM (Hyprland 0.56.1, quickshell 0.3.1, aarch64, software rendering). Omarchy was not updated. Bun 1.5.0 was installed for it.
- **Agents watched:** OpenCode 2.6.7, Claude Code 2.1.283 and 2.1.358, Codex 0.159.2. They ran on the lab Ollama with no accounts, apart from the exception under Test notes. Infomarchy was not patched.

## Verdict

**Not Mission Control. Keep it on the Watch List.** It finds running agents well, but it cannot start or approve anything. It said "nothing waiting — all sessions can continue" while each of the three agents was waiting for permission. Its stop control ended the visible client but left the command running for Codex, and for OpenCode in its default mode.

## Hallmarks

| Hallmark | Code | Hands-on | Final | Evidence |
|---|---|---|---|---|
| Voice | 0 | Absent | 0 | none in source |
| Hands-free | 0 | Absent | 0 | none in source |
| Visual | 2 | PARTIAL: a rich live dashboard, but several agent states are wrong | 1 | `im/24-work-view.png`, `im/23-desk-codex-waiting.png` |
| Oversight | 1 | PARTIAL: display and stop only; stop is unreliable | 1 | `im/20-after-end-codex.png`, `stop-*.txt` |

## Does it show the agents correctly?

| Agent and real state | What Infomarchy showed | Result |
|---|---|---|
| All three, running in a terminal | Card with project, pid, workspace, CPU and memory | PASS |
| OpenCode, running a command | Steady dot; "IDLE" in the Work view | **FAIL** (`22-dots-strip`, `24`) |
| OpenCode, "Permission required" | "nothing waiting" | **FAIL** (`02`, `03`) |
| Claude, running a command | Busy | PASS, both versions |
| Claude, permission prompt | "nothing waiting" | **FAIL**, both versions (`09`, `11`) |
| Claude `--bg`, running a command | No card | **FAIL**, both versions |
| Codex, running a command | Pulsing dot | PASS (`15-codex-dot-strip`) |
| Codex, approval prompt | "WORKING" and "nothing waiting", though the card repeats Codex's own "Action Required" title | **FAIL** (`21`, `23`, `24`) |

`24-work-view.png` shows the problem in one picture: the Codex session waiting for approval is "WORKING", and the OpenCode session running a command is "IDLE".

**Busy versus stale:** "stale" means no window, not busy, and idle for at least 6 hours (`collector.ts:1498-1519`). I ran the unmodified collector with its clock moved forward 7 hours. It marked a windowless idle OpenCode stale and did not mark sessions with windows. I did not see the stale badge on the desk. OpenCode work always reads as not busy, so a long windowless OpenCode task could be marked stale; that is an inference, not a test.

## Does stop kill the process?

| Target, while running a one-line-per-second loop | Client process | The command |
|---|---|---|
| Claude, interactive | Gone | PASS: stopped, 37 → 37 lines |
| OpenCode `--standalone` | Gone | PASS: stopped, 51 → 51 |
| OpenCode, default shared server | Gone | **FAIL**: continued, 37 → 41 → 60 |
| Codex 0.159.2 | Gone | **FAIL**: continued, 56 → 61 → 72 |
| Claude `--bg` | No card | Could not be tried |

After the Codex stop, the desk said "no agents running — go start something" while the command was still writing (`20-after-end-codex.png`, `stop-codex.txt`). Both failures have the same cause: the agent's work runs in a separate server process, and Infomarchy signals only the client (`stop-session.ts:77`).

The control has good safeguards. It needs a second click, and it re-checks pid, start time and command line before sending the signal.

## Defects

1. Stop leaves Codex and default OpenCode commands running and removes the card.
2. Permission prompts are missed. The title check does not match "Action Required" (`ai-ops.ts:85`), and Claude's own `waiting` status is ignored (`collector.ts:2441-2443`).
3. OpenCode never reads as busy, and its history shows "0 sess" despite an existing database.
4. Working Claude `--bg` sessions are not shown. The collector recognises `claude bg-pty-host`, but these ran as `claude bg-spare` (`collector.ts:1175`).

## Safety

- **Public IP on the wallpaper by default.** It asks Cloudflare (`https://1.1.1.1/cdn-cgi/trace`, `collector.ts:448`) and draws the address on the desktop, so it appears in screenshots and screen shares. I found an opt-out variable, `INFOMARCHY_SKIP_EXTERNAL_IP`, only in the code (`collector.ts:446`), not in the README or docs. It stops the lookup but still returns a cached address. After I set it and restarted, the address was still drawn.
- **Prompts on the wallpaper.** Recent prompts are shown on the desktop. There is a Privacy control, which I did not test.
- **Exposure:** with Web Mode off, no Infomarchy listener was open (`waiting-stale-ports.txt`). Web Mode uses bearer tokens; I only read that code.
- **Credentials:** calls that use Claude or Grok logins are opt-in, from code only.

## Not tested

Fleet, Web Mode, Hermes hosts, Gitea and GitHub panels, containers, and agents other than these three. The stop failure was seen once each for Codex and OpenCode. A real 6-hour idle period was not waited out.

## Test notes

- The `--standalone` OpenCode run used OpenCode's own hosted "Big Pickle" model instead of the lab Ollama, so that test prompt (the timestamp loop) probably went to an outside service. I then disabled that provider. The model used by the first OpenCode stop test was not checked.
- I masked the lab's public address in the screenshots.
- `codex-busy-samples.txt` shows `busy: False` because those samples ran the collector without `--report`; the desk display was correct.

## Recommendation

**Keep on the Watch List.** Mission Control needs full oversight: dispatch, approvals and cancel. Reconsider if stop reaches the agent's real work and permission prompts are detected.

The current README line says it has "busy and stale states, stop controls". Suggested caveat: "misses permission prompts, and stop can leave Codex or OpenCode commands running".
