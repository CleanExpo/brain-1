---
title: "How Anthropic Engineers ACTUALLY Prompt Claude Code"
source: "https://www.youtube.com/watch?v=hMgB1bjkI7o"
author:
  - "[[Ray Amjad]]"
published: 2026-07-05
created: 2026-07-05
description: "🚀 30% OFF for 4th of July ✨ https://www.agentengineer.pro/?utm_source=youtube&utm_campaign=hMgB1bjkI7oStay ahead with my newsletter 👉 https://www.agentengineer.pro/newsletter?utm_source=youtube&ut"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=hMgB1bjkI7o)

🚀 30% OFF for 4th of July ✨ https://www.agentengineer.pro/?utm\_source=youtube&utm\_campaign=hMgB1bjkI7o  
  
Stay ahead with my newsletter 👉 https://www.agentengineer.pro/newsletter?utm\_source=youtube&utm\_campaign=hMgB1bjkI7o  
  
To avoid bias, I've never accepted sponsor; my videos are made possible by my own products...  
  
—— MY CLASSES ——  
  
🚀 Become a top 1% agentic coder: https://www.agentengineer.pro/?utm\_source=youtube&utm\_campaign=hMgB1bjkI7o  
  
—— MY APPS ——  
  
💬 AgentStack, build AI agents for customer support: https://www.agentstack.build/?utm\_source=youtube&utm\_campaign=hMgB1bjkI7o  
  
🎙️ HyperWhisper, write 5x faster with your voice on MacOS & Windows: https://www.hyperwhisper.com/?utm\_source=youtube&utm\_campaign=hMgB1bjkI7o  
\- 100% FREE & OPEN SOURCE  
  
📲 Tensor AI, never miss the AI News:  
\- on iOS: https://apps.apple.com/us/app/ai-news-tensor-ai/id6746403746  
\- on Android: https://play.google.com/store/apps/details?id=app.tensorai.tensorai  
\- 100% FREE  
  
📹 VidTempla, let AI agents manage your YouTube channel: http://vidtempla.com/?utm\_source=youtube&utm\_campaign=hMgB1bjkI7o  
\- OPEN SOURCE  
  
—————  
  
CONNECT WITH ME  
🐦 X: https://x.com/@theramjad  
👥 LinkedIn: https://www.linkedin.com/in/rayamjad/  
📸 Instagram: https://www.instagram.com/theramjad/  
🌍 My website/blog: https://www.rayamjad.com/  
  
—————  
  
00:00 - Intro  
00:28 - Four Futures  
01:52 - Transcript Vault  
02:51 - The Class  
03:35 - Spec Frameworks  
04:47 - Map vs Territory  
05:32 - Raw Fable 5  
06:24 - Verification Environments  
09:11 - Loopy AI Class  
09:44 - Code Review Loop  
12:23 - Loopify Everything  
14:34 - Codex Chronicle  
15:40 - Junior vs Senior  
17:23 - Seed Thinking  
20:21 - Outro

## Transcript

### Intro

**0:00** · Okay, so about 3 weeks ago I went to a Code with Claude event in Tokyo the day after Fable 5 was released, and there were a whole bunch of Anthropic employees at the event. I think like over 20 or something, and I got a chance to speak to many of their engineers about Claude Code, their workflows, skills, loops, and a bunch more stuff. And I'll be sharing many of my learnings inside of this video. But before getting started, I want to quickly show you this cute Claude plushie that I got at the event. It's like a Claude scientist chemist kind of like plushie, uh, so I'm pretty happy about that.

**0:26** · But anyways, uh, my expectation when going to the event, I had this like idea in my mind of like, oh man, I'm gonna find like the perfect workflow or strategy and then like be a 10x power user or something. And I felt like they were like hiding the strategy internally behind the scenes or something like that. And everyone was using the perfect workflow. And I guess in hindsight, that was a naive assumption because one of the first things that Anthropic employees said to me at the event was that everyone at Anthropic is living in the future, but in like 4 different futures. And one of them may be directionally correct. And no one is really acting like they have it all figured out. Everyone is trying something a bit different.

### Four Futures

**1:01** · So you have people at Anthropic who are using like crazy multi-agent stacks or whatever. Some people are just doing their work in Claude CoWork. Some are doing like pretty vanilla terminal stuff.

**1:10** · Basically everyone is kind of running their own experiment and no one is acting like they have the perfect workflow or solution, which likely means that whatever you are doing right now, there's probably an Anthropic employee doing something very similar to it. Now of course there are some best practices that many people follow, such as having their reviewer agent being different from their builder agent to not be biased. But generally everyone is doing something a little bit different. So this was a time when Boris was saying he was making loops and orchestrating all these loops. And I asked a Nova and Anthropic employee at the events like, "Oh, have you set up loops yourself? What kind of loops do you have?" And she was like, "No, not really. Like, I don't know what Boris is talking about, but I want to ask him as well."

**1:44** · And even though everyone there is working in the future, especially because they're experimenting and getting models as soon as they finish training, every session that people do is still flowing back into a central system whereby analysis can be done over those sessions where they can watch together and kind of figure out what works. So this is what I was told of. And also sometimes in Slack, someone may have an idea and then quickly send a message being like, hey guys, can you run this prompt for us? People would run the prompt and then give the result back. So there's a lot of experimentation happening internally.

### Transcript Vault

**2:14** · And I think having a central vault for everyone's transcripts generally seems to be a good idea. We've seen many other companies doing this as well internally.

**2:24** · They're collecting everyone's transcripts with Claude Code. And for your personal Claude Code, I'd recommend editing your settings.json by going to VS Code or whatever. And then adding a line kind of like this at the very top for cleanup period days and set it to like a really big number because by default it's 30 days, which means your local session transcripts will be deleted automatically from your disk after 30 days. And ideally you don't want that because you want to spot patterns over a longer time horizon time period. So this video is sponsored by myself and my agentic coding classes. After popular demand, there is a 4th of July sale on right now, which means that you will save 30% on the lifetime plan.

### The Class

**2:59** · And also for the first time ever, you will save money on the team and enterprise plans as well. It is the most comprehensive class that you will find online about agentic coding, covering Claude Code, Codex, loop engineering, prompt engineering, context engineering, and a lot of techniques to get even better output out of these agents. And what's actually funny is I mentioned two of the techniques that I teach in the class. To one of the Anthropic engineers who works on the Claude desktop app, I think it was. And he was like, "Oh wow, that, like, I had never actually considered that before."

**3:27** · So I know it's good when Anthropic engineers themselves are like impressed with some of the things that are being taught. Now you have probably heard of spec-driven development frameworks like OpenSpec, SpecKit, or BMAD. And I think there's like a new one almost every month now. And I never really made videos about them because they felt limiting in some kind of weird way. And reassuringly, none of the Anthropic employees that I spoke to at the event used any kind of framework like this. Often it was just a case of, They describe the feature they want, specify a few constraints, have the model interview them with a bunch of questions, and then maybe make a design mockup.

### Spec Frameworks

**3:59** · They pick the one they like, and then it goes back into the plan mode, and then the plan is implemented. And then there's like a code review at the very end to catch anything that may have been missed. And just to be clear, I think it's kind of an axis like this. So some people have every single safeguard, edge case, exception inside of their spec. And at that point they basically just have code written in English instead. And for me, the ideal spec, quote unquote, or a plan would basically be, hey, we just describe the goal that we want, what we want our users to be able to do. We then define any constraints that we want to have in mind, such as like rate limiting or something.

**4:33** · And then the model will figure out the rest. And over the last few days since Fable 5 has returned, I found this to be especially true with Fable 5. And that is because as a Nova Anthropic engineer said to me, the map is not the territory. So if you have a really overly strict spec kind of like this, there may be points when the code coding agent is editing the codebase where it has to deviate from the spec. And if it's forced down whatever spec that you chose at the beginning, it'll lead to worse results than trusting the agent's judgment to adapt as it encounters any obstacles or difficulties.

### Map vs Territory

**5:07** · And I think this is kind of related to a bit of a lesson whereby as we are noticing the models getting better, many of the constraints and structures that we have specified around the models are now actually limiting the models from reaching their full potential. And it would just be easier if we gave a pretty simple prompt, some things that we absolutely don't want the model to do, and then have it figure out the rest. And over the last few days, I noticed this especially with Fable 5. So for some of my projects, I deleted my Claude MD files and also my memory files and also my skills. And I just had the raw experience of using the model.

### Raw Fable 5

**5:37** · And I just described, hey, can you add this? It asked me a bunch of questions and then implemented it like 95% of the way there every time. So I think it's worth considering, do you still need to be doing the same thing you were doing 3, 6 months ago? And I think the only way to really appreciate this is to try it and experience it yourself. So I would recommend like applying the same task using your current workflow and that could be like having a PRD, spec, issues, whatever.

**6:03** · And then doing the same thing again, but deleting all your skills or like moving them to a different folder and then just describing simply what you want to Fable 5 and then seeing what it does instead. But you may want to still go through the usual flow of having a plan mode, having execute, and then finally doing some verification at the end. Now something else I realized that is way more important is taking the time to set up good automatic verification environments.

### Verification Environments

**6:29** · So for example, for the Claude desktop application, whenever a change happens, then it's automatically verified on a cloud container running the desktop application. So Claude is automatically verifying that change with some kind of computer use. So that means whenever you have some kind of change happen in your code, you want to consider where is a user actually meeting this change? Are they meeting it via a browser? In which case you may want to use Cloud and Chrome or Playwright to actually verify that change has been implemented and is working successfully.

**7:00** · If you made a change to some kind of API surface, in that case you want an agent to make a request to the API endpoint and verify everything works as intended. Or if it's some kind of terminal surface, then you may want to use an agent to drive a terminal. So I imagine that the Claude Code terminal version of the application is actually verified with Claude running its own terminal in some kind of computer use thing. So after thinking about that, I was like, okay, I gotta put in more effort to make my own automatic verification environments.

**7:26** · So what I did, at least my application AgentStack, is every time there is a brand new PR that makes a change, then Claude automatically considers where is a user meeting the change. And then for each of those, it automatically verifies using some kind of browser use, whilst doing a recording to be like, hey, here is a user meeting the change and here is a change actually working.

**7:53** · So you can see over here, it changes the like header color, it scrolls down, it's as expected, changes this as well. And then it shows properly inside of the UI. So this is all verification that it's doing automatically on the cloud. And then it sends me a GIF on the appropriate Slack channel. Now it totally depends on your stack, but I would recommend investing the time to make these verification environments because they will pay dividends over the long term. And if you're doing any kind of browser verification, then you may want to simply install Playwright onto some kind of remote server and then have Claude connect to that remote server automatically. Or use something like the browser-based MCP. I know a bunch of companies use that.

**8:25** · And I think there's also like BrowserUse as well, which is another company. And you can just use that to verify your own sites. Ideally, I would recommend one that kind of allows for some kind of recording functionality and you can have those recordings automatically delivered to you on Slack, for example. So from what I gathered, the workflow that they mostly seem to follow is describing what change needs to be made that may require some interviewing or prototyping, then specifying any constraints that

**8:55** · may need to be considered, having that in some kind of plan mode, having that plan executed, then doing some kind of verification end to end with where the user would actually meet that change. And then also doing some code reviews as well to make sure everything has been accounted for. Now I also do talk about workflows like this in way more detail inside of my brand new Loopy AI class. So you'll find a whole bunch of covering this kind of stuff in way more detail.

### Loopy AI Class

**9:15** · And a brand new feature that I added to class to make it even easier to apply the ideas to your projects is basically this button over here where you can go down, choose Claude Code or Codex, and then click on this button and it will automatically open up Claude Code for you with a relevant prompt so you can start applying the ideas immediately. And basically to my knowledge, no other class has this kind of feature available. So if you are interested, it will be linked down below with the sale going on right now.

**9:43** · Anyways, a conclusion that I had from many of my discussions there was basically like going for the spec-first approach will often break in interaction with the real codebase. And it's better to have more of a fuzzy idea, have it navigate through the real codebase, build the PR, and then go through a code review to catch any edge cases, any like surprises, mismatches, or any other problems. So I usually go through a couple rounds of code review and that is by using the built-in code review inside of Claude Code. So I found this prompt to be really good.

### Code Review Loop

**10:20** · So you can do /code-review and then choose your reasoning effort. So I usually like going for max if it's a really big feature or medium or medium if it's just a small change. And when you do this, it will automatically find any of the edge cases that haven't been considered. So it's a case of like, do you want to try to like have the edge cases happen at the very beginning with some kind of perfect plan? Or do you want it to happen at the very end instead? Now this means that you may go through multiple rounds of code review. So for example, with this PR over here, it went through many more rounds of back and forth with the Codex code review that left comments on the PR.

**10:53** · So you can see that Codex left some comments over here and then it automatically replied with a follow-up commit. It left more comments and it just went back and forth, I think like 13 times almost or 12 times. So maybe I should have set some kind of cap or like a blast radius limit. But eventually Codex was happy and it didn't leave any more code review comments on the PR. So for me personally, I usually like having Codex doing code reviews on my PRs. I have tried using stuff like GrubTile and CodeRabbit, but one time I got Claude Code to look through all the previous PRs and determine whether GrubTile or CodeRabbit had actually said anything useful.

**11:29** · And it just concluded, not really. The Codex code review was more useful than the GrubTile and the CodeRabbit ones. So yeah, essentially once you have the code review and then you have the fixes, you may want to go in this loop like 2 or 3 more times and then you basically have a ready PR that would have covered even more things than any kind of initial spec that you could have created. So I guess the conclusion for me is I usually don't worry about my like initial prompt or my initial plan covering every single like thing because I know the code review, if I have it on a high setting and go through a couple of rounds of it, will catch almost everything that I have missed.

**12:03** · And sometimes it just turns out the change was wrong overall and then I discard the PR and I come up with a better one. With a better initial prompt that has an architectural fix instead of some kind of like local fix. And I also do talk about architectural and local fixes in more detail in my class. Now, because this part is essentially a loop that is happening up to 3 times, what's going back and forth between a code review and making changes based on the code review, my thinking since the event has kind of been, how can I loopify as much of the work that I'm doing as possible?

### Loopify Everything

**12:34** · So what I have happening on a regular basis is I have one loop that is automatically finding issues with my application on a regular basis by interacting with it and just generally running code reviews on different sections and automatically making issues. And then I have this backlog of issues and then I have them automatically addressed around the clock. And you can see this has literally been happening as I have been recording the video. It seems that I actually ran out of credits whilst recording. So I'll have to do a reset. But essentially I had all these threads happening on a cloud version on Hetzner.

**13:06** · So I have Codex set up on a dedicated server and then I have my local version automatically making brand new PRs on the remote server. And then it's automatically going back and forth, making any fixes from the code review, also getting code reviews from Claude as well by using the Claude P in headless mode too.

**13:28** · And then it's making all those changes. Now I can take this one step further and think like, okay, now it has to deploy the changes to the preview environment, has to set up a new database, seed the database with data, and then have some kind of browser use agent in the cloud actually verifying that change has been made. But in this case, it can't verify the change because it's to do with an MCP server. So I'd have to set up an environment where I can automatically verify any MCP server connections to AgentStack. So more of my thinking since the event has been, Okay, how can I loopify as much of the work as possible?

**14:01** · And what kind of environments do I need to set up so that I can regularly produce work for the agent to do, which are automatically filed as issues, and then regularly go through the issue backlog and open up brand new PRs? In my particular case, I usually like to have like 20, 30 PRs open all at once, and then it automatically merges PRs in, in order of how small the blast radius is. And oftentimes many of these changes are really small and very rarely require my own review, so they can be merged in automatically. Once I get to batch merging them in.

**14:33** · And one of the cool things inside of Codex is if you go to personalization, they have Chronicle Research Preview over here, whereby it regularly takes screenshots of your screen and then you can use it to automatically derive any new loops that you should be doing. So for example, one of the loops that it identified for me is like automatically pulling in data from the PostHog session replays and then automatically making and proposing changes to UI that would address those frustration signals. So sessions with any rage clicks or errors in the last 3 days.

### Codex Chronicle

**15:04** · And my thinking going forwards for the rest of the year is what kind of loops can I have running automatically on a regular basis? And then for them to deliver information to me regularly on Slack. And then I just have that as my decision surface. And then I make all my decisions via Slack and I focus on setting up the right environments for these loops to automatically run without me as much as possible. Now, so far, many of my loops have been scoped to small changes. For example, only changing like less than 500 lines or so. But I imagine that as the models get even better, then I will have loops that are working on more ambitious tasks as well.

**15:36** · Now, one of the questions I was really interested in asking and managed to ask a couple of Anthropic employees at the event is that with each generation, as the models are getting better, what is now the difference between a junior and a senior? What makes a senior researcher, a senior engineer still better than a junior engineer, junior researcher? Surely with you guys using the best models in the world internally, models better than Fable, better than Mithras right now, surely there shouldn't be much of a difference between the two. So to be a bit more specific, what exactly is a senior engineer doing differently from a junior engineer when working back and forth with these models?

### Junior vs Senior

**16:10** · Are they like prompting differently or doing something else? And the general response that I seem to have gotten was whilst they did agree that the gap is closing between junior and seniors, it's not a case of them promising the model differently.

**16:26** · It's more of a case of they still know that the model is wrong in many cases, even Fable, like Miphas level models, because when they're reading through the output of the model, a senior researcher has more lived experience to go on to determine that the model may have come to the wrong conclusion, have some kind of hidden assumption, and then just generally better at reading through the output of the model based on their own lived experience that they can then push it into a different direction. Whereas a junior engineer, junior researcher would kind of read through the output and be like, oh, everything checks off, makes sense, because they don't have the lived experience to go off.

**16:56** · But eventually the models will end up being so good that the junior would no longer be required, and then eventually the senior would no longer be required because the models would be improving themselves automatically. And at that point I was like, oh, so what are you gonna do? And often the answer was like, I'm gonna retire, and I guess they can do so because they would have enough equity from like the value of Anthropic shares or something like that. Now, one thing that I have become more interested in lately is using AI models like Claude to generate good ideas reliably. And I had a conversation with an Anthropic employee about this. I think he was one of those who was acquihired into Anthropic.

### Seed Thinking

**17:33** · And basically we were talking about this workflow of like having one really good insight. And this is either one insight that you uncovered yourself or you may have found online in some kind of like really high signal tweet or video. Or you may have come across in some kind of book. And usually what I do is I paste that insight in as a first message into Claude, and then it kind of like puts a model in a certain state. So by putting this in as a very first prompt, it's kind of like a seed for the model in a way.

**18:00** · It's kind of like if you have played Minecraft before, you kind of had a seed for generating a brand new world, and that world may have had tons of diamonds under the surface, for example. It's kind of like that. And once I've kind of activated a state in the model by giving it one really good insight at the beginning, then I can kind of say, hey, so what are the implications of this? Can you give me like 30 different variations? And I can have a bit of back and forth discussion with the model about this new idea. But usually I find that after about 50,000, 60,000 tokens, it kind of saturates and I got to start again. Because it seems that when it comes to generating new ideas, the magic wears off really quickly.

**18:34** · Which is why you should not be putting any new insights that you have into an existing chat. It should always be a brand new one instead. Because by doing that, you can avoid any pollution from the existing chat. And by actually using the --system\_prompts flag, you can also remove the default system prompt inside of Claude Code if you want to use that. Now I find that during this stage of telling it to branch into different possibilities, I still have to specify a number like 30 or 50 or something.

**18:59** · Because most of the ideas that the model ends up giving me are bad and it feels like a slot machine in a way. But some of the ideas end up being like really insightful, even more insightful than the original idea because they kind of touch on something even deeper or they spot a like meta-level pattern or trend instead. So usually what Claude Code, the slot machine, is producing here is a bunch of garbage, but occasionally there's a hidden gem here. So it still takes my human lived experience to know which insights are gems and which ones aren't. And it also takes human lived experience to have a good insight to begin with.

**19:34** · And that can even be your own insight, or it can be that of someone you found online from Twitter or YouTube or something. Now what this means for me is I only try to consume content from people who I know reliably deliver good insights. And then I usually end up unfollowing people or muting people who don't deliver good insights on a regular basis.

**19:55** · Now I find that one of the implications of this for me is that a library of insights or a library of seeds is exceptionally valuable because there's so many different things that I can load into Claude Code to generate more ideas, figure out how I can improve my workflows and so forth. And that's why I also made it much easier in my class because many people consider my class to be filled with insights. And that's why I made it really easy for you to explore any of the ideas inside of Claude Code by simply pressing this button over here.

### Outro

**20:23** · So yeah, this video is getting a bit long, but there are still many more things that I learned from the event through my chats. And I will be making more videos about it inside of my class.