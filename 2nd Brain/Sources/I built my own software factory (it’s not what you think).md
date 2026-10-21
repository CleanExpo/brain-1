---
title: "I built my own software factory (it’s not what you think)"
source: "https://www.youtube.com/watch?v=blI10_91xgA"
author:
  - "[[Ras Mic]]"
published: 2026-09-02
created: 2026-09-02
description: "In this video, I share with you how I ship features at speed while maintaining quality using my software factory Thank you Cursor for sponsoring the video, check them out: https://rasmic.link/cursor"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=blI10_91xgA)

In this video, I share with you how I ship features at speed while maintaining quality using my software factory  
  
Thank you Cursor for sponsoring the video, check them out: https://rasmic.link/cursor  
  
My skills: https://github.com/michaelshimeles/skills  
  
Bezalel: https://bezalel.sh  
  
Connect with me:  
My Site: https://rasmic.link/site  
Follow me on X: http://rasmic.link/x  
Follow me on Instagram: https://rasmic.link/instagram  
Follow me on Tiktok: https://rasmic.link/tiktok  
Join my Discord: https://rasmic.link/discord  
Subscribe to my second channel: https://rasmic.link/more-micky

## Transcript

**0:00** · I built my own software factory. Now, when you hear that phrase, you're probably thinking of a giant custom harness, and that could be far from the truth. To be frank, a proper software factory is more about your workflow, skills, and domain knowledge more than it is the harness. So, a software factory should be harness agnostic and model agnostic. So, I can use codecs, claude code, grock, grockbot, this bot, that bot, Hermes agent, whatever it is.

**0:24** · If I have a proper software factory setup, I can use whatever model and whatever harness and I can still get results. In today's video, I'm going to be sharing with you the projects I've built with my software factory. I'm going to explain to you how the software factory works, which means I'm going to be sharing with you my agents.mmd file and my skills. These are things I've never shared before. I've shared one skill file here and there, but I'm going to share everything with you in its entirety. And finally, I'm going to show you how to apply this to your agentic development. Yes, you can copy my skills, but you know what's more powerful? If you build your own.

**0:55** · Let's get into it. So, some of the cool projects that I've built that I want to share with you. First of all, you all know Pluto. I've been talking about Pluto for months. But here's what's so interesting. I rebuilt Pluto in 2 weeks.

**1:09** · Meaning, I deleted everything and I rebuilt it from scratch in two weeks.

**1:13** · Now, you might be wondering, why would you rebuild the entire thing in two weeks? First and foremost, I made the realization that OpenClaw as the agent was a terrible decision. So, we removed OpenClaw and we built our own personal agent using the Eve framework by Versel.

**1:31** · I have a dedicated video coming on that.

**1:32** · If you want to see it, make sure to let me know in the comments down below. So, we used Eve as the underlying framework and I basically built Pluto in two weeks and it was all because of my software factory. In the same way with Grockpot, you can create, you know, multiple different agents. I have a proposal writer agent. I have a client research agent. I have a baby helper agent.

**1:53** · Recently had a child. Make sure you write W's in the chat. But I can also create a group chat where I can have different agents chat with each other, get work done, or I can directly chat with the underlying main agent, the chief of staff as Grogbot likes to call it. And there's a lot of cool things we've given this agent access to like its own computer, its own sandbox environment, file system, its own email.

**2:16** · You can even give your agent access to its own card so it can make purchases for you. And obviously, you can chat with your agent via iMessage. Cool stuff. Another project that I built, and this one's been getting traction on Twitter, is Bezel. Bezel, for those of you who don't know, was a biblical character in Exodus who was a master craftsman and God had given him wisdom to build the first tabernacle.

**2:36** · That's why I called it bezel because with bezel what you can do is you can have all the powerups all the tools all the things that make Pluto great but you can give that to your own agent whether you're using codeex cla code cursor whatever

**2:53** · agent that it is that you're using you can basically have your own Pluto with your own agent using bezel and the way it works is it's one MCP server gives you access to thousands of connectors your own email client you can even give your agent access to its own computer, sandbox, memory, credit card. You can even connect your bank account and you can get your agent to do some, you know, budgeting and analysis on your money.

**3:18** · And you can also set up iMessage. And what's cool is you can connect multiple agents. I have my Claude code and my codeex connected. And I can even select which agent gets which tool. Another project I've been working on is my church payment system. I want people to be able to, you know, set up like a monthly giving subscription or a weekly one or a bi-weekly one with a specific amount and get receipts automatically that they can give to their accountant so they could file their taxes. Working on that as well. And then I have a whole other organization called Boring Computers where I'm working on Bezel.

**3:50** · I'm working on I called the version two of Pluto Ruth. Nemiah is basically Boring Computers, my own little cloud VM. Ezekiel is the E framework forked to work on Cloudflare. Pretty awesome stuff. And Scribe is basically my own tracing hotel environment for my agents.

**4:07** · I say that all to say, ladies and gents, I've been shipping. Now that you understand the power of my software factory, I think it's about time we talk about it. But before we do, diapers are expensive. Let's hear a word from today's sponsor. I don't mean to flex, but look at this number. Over 500 PRs closed, and this is in a very short time, and a lot of this is because of Cursor Cloud Agents. Let me share with you my workflow. We have a place where we collect issues. In our case, it's linear. You can use anything as long as there's an MCP connection.

**4:36** · That MCP connection fires off a cursor cloud agent. And these are the three steps that are followed. Cursor cloud agent reproduces the bug, makes the fix, and records a video demonstrating the fix.

**4:48** · I'm going to show you the result of this. Here's one PR summary, the things that were fixed. But here's the most important part for me as someone who reviews these PRs. I get a video of the fix in action. And because of this, I don't have to blindly trust what the agent says. I have video proof of the fix being implemented. You see it right here in front of you. Here's another PR.

**5:09** · Again, you have your summary and there's this video right here linked. I jump straight to the video first before I even read the PR just because it saves me so much time. So, we were updating our onboarding flow and you could see here the agents at work. But here's what's even more insane. This will blow your mind. I can get the cursor cloud agent to verify the bugs that are sent cuz let's say someone reported a bug that doesn't really exist. Here's an instance where the agent verified the bug actually being real. It says here displaying stalled run. And then if I move the video forward, it says confirming stuck chat.

**5:40** · So it confirmed that the bug was real. But guess what it did? It didn't just confirm that the bug was real. It also fixed it. So, not only can I use the agent to fix bugs, I can use it to confirm the errors that people are submitting. All this is possible because they have a powerful harness, a powerful cloud environment. I have a desktop running right here that I can control myself with my application running locally, and I also have access to state-of-the-art models, and I can switch with just a few clicks.

**6:08** · If you're not using Cursor Cloud Agents to ship PRs the way we are, then you're falling behind. Make sure to change that by clicking the link in the description.

**6:17** · Let's get back to the video. All right.

**6:19** · So, the software factory consists of a few files. I actually have it open here on VS Code. We have an agents.md file.

**6:27** · And then we have new feature, which is a skill. GP loop and GPL loop apps. The difference between GP loop and GPL loop- apps is GP loop- apps is called when you have like, you know, 3,000, 4,000, 5,000 lines of code. And then we have evidence-driven testing. We have code structure before and after. Let's look at the agents.mmd file. So here's the workflow. Step one, isolate. We're going to call the new feature skill. Every new feature starts in a fresh git work tree branched from origin main so agents can work in parallel without conflicts.

**7:02** · Never build on main. This line right here is one of the most important lines in this agent.mmd file. And I'm going to explain to you why. So let's say we're working on a project, right? In this case, let's say we're working on project bezel. One thing that agents have unlocked for us is the ability to work on different features in parallel. Now, let's say this is the project development path. This is the main branch, right? For those of you who use git, then you're familiar with this. For those of you who don't, you might not be. Just try to follow along. So, we're on the main branch.

**7:32** · This is the start of the project. This is the completion of the project. Let's say I want to work on the very first feature, right? What's going to happen is what isolate is going to do using the new feature skill.

**7:47** · Isolate is going to make a copy of the existing project and start a new path.

**7:53** · Right? This is what we call branching in git. And let's say this is new feature one. Right? This is like I'm just working on some random feature. What the agent is going to do because of new feature? The agent is going to start building the new feature on this new branch. It's not going to build on the main branch. It's going to build on a new branch on a new work tree. What's cool about this is we can have multiple agents working at different parts at different stages on different features and guess what?

**8:24** · The main branch is not affected. Usually what happens is if you don't have something like this set up is you might have one agent working on this branch, but then you tell another agent to build another feature. What's going to happen is it's going to be working on the same branch that the previous agent was working on and this can cause a problem. This can cause a collision.

**8:46** · This agent might create a new file and this might delete the file or these two agents might edit the same file. There's a lot of issues that arise in this situation. So what isolate allows is it allows for my agent to spin off a work tree and in that work tree I can build my new feature. Here's what's cool. Let me just delete this. So, this is cleared up. Once the feature has been built, I'm just going to uh speedrun to the end.

**9:13** · Once the feature has been built, what the agent is going to do is it's going to merge it back into main. So, during this time while I was developing this feature, I could have had 10,000 other agents working on a different feature.

**9:26** · They're not going to collide. They're not going to override each other.

**9:29** · They're not going to step on each other's toes. Right? So, this is what the new feature does, right? And if I read the skill itself, you can see the description here. It says start a new task in an isolated git work tree branched from origin main so multiple agents can work on the same repo in parallel without conflicts. Use at the beginning watch this of every new feature fix or task before writing any code. So this gets called in the very beginning. This is why step one is isolate. Step two is code structure.

**10:01** · Code structure happens during this point when the agent is working on the feature. What code structure basically is, it's basically telling the agent to write code in a service layer architecture with action/boundaries orchestrating the why and when. A service layer owns the reusable how with explicit inputs and structured returns.

**10:23** · This is just basically a way I like code to be structured because if it ever come a time where I have to manually review this code like it's 2022 or something then it's written in a way that is easy for me to digest and get used to. Right?

**10:39** · So for the developers you might disagree with a service architecture. You might want it written in a different way. The point for this is get this skill written in such a way where the code written makes sense to you. For me, a service layer architecture makes sense for me.

**10:54** · Not only that, the agents are really good at it, right? And when we read the description, it says, "Use when multiple workflows duplicate the same operational logic, when deciding what belongs in action versus shared services or when refactoring repeated operational blocks across domain flows. Use when adding new features that share mechanics with existing ones." Another thing I found that AI loves to write duplicate code or loves to write duplicate functions. This skill helps with writing maintainable code. So first we isolate the feature, right?

**11:25** · This is where new feature gets called. Second, we build the feature, right? Using code structure. We're building this feature as we speak, right? Our agent is building, building, building. Number three, prove. We're going to call the evidence-driven testing skill. Verify with the repost checks plus runtime evidence. Capture the before state while reproducing the issue prior to fixing it when it's cheapest and after. Once the change works, what evidence-driven testing does is it's going to test whether the bug that you reported actually is broken.

**11:56** · It's going to try to reproduce the issue. It's going to make a fix and it's also going to record the solution in action. Now, this will only work if your machine meets a certain criteria. But if this does not work for you, you can always use a cloud agent or you can use the next step which automatically is going to be added which is the ship step. But I'm more so talking about the before and after skill. Now, this is a skill I ripped off the Verscell repo.

**12:24** · So, this is Verscell skill that I've added into my software factory. Look what it says here. It says captures before and after screenshots of web pages or elements for visual comparison.

**12:34** · Use when the user says take before and after, screenshot comparison, etc., etc., etc. So, before and after basically will take a screenshot of the before state and the after state. And here's what it does. it will post it in the PR. Here's an example of the before and after PR. So, I wanted to update the dashboard agent control panel. I wanted there to be more toggles and like I just wanted the UI to be changed. And this was the before state. I didn't really like this. And this is the after state, right?

**13:02** · So, you can imagine when I'm reviewing PRs, I have a before and after state. It makes life really, really easy, right? It makes reviewing very easy. That's what before and after does.

**13:14** · So, if evidence-driven testing doesn't work for you, you can ask your agent, make it work for me. If it doesn't, fear not. You have before and after. But let's look at step four, shipping.

**13:23** · Before and after, we just talked about.

**13:25** · Then it says, then GP loop. Open the PR with before and after proof embedded in the description. Screenshot or video whenever the change has visible surface.

**13:34** · Measure numbers or output pairs when it doesn't. And then it says, "Run GPL loop or/GL loop apps when the PR exceeds GPL's file count limit until Grapile reports five out of five with zero unresolved comments. Finish by presenting the PR URL." This part is my favorite. Let me show you what happens.

**13:53** · Let me go to the example PR earlier.

**13:56** · Reptile, which is one of my favorite code review agents. You can see here we got a confidence score of five out of five. But here's what's interesting. I want you to realize that this was the first code push. This was the first PR and then Greal gave a review. It wasn't a five out of five to start with. Maybe a three out of five, a four out of five.

**14:15** · Could have been a two out of five, right? But my software factory because it runs/gp loop. It will wait for the confidence score. Once it sees it's not a five out of five, it will read the reviews and it will push a fix. And that's what this is. This is a second push. And then grab reviewed again.

**14:31** · Still didn't get a five out of five.

**14:33** · gave some more feedback, right? You can see here, this is the feedback it gave and my agent read this feedback and solved it and it pushed again. After that, notice there's no feedback and the score went from whatever score it was to a five out of five. Here's a perfect example of a PR that's currently in the works. So, I have a PR. I'm just going to open this in the browser so you can see this. This is an open PR right now.

**14:58** · Uh, the onboarding is being changed. You could see I have a before and after working right now. But let's look at the confidence score. Oh, the confidence score just became a five. The reason why I know it just became a five is because I scrolled up earlier in the PR. Notice here it did a bunch of work and the last step was PR with before and after GP loop to five out of five. So, it kept working. It read the feedback and it kept improving onto the PR until it got a five out of five.

**15:27** · So when I'm getting PRs because of my software factory, I'm not getting a PR that's getting a two out of five, a three out of five that has a security issue. I'm getting a PR that's been fully reviewed by Grapile.

**15:41** · So what happens in this stage is let's say I've gone to the point where the features good, the PR has been made.

**15:49** · This is not getting merged by me until I get a five out of five. So, my software factory will continue to read the feedback from Greile and then will only give me the PR URL once it's got a five out of five. Once we've reached five out of five status, it's my job to look at before and after. It's my job to read the description and then I just merge.

**16:10** · Doing this with multiple agents, multiple features, multiple harnesses.

**16:16** · You can see how I can move really, really fast with a project that I have a defined scope on. I know exactly how things should look and even if I mess up and I want to rebuild something again, Pluto took me, I would say maybe a month initially, a month and a half to get it to a stable version. Pluto V2 with the software factory version one I did not use a software factory. With V2, it literally took me a week and a half to get it working, 2 weeks for polish. And now it's just more of a marketing thing, planning and all that type of stuff.

**16:47** · It's literally ready to go. And that's because my software factory is harness agnostic and it's model agnostic. I can use this with codeex, I can use this with cursor, I can use this with cloud code, I can use this with whatever harness that it is that you want to use.

**17:00** · It probably won't work with anti-gravity cuz Gemini is just terrible. So don't use it with anti-gravity. So, when you take my agents.mmd, which tells your agent how to use every single skill that I have, you inevitably have a software factory that will produce five out of five features that are ready for you to test and merge. This is what a software factory is. Now, in terms of how you can use this, the first thing that I would do is I would go to the GitHub URL/Michal/skills.

**17:32** · I'll link it in the description as well.

**17:34** · Copy this, give it to your agent, and build a sample project. See how this works for you. But then I want you to tweak it to your liking and to your workflow. Right? This didn't happen all at once. This was weeks and months of figuring out what my workflow is, figuring out what I do repeatedly. Like the one thing I noticed that I kept doing repeatedly again and again is after I got a PR, I would run GP loop always. Right now, this is part of my software factory. I don't need to run gre loop cuz the agent knows to run gre loop. Why?

**18:04** · Because it is explained in the agents.mmd file. And a couple of the rules that I have in my agents.mmd file is never commit directly to main one work tree and one branch per task per agent. Never reuse or modify another agent's work tree, branch or uncommitted work. So I can truly have agents work in parallel. Scope check before starting.

**18:24** · Skim open PRs changed files. Uh never force push to main. Resolve log files.

**18:30** · Work trees. don't isolate shared resources and then how to complete a task like so I have all this information that you give to your agent with these skills it will start to cook features for you in the highest quality possible and ladies and gents that is my software factory there's a lot more I can talk about but I think I want to end it off here let me know in the comments down below what you think let me know if you want me to see more videos about this I want to challenge you all to download all of this and to actually build something with it and I want to know your feedback let me know the comments down below.

**19:01** · Make sure to like, comment, subscribe, hit the notification bell. We just hit 100K subs. Thank you so much.

**19:07** · God bless you all. It is really a dream come true. And I have not forgot I'm going to do something special. Just give me some time. Recently had a baby, so been really busy with that. But that's pretty much it. Like, comment, subscribe, hit the notification bell.

**19:19** · I'll see you in the next one. Peace.