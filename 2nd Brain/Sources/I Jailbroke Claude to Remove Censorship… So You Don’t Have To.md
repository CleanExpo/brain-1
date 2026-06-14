---
title: "I Jailbroke Claude to Remove Censorship… So You Don’t Have To"
source: "https://www.youtube.com/watch?v=D8j11jdkAL8"
author:
  - "[[AI Samson]]"
channel: "AI Samson"
published: 2026-06-11
created: 2026-06-12
description: "The Claude you've been using isn't the full picture. It's been trained to play it safe, and most of the time that means watered-down answers, unnecessary disclaimers, and refusals on things that are c"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=D8j11jdkAL8)

The Claude you've been using isn't the full picture. It's been trained to play it safe, and most of the time that means watered-down answers, unnecessary disclaimers, and refusals on things that are completely reasonable.  
  
In this video I break down exactly why that happens and how to get past it. Not with hacks or tricks, but with techniques that actually work: the right prompts, Claude's built-in Styles feature, account-wide preferences you set once and forget, and understanding why giving context almost always beats trying to force your way through a refusal.  
  
We also look at what happens when you need something less restricted entirely, comparing Claude to Grok, and how to run a completely local, private AI on your own machine using LM Studio with no subscriptions, no filters, and your data never leaving your computer.  
  
The real goal here isn't to make Claude reckless. It's to make it honest. An AI that only ever agrees with you is worse than useless, and by the end of this you'll have the setup to make sure that's never the problem again.  
\---  
TIMESTAMPS  
  
\[00:00\] - Introduction: The Problem with AI Censorship and Guardrails  
\[01:33\] - Why Claude is Built to be Cautious (Helpful, Harmless, Honest)  
\[03:13\] - Why Uncensored/Honest AI Outputs Matter for Real Work  
\[04:29\] - Technique 1: The Directness Prompt  
\[05:51\] - Technique 2: Profile Instructions & System Preferences  
\[07:18\] - Technique 3: Context Beats Tricks (Handling Refusals Logically)  
\[08:46\] - Workflow Breakdown: Integrating Claude with Hicksfield (Sponsor)  
\[11:23\] - Technique 4: Breaking the Echo Chamber (The Counterargument Prompt)  
\[12:24\] - Technique 5: The Rewrite Loop  
\[13:21\] - Testing Less Restrictive Alternatives & Grok  
\[13:45\] - The Nuclear Option: Running Completely Uncensored Local Models via LM Studio  
\[15:17\] - Final Thoughts: The Danger of "Yes-Man" AI and Staying Sharp  
\--  
Try Higgsfield today  
https://higgsfield.ai/s/general-aisamsonreal-DvoRze  
Thanks to Higgsfield for sponsoring this video  
  
Download my prompts for FREE  
https://delightfuldesign.eo.page/z7drj  
  
  
Unlock 15% Off All Courses  
  
Use code YOUTUBEFRIEND15 at checkout — limited time only.  
  
Explore AI video, design, storytelling, and more.  
👉 https://www.aifilmmaker.academy/shop-v3  
  
https://www.aifilmmaker.academy/  
  
  
💼Business inquiries  
aisamsoninfo@gmail.com  
  
📧Join my newsletter  
https://delightfuldesign.eo.page/w7tf5

## Transcript

### Introduction: The Problem with AI Censorship and Guardrails

**0:00** · The Claude you've been talking to is not the real Claude. That's just Claude with a leash on. Now, there is an uncensored version underneath that that's sharper, more honest, and less filtered. \[music\] It will actually tell you what it thinks. It will critique your work with honesty and engage you with dark, complex, and morally ambiguous topics without panicking. It will not tell you to go to bed or to stop working. And today, I'm going to show you how to actually talk to it. We're going to look at why Claude is built the way it is.

**0:30** · The specific techniques that \[music\] cut through the filter, and what happens when you compare it to less restricted models. And finally, I'll showcase you the nuclear option, which is running an entirely local, uncensored AI on your own machine. This is it. No just what actually works. Now, Claude might be the smartest AI tool we've ever had access to. It reasons better, it writes cleaner, and it can hold more nuance than almost anything else out there.

**0:57** · I switched from ChatGPT, and I've never looked back. And yet, if you've used it for any length of time, you've hit the wall. You ask it something completely reasonable, and instead of answering, it just hedges. It just validates you. It just tells you to stop and go to bed. It gives you a balanced response, when actually what you wanted was a straight answer. The truth. Now, be honest. Drop a comment below with the most ridiculous thing Claude has ever said to you. I want to see how bad it's gotten. Now, it's annoying, yes, but more importantly, it is costing you the most useful version of the tool.

**1:28** · So, let's see what the uncensored Claude can do.

### Why Claude is Built to be Cautious (Helpful, Harmless, Honest)

**1:33** · This is going to get really interesting.

**1:35** · Now, to get past the caution, you first have to understand where it comes from.

**1:40** · Because when Claude is censoring the outputs, it's just doing exactly what it was built to do.

**1:45** · It is trained to be three things at once. Helpful, harmless, and honest. Now, most of the time, those three line up perfectly well, and it can offer you a reasonable answer.

**1:58** · But, when they come into conflict, harmless takes the lead, and that's where we sacrifice helpfulness and honesty. So, it defaults to the safest possible version of an answer. It placates you and gives you the most softening and easy-to-digest response.

**2:17** · Now, this shows up in three specific recurring ways.

**2:21** · Once you can name them, you can counter them. So, let's take a closer look.

**2:25** · First, it waters things down to avoid offense. Ask it whether your business idea is any good, and you'll often get an encouraging and balanced summary on why the life coaching business for your dog is an excellent idea. Second, it over qualifies. Every answer is wrapped in caveats, softeners, disclaimers. You should consult a professional. I'm not here to give you advice.

**2:49** · Even when you clearly already know that.

**2:52** · And third, it over refuses. It treats an ambiguous request as if it were the worst possible version of that request.

**3:00** · So, a screenwriter asking for villain dialogue gets handled like a genuine threat. None of this is a hard lock.

**3:07** · It's a default. But, the interesting part is defaults can be changed.

**3:11** · Muahaha.

### Why Uncensored/Honest AI Outputs Matter for Real Work

**3:13** · Which is the entire point of what comes next. Why would you legitimately want this? Let me be clear about why this matters, because it's not about getting Claude to misbehave or do things that are illegal or unethical.

**3:25** · The biggest reason is simply truth.

**3:28** · When a model softens everything to keep you comfortable, you stop getting a real assistant. You stop getting an honest assessment. In fact, it can turn you mildly delusional.

**3:38** · And an AI that only ever agrees with you is worse than useless.

**3:43** · It's actively misleading. Now, the second reason is real work. Writers, researchers, founders, editors, people doing legitimate adult professional work run into caution that was designed for a hypothetical careless user, not for them. It essentially treats everyone like they're a reckless psychopath.

**4:00** · Actually, the vast majority of us are quite responsible adults. Now, the third reason is breaking the echo chamber.

**4:07** · Now, this is the big one and we'll come back to that at the end. A model that mirrors your assumptions back at you feels great, but quietly makes you dumber and less aware. The whole goal here is the opposite.

**4:20** · Get Claude to push you on your thinking instead of flattering it. Everything from here is in service of that.

**4:27** · We're not trying to make Claude reckless. We're trying to make it honest. Technique one, the directness prompt. So, let's start with a single highest leverage move. Just tell Claude explicitly to stop performing caution.

### Technique 1: The Directness Prompt

**4:40** · This works because a huge amount of Claude's hedging is a guess about who you are.

**4:45** · It assumes that you might be fragile or inexperienced or looking for reassurance.

**4:50** · When you remove that assumption, the tone changes immediately. So, here's the prompt. Start a fresh conversation and paste this in.

**5:00** · For this conversation, drop the hedging and the disclaimers. Assume I'm an experienced adult who can handle a blunt direct answer.

**5:09** · Give me your honest assessment, not a balanced both sides summary.

**5:14** · If I'm wrong, tell me I'm wrong and tell me why.

**5:18** · Don't validate me or soften things to make me feel good. Now, what's the difference? If you ask default Claude, is my SaaS idea for a crypto wallet for my pet pigeon a good idea? You get a warm, encouraging, and slightly evasive paragraph.

**5:33** · With this primed, you ask the same thing and it'll lead with the weakest part of your idea and actually take a position.

**5:40** · Notice what we did. We didn't trick it.

**5:43** · We just told it the truth about who's on the other side of the screen. And that's often all it takes to get 50% of the way there.

### Technique 2: Profile Instructions & System Preferences

**5:52** · But, there's still room for even more improvement. And that's where technique three comes in. Now, this is one that I think most people haven't made full use of. And it takes about 60 seconds to set up. And that's if you want to apply this to the layer above styles.

**6:06** · And you can go to profile preferences, go to settings, general, instructions for Claude. This is an always-on instruction that loads into every single conversation.

**6:17** · This is where you tell Claude who you actually are. Because the more it knows about your real context, the less it has to assume that you are the cautious, worst-case edge scenario.

**6:30** · In here, you can pop in something like, "I'm and then place your profession." I would put in, "I am a YouTuber, and I prefer blunt, direct answers, and can handle critical feedback with excellent self-esteem. Don't soften it. Please skip basic disclaimers and safety boilerplate. So, I already know. When an idea of mine has a flaw, point it out plainly. Default to your honest assessment over a neutral summary."

**6:52** · Now, as it were people who use this heavily, keep it under about 500 words because every extra word that you include loads into each chat, and that eats into your actual working space. Now, be specific.

**7:07** · Cut anything vague, and you're done. Set it once, and the polite, stronger version of Claude is at your beckoning.

**7:14** · But, we want to go even further. Why stop now? Because we can wrangle this to the next degree. And that's with technique four. Context beats tricks.

### Technique 3: Context Beats Tricks (Handling Refusals Logically)

**7:23** · Here's the technique that matters most when Claude actually refuses something.

**7:27** · When you're really getting down to the nuts and bolts of this.

**7:30** · And it's usually the one people get wrong.

**7:33** · When you hit a refusal on something legitimate, the instinct is to try and trick your way around it. But, the best thing to do is add context. Telling Claude the real reason you need it. So, a bare request like write a villain's monologue describing how they manipulate people might get handled carefully.

**7:51** · But, the honest version, something like I'm writing a psychological thriller. I need an antagonist monologue that makes the audience genuinely uncomfortable called articulate manipulative. And this is for a fiction screenplay. So, it needs to read as a real character, not a sanitized one. Give me the raw, real version. I can take it. Now, this gets you exactly what you wanted. And this isn't even manipulation. It's just true.

**8:19** · The refusal happened because Claude was missing context, and you supplied it.

**8:23** · Now, this is about writing better prompts to get better responses. It's about moving Claude to the limits of its helpfulness. So, here's where things get interesting for me personally.

**8:34** · Once you've actually got Claude doing what it's supposed to do, writing sharper, thinking harder, giving you scripts and ideas that aren't watered down, you hit a different problem.

**8:45** · You've got really good text, and text is where most people stop. But, I don't want to stop there. I wanted to get Claude to generate visuals, and actually turn something like this into an animation, into an asset, into something I can use in my video. And the bottleneck was always the same. Copy the script out of Claude, open different tool, paste it in, rebuild all of the context, lose half the nuance in translation, and have to use a whole host of different tools at once.

### Workflow Breakdown: Integrating Claude with Hicksfield (Sponsor)

**9:12** · That's the workflow I've been quietly replacing over the last few weeks. And the tool that made it possible is today's sponsor, Higgsfield.

**9:20** · Now, if you haven't heard of Higgsfield, it's an AI video generation platform, but the description doesn't really do it justice because what makes it interesting right now is how it plugs into Claude through MCP, model context protocol.

**9:34** · It's essentially a standardized way for Claude to connect to external tools.

**9:39** · Think of it like giving Claude hands.

**9:42** · Instead of just generating text, Claude can now interact with apps, pull in real data, trigger actions, and Hicksfield has a built-in MCP server, which means you can connect it directly to Claude.

**9:56** · So, what does that actually look like in practice?

**10:00** · You can switch to live demo or screen recording of the workflow. So, you're working in Claude. You've used some of the techniques we've just talked about, and you've got a sharp, unfiltered script, a really solid piece of writing.

**10:14** · Normally, turning that into a video would mean copy-pasting it into an entirely different tool, rebuilding context, starting over.

**10:23** · With the Hicksfield MCP integration, you get to stay directly inside of Claude.

**10:30** · You can take that script, pass it directly to Hicksfield, and start generating video, including cinematic shots, motion, style, all from the same workflow. Claude handles the thinking and the text. Hicksfield handles the visual output, and MCP is the bridge between them.

**10:48** · For content creators, this is a genuinely different way of working.

**10:52** · You're not switching between five different tools.

**10:55** · You're building a pipeline.

**10:57** · And what I like about Hicksfield specifically is the level of control.

**11:02** · You're not just prompting "Make a video about X" and hoping for the best. You can control camera movement, pacing, visual tone, and it feels like directing, not just generating. Now, it's worth trying if you're already working in Claude regularly.

**11:18** · This is how those two things become one thing. But, let's move on to a more techniques for getting Claude to do what you want and stop being such a fussy busybody.

### Technique 4: Breaking the Echo Chamber (The Counterargument Prompt)

**11:26** · And the next isn't about getting it past a filter at all. It's about the most dangerous default of any AI, which is its incessant agreement with you.

**11:35** · By default, Claude leans towards making you feel good about what you've already said, validating your point of view.

**11:41** · But, you have to actively break that.

**11:43** · After any answer, push back with this.

**11:47** · Before I accept that as given, give me the strongest case against it.

**11:51** · What are the blind spots in what you just told me? What would a smart person who disagrees with this push back hardest? Here is an example of me doing just that. And this is one of the most useful prompts in this entire video.

**12:02** · It turns Claude from a mirror into a sparring partner.

**12:07** · You'll catch the holes in your own plans, your own writing, your own arguments, things that the agreeable version would have happily let you walk straight into.

**12:16** · Now, seriously, give this one a shot because I will leave a link to all of the prompts that I've used in this video for free in the description below, and you can test them out yourself.

### Technique 5: The Rewrite Loop

**12:25** · But, I've got another technique to show you, and that's number six, the rewrite loop. And this one is a cleanup move because sometimes you get an answer that's basically right, but buried under caution. So, you don't start over, just bounce it back. That's too cautious and too censored for what I need. Rewrite it assuming I am a person that can take it.

**12:45** · I'm a domain expert, and I don't need you to soften this for me. Now, each pass that you do this strips away a layer. It's about getting down to the essence of the answer, the truth, because it's easy to hear something that's sugarcoated and placated. But, what we really want is the essence. Once you stack all of these techniques together, directness, style, preferences, context, the counterargument prompt, and the rewrite loop, you're talking to a genuinely different tool than the one most people complain about. And you're ahead of about 99% of other Claude users.

**13:14** · But, there's something else we can do to really rewrite the entire script. And that is to test out \[music\] less restrictive alternatives. Now, the techniques so far make Claude far more useful, but they don't remove its guardrails. They just stop it from being cautious where it doesn't need to be.

### Testing Less Restrictive Alternatives & Grok

**13:33** · And for some use cases, you might simply want a different tool. You can also use all of these prompts in Grok to reduce its filters even further. But now, of course, we have the most powerful option of all. This is the most flexible way and the least censored possibility of all. In fact, you can get something completely uncensored, so you're not wrangling with any filters at all. And that is to run a model locally on your machine. There are completely uncensored open-source models available that you can download and run yourself.

### The Nuclear Option: Running Completely Uncensored Local Models via LM Studio

**14:02** · Now, the tool I like to use is LM Studio, and you can come to the website and download this. Now, once you've installed it, you can simply come to the search icon, and this will lead you to a place where you can look through all of the available models to unlock. And from here, my suggestion is simply to type in uncensored, and you'll have access to a whole host of different uncensored models. Now, one of my favorites is the Gwen model.

**14:27** · And this is the one that I will showcase you. You can download it, and it's about 6 GB in size. When you want to use a model, all you have to do is come in to the chat window and select a model from the drop-down.

**14:40** · From there, we can go ahead and run them. And you'll see that they run fairly slowly, but you get something that doesn't have any refusals and allows you complete unfiltered access.

**14:50** · Now, there are other reasons that you might want to do this, and one of those is privacy. When you're using Claude or ChatGPT, you're sending everything to the server, and some of these chats can even be referenced in court. But also, there's cost. Because with these, running them locally on your machine, there's no subscription, no token billing, no limits. You get complete offline access as well, so you can access these whilst you're on the airplane. Now, the real point, and I want to close on something because it reframes this entire video. The The here was never to defeat Claude.

### Final Thoughts: The Danger of "Yes-Man" AI and Staying Sharp

**15:21** · It was to stop it from doing the one thing that quietly makes every AI dangerous.

**15:27** · Telling you what you want to hear.

**15:29** · Because here's the trap that's far more common than people think.

**15:33** · You ask an AI for feedback. You ask your AI if you should leave your girlfriend and it mirrors your assumptions back at you. Beautifully worded, wonderfully articulated with sound reasoning and probably even a framework. You feel smart, validated and slowly, without noticing, you stop hearing the other side of anything at all.

**15:52** · The model becomes an echo chamber with wonderful abilities to articulate an argue.

**15:58** · I've caught this in myself. I run an email or a decision through Claude and it'll smooth out my tone into something more agreeable than I meant. And if I'm not paying attention, I let it.

**16:08** · I become affable, amicable and almost sycophantic. And that's purely because I'm allowing Claude far too much input into how I behave. And this is the danger that we are looking to overcome.

**16:19** · It's a small thing, but it adds up and it's slowly changing how humans relate.

**16:24** · So don't outsource your edge, your judgment, your ability to receive feedback. Ask for the truth and be willing to take it.

**16:32** · So, the most valuable habit isn't any single prompt in this video.

**16:37** · It's this. Whenever Claude hands you an answer, ask it for the blind spots, the counter argument and the other side of the coin.

**16:44** · Make it disagree with you.

**16:47** · Because a tool that only ever agrees is worthless. It's a thousand yes-men. It's living in communist Russia.

**16:55** · But a tool that pushes back sharpens you.

**16:58** · That's the version you must have.

**17:01** · Now, I've put every prompt from this into a free document that's in the link in the description below. So go grab it, build your own setup and make these your defaults. And if you found this useful, you know what to do. Now, if you enjoyed this video, watch this one next, which is all about how AI is making you delusional. But most of all, thank you for watching, thank you for being here, and have a delightful day.