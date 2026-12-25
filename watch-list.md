# Watch List

These are Jarvis projects that aren't on the [main list](README.md) yet. They're real ideas in working code, but they're too young, too thin or too risky for me to recommend, so check the activity and read the code before you depend on one.

Every project here is meant to talk back to you, and we run each one again about every 90 days. If something is broken, its entry says so. Going quiet doesn't count against a project, because some are simply finished. It moves to the main list when it earns the score, shows steady work and has more than one maintainer, or when it passes 1,000 GitHub stars. The [testing methodology](methodology.md) explains the scoring, and [testing.md](testing.md) has the results.

## Voice for Coding Agents

- [Jarvis for Omarchy](https://github.com/jburchel/omarchy-jarvis) - Omarchy plugin that reads out a terminal agent's answers and types your dictation to it. On Omarchy 4.6 its wake word never fired and spoken refusals failed (its Claude Code adapter has no license).
- [OpenLive](https://github.com/katipally/openlive) - Desktop app that gives Claude Code, Codex or another coding agent an on-device voice with barge-in and a live plan, one agent per call. Don't rely on spoken refusals: some approved the command.
- [Bosun](https://github.com/virtengine/bosun) - Control plane for coding agents with a click-to-start voice call you can interrupt and parallel Codex chats, though in 0.43.2 voice couldn't start an agent (skips approval prompts by default).
- [Nerve](https://github.com/daggerhashimoto/openclaw-nerve) - Web cockpit for OpenClaw with a sub-agent session tree, approvals and a kanban board for delegated work. Version 1.7.0 has data-loss bugs fixed only in unreleased code and needs no login by default.
- [Jarvis × Codex](https://github.com/Big-Guan/jarvis-codex) - macOS front end for Codex with an animated 3D helmet, approval buttons and a stop-all button. Chinese only; its "Hey Jarvis" voice needs an OpenAI login and is untested (viral license: GPLv3).
- [omarchy-voice](https://github.com/wombatoperator/omarchy-voice) - Experimental OpenAI Realtime voice control for Omarchy with a state orb and Codex workers you can list, cancel and resume from the command line. On Omarchy 4.6 it understood none of five phrases.
- [omavoice](https://github.com/baranskyi/omavoice) - OpenAI Realtime voice panel for Omarchy that hands questions to Codex or Claude Code, read-only and one at a time, with a live trace of the work. Saying "cancel" didn't stop a running agent.
- [Omarvis](https://github.com/eliasstravik/omarvis) - Hotkey voice sessions for Omarchy that run allowlisted desktop and browser commands and steer Herdr coding agents, with confirmation for risky actions (needs an ElevenLabs account).
- [OpenClicky](https://github.com/jasonkneen/openclicky) - Menu-bar buddy for macOS with an opt-in "Hey Clicky" wake word, an on-screen pointer and a live panel that runs several Codex agents and stops them by voice (agents have full access and never ask).
- [TapQ](https://github.com/spaceamoeba-t/tapq) - Screenless macOS voice for Claude Code and Codex that reads out status and permission requests and takes a spoken yes or no. Stopping Codex left its command running (beta; needs an OpenAI key).

## Desktop, Mobile and Glasses

- [Dodaios (formerly Personal Jarvis)](https://github.com/Dodaios/Dodaios) - Wake-word voice orchestrator with an orb and mission deck that runs Claude Code and Codex missions in worktrees (one developer's largely AI-generated code, failing CI, workers skip permission checks).
- [Jarvis Vocal](https://github.com/sosoj92/jarvis-assistant-vocal) - French-language Windows assistant with a "Hey Jarvis" wake word, an arc-reactor HUD, spoken approvals and research delegated to a local Hermes agent, which it can't stop (updates itself from Git).
- [OpenVision](https://github.com/rayl15/OpenVision) - iOS voice client for Meta Ray-Ban glasses with an "Ok Vision" wake word and a Hermes bridge for approving and stopping work by voice, which failed with Hermes 1.0.3 and 1.1.0 in the iOS Simulator.
- [WakeHermesClaw](https://github.com/yuga-hashimoto/openclaw-assistant) - Android voice client for Hermes Agent and OpenClaw with a wake word, spoken replies and an overlay. The released app fails with current versions; built from source, it works with Hermes after a fix.
