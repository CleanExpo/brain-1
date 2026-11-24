---
type: source
title: "Build Your Own JARVIS: the free prompt pack"
author: Zubair Trabzada (AI Workshop)
origin: AI Workshop Lite on Skool, https://www.skool.com/aiworkshop-lite (private community; classroom page not read: the browser was not signed in on 25/11/2026)
captured: 2026-11-25
capture_method: Pasted by Phill into a Claude Code session. Not yet checked against the Skool classroom page.
related: ["[[jarvis-uncensored-video-extract-2026-11-25]]"]
---

# Build Your Own JARVIS: the free prompt pack (summary)

Six prompts, run in order in Claude Code, that build a "talking second brain" from a folder of markdown notes. Summary of the pack as pasted; the prompts themselves are the author's.

## Before you start (as stated in the pack)

- Claude Code, Google Chrome (for the microphone and voice), and a folder of markdown notes.
- The pack asks for an Anthropic API key, but offers a no-key route: have the chat endpoint call `claude -p` so it runs on the Claude Code subscription. **Nexus uses the no-key route** (subscription-only rule).
- Its one safety rule: never paste an API key into a chat window.

## The six prompts

1. **The Galaxy.** `build.py` (Python standard library) scans every .md file and writes `viewer/graph-data.js` as `const GRAPH = {nodes, links}`; each node has a label, group (folder) and an excerpt of about 700 characters; notes link when one mentions another's title or they share wikilinks. A single-page viewer uses the 3d-force-graph library from a CDN: black starfield, glowing colour-coded nodes, idle drift, click to fly to a node, highlight its neighbours and show the excerpt. `server.py` on port 4700 serves only the viewer folder. Every node id equals its position in the array.
2. **The Brain.** A `/chat` endpoint scores notes against the question by keyword overlap (titles weigh more), takes the top 6, asks the model to answer only from them in 2 to 3 sentences, and returns the answer plus the indexes of the notes used. Per-session history so follow-ups work. The key never reaches the browser.
3. **The Voice.** Speak answers with the browser's speechSynthesis (British voice preferred); a microphone button uses webkitSpeechRecognition; status line while listening and thinking; start audio after the first click.
4. **Fly-to-source.** Fly the camera to the top source note and open it; light the whole cluster when 4 or more notes were used; keep the spoken answer short.
5. **The Personality.** A dry, polite British butler with a sharp wit who says "sir" now and then; small talk does not move the camera; a boot greeting with the real note count.
6. **Total Recall.** "Remember that ..." writes a real markdown note into a captures folder, adds it to the galaxy live next to its most related note with a glow pulse, and confirms aloud.

## The paid upsell the pack describes (not built, not needed)

Reactor-style HUD, cloned ElevenLabs voice with a wake word and barge-in, morning briefings from Gmail and Calendar, voice web research, agent actions with a confirmation gate, screen vision, Mac control, a "time machine", and model hot-swap.

## What Nexus built from it

All six prompts, adapted, in `~/Command Desk/jarvis` on 25/11/2026: it runs on the Claude plan through `claude -p` (no API key), reads the 2nd Brain vault (6,530 notes), binds to this Mac only, and writes "remember that" notes to its own `captures/` folder rather than into this vault. See [[jarvis-uncensored-video-extract-2026-11-25]].
