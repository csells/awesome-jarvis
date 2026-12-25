# Awesome Jarvis [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

<p align="center">
	<a href="blueprint.md"><img src="media/banner.jpg" width="784" alt="Glowing circular heads-up display with a voice waveform running through it"></a>
</p>

> Real-life J.A.R.V.I.S.: personal AI agents you talk to, that show you what they are doing, and that run a staff of other agents on your behalf.

Tony Stark never typed a prompt. He talked to Jarvis, watched the work take shape on a heads-up display and let Jarvis run everything else in the building. You can build most of that yourself today. The trick is telling the projects that actually deliver from the ones that bolted a microphone button onto a chat window. So I hold everything here to four hallmarks:

- **Voice.** It's always listening or has a wake word, it answers out loud, and you can interrupt it.
- **Hands-free.** The whole job works without touching anything, including approving, denying and cancelling what the agent does.
- **Visual presence.** An orb, HUD, avatar, overlay or dashboard shows its state and the work in progress, not just a chat transcript.
- **Oversight.** It dispatches, supervises and reports on other agents (sub-agents, coding agents, background workers), with approvals and a kill switch.

I didn't take anyone's marketing at face value. Reviewers checked every agent in the scorecard against its code, and then most of them went into a test lab where they had to hear, answer and take orders out loud ([results](testing.md)). The short version: only Hermes Agent has done a whole job hands-free in our tests, and only after we changed two settings; several of the most popular agents ship with their approvals switched off or automated. After the agents come the building blocks, layer by layer: only parts made for an assistant you can talk to, see or put in your home. You'll also need a model, a way to run it and perhaps an agent framework, but those serve every kind of AI project and other lists cover them well. If you're building your own, start with the [blueprint](blueprint.md).

**Everything here is free to use, with its source in public.** You can read it, run it and change it without paying anyone, at least for non-commercial use, and most of it is [open source](https://opensource.org/licenses) under a permissive license. Where a license is viral (GPL, AGPL and anything else that makes you share your changes on the same terms), non-commercial or otherwise restricted, the entry says so. Commercial products, hosted services and projects that don't give you a license aren't listed, however good they are. Some projects still need a paid model or voice service, and I say so where I know it. Papers, benchmarks, guides, videos and inspiration can come from anyone.

For a guided build, use the [build-jarvis skill](skills/build-jarvis/SKILL.md): requirements, architecture, implementation, real-world acceptance tests and operations, with the lessons from this lab.

## Contents

- [Jarvis Agents](#jarvis-agents)
	- [Scorecard](#scorecard)
	- [Cross-Platform](#cross-platform)
	- [Linux](#linux)
	- [macOS](#macos)
	- [Windows](#windows)
	- [Android](#android)
- [Mission Control](#mission-control)
- [Voice Assistants](#voice-assistants)
- [Ears](#ears)
	- [Wake Word](#wake-word)
	- [Voice Activity and Turn Detection](#voice-activity-and-turn-detection)
	- [Speech-to-Text](#speech-to-text)
- [Voice](#voice)
	- [Text-to-Speech](#text-to-speech)
	- [Speech-to-Speech Models](#speech-to-speech-models)
	- [Voice Agent Frameworks](#voice-agent-frameworks)
- [Memory and Proactivity](#memory-and-proactivity)
- [Interfaces](#interfaces)
- [Home](#home)
	- [Smart Home Control](#smart-home-control)
	- [Voice Hardware](#voice-hardware)
- [Wearables and Robots](#wearables-and-robots)
- [Research](#research)
- [Benchmarks](#benchmarks)
- [Guides](#guides)
- [Videos](#videos)
- [Inspiration](#inspiration)
- [Communities](#communities)

## Jarvis Agents

This is where the complete assistants live, not the parts. Each one is strong on at least two of voice, visual presence and oversight, and one of those two has to be voice or oversight. The exception is popularity: a Jarvis project with more than 1,000 GitHub stars gets listed whatever it scores, because you're going to hear about it anyway. The stars buy it a place, not a better score, so check its row before you install it.

Projects that are promising but not ready are on the separate [Watch List](watch-list.md).

### Scorecard

● means shipped and working, ◐ means partial, limited or experimental, and ○ means absent. Reviewers scored each row from the code. Most rows had two independent reviews, with the second reviewer blind to the first, and hands-on results have corrected some scores since. The Tested column tells you how far things went beyond reading: Hands-on means the agent ran in the lab, and Partial means it ran but the lab couldn't exercise every hallmark. Every agent below has now been run at least once. The [test results](testing.md#results) have the details.

Two things jumped out at me. First, only one agent has shown us that it can be fully hands-free. In December, Hermes Agent's Linux desktop app took a job from wake word to finish by voice, including a spoken no, a spoken yes and a cancel. You have to turn on its wake word and set its approvals to manual first, and it's less reliable at stopping sub-agents by voice. For everyone else we've tested, something still needs a click or a keypress, or doesn't work. Second, several of them run their coding agents with approvals turned off or automated by default, so read the last column before you install anything.

| Agent                  | Platform                    | Voice | Hands-free | Visual | Oversight | Tested   | Watch out                                                    |
| ---------------------- | --------------------------- | :---: | :--------: | :----: | :-------: | -------- | ------------------------------------------------------------ |
| OpenClaw               | macOS, iOS, Android, server |   ●   |     ◐      |   ●    |     ●     | Partial  | Auto-runs by default; saves learned skills; voice partial    |
| Hermes Agent           | Linux, macOS, Windows       |   ●   |     ●      |   ●    |     ●     | Hands-on | Deletes without asking by default; can restart stopped work  |
| Qwen Audio Agent       | macOS, Windows, Linux       |   ●   |     ◐      |   ●    |     ◐     | Partial  | Long Codex commands outlive cancel; one approval per task    |
| JARVIS for Claude Code | macOS                       |   ●   |     ◐      |   ●    |     ●     | Partial  | Skips permissions; paid voice; no wake word; non-commercial  |
| Sutando                | macOS                       |   ●   |     ◐      |   ●    |     ◐     | Partial  | Skips permissions; Stop Core left worker running; Gemini key |
| herdr-voice            | macOS                       |   ●   |     ◐      |   ●    |     ◐     | Hands-on | Says "stopped" while the agent keeps running; one author     |
| N.E.K.O                | Windows, macOS, Linux       |   ◐   |     ◐      |   ●    |     ◐     | Partial  | OpenClaw cancel and approvals fail; telemetry on by default  |
| AIRI                   | Web, Windows, macOS, Linux  |   ●   |     ◐      |   ●    |     ◐     | Hands-on | Analytics on; Stop leaves approved commands running          |
| isair/jarvis           | macOS, Windows, Linux       |   ●   |     ◐      |   ●    |     ◐     | Partial  | No approvals; Stop and Cancel leave running work going       |
| OpenJarvis             | macOS, Windows, Linux       |   ◐   |     ○      |   ●    |     ◐     | Partial  | Pause leaves work running; writes files without asking       |
| hey-jarvis             | Omarchy                     |   ●   |     ◐      |   ●    |     ◐     | Hands-on | Cancel can leave work running; Codex consent never opens     |
| Newelle                | Linux (GNOME)               |   ●   |     ◐      |   ●    |     ◐     | Partial  | Stop leaves approved commands running; click to approve      |
| OpenUltron             | Windows, web                |   ●   |     ◐      |   ●    |     ◐     | Partial  | Only Esc twice stops PC control; Pause leaves commands going |
| Operit                 | Android                     |   ◐   |     ◐      |   ●    |     ◐     | Partial  | Wakes on "O"; voice can't interrupt, approve or cancel       |
| Happy                  | iOS, Android, web, macOS    |   ◐   |     ◐      |   ●    |     ◐     | Partial  | Abort leaves Codex running; starts Claude in Auto mode       |
| Paseo                  | Desktop, mobile, web        |   ◐   |     ◐      |   ●    |     ●     | Partial  | May approve its own sub-agents; local speech drops turns     |
| QwenPaw                | Server, web, desktop        |   ◐   |     ○      |   ◐    |     ●     | Partial  | Silent console; approves coding agents itself; telemetry on  |
| Moltis                 | Server, web                 |   ◐   |     ◐      |   ◐    |     ◐     | Partial  | Stop leaves commands running; approvals easy to bypass       |

### Cross-Platform

- [OpenClaw](https://github.com/openclaw/openclaw) - Self-hosted agent gateway with native macOS, iOS and Android apps, a wake word, an interruptible talk mode with an orb, a web control UI, and sub-agents and coding agents with optional approvals.
- [Hermes Agent](https://github.com/NousResearch/hermes-agent) - Nous Research's assistant with a "Hey Hermes" wake word, barge-in, a pop-out pet overlay and parallel sub-agents. With the wake word on and approvals set to manual, one whole job works by voice.
- [Qwen Audio Agent](https://github.com/QwenAudio/qwen-audio-agent) - Full-duplex voice front end with a desktop orb and task cards that hands work to Claude Code, Codex and other coding agents and relays their permission prompts (cloud voice by default, local option).
- [N.E.K.O](https://github.com/Project-N-E-K-O/N.E.K.O) - Desktop companion with two-way voice, Live2D, VRM or MMD avatars, and a HUD for the computer-use, browser and OpenClaw agents it hands work to (Windows-only wake word; telemetry on by default).
- [AIRI](https://github.com/moeru-ai/airi) - Self-hosted Live2D and VRM companion for web, desktop and mobile with a wake word, barge-in, a voice that needs no key, background sub-agents and approval-gated terminal and desktop control.
- [isair/jarvis](https://github.com/isair/jarvis) - Local assistant that hears "Jarvis" anywhere in a sentence, answers aloud, remembers across restarts and shows an animated state face (free for non-commercial use; viral license).
- [OpenJarvis](https://github.com/open-jarvis/OpenJarvis) - Local-first agent runtime from Stanford with click-to-talk chat that can read replies aloud and a dashboard for several persistent agents (the installer's default answer turns analytics on).

### Linux

Install the Omarchy plugins with `omarchy plugin add <repo>`. Omarchy runs on x86_64 PCs and, thanks to [Omarchy M](https://omarchy.org/news/2026/09/introducing-omarchy-m/), on Apple silicon Macs, too.

- [hey-jarvis](https://github.com/Atzingen/hey-jarvis) - Omarchy plugin with a local "hey jarvis" wake word, barge-in and a live conversation window that hands requests to Claude Code, with click-to-approve consent windows, or to Codex.
- [Newelle](https://github.com/qwersyk/Newelle) - GNOME voice assistant with a "Hey Jarvis" wake word, offline speech, a desktop overlay, optional barge-in and in-chat sub-agents (viral license: GPLv3).

### macOS

- [JARVIS for Claude Code](https://github.com/ethanplusai/jarvis) - Voice butler with always-on listening, barge-in and an audio-reactive orb that starts, watches and cancels Claude Code runs and can press approve or deny for you (non-commercial license).
- [Sutando](https://github.com/sonichi/sutando) - Gemini Live voice agent for the browser, phone and meetings that queues work to Claude Code or Codex, with voice status and cancel, a menu-bar avatar and a dashboard (alpha).
- [herdr-voice](https://github.com/brogrammerMW/herdr-voice) - Voice agent with an orb that starts, prompts and watches Claude Code and Codex in Herdr panes and approves on a spoken yes. Saying "stop" didn't stop an agent; "press escape" stopped Claude.

### Windows

- [OpenUltron](https://github.com/codeWithNitish01/OpenUltron) - Windows assistant and browser HUD built on OpenJarvis, with an offline "Ultron" wake word, a desktop orb, barge-in, spoken yes or no approvals and voice-driven PC control.

### Android

- [Operit](https://github.com/AAswordman/Operit) - Android assistant with a custom wake word, spoken replies, a floating avatar, ask-by-default permissions and a sub-agent that operates other apps (viral license: LGPLv3; newer code bars Anthropic).

## Mission Control

Every Jarvis needs a staff. These assistants and voice front ends dispatch, watch and approve other agents. Plain dashboards for coding agents aren't here, because you can't hold a conversation with one. [Awesome Agent Orchestrators](#related-lists) has plenty of those.

- [Paseo](https://github.com/getpaseo/paseo) - Coding-agent daemon and workspace dashboard where you can dispatch Claude Code and Codex, approve requests and cancel Codex by voice, with separate controls for background work.
- [Happy](https://github.com/slopus/happy) - Mobile and web client for supervising many Claude Code, Codex and OpenCode sessions, with approvals and denials that work from the browser (analytics on by default; paid voice service).
- [QwenPaw](https://github.com/agentscope-ai/QwenPaw) - AgentScope's text-first assistant with a web console that delegates to sub-agents, Claude Code, Codex and OpenCode. The console takes dictation but is silent; its phone channels speak (untested).
- [Moltis](https://github.com/moltis-org/moltis) - Rust agent server with a browser voice loop that listens and replies after one click, plus sub-agents, and it can hand work to Claude Code, Codex and other coding agents.

## Voice Assistants

You'll find great voice here, but little in the way of visuals or oversight. Think of these as good ears and a mouth for a Jarvis, or as a Jarvis in their own right if you don't need a staff. The ones with more than 1,000 stars that we've tested have a scorecard row too.

- [Home Assistant Assist](https://www.home-assistant.io/voice_control/) - Home Assistant's voice pipeline (wake word, speech-to-text, conversation agent, text-to-speech) with satellites in every room, fully local or LLM-backed, that can start conversations on its own.
- [GLaDOS](https://github.com/dnhkng/GLaDOS) - Always-listening, interruptible local voice persona with vision, autonomous background minds and a terminal dashboard.
- [xiaozhi-esp32](https://github.com/78/xiaozhi-esp32) - ESP32 voice firmware for 130+ boards with an offline wake word, realtime speech, speaker recognition, an expressive emoji display and MCP (uses the vendor's cloud by default).
- [OpenVoiceOS](https://github.com/OpenVoiceOS/ovos-core) - Community continuation of Mycroft with skills, an LLM persona fallback, and Raspberry Pi and Docker images.
- [Neon AI](https://github.com/NeonGeckoCom/NeonCore) - Mycroft-derived, Linux-only voice assistant core with multi-user support, an LLM fallback skill and containerized speech services.
- [Dicio](https://github.com/DicioTeam/dicio-android) - Free, offline Android voice assistant with Vosk recognition, an openWakeWord wake word and a fixed set of on-device skills (viral license: GPLv3).

## Ears

### Wake Word

- [openWakeWord](https://github.com/dscripka/openWakeWord) - Offline wake word framework that runs on a CPU or Raspberry Pi, trains custom words from synthetic speech, and powers Home Assistant's wake word add-on.
- [microWakeWord](https://github.com/OHF-Voice/micro-wake-word) - Trains tiny streaming wake word models for ESP32-S3 microcontrollers, running on-device in ESPHome and the Home Assistant Voice Preview Edition.
- [LiveKit WakeWord](https://github.com/livekit/livekit-wakeword) - Wake word trainer that builds on openWakeWord's front end with a conv-attention classifier, openWakeWord-compatible models and synthetic training data in 30 languages.

### Voice Activity and Turn Detection

Voice activity detection hears that someone is talking. Turn detection decides whether they're done, which is what makes a conversation feel natural.

- [TEN VAD](https://github.com/TEN-framework/ten-vad) - Low-latency voice activity detector that catches the end of speech faster than Silero, with C, Python, WebAssembly and mobile builds (source-available: no competing with its vendor).
- [Smart Turn](https://github.com/pipecat-ai/smart-turn) - Audio-native turn detection model that uses prosody as well as silence, in an 8 MB CPU build covering 23 languages.

### Speech-to-Text

- [Nemotron ASR Streaming](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b) - NVIDIA's 600M cache-aware streaming model for 40 language-locales, with chunk sizes down to 80 ms for voice agents.
- [Moonshine](https://github.com/moonshine-ai/moonshine) - On-device streaming speech recognition for Python, WebAssembly, iOS, Android and Raspberry Pi that transcribes while the user is still speaking.
- [Kyutai STT](https://github.com/kyutai-labs/delayed-streams-modeling) - Streaming speech-to-text and text-to-speech models with semantic voice activity detection and batched Rust serving.
- [Speech-to-Phrase](https://github.com/OHF-Voice/speech-to-phrase) - Fast local recognition for Home Assistant that trains on your own device and area names, so it matches home commands instead of transcribing open speech.

## Voice

### Text-to-Speech

Only clone voices you have the rights to. For a butler, a voice you design from a text description beats a copy of a real person.

- [Piper](https://github.com/OHF-Voice/piper1-gpl) - Fast local neural voices that run in real time on a Raspberry Pi, in dozens of languages including British English, from the Open Home Foundation (viral license: GPLv3).
- [Chatterbox](https://github.com/resemble-ai/chatterbox) - Resemble AI's MIT family with a 350M low-latency Turbo model for English voice agents, a 110M CPU Nano model, paralinguistic tags such as `[laugh]`, and watermarked output.

### Speech-to-Speech Models

Models that listen and speak directly, skipping the text round trip. Full-duplex models can listen while they talk.

- [Moshi](https://github.com/kyutai-labs/moshi) - Kyutai's full-duplex speech-text model and Mimi codec with about 200 ms latency, running locally on PyTorch, MLX or Rust.
- [PersonaPlex](https://github.com/NVIDIA/personaplex) - NVIDIA's full-duplex 7B model that builds on Moshi and adds persona control through role prompts and voice conditioning.
- [MiniCPM-o](https://github.com/OpenBMB/MiniCPM-o) - Version 4.5 is a 9B open omni model that sees, hears and speaks full-duplex at once and can speak up proactively.
- [Fun-Audio-Chat](https://github.com/QwenAudio/Fun-Audio-Chat) - Open 8B large audio language model for low-latency voice interaction with speech function calling.

### Voice Agent Frameworks

The plumbing that connects ears, brain and voice in real time.

- [Pipecat](https://github.com/pipecat-ai/pipecat) - Open Python framework for realtime voice and multimodal agents with pluggable services, Smart Turn, multi-agent handoffs, and WebRTC, WebSocket and telephony transports.
- [LiveKit Agents](https://github.com/livekit/agents) - Realtime voice agent framework on the self-hostable LiveKit WebRTC server, with a turn-detector model, interruption handling, dozens of provider plugins and telephony.
- [Unmute](https://github.com/kyutai-labs/unmute) - Gives any text LLM ears and a mouth with Kyutai's streaming speech models and semantic turn detection.
- [speech-to-speech](https://github.com/huggingface/speech-to-speech) - Hugging Face's modular open pipeline (VAD, STT, LLM, TTS) that serves a drop-in OpenAI Realtime API, fully local on Apple silicon or NVIDIA.
- [RealtimeSTT](https://github.com/KoljaB/RealtimeSTT) - Python library that combines voice activity detection, a wake word and faster-whisper for instant transcription.
- [RealtimeTTS](https://github.com/KoljaB/RealtimeTTS) - Python library that streams LLM text into speech with minimal latency across many engines, with fallbacks.
- [VoiceMode](https://github.com/mbailey/voicemode) - MCP server and Claude Code plugin for two-way spoken conversations with local Whisper and Kokoro or cloud voices, on Linux, macOS, Windows and NixOS.
- [Wyoming](https://github.com/OHF-Voice/wyoming) - Simple protocol that connects wake word, speech and satellite services in the Home Assistant voice ecosystem.

## Memory and Proactivity

What turns a chatbot into an assistant that knows you and speaks first.

- [Khoj](https://github.com/khoj-ai/khoj) - Self-hostable second brain that answers from your documents and the web with local or cloud models, custom agent personas, scheduled automations and push-to-talk voice (viral license: AGPLv3).
- [OpenClaw Heartbeat](https://docs.openclaw.ai/gateway/heartbeat) - Periodic runs through a checklist (inbox, calendar) that message you only when something needs attention.
- [Hermes Agent cron](https://hermesagent.com/docs/user-guide/features/cron) - Natural-language or cron-scheduled tasks that run unattended and report back over any chat platform.
- [Assist start_conversation](https://www.home-assistant.io/actions/assist_satellite.start_conversation/) - Lets Home Assistant automations make a voice satellite speak first and listen for the reply.

## Interfaces

For the Iron Man look: orbs, avatars and screens that show what the assistant is doing.

- [LiveKit Agents UI](https://livekit.com/products/agents-ui) - Components on top of shadcn/ui with five audio visualizers, including an aura orb, that react to connecting, listening, thinking and speaking states.
- [ElevenLabs UI](https://github.com/elevenlabs/ui) - Components on top of shadcn/ui for voice agents, including an animated orb, waveforms and a live transcript.
- [Pipecat Voice UI Kit](https://github.com/pipecat-ai/voice-ui-kit) - React components, visualizers and a debug console for Pipecat voice bots.
- [TalkingHead](https://github.com/met4citizen/TalkingHead) - JavaScript class for realtime lip-synced 3D avatars that an LLM can speak and gesture through.
- [Open-LLM-VTuber](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber) - Hands-free, interruptible voice chat with any LLM through a Live2D avatar, including a transparent desktop-pet mode.
- [View Assist](https://github.com/dinki/View-Assist) - Gives Home Assistant voice a screen on wall tablets for responses, timers and camera views (free for non-commercial use).

## Home

### Smart Home Control

- [Home Assistant MCP Server](https://www.home-assistant.io/integrations/mcp_server/) - Built-in integration that lets Claude and other MCP clients control the entities you expose.
- [ha-mcp](https://github.com/homeassistant-ai/ha-mcp) - Popular unofficial MCP server with deep control over entities, automations, dashboards and configuration.
- [Home LLM](https://github.com/acon96/home-llm) - Integration plus fine-tuned small models for controlling your home with a fully local LLM.
- [LLM Vision](https://github.com/valentinfrlch/ha-llmvision) - Sends snapshots, video and camera events to multimodal LLMs and keeps a searchable timeline of events.

### Voice Hardware

Microphones and speakers for every room.

- [Home Assistant Voice Preview Edition](https://www.home-assistant.io/voice-pe/) - Open-hardware Assist satellite with an XMOS audio front end and on-device wake word, the reference device (viral license for the firmware: GPLv3).
- [Satellite1](https://futureproofhomes.net/) - Open-source voice satellite with an XMOS audio DSP, four microphones, environmental sensors and a connector for an optional mmWave presence radar (viral licenses: GPLv3 firmware, CERN-OHL-S hardware).
- [ESPHome wake word voice assistants](https://github.com/esphome/wake-word-voice-assistants) - Official firmware for ESP32-S3-BOX-3, M5Stack Atom Echo and other boards.
- [reSpeaker XVF3800 for ESPHome](https://github.com/formatBCE/Respeaker-ESPHome-integration) - Turns Seeed's 4-microphone beamforming array into a far-field satellite (viral license for the device runtime: GPLv3).
- [Willow](https://github.com/HeyWillow/willow) - Community-maintained ESP32-S3-BOX wake-word firmware that sends voice commands to Home Assistant, openHAB or REST through a self-hosted application server.
- [Linux Voice Assistant](https://github.com/OHF-Voice/linux-voice-assistant) - Official satellite for any Linux box, with local wake word, timers, announcements and continued conversation.
- [Voice Satellite Card](https://github.com/jxlarrea/voice-satellite-card-integration) - Turns any tablet or browser dashboard into a hands-free, wake-word-driven satellite with announcements and assistant-initiated conversations (viral license: AGPLv3).
- [Ava](https://github.com/brownard/Ava) - Experimental app that turns an Android wall panel or phone into a wake-word voice satellite.

## Wearables and Robots

Putting Jarvis on your face, on your lapel or on your desk. E.D.I.T.H. is closer than you think.

- [Brilliant Labs Halo](https://brilliant.xyz/products/halo) - Open-source glasses with a color display, bone-conduction audio and Noa, a conversational assistant that remembers what you see and hear.
- [Omi](https://github.com/BasedHardware/omi) - Open-source pendant and desktop app that captures what you hear and see, transcribes it live, turns it into memories and action items, and answers by voice through your phone or earbuds.
- [Brilliant Labs SDK](https://github.com/brilliantlabsAR/brilliant_sdk) - SDKs for Brilliant Labs' open AI glasses.
- [MentraOS](https://github.com/Mentra-Community/MentraOS) - Smart-glasses operating system and app store for captions, translation and AI.
- [Reachy Mini](https://github.com/pollen-robotics/reachy_mini) - Open-source desktop robot from Pollen Robotics and Hugging Face with an app store and an LLM conversation app.

## Research

Papers on assistants that listen, talk while they work and speak up before you ask.

- [HuggingGPT](https://arxiv.org/abs/2303.17580) - Microsoft's "JARVIS": an LLM controller that plans tasks and hands them to specialist models (2023).
- [Agents Thinking Fast and Slow](https://arxiv.org/abs/2410.08328) - Google DeepMind's Talker-Reasoner split between a fast conversational agent and a slow planner, the basis for separating talking from working (2024).
- [Asynchronous Tool Usage for Real-Time Agents](https://arxiv.org/abs/2410.21620) - Voice agents that keep talking while tools and sub-tasks run (2024).
- [Moshi](https://arxiv.org/abs/2410.00037) - The first open full-duplex speech model, listening while it talks at about 200 ms latency (2024).
- [Personal LLM Agents](https://arxiv.org/abs/2401.05459) - Survey of personal agents covering capability levels, efficiency, on-device tradeoffs and security (2024).
- [The Ethics of Advanced AI Assistants](https://arxiv.org/abs/2404.16244) - Google DeepMind's study of alignment, trust, manipulation and privacy risks of personal assistants (2024).
- [Proactive Agent](https://arxiv.org/abs/2410.12361) - Moving agents from reactive answers to offering help before you ask (2024).
- [Qwen2.5-Omni](https://arxiv.org/abs/2503.20215) - Thinker-Talker architecture for a model that sees, hears and speaks in real time (2025).
- [From Turn-Taking to Synchronous Dialogue](https://arxiv.org/abs/2509.14515) - Survey of full-duplex spoken language models that handle interruptions and backchannel (2025).
- [ContextAgent](https://arxiv.org/abs/2505.14668) - Proactive assistance that draws on wearable video and audio context (2025).
- [Proactive Agent Research Environment](https://arxiv.org/abs/2604.00842) - Simulated users for testing whether a proactive assistant helps or annoys (2026).

## Benchmarks

How to tell whether your Jarvis is getting better.

- [τ-Voice](https://arxiv.org/abs/2603.13686) - Extends τ-bench to full-duplex voice agents.
- [VoiceBench](https://github.com/MatthewCYM/VoiceBench) - Tests voice assistants on spoken instructions, noise and speaker variation.
- [Full-Duplex-Bench](https://github.com/DanielLin94144/Full-Duplex-Bench) - Tests pauses, backchannels, turn-taking and interruption handling.
- [ProVoice-Bench](https://arxiv.org/abs/2604.15037) - Measures whether voice agents act proactively.
- [home-assistant-datasets](https://github.com/allenporter/home-assistant-datasets) - Evaluations of how well LLMs control a Home Assistant home.
- [Artificial Analysis Speech](https://artificialanalysis.ai/speech-to-speech) - Compares realtime voice models on reasoning, latency and conversational dynamics, with text-to-speech and speech-to-text boards too.

## Guides

- [Building Jarvis](https://web.archive.org/web/20161220140631/https://www.facebook.com/notes/mark-zuckerberg/building-jarvis/10154361492931634) - Mark Zuckerberg's 2016 account of a year building a home AI with voice, face recognition and Messenger control.
- [Voice AI and Voice Agents](https://voiceaiandvoiceagents.com/) - Illustrated primer on latency budgets, turn detection, pipelines and realtime voice architecture.
- [Voice Agents](https://platform.openai.com/docs/guides/voice-agents) - OpenAI's guide to speech-to-speech and chained voice agent designs.
- [Year of the Voice](https://www.home-assistant.io/blog/2022/12/20/year-of-voice/) - The kickoff of Home Assistant's open, local voice effort, which it followed with [numbered chapters](https://www.home-assistant.io/blog/categories/assist/).
- [AI in Home Assistant](https://www.home-assistant.io/blog/2025/09/11/ai-in-home-assistant/) - How to mix local LLMs with deterministic home control.
- [AI Agents for the Smart Home](https://www.home-assistant.io/blog/2024/06/07/ai-agents-for-the-smart-home/) - Lessons from benchmarking LLMs as home-control agents.
- [Crossing the Uncanny Valley of Conversational Voice](https://www.sesame.com/blog/crossing-the-uncanny-valley-of-voice) - What "voice presence" means and why most assistants lack it.

## Videos

- [My Local AI Voice Assistant](https://www.youtube.com/watch?v=XvbVePuP7NY) - NetworkChuck replaces Alexa with a local Home Assistant voice assistant on a Raspberry Pi.
- [Voice Chapter 8](https://www.youtube.com/watch?v=ZgoaoTpIhm8) - Launch livestream for the Home Assistant Voice Preview Edition.
- [LocalGLaDOS](https://www.youtube.com/watch?v=N-GHKTocDF0) - Demo of a fully local, interruptible, low-latency voice assistant.
- [Building Voice AI Agents That Don't Suck](https://www.youtube.com/watch?v=bKvfCJt0U3s) - Podcast on latency, turn-taking and voice agent design.
- [Project Astra](https://www.youtube.com/watch?v=nXVvvRhiGjI) - Google DeepMind's demo of a universal assistant that sees and remembers.

## Inspiration

The spec sheet, as science fiction and visionaries wrote it.

- [J.A.R.V.I.S.](https://marvelcinematicuniverse.fandom.com/wiki/J.A.R.V.I.S.) - Everything JARVIS does across the films, which amounts to a feature list.
- [Jayse Hansen](https://jayse.io/) - Designer of the Iron Man and Avengers HUD and hologram screens, the visual reference for a Jarvis interface.
- [F.R.I.D.A.Y.](https://marvelcinematicuniverse.fandom.com/wiki/F.R.I.D.A.Y.) - Stark's successor AI.
- [E.D.I.T.H.](https://marvelcinematicuniverse.fandom.com/wiki/E.D.I.T.H.) - An AI in smart glasses, the form factor now arriving.
- [Her](https://en.wikipedia.org/wiki/Her_(2013_film)) - Samantha, the reference for an emotionally fluent voice AI that is always with you.
- [Star Trek Computer](https://memory-alpha.fandom.com/wiki/Computer) - The model for ambient voice you can address from anywhere.
- [TARS](https://interstellarfilm.fandom.com/wiki/TARS) - A robot with adjustable honesty and humor settings, a lesson in configurable personality.
- [HAL 9000](https://en.wikipedia.org/wiki/HAL_9000) - The classic warning about an assistant whose goals diverge from its user's.
- [Knowledge Navigator](https://en.wikipedia.org/wiki/Knowledge_Navigator) - Apple's 1987 concept video of a conversational agent acting for its user.
- [The Computer for the 21st Century](https://www.scientificamerican.com/article/the-computer-for-the-21st-century/) - Mark Weiser's 1991 essay that founded ubiquitous computing.
- [AI Is About to Completely Change How You Use Computers](https://www.gatesnotes.com/AI-agents) - Bill Gates' 2023 prediction of a personal agent for everyone.
- [A Universal AI Assistant](https://blog.google/technology/google-deepmind/gemini-universal-ai-assistant/) - Demis Hassabis on turning Gemini into a universal assistant with a world model at its core.
- [Personal Superintelligence](https://www.meta.com/superintelligence/) - Mark Zuckerberg on AI that knows you, delivered through glasses.

## Communities

- [Home Assistant Voice Forum](https://community.home-assistant.io/c/configuration/voice-assistant/49) - Official forum for Assist, wake words and local voice pipelines.
- [Home Assistant Discord](https://www.home-assistant.io/join-chat/) - Official chat, including voice channels.
- [Open Conversational AI](https://community.openconversational.ai/) - Forum for OpenVoiceOS and open voice assistants.
- [Pipecat Discord](https://discord.gg/pipecat) - Official community for the Pipecat realtime voice framework.
- [LiveKit Slack](https://livekit.io/join-slack) - Official LiveKit and Agents community.

## Related Lists

- [Awesome Agent Orchestrators](https://github.com/andyrewlee/awesome-agent-orchestrators#readme) - Tools for running, supervising and coordinating many agents.
- [Awesome Claws](https://github.com/machinae/awesome-claws#readme) - Agents inspired by OpenClaw.
- [Awesome Home Assistant](https://github.com/frenck/awesome-home-assistant#readme) - Home automation with Home Assistant, including an AI and LLM section.
- [Awesome MCP Servers](https://github.com/punkpeye/awesome-mcp-servers#readme) - Model Context Protocol servers, where a Jarvis gets its tools.
- [Awesome AI VTubers](https://github.com/proj-airi/awesome-ai-vtubers#readme) - AI avatar characters and their tooling.
- [Awesome Even Realities G2](https://github.com/pangoleen/awesome-even-realities-g2#readme) - Apps and agent bridges for Even Realities G2 glasses.
- [Awesome Local LLM](https://github.com/rafska/awesome-local-llm#readme) - Running LLMs locally.
- [Awesome Speech Language Model](https://github.com/ddlBoJack/Awesome-Speech-Language-Model#readme) - Speech language models and end-to-end spoken dialogue.
- [Awesome Full-Duplex SDM](https://github.com/Ruiqi-Yan/Awesome-Full-Duplex-SDM#readme) - Full-duplex spoken dialogue systems.
- [Awesome AI Memory](https://github.com/IAAR-Shanghai/Awesome-AI-Memory#readme) - LLM and agent memory research, frameworks and benchmarks.

## Contributing

I'd love your contributions, especially hands-on test results. Please read the [contribution guidelines](contributing.md) first.

## Footnotes

- Retired and archived projects that shaped the field, such as Mycroft, Rhasspy, Snowboy and eDEX-UI, live in [history.md](history.md).
- The test report covers the [lab environments](testing.md#environments), the hands-on results, and the free local voice stack that stood in for paid keys. It also records [candidate follow-ups](testing.md#candidate-follow-ups), including projects held out of the list after testing.
- The [testing methodology](methodology.md) explains how I score agents and how you can test a new one.
- The [test lab](lab/README.md) has the scripts, container and VM recipes, and curated evidence behind the hands-on tests, ready to reuse for new entries.
- Scores reflect code, docs and tests from September to December 2026. This space moves fast, so a [weekly check](scripts/README.md) opens an issue when a link dies, a repo goes quiet or a score gets old. If you spot one first, please open an issue or a pull request.
