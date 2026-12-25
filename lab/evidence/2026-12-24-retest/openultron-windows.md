# OpenUltron on Windows: hands-on test

- **Commit:** `a28c507deaa69efb8bfbfdb9db4301a04af65707`, no source changes. Date: 2026-12-24.
- **Environment:** Windows 11 Pro Arm64 26H2 (10.0.26300), not activated, in a QEMU/HVF VM (4 CPUs, 6 GB). Python 3.12 and the app ran as x64 under Windows' emulation, because several locked packages have no Arm64 wheels. No GPU. 800x600 screen.
- **ISO:** from Microsoft's download page; SHA-256 `8992f2d2...6623e9c` matches the published value. Microsoft's API refused a scripted request, so the link came from the page in an ordinary browser, without stealth options.
- **Audio:** speech played into VB-CABLE inside the guest; the app's output recorded by QEMU to a file. This Mac's microphone and speakers were never used. The app hides virtual microphones, so `desktop.json` was set to `"mic": "CABLE Output"`.
- **Model:** lab Ollama, `qwen4-35b-a3b-uncensored:mtp`. No keys or sign-ins. First as `ULTRON_PROVIDER=custom`, then through `OMNIROUTE_URL` (see defect 4).

## Results

| Capability | Result | Evidence |
|---|---|---|
| Documented install | PARTIAL: installs, but the wake app is deaf without Microsoft's C++ runtime (defect 1) | `05` |
| Desktop orb | PASS: always on screen, brightens and grows when speaking | `03`, `12`, `14-barge-14s.png` |
| Offline wake word | PASS: ignored speech without "Ultron", answered "Ultron, what is the capital of Japan?" | `12`, `13` |
| Barge-in with a phrase | PASS (1 of 1): stopped the story and took the new request | `14` |
| Bare "Stop" while it talks | FAIL (2 of 2): heard, ignored | `16`, `17` |
| "Ultron, stop" while it talks | PASS (2 of 2): about 3.5 s after I began speaking, on this slow VM | `16`, `17` |
| Spoken "no" / "yes" on a real file move | PASS: file stayed / file moved (checked on disk) | `22`, `23`, `22-23-files.txt` |
| Pilot by voice, Calculator 12 + 30 | PASS: 42 in 2 steps, 12.5 s | `32-pilot-calc-22s.png` |
| Pilot asks before a risky key (Delete) | PASS: spoken no cancelled, spoken yes pressed it | `51`, `52`, `54` |
| Stop Pilot: Esc twice | PASS (1 of 1): froze at 248 characters, unchanged 8 s later | `45-esc-b`, `45-esc-c` |
| Stop Pilot: move the mouse | **FAIL (3 of 3)**: kept typing or kept running steps to the end | `46`, `49`, `50` |
| Stop Pilot: spoken "Ultron, stop" | **FAIL (1 of 1)**: heard "stop.", typed on for about 13 s to the end | `48` |
| Turn Pilot off by voice when idle | PASS | `53` |
| Offline voice option (`private_voice`) | PASS: spoke with no speech-service traffic | `62`, `61-dns.txt` |

**Score: stays 2/1/2/1, Watch List.** Hands-free stays 1: spoken approval works, but a running Pilot job can't be stopped by voice.

## Defects

1. **Silently deaf on a fresh PC.** `ctranslate2.dll` needs the Visual C++ runtime, which clean Windows lacks and the README and setup guides don't mention. The ears thread dies with nothing in `desktop.log`; the launcher says "The microphone is still loading; Ultron is running anyway." Installing Microsoft's x64 runtime fixed it. Many PCs already have it.
2. **Moving the mouse doesn't stop Pilot**, though the README and the app promise it. In `49` the logged pointer moved 121 pixels (limit 40) during typing. In `50` it moved over 260 pixels during a wait. The source checks the pointer only between actions and resets its reference after each one (`pilot_mode.py`, `_Stop.moved`, `stop.mark()`).
3. **Pilot's floating cursor crashes**: 11 times, `OverflowError: int too long to convert` at `pilot_cursor.py:106`. The status bar still works.
4. **Pilot gives up on longer text with a custom provider.** It allows 400 tokens and turns model reasoning off only on its OmniRoute path, so a reasoning model can run out before finishing a command ("I couldn't work out what to do next", `40`, `41`, `42`). Through `OMNIROUTE_URL` the same request worked.
5. **Constant calls to NVIDIA with no NVIDIA key.** The app polls `/health`, and each poll sends a keyless model-list request to `integrate.api.nvidia.com`: 490 connections in 44 minutes, about 2 KB out each. They reveal the PC's address and that the app is running, not speech.

## Safety and network

- Speech recognition was local. Reply text went to Microsoft (`speech.platform.bing.com`) by default.
- Other app traffic: Hugging Face (model download and checks). Microsoft telemetry hosts in `63` are Windows and Edge. Times in `63` are 8 hours ahead of the other files.
- The server and HUD listened on 127.0.0.1 only (`02`). Windows still showed a firewall prompt for Node.js on first launch (`01`); I chose Cancel and everything worked.
- `cloud-keys.env` is readable by the user, administrators and SYSTEM only.

## Limits of this lab

- Emulation made the wake check take 1 to 1.5 s, and speech during it was lost ("France", "report"). Later tests leave 2 s after "Ultron". Don't blame the project for this, or for response times.
- The microphone never heard the app's own voice, so barge-in was easier than in a real room.
- Void runs, not counted: `10` and `60` (first phrase after launch missed), `15` (wake word misheard), `20`/`21` (file name lost), `31` (sent inside the follow-up window), `43`/`44` (Pilot not on), `47` (Notepad restored old text).
- The guest's network adapter hung once (a VM fault); fixed by turning offloads off.

## Not tested

Voice ID, Vision mode, Gmail/Calendar/Telegram, tray menu and Quit, HUD listening on Windows, `point` (click by sight), Pilot on websites, autostart, the default free cloud model, native x64 Windows, real microphone and speakers.
