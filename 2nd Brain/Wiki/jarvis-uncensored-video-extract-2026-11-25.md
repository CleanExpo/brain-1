# What to take from the "Uncensored JARVIS" video for Command Desk

Written 25/11/2026.

**Source:** "I Built an Uncensored JARVIS… Here's What Happened" by Zubair Trabzada (AI Workshop), published 24/11/2026, 14 min 13 s.
- Link: https://www.youtube.com/watch?v=xW77SSvuto0
- The title, chapters and description were read from the YouTube page. The transcript is the one Phill pasted.
- REA was checked on GitHub the same day: github.com/morluto/rea, MIT licence, 477,066 stars, last change 24/11/2026. The video's "close to 500,000 stars" is right.

**Not pulled:** the "prompt pack". It sits behind a sign-up to his Skool community, and creating an account is your call. Nothing in the video depends on it.

## What his JARVIS does (as shown in the video)

1. **One assistant you talk to.** It answers by voice and holds a text, voice and screen-share conversation (1:13-1:52).
2. **"Switch to your uncensored brain."** A voice command moves it from Claude Opus 5.5 to "DeepSeek V4.1 Flash Uncensored" (2:01-2:22).
3. **The uncensored brain is reached through the Venice AI paid API** (9:22-10:40). He also names a smaller model you can run at home: Qwen 3.8 27B uncensored, downloaded from Hugging Face.
4. **REA (Reverse Engineer Anything)** takes a website apart. It opens the site in a clean browser, scrolls it, captures the public files and writes a teardown report (4:08-5:47). His example: igloo.inc runs on a single 1.4 MB script using three.js and GSAP, with no video or images.
5. **Security self-test.** He pitches pointing it at your own site or SaaS to find weak spots before an attacker does (6:46-7:22). Nothing is shown; it is only described.
6. **Extras:**
   - a 3D view of his files;
   - Canva, Notion and Gmail connectors;
   - its own phone number for calls and texts;
   - camera and screen sharing.
7. **How "uncensored" works.** People take an open-weight model and strip out its refusal behaviour without retraining it (10:42-11:20). He calls these "abliterated" models.

## What fits Command Desk, and what does not

| Idea from the video | For Command Desk | Why |
|---|---|---|
| Switch brains on command | **Already there** | Command Desk picks between your Claude, ChatGPT and Cursor plans for each message, and has Auto. Only a quicker one-tap switch is missing. |
| Uncensored brain via Venice AI API | **Do not build** | It is a paid API-key lane, and your rule of 26/10/2026 allows subscription accounts only (Jev is the one exception). DeepSeek V4.1 Flash is already approved through OpenRouter, but only for CARSI research and code reviews. |
| A model running on your own machine (Qwen 3.8 27B) | **Yes, later** | No key and no spend, and private by design. It needs a model runner (neither Ollama nor LM Studio is on this MacBook) and a large download you approve. It should run on the Mac Mini's external drive, per the Mini storage rule. Use the normal version, not the "uncensored" one: nothing in our work is refused by a normal model, and the uncensored one adds brand risk. |
| REA: take a website apart | **Yes, first** | This fits your rule to study real reference work before designing. A "Teardown" job would run REA on a link and return the report and screenshots. Command Desk jobs currently run with no network, so this needs a new kind of job that may reach only the one site named. Public sites and our own apps only. |
| Test our own sites for weaknesses | **Yes, without an uncensored model** | The estate already has security-audit, pi-seo and the Synthex audit. A scheduled Command Desk loop could run them against our own sites, staging first. Claude and Codex do this for systems you own. |
| Voice: talk to it | **Yes, small** | The VoiceMode plugin is already installed here. Hold-to-talk on the chat page would cover what he shows. |
| Phone number, camera, 3D file view | **Skip** | A phone number costs money every month. The Claude app already covers camera and screen sharing. The 3D view is decoration. |

## Recommended order (Phase 4 of MISSION-CONTROL.md)

1. **Teardown job (REA).** Paste a link, get a report and screenshots, saved with the project.
   - Done when: a teardown of one public reference site and one of our own sites is in Command Desk, and the job could reach no other address.
2. **Hold-to-talk** on the chat page through VoiceMode.
   - Done when: a spoken question gets a spoken answer on your plan.
3. **Own-site check loop.** A weekly security and SEO sweep of our own sites, with results on the Health page. It reads only; it changes nothing.
4. **Local model lane on the Mac Mini.** Needs your OK for the download: which model, its size and where it is stored.

**Decision for you:** start with the Teardown job.

## How REA installs (read from its source on 25/11/2026, nothing installed yet)

- **What it is:** a local MCP server plus a CLI, published on npm as `rea-agents` (current 6.10.1). Its own `mcp.json` runs `npx -y rea-agents@6.10.1 mcp` over stdio.
- **No API key and no paid lane.** It runs on this computer. Your Claude plan does the thinking, so it fits the subscription-only rule.
- **Runtime:** it needs Node 22.23.4+, 24.22.1+ or 26.12.1+. This MacBook has Node 26.13.1 and npm 11.20.0, so nothing else needs installing for websites and JavaScript apps.
- **Optional extras:** Hopper, Ghidra or IDA are needed only to take apart compiled programs. Website teardowns do not need them, so we skip them.
- **What `npx rea-agents setup` changes:** it adds REA to `~/.claude.json` for every project and copies its skill into `~/.claude/skills`. That is wider than we want.
- **How it captures websites:** the README lists websites as a target, but I have not yet read the website-capture guide. Confirm on the first run.

## Teardown job plan

1. **Install it only for Command Desk.** Use a separate Claude profile (`CLAUDE_CONFIG_DIR`, REA's own documented route), pinned to version 6.10.1, so no other project sees it.
2. **Register it in the skill-watch list**, so the daily check flags new versions and we upgrade on purpose, never automatically.
3. **Add a "Teardown" job to Command Desk.** It takes one link, runs REA, and saves the report and screenshots with the project. Only public reference sites and our own sites.
4. **Done when:** one teardown of a public reference site and one of our own site are saved in Command Desk.
