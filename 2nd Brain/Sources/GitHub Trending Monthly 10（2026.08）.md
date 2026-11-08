---
title: "GitHub Trending Monthly #10（2026.08）"
source: "https://www.youtube.com/watch?v=NcR3AU8GSrQ"
author:
  - "[[Github Awesome]]"
published: 2026-09-01
created: 2026-09-02
description: "Today, we’re bringing together 34 projects that drew the most attention from developers in August.Paid channel subscription: https://www.youtube.com/channel/UC9Rrud-8CaHokDtK9FszvRg/joinText versi"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=NcR3AU8GSrQ)

Today, we’re bringing together 34 projects that drew the most attention from developers in August.  
  
Paid channel subscription: https://www.youtube.com/channel/UC9Rrud-8CaHokDtK9FszvRg/join  
  
Text version link: https://githubawesome.com/github-trending-monthly-10-2026-08/  
  
00:00 - Introduction  
00:16 - deepseek-harness https://github.com/deepseek-ai/deepseek-harness  
00:40 - anydoc https://github.com/firecrawl/anydoc  
01:06 - crm https://github.com/trycompai/crm  
01:29 - arc-task-gen https://github.com/pathwaycom/arc-task-gen  
01:55 - kimi-k3-in-c https://github.com/FareedKhan-dev/kimi-k3-in-c  
02:24 - openGym https://github.com/arvids-unavailable/openGym  
02:47 - threeui https://github.com/MengTo/threeui  
03:10 - ip-as-logo-skill https://github.com/s1dashu/ip-as-logo-skill  
03:35 - PRAXIST https://github.com/sapientinc/PRAXIST  
03:59 - anti-slop https://github.com/dmmulroy/anti-slop  
04:21 - OpenBot https://github.com/CopilotKit/OpenBot  
04:44 - cumora https://github.com/yetone/cumora  
05:11 - Fuxi https://github.com/fuxicodex/Fuxi  
05:35 - anatomy https://github.com/thebuggeddev/anatomy  
05:59 - mycontext https://github.com/openTrinity/mycontext  
06:23 - unlazy https://github.com/Leonxlnx/unlazy  
06:46 - fx https://github.com/vercel-labs/fx  
07:11 - h3.c https://github.com/antirez/h3.c  
07:37 - sol-advisor https://github.com/DannyMac180/sol-advisor  
08:04 - claudish-to-english https://github.com/gvzdv/claudish-to-english  
08:29 - walgit https://github.com/tobi/walgit  
08:56 - morphicons https://github.com/guillermolg00/morphicons  
09:22 - phone-harness https://github.com/ShawnPana/phone-harness  
09:46 - terminal-code https://github.com/zenbu-labs/terminal-code  
10:09 - MangoDisk https://github.com/harry0703/MangoDisk  
10:34 - JoyAI-Video-Edit https://github.com/jd-opensource/JoyAI-Video-Edit  
11:04 - Amagine3D https://github.com/amagine-ai/Amagine3D  
11:30 - zsvirt https://github.com/ZSvirt/zsvirt  
11:59 - moli https://github.com/lexmount/moli  
12:29 - kage https://github.com/MengTo/kage  
12:53 - VirtualMacOniPad https://github.com/nfzerox/VirtualMacOniPad  
13:17 - gemma-translator https://github.com/google-gemma/gemma-translator  
13:43 - FrontierAgent https://github.com/ApodexAI/FrontierAgent  
14:08 - scroll-craft https://github.com/nateherkai/scroll-craft  
  
Thank you so much for watching. Please like the video and subscribe to our channel.  
  
#github #ai #opensource  
  
Notice: The content was created with the assistance of AI and may contain inaccuracies or errors.  
  
▬▬▬▬▬▬ 👋 Contact me 👋 ▬▬▬▬▬▬  
➡ LinkTree: https://link.githubawesome.com/linktree  
➡ Buy Me A Coffee https://link.githubawesome.com/buymeacoffee

## Transcript

### Introduction

**0:00** · Today, we're bringing together 34 projects that drew the most attention from developers in August. Regular viewers will recognize many from earlier episodes, but this roundup puts the month's biggest projects in one place.

**0:13** · Let's get into it.

### deepseek-harness

**0:16** · Deep Seek Harness is an agent runtime where even the model adapter, tool registry, session log, and agent loop are plugins. Profiles compose those pieces for a browser UI, headless jobs, SDK access, or automation, while patch layers let you replace configuration without editing a privileged core.

**0:34** · Sessions use an append-only event log, so replay and persistence share one source.

### anydoc

**0:40** · Anydoc turns office files, open document, EPUB, CSV, RTF, and text-based PDFs into one consistent flavor of markdown. The Rust core detects formats from file contents, preserves structures like tables, footnotes, equations, and speaker notes, then exposes the same converter through a CLI, Node, Python, and WebAssembly. Local conversion makes the browser build particularly useful for private files.

### crm

**1:06** · Comp CRM flips the usual AI CRM design.

**1:09** · The agent owns the work queue, while the interface shows what it found and why.

**1:14** · It researches contacts on a schedule, records strong evidence directly, and sends weak matches to a human instead of guessing.

**1:22** · Durable sessions survive redeploys, and its shell sandbox has neither network access nor database credentials.

### arc-task-gen

**1:29** · ARC Task Gen creates fresh grid puzzles that match the measurable shape of the public ARC AI 1 evaluation set without publishing another soon-to-be contaminated benchmark.

**1:39** · It samples grid size, colors, and example counts from real tasks, generates one puzzle per model call, then filters semantic near duplicates and malformed outputs. Results use standard ARC JSON, so existing harnesses work unchanged.

### kimi-k3-in-c

**1:55** · Kimi K3 in C runs Moonshots 2.78 trillion parameter model through a C99 inference engine without a GPU, blast, or an ML framework. It keeps part of the dense trunk in memory, streams the rest from disk, and caches routed experts inside your RAM budget.

**2:12** · The maintainers measured an 8.24 GB peak in 26.5 seconds per token.

**2:18** · The checkpoint and packed trunk still demand roughly 1.7 terabytes of fast storage.

### openGym

**2:24** · OpenGym is a self-hosted workout and bodyweight tracker that keeps your training history in plain JSON files on your own machine.

**2:32** · It builds weekly routines, guides each session with timers and previous weights, then charts progress and personal records.

**2:40** · The web app works offline, syncs across devices, and uses passkeys instead of passwords.

### threeui

**2:47** · ThreeUI is an open-source catalog of interactive 3JS components you can preview, tune, and drop into a React project.

**2:55** · Each component page includes a live renderer, controls, variant picker, and the complete community source, while the NPM package supports both top-level and per-component imports.

**3:06** · This repository contains only the free community catalog.

### ip-as-logo-skill

**3:10** · IP as logo is an agent skill that turns a product brief into simple rounded mascot concepts instead of giving an image model a vague mascot prompt. It proposes three directions, then generates six square candidates with limited shapes, three semantic colors, and lower corner compositions.

**3:29** · The repository contains instructions, not a generator, so you still need a supported image model.

### PRAXIST

**3:35** · Praxis turns an already runnable project into a persistent research loop.

**3:41** · Parallel agents test competing implementations, a task-owned evaluator converts results into structured evidence, and later generations use that evidence to choose what to try next.

**3:52** · Runs can be monitored, stopped, resumed, and replayed with providence attached to reported improvements.

### anti-slop

**3:59** · Anti-slop is an opinionated Oxlint plugin for TypeScript and JavaScript teams that want unsafe shortcuts to fail in CI.

**4:07** · Its rules reject chained assertions, unknown widening, module mocking, and assertions without a nearby safety explanation.

**4:15** · An included agent skill vendors the plugin into your repository and merges the lint configuration.

### OpenBot

**4:21** · Open bot gives each AI coworker its own container, browser profile, files, and granted tools, then routes every action through a policy gateway before execution. You can watch the screen, take control for logins or 2FA, and inspect permitted, refused, or failed actions afterward.

**4:39** · Any AGUI agent can connect, so the governance is framework independent.

### cumora

**4:44** · Kumara is cross-platform team chat where humans and AI agents share conversations, a task board, and a calendar.

**4:53** · Agents keep personas in memory, claim work, and coordinate through server-side freshness checks that stop stale replies from colliding with newer decisions.

**5:02** · You can run their brains in managed cloud pods or attach local cloud code and Codex instances without handing provider keys to the server.

### Fuxi

**5:11** · Fushi is a self-contained terminal coding agent that routes work across multiple LLM providers instead of locking you to one model. Its think-act-verify loop can edit files, run shell commands, use MCP servers, launch sub-agents, and preserve sessions with checkpoints in memory.

**5:29** · It ships as one go binary with permission controls and command classification.

### anatomy

**5:35** · Anatomy Ally A turns a browser into an interactive anatomy study desk. You can rotate and zoom 3D organs, isolate layers, open cross sections, compare specimens, and jump into lessons or quizzes without installing anything.

**5:49** · The library covers major body systems with searchable organ notes, clinical context, and multiple languages. It's built with 3.js and Next.js.

### mycontext

**5:59** · My context is a local-first desktop memory layer for AI tools built around your work history instead of isolated chats. It ingests messages, documents, and meeting records into SQLite, then links people, projects, and evidence in a personal context graph. Search answers keep source references while its digital self can draft replies but needs approval to send them.

### unlazy

**6:23** · Unlazy is an agent skill that makes done mean the checks actually passed. Before substantial work, it turns requirements into an acceptance ledger with runnable commands and expected output. Agents can split work into scoped leaves, claim non-overlapping paths, and re-verify returned results before reporting completion.

**6:43** · It works with Claude code and CodeX.

### fx

**6:46** · FX is a tiny coding agent written in Zig, designed to feel more like a Unix command than an IDE squeezed into your terminal. The repository lists a 7.8 byte binary with interactive sessions, one-shot JSON output, MCP tools, and sub-agents.

**7:02** · You can run it natively, connect it to editors through ACP.

**7:06** · It embeds as WebAssembly, too, so a larger app can carry the whole agent inside it.

### h3.c

**7:11** · H3.C runs Minimax H3 video generation natively on Apple silicon using C and Metal without routing prompts through a hosted service.

**7:20** · It handles prompt-to-video with audio, first and last frame conditioning, plus ordered image, video, and audio references. An interactive mode keeps the model prepared between prompts, while SSD streaming trades speed for lower resident weight storage.

### sol-advisor

**7:37** · SolAdvisor splits AI coding work into four lanes, not one agent doing it all.

**7:42** · Saul handles requirements and final acceptance. Luna takes the routine work.

**7:47** · Terra gets the higher risk changes and a separate Saul reviewer checks the diff with read-only access. So, the agent that wrote the code never grades its own homework. It runs inside codex as a plugin and it never silently falls back to a weaker model. It tells you.

### claudish-to-english

**8:04** · Claudish to English translates Claude codes messages into plain English right in your terminal without touching the real transcript underneath. It adds a plain English block under each response or replaces it entirely if you want and it runs on a llama locally by default.

**8:21** · So, nothing leaves your machine. If a rewrite fails, timeout, missing key, whatever, it just shows you the original text.

### walgit

**8:29** · Walgit is a git server that skips the database and the leader election. One binary sits in front of S3 or GCS and a write-ahead log in object storage becomes the source of truth. Every local repo is just a cache on it. Any instance can accept a push since there's no election protocol deciding who's in charge. Clones ship as static files from the bucket or a CDN, so the server barely moves any bytes.

### morphicons

**8:56** · Morphicons morphs any icon into any other across Lucide, Tabler, Heroicons, whatever without you hand declaring which parts rotate into which. It runs procrustes analysis to work out the optimal rotation automatically then interpolates in polar coordinates instead of raw SVG points, so shapes don't shrink or shear halfway through.

**9:17** · You can interrupt an animation mid-flight and it keeps its velocity.

### phone-harness

**9:22** · Phone harness is a clever hack built entirely on things macOS already gives you.

**9:28** · iPhone mirroring puts your phone on the desktop as an ordinary window, so the harness screenshots it, runs Apple's own vision OCR to find every on-screen word and post synthetic clicks at those coordinates. Then screenshots again to check what happened. No jailbreak, no injected app.

### terminal-code

**9:46** · Terminal code puts actual VS code inside your terminal.

**9:49** · Not a look-alike with similar key bindings.

**9:52** · The trick is stacking two existing pieces. Coder's code server already runs real VS code in a browser. So this pipes that through a browser the authors built to render inside the terminal itself using the kitty graphics protocol to draw real pixels between your other panes.

### MangoDisk

**10:09** · Mango disk is a cross-platform disk cleaner that starts by showing you exactly what's taking space rather than deleting on first scan. It maps large folders with a tree map, finds exact duplicates by content, and recognizes rebuildable caches from browsers, developer tools, containers, and local AI models.

**10:29** · Clean up requires review and confirmation with every operation recorded.

### JoyAI-Video-Edit

**10:34** · Joy AI video edit edits footage while it's still being shot. No waiting for the clip to finish, no offline render queue. You give it an instruction and it edits frames as they stream in using a 16 billion parameter diffusion transformer that processes each frame causally, never peeking ahead.

**10:52** · It handles background swaps, subject changes, and style transfer.

**10:57** · The team clocks it at 30.19 frames per second at 720 by 1280.

### Amagine3D

**11:04** · Imaginary 3D generates CAD for hardware enclosures, not a mesh you're stuck with.

**11:10** · Describe the product, add reference images and dimensions, and it builds covers, hinges, latches, and the full assembly with clearances and print tolerances built in. The agent works on actual geometry, not text guesses. It measures the model, checks collisions along the hinges motion path, and only commits once it passes.

### zsvirt

**11:30** · Zephyr is an open-source virtualization platform for anyone quietly planning their VMware exit. It covers the full stack, compute, virtual networking with security groups, and storage with snapshots and backups built on an asynchronous stateless architecture.

**11:47** · It's backed by ZStack, an infrastructure company with real production deployments, and it ships specific migration tooling and guides for moving off VMware instead of a generic import script.

### moli

**11:59** · Molly is a browser engine built for AI agents, not for looking at pixels.

**12:04** · Written in Rust, it runs real JavaScript through V8 and gives you a DOM, but skips layout and rendering unless you ask for a screenshot. The team clocks it at 73 megabytes of peak memory against Chrome headless's 7773 and a CDP ready time of 34.85 milliseconds versus Chromium's 169.37.

**12:25** · It ships an MCP server, so agents can drive it directly.

### kage

**12:29** · Koji is a five-chapter night walk through a Kyoto mountain temple rendered live in 3js. The whole thing is one static HTML file, no build step, no package manager, you serve it and it runs. Scroll and a WebGL camera moves through a procedural temple, torii gate, and drifting leaves layered under pre-rendered artwork with fog and bloom shifting across five sections.

### VirtualMacOniPad

**12:53** · Your iPad Pro runs the same M1 or M2 chip as a MacBook, but iPadOS won't let you run Xcode on it. Virtual Mac on iPad does, using real hardware virtualization and reconstructing Apple's own frameworks on a jailbroken device with Dopamine or TrollStore X.

**13:10** · Once it boots, you get a full macOS session, magic keyboard or touchscreen input, and working Xcode.

### gemma-translator

**13:17** · Gemma translator turns a Raspberry Pi 5 into an offline conversation translator for two people talking across a table.

**13:25** · No internet needed after setup. Speech goes in through moonshine, gets translated by Gemma 4, and comes back out as speech on the other side. The interface splits into two lanes with a keyboard that flips for whoever's holding the device, and the whole pipeline runs locally.

### FrontierAgent

**13:43** · Frontier Agent is a terminal app for agent work that takes hours, not a quick chat loop. Run React for one focused agent or agent team, which splits work across parallel sub-agents on a live task board with a coordinator keeping them straight. Everything runs in a sandboxed file system. Read-only inputs, a working directory, separate outputs, so agents can't step on each other's files.

### scroll-craft

**14:08** · ScrollCraft is a Claude code skill for building scroll-driven websites that don't look like every other AI site. It runs on a refuse list, no gradient text, no feature card grids, none of that AI purple look, and enforces one of eight page grammars.

**14:24** · A fingerprint gate checks each new site against your past work and forces it to differ on four or more dimensions.