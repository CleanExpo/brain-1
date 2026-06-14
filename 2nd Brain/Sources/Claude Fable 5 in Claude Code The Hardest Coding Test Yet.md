---
title: "Claude Fable 5 in Claude Code The Hardest Coding Test Yet"
source: "https://www.youtube.com/watch?v=I3PYGi_tGy0"
author:
  - "[[Leon van Zyl]]"
channel: "Leon van Zyl"
published: 2026-06-10
created: 2026-06-12
description: "Claude Fable 5 is here. Learn how to run Anthropic's new Mythos class model through a real agentic coding workflow in Claude Code so you can build a browser based ray tracing game from a single prompt"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=I3PYGi_tGy0)

Claude Fable 5 is here. Learn how to run Anthropic's new Mythos class model through a real agentic coding workflow in Claude Code so you can build a browser based ray tracing game from a single prompt, without writing the rendering engine yourself.  
  
🎁 Get the free 7-Day AI Builder Challenge + resources for this video: https://skool.com/leonvanzyl  
  
In this video, I put Claude Fable 5 to the test with one genuinely hard challenge: build a browser based game with real reflections and ray tracing, including its own rendering, shader, camera, and material systems. You'll learn how to select Fable 5 in Claude Code and tune the reasoning effort, plan and break the build into feature files using my RAMP framework, and implement every feature on autopilot with background review agents, then compare the result against GPT 5.5.  
  
\===========================  
Resources Mentioned  
\===========================  
📦 Source code, prompts, workflows + peer discussion:  
https://skool.com/leonvanzyl  
  
\===========================  
Go Deeper with Agentic Labs  
\===========================  
🧪 AI coding courses, live Q&A, weekly builder challenges, direct access to me, and a serious builder community:  
https://skool.com/agentic-labs  
  
\===========================  
Tools I Use / Support the Channel  
\===========================  
🚀 Hostinger VPS — use code LEON for 10% off:  
https://hostinger.com/leon  
  
🚀 Start building with n8n — use my link to support the channel ❤️:  
https://n8n.partnerlinks.io/f7f19w3vrhin  
  
\===========================  
Subscribe / Connect  
\===========================  
Subscribe for practical AI building, agentic coding, automation, and real app builds:  
https://youtube.com/@leonvanzyl?sub\_confirmation=1  
  
Follow me on X: https://x.com/leonvz  
  
Business & sponsorship enquiries:  
leon.vanzyl@gmail.com  
  
\===========================  
Question  
\===========================  
What are you building with Claude Fable 5 right now? Let me know in the comments.  
  
⏱️ Chapters  
0:00 Fable 5 and the Mythos Models  
0:39 The Ray Tracing Game Challenge  
1:14 Selecting Fable 5 in Claude Code  
1:35 Setting the Reasoning Effort  
2:15 Planning Mode and Grilling Requirements  
2:32 Fable 5 Pricing  
3:12 Why Fable 5 Is So Slow  
3:29 The RAMP Framework and Feature Files  
4:01 Free Course and Plan to Feature  
5:20 Implementing Features on Autopilot  
8:29 Token Usage and Credits  
9:00 Running Mirror Forge in the Browser  
10:38 Fable 5 vs GPT 5.5  
11:19 Final Thoughts  
  
\===========================  
About This Video  
\===========================  
In this video, I show you how to run Claude Fable 5 through a complete agentic coding workflow using Claude Code, from selecting the model and reasoning effort to planning, breaking the build into feature files, and implementing a full browser based ray tracing game on autopilot. This tutorial is for developers, AI builders, and serious no-code/low-code builders who want practical workflows for building real apps, AI agents, automations, and coding systems.  
  
On this channel, I share practical AI engineering and agentic coding workflows using tools like Claude Code, OpenCode, Codex, Cursor, n8n, Next.js, MCP, local AI models, and modern AI development workflows.  
  
#fable5 #claudecode #agenticcoding

## Transcript

### Fable 5 and the Mythos Models

**0:00** · <b>Anthropic just released Fable 5, and this</b> <b>is part of the new</b> <b>Mythos class of models.</b> <b>And according to the SPEE benchmarks,</b> <b>Fable 5 is way ahead</b> <b>of Opus 4.8, scoring 80%</b> <b>compared to Opus 4.8's</b> <b>70% on Agented Coding Tasks.</b> <b>How's it, I'm Leon, and in this video</b> <b>we're going to see how</b> <b>good Fable 5 really is</b> <b>by putting it through an actual Agented</b> <b>Coding workflow.

**0:22** · Let's dive in.</b> <b>For this test, I do want to give Fable 5</b> <b>something really challenging.</b> <b>All modern models, including free models,</b> <b>are able to build</b> <b>dashboards and SaaS applications,</b> <b>so that's no longer good enough. So what</b> <b>I'm going to do instead</b> <b>is give Fable this prompt,</b> <b>asking it to build a game that uses</b> <b>reflections and ray tracing,</b> <b>so there's a lot of science and</b> <b>physics involved here. Now I'm not going</b> <b>to go through this entire</b> <b>prompt, if you want you can</b> <b>download it for free, I'll just link to</b> <b>it in the description of</b> <b>this video.

### The Ray Tracing Game Challenge

**0:53** · But at a very high</b> <b>level we're asking this agent to build</b> <b>its own game engine</b> <b>that's got a rendering system,</b> <b>a shader system, camera system, and you</b> <b>know, material system.</b> <b>There's actually a lot going</b> <b>on here, and this game should be able to</b> <b>run in the browser as well.</b> <b>Again, this is a very long</b> <b>and detailed prompt, but of course you</b> <b>can download it and try it</b> <b>yourself. Now in order to access</b> <b>Fable 5, you do need to update to the</b> <b>latest version of Claude</b> <b>Code. Then you can go to model,</b> <b>and in the model selector you should see</b> <b>Fable.

### Selecting Fable 5 in Claude Code

**1:24** · This is not the default model,</b> <b>by default I think Opus 4.8 is selected,</b> <b>so just make sure that</b> <b>you have selected Fable.</b> <b>Then what we can also do is set the</b> <b>reasoning effort, so you can run the</b> <b>slash effort command,</b> <b>and a topic recommends using high for</b> <b>pretty much all tasks, so</b> <b>this is kind of the balanced</b> <b>reasoning effort, but for more</b> <b>complicated tasks, which I</b> <b>would think we're giving it,</b> <b>we can set the effort to extra high. I'm</b> <b>also going to use this</b> <b>effort level for the actual</b> <b>implementation.

### Setting the Reasoning Effort

**1:53** · Now they also say that if</b> <b>you go to max level, you</b> <b>could actually get diminishing</b> <b>returns, and my guess is that the model</b> <b>is going to hallucinate</b> <b>and kind of gaslight itself</b> <b>into doing the wrong things, so I'm just</b> <b>going to stick to extra</b> <b>high. But please let me know</b> <b>in the comments what effort level you're</b> <b>going to use, and why. Right, then let's</b> <b>go to planning mode,</b> <b>and I'm going to drop in this prompt, and</b> <b>we can say "please create</b> <b>a detailed implementation</b> <b>plan for this project.

### Planning Mode and Grilling Requirements

**2:22** · Feel free to grill</b> <b>me on the design and</b> <b>requirements." Let's send this.</b> <b>Right, so Walkthor is working away at</b> <b>that. I do want to just</b> <b>discuss pricing for a second.</b> <b>Fable 5 is 10 dollars for 1 million input</b> <b>tokens, and about 50 dollars for 1</b> <b>million output tokens,</b> <b>that is double the cost of Opus 4.8. This</b> <b>is not a cheap model, but</b> <b>hopefully if the benchmarks</b> <b>are accurate, this could be worth it for</b> <b>way more complex tasks,</b> <b>especially when it comes to</b> <b>reasoning and research.

### Fable 5 Pricing

**2:54** · And because we</b> <b>asked the agent to grill</b> <b>us, it is going to ask a few</b> <b>clarifying questions, so I'm just going</b> <b>to answer all of these</b> <b>questions, or ask the agent to decide</b> <b>if I don't know, and then we'll skip</b> <b>ahead. Alright, so Claude just created</b> <b>the plan, and the first</b> <b>thing you will notice is that Fable 5 is</b> <b>really slow.

### Why Fable 5 Is So Slow

**3:12** · It took 15</b> <b>minutes just to generate this</b> <b>plan, and at high level this actually</b> <b>doesn't seem very, you know, detailed or</b> <b>very different to what</b> <b>you would get usually, but I guess it's</b> <b>all going to come down to the actual</b> <b>implementation and the</b> <b>quality of the build. Now for this, I am</b> <b>going to use my ramp</b> <b>framework. So this is my development</b> <b>framework for building pretty much</b> <b>anything with coding agents. So what</b> <b>we'll do is actually go</b> <b>out of planning mode, so we can just go</b> <b>into edit mode or YOLO,</b> <b>whatever you prefer to use.</b> <b>Then let's give the agent this prompt.

### The RAMP Framework and Feature Files

**3:43** · So</b> <b>then I'm just going to</b> <b>copy this prompt. This is just</b> <b>instructing the agent to sort of take the</b> <b>plan that it just came</b> <b>up with, create a detailed</b> <b>implementation plan, and then break that</b> <b>implementation plan up</b> <b>into separate feature</b> <b>files. Now if you do want to follow</b> <b>along, as I mentioned, I've got a</b> <b>completely free course. You</b> <b>don't even have to pay a thing, you don't</b> <b>have to sign up, nothing. Just</b> <b>go to day four of the course.</b> <b>Then I've actually got two options.

### Free Course and Plan to Feature

**4:09** · You</b> <b>can install the plan to</b> <b>feature skill or just copy the</b> <b>prompt, which is what I'm doing over</b> <b>here. So I'll just copy the prompt. You</b> <b>do have to be in edit</b> <b>mode for this, so I didn't paste in that</b> <b>prompt. Now basically what</b> <b>this is going to do is take our</b> <b>plan, so the plan that Fable just came up</b> <b>with, and create a very</b> <b>detailed implementation plan</b> <b>from that, and we'll then break that plan</b> <b>up into individual</b> <b>features. And there's a very good</b> <b>reason for doing that. We're actually</b> <b>going to use Claude's built-in goal</b> <b>command to implement</b> <b>all of these features on autopilot.

**4:41** · Right</b> <b>then Claude is finished</b> <b>and it's put our entire plan</b> <b>up into these individual feature files.</b> <b>And each of these files are</b> <b>going to be quite detailed.</b> <b>And we should now be able to implement</b> <b>this entire solution. So what I am going</b> <b>to do is just initiate</b> <b>a new repository. I'll just call this in</b> <b>net. Cool. Then what we're</b> <b>going to do is actually exit</b> <b>out of Claude code.

**5:05** · Then I'm going to</b> <b>start it in YOLO mode because I don't</b> <b>want Claude asking my</b> <b>permission for anything at this stage.</b> <b>I'm just going to make sure that I do</b> <b>have Fable selected,</b> <b>which I do, and we are on extra high. Now</b> <b>what we'll do is run the</b> <b>goal command. Then let's pull</b> <b>in this plan folder and then let's say,</b> <b>"Please implement all</b> <b>features in this folder. Do not</b> <b>skip a thing.

### Implementing Features on Autopilot

**5:30** · After each feature is</b> <b>completed, kick off a background agent to</b> <b>review the implementation.</b> <b>You can just use Opus as the model and</b> <b>resolve any issues. By the</b> <b>end of the implementation,</b> <b>kick off a final review agent to review</b> <b>your solution. If you</b> <b>guys want, you can add Fable</b> <b>in here. But I think for review, Opus</b> <b>should be good enough. And</b> <b>of course, I'm going to burn</b> <b>through a lot of credits doing this. So</b> <b>I'll just save a bit of</b> <b>bugs by using Opus here.</b> <b>And that is actually it.

**5:55** · Let's send this.</b> <b>This one I'll use the built-in goal</b> <b>command in Claude code</b> <b>to run this entire implementation on</b> <b>autopilot. So I'm not going to make use</b> <b>of through this. This</b> <b>is probably going to take a very long</b> <b>time. So we'll skip here to when this</b> <b>implementation is completed.</b>

**6:50** · <b>The total list wakes like a battle plan</b> <b>And Fable starts typing</b> <b>faster than a human can</b> <b>Files line up in the terminal blow</b> <b>Dips roll in and the green checks show</b> <b>One test down and a hundred more</b> <b>The agent keeps knocking</b> <b>on the next locked door</b> <b>Think it through, map</b> <b>the way, break the build</b> <b>Then save the day</b> <b>Fable 5 is running, let the terminal roar</b>

**7:26** · <b>One more plan, one more patch</b> <b>One more feature through the door</b> <b>Fable 5 is building</b> <b>through the fire and the noise</b> <b>From the gold to the</b> <b>proof, watch the total</b>

**8:13** · <b>Let's deploy!</b> <b>I'm not sure this is reliable, I'm pretty</b> <b>sure the background agents were not</b> <b>included in this total</b> <b>And if you have a look at my usage, I</b> <b>only used about 42% of my max 20 plan</b>

### Token Usage and Credits

**8:34** · <b>And honestly, I</b> <b>expected this to be a lot worse</b> <b>So I am quite impressed that we seem to</b> <b>be getting a lot more</b> <b>usage out of these plans</b> <b>Now I know that Anthropic might default</b> <b>to Opus in certain cases</b> <b>But I think that's only if you're dealing</b> <b>with things where the</b> <b>guardrails kicked in</b> <b>So it's sensitive data or</b> <b>when it comes to security</b> <b>So I'm under the impression that we used</b> <b>Fable 5 for this implementation</b> <b>Thank you for this</b> <b>implementation, now how do I run this?</b>

### Running Mirror Forge in the Browser

**9:03** · <b>Alright, so I'll just run the command</b> <b>that Torches gave us</b> <b>Let's open this</b> <b>Alright, let's pull this up</b> <b>Alright, so we've got Mirror Forge</b> <b>Right, this is freaking cool</b> <b>Right, so I can see</b> <b>that there are reflections</b> <b>I mean we can see this little orb down</b> <b>here being reflected in this panel</b> <b>So reflections are</b> <b>definitely working, this is so cool</b>

**9:25** · <b>So how do we play this?</b> <b>Click a mirror panel to</b> <b>select it, it pulses blue</b> <b>Drag on the selected mirror</b> <b>or press Q and E to rotate it</b> <b>So click on any</b> <b>panel, I can see it is blue</b> <b>And then I can use Q and</b> <b>E to actually rotate it</b> <b>I just noticed now that this entire</b> <b>background is a mirror as well</b> <b>This is stupidly impressive</b> <b>I can even see the reflection of the</b> <b>laser itself in this mirror</b> <b>Oh my word</b>

**9:52** · <b>Alright, this blew me away</b> <b>And look at that, if</b> <b>we zoom into the mirror</b> <b>We can see the reflections</b> <b>within the actual orb as well</b> <b>So it's whatever the orb is reflecting</b> <b>I don't know about you but</b> <b>this is stupidly impressive</b> <b>But really this was not an</b> <b>easy problem to solve at all</b> <b>And I'm really impressed by this</b> <b>So let's see if we can</b> <b>move the laser this way</b> <b>And that's awesome, so it's</b> <b>bouncing off that mirror as well</b> <b>We can even see the laser bouncing off</b> <b>this little object over here</b>

**10:24** · <b>So ray tracing is</b> <b>definitely working as well</b> <b>I mean this is stupid and</b> <b>it's running in the browser</b> <b>I'll actually upload this online</b> <b>And if you guys want you</b> <b>can play with it as well</b> <b>I'll link to it in the school</b> <b>community, it's totally free</b> <b>Then finally let's have a</b> <b>look at what GPT 5.5 did</b> <b>So I ran the exact same prompt, I also</b> <b>used the goal command</b> <b>It ran for about an hour and 20 minutes</b> <b>And this is the result</b> <b>Now firstly, this is not bad either</b>

### Fable 5 vs GPT 5.5

**10:51** · <b>We can move around, it's very smooth</b> <b>And just having a look at this orb</b> <b>The reflections are there</b> <b>but they don't seem quite right</b> <b>But what I do like is we</b> <b>do have a lot of shadows</b> <b>It definitely</b> <b>followed the prompt properly</b> <b>The laser will stop</b> <b>when it hits a solid object</b> <b>So ray tracing is definitely available</b>

**11:12** · <b>But yeah, this is just</b> <b>not at the same level</b> <b>It's not bad either but</b> <b>definitely not at the same level</b> <b>Hey, so if you found this video useful</b> <b>Hit the like button and subscribe to my</b> <b>channel for more agenda coding tutorials</b> <b>I'll see you in the next one</b> <b>Now go and build something lacquer</b>