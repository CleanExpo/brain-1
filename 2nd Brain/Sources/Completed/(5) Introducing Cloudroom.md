---
title: "(5) Introducing Cloudroom"
source: "https://www.youtube.com/watch?v=FbKXvab-0yQ&t=194s"
author:
  - "[[David Ondrej]]"
published:
created: 2026-10-14
description: "Enjoy the videos and music you love, upload original content, and share it all with friends, family, and the world on YouTube."
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=FbKXvab-0yQ)

## Transcript

**0:00** · My name is David Andre and I'm happy to introduce Cloud Room. Cloud Room is a new breakthrough in cloud agents that allows anybody to run any harness, any model with your existing subscriptions for cloud agents. And not only that, each cloud agent gets its own isolated sandbox and it's fully open source on GitHub and you can use it for free.

**0:20** · We're releasing the free plan today.

**0:22** · We'll see how the capacity goes, but you can also self-host it. You can fork it.

**0:26** · You can insp have your own agent inspect the code. Again, it's fully open source with free tier cloud agents, the first one in the world. And let me just show you how powerful this could be because giving each agent its own computer means you can scale infinitely and these agents keep working even when your laptop runs out of battery or you just close it. So this is what cloud room looks like. The core thing is you can choose either local local workree or cloud, right? So, it's up to you where you launch each agent. And let me just show you how easy it is.

**0:58** · Launch five different agents, each one with a different harness and different model, and ask them what machine are they on.

**1:06** · Launch all of them as cloud threats.

**1:09** · Boom. I'm also going to do a new thread to show you the ease of launching many sub agents, right? Launch 25 sub aents underneath you. Each one using haiku 5.5. and tell them to look for different small bugs in different parts of the codebase, but tell them to not make any changes yet. Right? So on the left, look how fast that was. This um open 5.5 high just launched multiple agents just like that.

**1:35** · And if we click through them, you can see this is a cloth code, this one's Hermes, this one's open code, this one's pi agent, and this one is um codex with Astra, right? So you can use any your favorite harness, right? whatever you're already using your existing subscriptions there's no extra pay for tokens whether it's cloth code cursor codeex spy agent hermes open code FX a

**1:59** · grog build or any other harness we support ACP as well you can use all of these and not only that you can use them in the cloud so I can say what machine are we on just to see that we're not on my MacBook here and this is going to launch a cloud thread and look how fast that is within like two seconds the agent is responding and boom We're on a cloud room, cloud sandbox, right? We've put a lot of work to make this as fast as local and I really believe this is the best solution for cloud engines. And look at that.

**2:28** · It's launching 25 different Hiku sub engines and each of these is in its own isolated sandbox.

**2:33** · Let me just show that to you. If I reload, boom, you can see that I have 38 agents running. Each of these is the own sandbox. I just have the privacy mode turned on so you guys don't see the name threads, but we can see the thread names here and you can see the models, right?

**2:46** · So some of these are sold, open 5.5, high 5.5. So all of these are are the agents that are running for me. And this is just scratching the surface of what cloud room can do. And by the way, this is available right now. So as I mentioned, depending on capacity, I'll be releasing access to more and more people. But the free plan is available today. So go to cloudroom.dev. It's also going to be the first link below video.

**3:08** · And uh make sure to download the app.

**3:10** · And again, you can use it completely unlimited or local just like any app. So whether you're using codeex or claw desktop or something else, you know, cursor, all of these agents, your existing subscriptions are here. You can already use them. Um, so yeah, and by the way, the same same thing works the other way. I can say make sure to stop all of these agents and archive their threats.

**3:33** · Everything is agent first. They can modify, they can update, archive, rename, move them from local to cloud.

**3:39** · More on that later. You can control everything with plain English. All right. So let me explain why cloud room is different from all the existing cloud agent solutions because there is like you know cursor cloud or codex cloud but there's many issues with them. First of all, they only let you use their own harness, right? So, Enthropic is never going to let you bring COX harness or PI agent. Same thing with cursor. You need to use cursor or or Grog build. You cannot use CEX. You cannot use Hermes.

**4:11** · You can use OM. You cannot use your favorite models harnesses and subscriptions with these existing cloud agent solutions. All of them are closed source. None of them is open source.

**4:22** · Cloudroom is the first one.

**4:25** · Also, Cloud Room is the only AI coding tool that gives you an isolated sandbox for every threat. Right? So, as I'm showing you here, these are different sandboxes. These are different Linux VMs. Each agent running in his own computer, completely isolated from the other ones, which means you can scale infinitely whether it's 38 agents, 380, 3,800.

**4:47** · Obviously, we're going to see where the power users take it. There are limits on the free plan, but the paid plans can do much, much more.

**4:55** · So, we're the only AI coding tool that gives you an isolated sandbox for every threat, which already is a major breakthrough. But the reason why I'm calling it a breakthrough is that Cloud Room is the world's first software where you can do that on a free plan. You get cloud agents on the free plan, each one of its own isolated VM. Now, let me explain why this matters, right? It might not be obvious to you if you haven't been like deep in the field, but isolated sandboxes are like the obvious best architecture for cloud agents.

**5:24** · A lot of people try to squeeze everything onto like a Mac Mini or a single VPS or stuff like that or maybe a sec second computer. Let's say you have a old laptop at your home. There's many issues with that. First of all, um infinite scalability can only be achieved when you give each agent its own computer. If you have, let's say, a Mac Mini, sure it can maybe handle five agents, 10 agents, but all of us are using more agents today than we used a year ago. And it's doesn't take a genius to realize how fast AI is improving.

**5:55** · So me and you, we are using more agents today than 12 months ago. And by pure logic, we will be using a lot more agents 12 months from now than we are today. So if you buy a certain piece of hardware, what if you need that plus 20%. Well, you cannot run that on that hardware and you're limited, right?

**6:12** · Also running these in isolated sandboxes gives you a much better security because if one of these uh VMs uh you know maybe the agent gets prompt injected or downloads some harmful package whatever you really don't want that agent to be on your main computer if it's in an isolated sandbox only that specific agent can get compromised. It's much better for security and uh yeah you need certain isolated walls so that you know agents don't interrupt on each other. They don't step on each other's toes.

**6:39** · I mean again if you're running one or two um codex instances or cloud code instances it might not be obvious but as soon as you start running five 10 15 you you'll need like okay I need work trees right but even then in work trees all it takes is like one agent you know pushing something to the primary checkout and it's dirty and other agents are struggling or maybe one agent is like running database tests and that's taking up all the resources of your computer.

**7:07** · It's not ideal at all when the agents share a single machine and um really if you're doing that you're be betting against the progress of AI and if anything \[clears throat\] that's one trend in the current world you don't want to be betting against AI getting better it's getting better and the speed of improvements is only accelerating. So this is why isolated sandboxes matters.

**7:30** · You can literally launch 100 sandboxes with one prompt inside of Cloud Room. I just showed you how to do that with 25 and u yeah it's infinitely scalable. So if you just need 20 agents 30 agents suddenly to deliver a client work or take some opportunity in the stock market you can just do that. If you have hardware that's limited to certain amount you can't. So let me show you the normal usage right because um I don't want to do the fancy demos only. Let me just do it here. Boom. Can archive this and we'll archive all the sub aents as well. So the normal usage you just work in a project right.

**8:01** · So right now this is the project which could be a repo, could be a local folder, up to you and again you select local or cloud entirely up to you. You can also change it with keyboard shortcuts. You can there's like keyboard shortcuts for everything. So you can change you know quick to Astra, quick to opus, you can select the reasoning effort. So let me do low, let me do extra high, let me do max or high.

**8:21** · If you're on like um GBT like let's say you know Astra, you can do fast.

**8:26** · Whatever supports harness supports fast, you can just switch on that very easy.

**8:30** · So that's that. And again you can switch to cloud thread just like that and you simply speak your prompts right so you use it as you would do the codex app or the cursor app or cloud desktop ex like if you're already using these switching to cloud room will be so easy so the way I work is like let's say give me change like how we could improve the web app maybe I would like to improve this section to be a bit nicer a bit more custom so that I don't know the color is different based on the color of the harness.

**9:01** · Okay, show me four different designs, each one rendered as a real image render.

**9:07** · Boom. So, I've just prompted prompted that and it launches a new thread on the left. This one's running in the cloud and you can see on the left which threads are cloud threats and which are, you know, local on my own laptop. Very easy with this icon.

**9:19** · Now, another thing as you might have noticed here is teleport. This is another feature we have that I don't think many other softwares have. I don't know if there's any other one that has it to be fair. And that allows you to teleport threats from your Mac from your MacBook to a cloud sandbox and back. So let me just show you.

**9:39** · So we're going to start on local and I'm going to do what machine are we on right now.

**9:44** · So I'm going to prove it to you, right?

**9:46** · The agent will analyze the computer and it's going to say, "Oh, MacBook Pro blah blah blah." And then we're going to run teleport.

**9:56** · We're on MacBook Pro. Okay. So now I'm going to right click, teleport to cloud.

**10:00** · And you can see this cute little animation teleporting to cloud and the same thread with the same context and everything. Same repo, all the dependencies it needs. It's going to move to a new isolated sandbox in the cloud and continue in there. So let's say you're working for I don't know an hour, 90 minutes on your local and then you need to leave suddenly some opportunity. You need to go to the airport, you need to go cafe and you have your work running, the agents are running and they need to keep running, right? So now we can say check again what computer or machine are we on right now.

**10:33** · I mean already answered but I just want to prove it to you for like completely.

**10:37** · We're still on a cloud room cloud sandbox not your Mac. See and now we're on the sandbox. And literally within a matter of seconds the entire chat same model same harness everything working in an isolated cloud sandbox. And again each of these threads I really need to stress this. Each of these cloud threats has its own isolated sandbox. Um, yeah.

**10:59** · So, why did nobody else do it, right?

**11:02** · You might be thinking, "Okay, David, amazing innovation. Why didn't this exist yet?" Like, "How come nobody else figured this out?" Well, first of all, the existing solutions like the big labs and the big companies, they have perverse incentives, right? They're training models. They want all of the data. And any breakthrough or innovation they have, it's closed.

**11:22** · fully closed source, no like no openness to other harnesses like even cursor right cursor if you think about it for a long time since like they started you could use any model and that was the benefit of cursor but since the acquisition of SpaceX um SpaceX buying cursor you cannot use GPD models in there right so Astra was the best model for a solid three weeks and you could not could not use it in cursor and that's the problem with these um existing solutions they are not agent agnostic they are not harness agnostic They want you to use their own harness.

**11:54** · They're forcing you to pay for their own subscription. They're they're forcing you to use their own harness and use their own GUI even if you might not want to, right? All of us are already paying big money for claw subscription for corx subscription, grock subscription, whatever or open code go, you want to use those tokens. Okay, if you're paying for the tokens, you should be able to use them. And that's the entire vision of cloud. You can use any model, any harness, any inference provider. And number two, so first of all, why nobody else did it? The perverse incentives, right?

**12:25** · These labs want to keep everything closed source and they will they will not open source their u infra and definitely not their core of their infra fully on GitHub like we did right now and we're already at 320 stars by the way. And the second reason why nobody else did it is that it's hard.

**12:41** · Like it's very hard, right? You can have data loss by having uh so many different sandboxes. And again, this is each of these is basically its own computer, right? If you don't understand what sandbox is, this is a Linux computer running in the cloud with persistent internet connection where the agent has the full computer for himself. Okay, so spinning up hundreds of computers constantly spinning them up and down launching them each one persistent state like it's hard. Okay, data loss can happen if you don't know what you're doing. Speed.

**13:09** · If it's like takes you 20 seconds to launch a new thread, you're not going to use it. I showed you earlier how fast it is to launch a new cloud thread. We worked very hard to make this like nearly local speed within half a second of launching a local thread. That's how it needs to feel.

**13:26** · Sync having all of your repos and all of your API keys synced between your computer and your you know MacBook or or Linux. Right now we have full support for u Mac and Linux. So those are the two operating systems we support fully.

**13:42** · Again another thing you need the same you need the same login right so again codex cloud code whatever login you're using in their CLIs you need them usable both on local and in cloud so that's also very hard and by the way you need all of these to work if just one of these doesn't work people are not going to use it right there's a reason why cloud agents have been around for I don't know year or so and most people still haven't migrated and that's because there's friction and all it takes is for one of these to be not optimal and people will not move their work over.

**14:12** · So that's what I spent the last five or six weeks doing with Cloud Room working closely with around 25 different beta testers literally every day like six to 10 hours every single day just polishing and dockering this product so that all of these are as as good as local that really is the standard. It needs to be as good as local and in fact better because each agent has its own sandbox. So who is cloud room for right? It it's not like comp competing with muse or instinct as a consumer product. Cloudroom is for power users.

**14:44** · It's for the serious builders, for entrepreneurs, for people who are already using multiple $200 a month subscriptions. Right? So very simple question you can ask yourself.

**14:54** · Are you already paying $200 a month for cloud code and $200 a month for COEX? If you have at least two different $200 a month subscriptions, then Cloud Room is probably for you. This is for people who already understand that the future of agents is cloud agents. Who already understand that soon enough all of us will be running hundreds if not thousands of agents in parallel at the same time. launched by different triggers.

**15:17** · Not just, you know, typing manually in the keyboard, but some of them launched by web hooks, some routines, you know, database outages, product improvements, new customers, different hooks, different situations with different harnesses, different conditions, completely independent of the state of your laptop. So, the people who already understand that cloud regions are the future and are already power users of multiple $200 a month plans, this is who I built Cloud Room for. So my job is not to convince you that cloud agents are the future.

**15:46** · It's going to be obvious to everybody over the next 6 to 12 months. The thing is if you're that person who has multiple plans and by the way that's another thing we can touch on. It's very easy switching between multiple plans. U here you can see the provider usage between your different subscriptions and you can see you can easily switch between multiple plans. So here I have two different uh cloth code plans and I can switch between them because I just hit the limit on the 100.

**16:13** · Uh so I hit I switch to my main 200 and I can continue on there. You can see your limit and uh yeah so that's who cloud room is for and those who really want to be at the frontier of AI and want to maximize the amount of agents they're using. So again you can go to cloudroom.dev dev. Start for free, you know, try to push it to the limits. Once you need more agents, you know, you can see the differences on the pricing page. Start with the pro plan or get to the ultra plan if you want direct access to me and my team.

**16:44** · Everybody on the ultra plan gets a dedicated Slack channel with direct access to me. So, you can shape the product. You can report any bugs, features, we'll fix it like within a couple of hours. So, that's who Cloudroom is for. Now, why is the future of agents in the cloud, right? Again, this might not be obvious. Well, you have to think about the shifting usage patterns like not all of us are uh using agents at the frontier. So if you think about a year like year back or six months back all of our agent usage was basically like this analyze this repo and build a feature, right?

**17:15** · You're just prompting an agent and this is like you one at a time unblocking one agent at a time and that's not scalable at all.

**17:22** · Like literally here I have like let me just ask use room CLI and tell me how many open um agents open agent threats I have inside of /code/cloud room right now. Answer in short don't leak any private stuff. I'm recording a YouTube video. I'm actually curious how many agents I have right now. And that will make you understand you cannot be unblocking them one at a time.

**17:44** · It's possible if you have like five agents maybe 10 but as soon as you go beyond 20 or 30 you you can go crazy right trust me I tried uh right now I have 201 open threats right so we need different solutions we need different ways agents are started and the way we use today lab

**18:05** · um agents on the laptop is not going to be the same as in 6 months in 12 months in 18 months mainly the way agents are started are not going to be by humans because can I think it's like the don donb bar number where like you can only remember 150 things right so that's like 15 or 150 people in your life it's similar with the agents like after you go beyond you know 50 or 100 you can

**18:28** · completely lose track of like what was this thread like what was I doing in this thread and by the way in cloud room we have features like purpose where you can hover over the name and see the purpose of the thread and what percentage it was done again I think pretty I'm very certain we're the only AI coding tool in the world that has because I literally built it like two days ago.

**18:46** · But uh that's one thing right shifting usage patterns in the future most of our agents will be launched by themselves or by some trigger or by some event by by some rule by some instruction by a software factory we've built by a gentic loop we have running not by you and me unblocking each agent and one I mean think about a company with like 5,000 developers. You think the CEO is telling each of those programmers one by one what to do? Of course not. There's multi- layered management structure. Some of these people are selfarters.

**19:16** · Some of them are are like their work gets started by a customer feedback and stuff like that.

**19:22** · Same thing will be by agents. Everything in the AI field so far has been has been kind of inspired by the human brain and by people, right? Neural networks literally inspired by the human brain. And that's the same thing is going to be with uh multi- aent management. Once we're running thousands of agents, you're not going to be unblocking each one at a time. Some of these are going to get reviewed automatically by a different agent. Some of these are going to get launched by like a manager or like a director agent.

**19:50** · Some of them will just get selfarted, analyze some state of your database or health of the system and then self archive, right? There's going to be completely different usage patterns in the future. And for that, you need a persistent environment, something that's running always and has a stable internet connection, fast internet connection. In fact, all of these uh sandboxes have like 10 GB or 15 Gbit per second. So, extremely fast internet connection and like 99.99% uptime basically where it's always available, right?

**20:19** · Your agents need to be always available because as your agents are doing more tasks in your life and business, you cannot have agents not running and if they're on your laptop, how common is it your laptop is out of battery or you need to close it to go somewhere or you go to a cafe and the Wi-Fi is trash? can happen all the time and it happens to me every single day and that's why cloud agents are the future especially as more of them u run in software factories and agent loops and again I made a whole video on this like a couple days ago literally two days ago so if you want watch it after this video if you're more

**20:51** · interested in software factories so let me show you how easy it is to actually build like a mini software factory or agent loop inside of cloud room because what I showed you so far is the current way of working right so I want to prove it to you this is the best tool in the world at doing agentic engineering today. It's also the best tool for the future. We have what what we call an automation automations but this is really um like agentic engineering. This is like the next era of agentic engineering.

**21:20** · So a better word would be like a agent loop or mini software factory where basically you can select different triggers such as I mean these are like running on a schedule.

**21:30** · So for example discord slowness monitor checking why my discord is lagging. I don't know started happening today. I just build a simple agent loop for that.

**21:40** · Uh uh we have some some of these are paused.

**21:44** · Oh yeah, I think because they were launching they were launching like customer information. So I paused it before recording. U but yeah. Okay. This one is interesting. So it scrapes a archive with deep API uh every single or every other day at 8 a.m. launches a new cloud thread. And I can show you how that looks like. So I can run it now and sees what's happening on archive and what is relevant to me. So I have like next to little I have basically no time no extra time. I'm already working from the day I wake up to the day I go to sleep willingly by the way.

**22:14** · So please nobody worry about my health or anything. I'm hitting the gym every day.

**22:20** · But I want to educate myself and improve myself at the same time. Right? So how do I do this? Will I create an agently loop that checks archive which is you know where the research papers are and sees like what is relevant to me you know what could be something that I'm interested in uh something that could educate me and uh it's running every two days I think that's enough some of these are like security uh issues or like I I can show you how easy is to spin up a new one actually.

**22:46** · So let's let's do cloud one because you know these automations also need to be running in the cloud so they always run and I'm going to show you how easy it is to create one because forget about the UI.

**22:56** · UI is a thing of the past you know like user interfaces for humans this is not going to be the case everything needs to be controllable in fact explain the room CLI to me and how powerful it is and all the things you can do with it. All right so this agent was started here. This is the from the automation and look it's uh analyzing the archive for this specific

**23:17** · uh period last 48 hours I don't even understand it right I build it with an agent so the agent knows what to do and it writes the scripts and the system prompts for that but everything is like CLI first right so room CLI is uh the command line interface we have for agents where they can control everything inside of cloud room so they can spawn more agents schedule work with automations reach my Mac. That's another breakthrough feature that no other coding tool has, giving the cloud agents access to your Mac.

**23:46** · So, let's say you forget to attach a file or you told the agent to complete a certain task, but for the agent to complete that task, he needs to check your downloads folder and and get a file from there or get a get a certain repo that's in your in your document or like get a dependency that's only installed on your MacBook, right?

**24:06** · Well, most cloud agents products would completely fail. You know, may maybe you have a API key in the enev.local and and you told the agent to like use it to do some research and and you didn't attach it, right? You didn't upload it to to the cloud agent. Most even like plot code, even codeex, even cursor, they would fail completely. Why? Because they don't let the cloud agents access the Mac. Guess what? Inside of cloud room, we have this sorted with this feature where you can control how much access the agents get.

**24:33** · So you can either turn it off completely, you can do read only, you can have them ask before changes, or you can go do full access. So if they forget something, if they need to access something from your MacBook, they can do that at the level of, you know, permissions that you decide and yeah, they can also handle secrets and do all that other stuff. So everything is CLI first. So you can build new automations just by talking in plain English. And let me show you that, right?

**24:57** · Start a new automation launch that runs every 30 minutes and make it use GPD 6.1 soul max fast and have it do security review of all underlying dependencies. Make sure it's a clone automation and make sure it runs on this repo uh every 30 minutes and checks one different dependency of this project to see if there's any like breaches or public exploits or anything like that. Build this automation right now and and make it active.

**25:27** · Boom. Just like that. Literally I spoke for like what 20 seconds and it's going to create a new agentic loop a new mini software factory. I mean once you have a lot of agentic loops it really starts to become a software factory right when you have like one or two it's like okay you know it's really agent automations but once you have 10 20 30 and again I have like 40 different ones usually I don't have all of them turned on. usually have like 15 to 20 turned on.

**25:51** · At that point, it really is like a mini software factory where a lot of work is just starting completely without me and the agents go and in fact I'm going to upgrade it. Once you build automation, make sure that anytime it runs and it finds something, it spawns a sub agent with a different model. Let's go with um Opus 5.5 extra high through close code harness. And it reviews what it found to see if it's a real issue or if it's just overthinking. And if it's overthinking, just archive both of the threats.

**26:21** · Boom. So you can have an automation where it la it launches whatever every 30 minutes, every 5 hours, whatever you decide. Right? In the future, we're going to add different support for different triggers. Uh so it's even more configurable, even more advanced.

**26:34** · Really, I'm trying to build cloud infrastructure for AI agents. If you're um you know, paying attention this video, you probably realize that. But not just for the current day. What's in the future? Because I'm telling you in the future most agents will not be started by us. We are going to move to higher level of work and we're going to be managing and orchestrating agents. So there it is within what 1 minute 17 seconds created the automation. Uh uh uh and started it script list all 220 dependencies. Okay. Okay. And then basically it's going to check one of them and it already started here.

**27:05** · So it's checking this one dependencies we have axum and it's running soul max running on it. And this is uh another test. So you can see that how it works.

**27:16** · It's already working. And this automation will run you know every 30 minutes 30 minutes. It's called dependency watch. You can see the harness the model and the reasoning effort here inside of automations. And uh yeah I just created it literally within 20 seconds just speaking in plain English. And that's how you build software. Let me get this straight. It's not about this one thing. It's about building multiple of these, right? And thinking about like how would a 50 times bigger team look in a software company.

**27:44** · Well, it would have security researchers. It would have front end engineers. It would have billing testing team. It would have product missing product features, right? It would have a team for performance and and of testing.

**27:56** · And by the way, you can see the nested cloud agents. This guy decided to launch the reviewer here with Opus 5.5. And you can see that it was copying the repo from Mac. So much stuff is happening so fast. This is Cloud Room. This is what it feels like to use Cloud Agents. And all of this is running on isolated threads. None of it is touching my computer. I'm completely chilling. I'm recording a 4K video right now with OBS.

**28:16** · And and I'm completely chilling right now. It's uh it's not overloading at all. I'm I don't even hear the fans.

**28:22** · Why? Because all these agents, they're running in isolated clan boxes, isolated sandboxes in the cloud. You can see right here. Um the ones we started we have awake 34 different agents asleep 42 and u yeah just like that very easy to create an automation that's already quite advanced where it launches a frontier model from one um AI lab and then it checks it with another AI lab and if nothing happens it self archives.

**28:51** · So it literally can do pen testing, product improvements, you know, user feedback research all without your involvement, right? Only if there's like a serious issue that requires your judgment, you can tell it to um wait for you or you can tell it to fix it. Like if the fix is obvious and clear, you you know, you can tell it when the issue has obvious clear fix like you know when there's a dependency that has been breached and a new version has been patched, make sure to that the main agent fixes it and updates right away and pushes to production. You are fully in control. You can do whatever you want inside of Cloud Room.

**29:21** · You can configure it the way you want. That's what I mean.

**29:26** · It's for power users. It's for people who want to run the maximum amount of agents and people who really want to be at the cutting edge of AI. So I already talked about how laptop is the bottleneck. So let me just quickly go through it. Office analogy, right?

**29:38** · Imagine like as these agents are more and more powerful, it's really like a equivalent to a remote employee. So imagine you hire somebody to your team, to your company, and you you say, "Oh, listen, bro. You're using this computer, and by the way, five other people on the team are using it." Like that person would probably leave on day one. And that's how agents really feel. And by the way, as the models get more powerful, they will need more resources, right? Each model will need more resources of of its own.

**30:05** · And especially with computer use, computer use has been making massive progress in the last three or six months. you know, Codex's abil pinating, but even open source solutions like Kua driver or browser harness.

**30:18** · Anybody who has used computer use knows how annoying it can be when the agent just does popups or opens some apps or switches the focus of your screen or opens new browser tabs. It can be extremely annoying, but it's also productive because you want these agents to use the browser, to use different apps, right? Well, the solution is give each agent its own computer, aka isolated cloud sandboxes. Also, nobody hosts a website on laptop, right? And a lot of the same same reasons why apply for cloud agents. It's just convenient convenient running them locally, right?

**30:50** · With cloud code pioneering this and like tools like agent zero and then codex CLI and Hermes, they just pioneered like the the terminal and it's easy to install it. It's it's complex for somebody to manage like infrastructure for many different users and make it work and make it cheap, right? That's why nobody else did it. That's why nobody else bothered to do it and why nobody else opens sourced it and definitely didn't do it with a free plan, which is, by the way, free forever. And I'm going to work as hard as I can to make this power the free plan as powerful as it can be.

**31:21** · Obviously, it's costing me money and it's going to be subsidized by people buying the Pro and Ultra. So, if you're interested in that, please go to cloudroom.dev and do that. But really, there hasn't been any software, any company that's figured this um until today.

**31:38** · So, let me explain the differences between working locally in the cloud because it's not black and white, right?

**31:44** · I think like a pretty safe prediction is that it's going to be like 9010. 90% of our work, let's say in 6 months will be done in cloud agents and maybe 10% will be done locally, right? Again, depends what type of work you do, what types of tasks you do. So I have people on my team who are literally doing only cloud.

**32:01** · They're doing only cloud threats because their work is like more research more more like you know knowledge work type of stuff and they don't need the local ever and they literally have 100% on uh cloud threats inside of cloud room. Now for me as you can see I still use local right because first of all I'm developing cloud room so sometimes I need to fix something and I need to run it as a local thread but it's not going to be you know like there is use cases

**32:24** · where local still makes sense right like I don't know maybe you want to do something highly private super private or you want to do it on your own operating system right like maybe like some Xcode development for Mac OS where Apple only restricts it to you know Mac devices only certain situations it it makes sense to run local or like a heavy rendering job and if you have a powerful like Mac Studio or maxed out MacBook Pro, it makes sense to run it on that machine because it's going to be faster than if you run it on the Linux sandbox, right?

**32:51** · But literally for 90 maybe even 95% of tasks, cloud is better and you're going to feel that as you move some of your work over. And the way to do that is, by the way, one project at a time, right? Don't try to like move everything over to the cloud. You're probably going to be annoyed. You're going to face some friction and it's going to be like a big jump, right?

**33:09** · move 10% over 20% over one project, two repos, three repos, and like every week move more and more over and see like wow it's actually it's actually possible right the the the like a lot of people I talked in the very early weeks of building cloud room they thought that their work needed local but actually as I probed more and dug deeper it I

**33:33** · realized that like it's only a limitation of existing cloud solutions right whether they used cursor or am or or Devon and they hit some limit and they felt okay well yeah that's the issue with cloud agents no that's the issue with that one implementation of cloud agents right a lot of the reasons

**33:49** · why people think they need local just means there hasn't been good enough cloud agent solution so far and actually if there is you can do that work just as well with cloud agents if not better and by the way just to be very clear I'm still highly confident that cloud room is still the best tool for local development as well. Like I'm as I'm showing you, I'm using it on many different um local threads and I'm I'm going to show you like what machine are we on right now.

**34:20** · Okay. So I want you to launch 100 different sub aents all on local and make half of them codex and half of them cloud code. Uh the codex ones make them use GPT6 Luna and the cloth code ones make them use um haiku 5.5. and just ask them to um research different competitors and just you know say the name of a single competitor but tell them to not make any changes. Don't overthink it. Just launch these 100 sub aents right now below you.

**34:49** · Sometimes you got to tell the model to not overthink it, right? So I already demonstrated how much the cloud agents can handle, but let me show you that this is still the most powerful agentic engineering tool, AI coding tool for local development as well. And a big part of that is because we built it on top of BB. So huge shout out of BB and the founder. Great tool. Um after working with it for like a month, month and a half, I decided it's time to fork it and go even faster.

**35:15** · But a lot of these foundations are like hardened are fully like I have literally hundreds of hours inside of cursor GUI. And when Fable came out, boom, there it is. Look at this. Okay. So, it launched the first u Oh, it's going. It launched the first uh batches. It's going. It's Yeah, this is this is probably going to be um I'm going to hear the fans soon because again, these are running local.

**35:43** · So, they're using my computer's hardware and CPU and GPU. So, uh it's hopefully it doesn't start lagging this recording.

**35:53** · But my point is I was using the competitors. I was like hundreds of hours inside of the Codex app and the cursor GI app which are some of the best GIS out there, some of the best experience out there. And uh as soon as I'm just going to tell it to No, actually let me let me finish it.

**36:12** · Let's let's finish it. Okay, I think my MacBook can handle it. As soon as I was running more than 15 worksheets inside of Cursor, the app was crashing. I was literally tweeting about this multiple times per day. the cursor GUI was crashing and the team I don't know at the time I think they were focused on Grockbot so they didn't really care that much but there were multiple memory leaks inside of cursor and that's like the most famous most popular AI coding tool right okay so it launched all all of them we can see there's literally 100

**36:40** · different sub aents here so I'm going to tell it all right now pause all of them right now just stop them to make sure they're not \[clears throat\] Cursor GUI had multiple memory leaks, right? Because it's like a fork of VS Code, so everything is a browser. It's not really optimized for this. A lot of softwares that were built before, you know, really the fable generation and GBD 5.6 and then Astra, they were not built for the volume of agents that people are running. And especially with Opus 5.5 and by the way, Fable 5.5 is just around the corner.

**37:15** · we're going to be running even more agents. Opus 5.5 is so fast that any work finishes fast in terms of u how long it took maybe with Astra which is slower right so I already used a lot of these tools and they have issues right so for example cursor the reason I use the cursor GUI

**37:36** · is because you could use fable you could use GBD you could use grock you could use any model but then after the acquisition it's no longer the case they're training their own models and now openi banned from using the latest GPT models. So when Astra 6.5 comes out, you cannot use it inside of Cursor, right? If you look at Codex, it's more performant than Cursor Gy, right? Codex app doesn't crash nearly as much as the Cursor Gy does, but the main issue is you can only use GBD models. Right now, Enthropic has the best models. The 5.5 series is great. Again, Fable 5.5 is right around the corner.

**38:06** · So you cannot use them inside of Codex app. I mean, it's as simple as that, right? Another issue is maybe you use cloud app right again you cannot use cloud models but you can even do stuff like this you cannot use uh you cannot control threads

**38:23** · agents cannot control different agent threads inside of cloud desktop who knows why I have no idea but it's not possible and a lot of the early beta testers coming to cloud room were switching away from cloud desktop for this very reason make sure to not launch any more agent of your sub agents and just archive all of them right I think I only told it to stop it and not archive it. Oh yeah, pause all of them. Okay. And by the way, you can do Q make your previous answer simple, simpler and shorter. So you can be queuing messages, right? What day is it today? No problem.

**38:55** · Multiple queuing messages. And if you want to present something like by the way, what is my name? Answer in short. Boom. You can do command enter and presend it. Right? So even when my queue is loaded, you can present all of the stuff you know in codex in cursor GI in cloud desktop we have it all. Okay.

**39:12** · So I want to make it clear even though cloud is in the name of cloud room and it's fully like cloud first it is still the the best uh agentic engineering tool for local and I'm highly confident in making that statement uh because we've seen that even now with like a small number of beta testers we have like pretty crazy invite rate like literally like 11

**39:37** · 11 to 15% of users brought a friend and that friend joined right so over like 25% % of people invited a friend and between 11 and 15% of pe of those actually joined which is insane for the early product like early stage startup right so

**39:54** · again everyone will use cloud regions in the future it's inevitable right you'll either be early adopter and start using them today or you'll try again in six months like the choice is yours and again I want to stress this cloud room is free and open source right you can literally go with the free plan you can even self-host it on your own hardware if you don't want to use a my solution.

**40:13** · It's completely fine. Do whatever you want. The architecture is fully open source. Also, the Gy is fully open source. Let me show that as well. Boom.

**40:20** · This is the Gy repo. Explaining some of the architecture behind teleport and how that works. Both are fully open source.

**40:27** · Apache 2.0 license. So, you can fork them, you can penetration test them, you can do whatever you want with them. And you can start on the free plan and it's going to be free forever plan. Um, and again, there's I'm going to make this clear. I'm going to let people in waves, right? So when you download it, it's going to be um local threats are going to be available right away and then it's going to be probably Q depending on how much the demand is, right? If this video gets 20,000 50,000 views, it's going to be a lot of people coming in. So I need to make sure we have capacity and we let in people gradually.

**40:56** · But uh so yeah, it could take a day or two before you get access to cloud threats on the free plan. Obviously, if you want to skip that and get instant access, both of the paid plans give you that. So again, it's free. It's open source and you can self-host it. You can fork it.

**41:13** · You can stay on the free plan forever.

**41:15** · Let me talk about the architecture a bit. Let's see. Recording for 40 minutes. So this is good because it's only for the most technical people at this point. So some of the \[clears throat\] technical decisions, right? Rust first especially for the core. U you can see 78% of it is in Rust to make it as fast as possible. Memory safe language agents love Rust. So yeah, that was some of the first things I I knew I wanted to do. build it as much in Rust as possible. Also, it's very modular. So, the GUI, the web app, and the core are split into like separate apps, basically separate code bases.

**41:46** · Uh, so yeah, I already showed you the core and the GUI. Both are separate GitHub repos.

**41:56** · And again, you can actually access this from the from the landing page on cloudroom.dev. Again, it's going to be the first link below the video. I need to drink, guys. I'm speaking for 40 minutes straight.

**42:08** · So you can access the GitHub here and get started right here and right here.

**42:13** · \[clears throat\] The GI app is as lightweight as possible. So as I showed you, it can handle hundred hundreds of threats. I I I showed you which one was it? This one.

**42:26** · Uh I showed you like 200 open. I think this one. Yeah, 2011 open thread. Um no problem. Like nothing is lagging. I can just scroll through it very easily. long chats work normally and even okay actually on top of these 200 I launched another 100 sub aents so that was like over 300 open threats running no problem no problem uh no crashes very stable uh

**42:50** · again built on top of BB so major shout out to BB let me actually um I'm just ask it give me a direct link to the official GitHub repo of BB why even search for it when you have agents nowadays right you can just have find it and give you a direct link. Boom, there it is. So again, major shout out of BB.

**43:11** · This is what it was built upon. So if you're already using BB, it's going to be very um familiar to adopt Cloud Room.

**43:19** · Very easy. You just get, you know, free cloud compute basically cloud threads on top of that. as long as a lot as well as a lot of optimizations such as you know these fast keyboard shortcuts where you can like um move stuff around and better UI and polishes because I'm very particular with the UI in UX and like what is possible and you know making sure that you can like translate for example context command from cloud code a lot of people want to use that a lot of these things we've built and u improved on top of BB over the past five to six weeks so again a huge shout out

**43:51** · of BB made it faster to use a great GUI to build on top of. So that's the beauty of the open source software. So I'd be you know if you fork I mean 46 people already forked cloud room right? So if you decide to fork it and and build on top of it um I'm more than happy with that.

**44:08** · It's advancing everybody and that's why I call it like a technological breakthrough because this makes cloud agents more accessible for everybody. something that OpenAI, Open AI, Enthropic, Cursor, you know, Devon, Cognition, all of these companies had the opportunity to do this, but no, none of them did it. So, I'm doing it myself. Again, uh sandboxes, right? We already touched on that essential architecture decision.

**44:35** · Speed matters. So, uh everything is as fast as local, you know, for power users, speed matters. So, all of that stuff is like keybind first.

**44:43** · Everything's accessible very fast. um convenient keyboard shortcuts for everything. So, I'm going to show you.

**44:48** · You can go like to the bottom fret with a keyboard like let's say I'm let's say here I can go to the bottom fret at the bottom. I can go jump back to the top fret right here. Boom. U switch that like you you can do command N for a new thread. You can like go to settings and basically keybind everything keyboards right here. Look how many different things are possible to keybind. Um, yeah, really incredible.

**45:13** · GitHub friendly, right? Everything is like compatible with GitHub. You can like import stuff from GitHub very easily once you authenticate it.

**45:21** · Mac OS and Linux first. So, I think these are, by the way, the two operating systems. If you're not on one of these, I would recommend getting at least one computer that's Linux or Mac OS. Why?

**45:31** · Well, Mac OS is just stable and Apple has the best hardware. So when people are building complex software, they they don't want to deal with some some weird operating system quirks, right? So that's why a lot of the top engineers and AI already use MacBooks and also MacBooks are just the best for um having the shared memory between the CPU and GPU. So not only is the operating system very stable and predictable and it just works, which is a very important value at. So that's the value of Mac OS, right? Stable, predictable, it always works, highly performant.

**46:02** · And then Linux just super customizable um lightweight open source um yeah with with like Omari you can see the trend of really building it as agent first so these two are going to be more popular very easy production to make um Windows unfortunately it's going to become or maybe fortunately you know it's going to become less and less popular still in enterprise a lot of big companies use it but I'm talking about the power users people on the frontier everyone uses either Mac OS or Linux so please if you don't have either of these machines pick one It's going to be a good investment for the future.

**46:34** · And uh yeah, also if you want more of the like technical stuff, what we're doing, we have a blog as well. So it's cloudroom.dev/blog.

**46:45** · Again, I'm going to link it as another link below video. So you can read more about what we're doing and some of the architectural choices we've made here and read through some of these blog posts we've written. And yes, all of them are written by hand by humans, either me, either by me or my founding engineer. So all of them are you know real written stuff. Uh let's see what else is for technical people.

**47:08** · I think that's that's the main things about the architecture. Again both the core and the and the GUI are fully open source. So feel free to you know have your agent read through this GitHub repos and understand more about the architecture and some of the technical decisions we've made. So okay let me also show you the this feature I mentioned earlier. this feature, right?

**47:27** · Very, very powerful. Simple idea, very simple and elegant idea, but extremely powerful. So, I'm going to launch a cloud agent and I'm gonna like have it do some local work and basically show that like if it needs something from my laptop, it can get it, right? So, look to my MacBook and let me know how many files are in my downloads folder right now.

**47:52** · Something like that.

**47:54** · And also we can test it on the on the some of the threats right in terms of um so okay downloads has four items whatever whatever list out the five most recent items without like leaking any private names I'm recording YouTube video right now so just if there's something private or sensitive like censor part of it but what are the most five recent files in my downloads folder on my MacBook and like how far. When were they created?

**48:28** · And actually, if we do a new one, command N, boom, we switch to cloud repo. You can say, how many um on my MacBook in the like main /code folder, how many projects do I have there? Answer in short.

**48:50** · \[clears throat\] So it cloned the you see it's cloned it from GitHub. So everything is like git and github compatible.

**48:59** · And uh since the as I mentioned earlier the sandboxes have extremely fast internet. I do recommend storing stuff on GitHub and have the agents just pull it up very quickly. So you have 85 folders in /code.

**49:13** · Okay. Roughly 40 different projects.

**49:16** · What is the total file size of all of these and these repos? Answer in short.

**49:22** · 40 of them are cloud room site copies.

**49:24** · Okay, interesting.

**49:27** · Check which of these Cloudroom site copies are actually I'm going to do even more interesting. Go into the main uh /code/cloudroom repo on my MacBook. Find the branding folder in there and find the logo, the main logo in there, the PNG file, and open it in preview for me on my MacBook. So again, this is a cloud thread. I need to stress this. This thread is running in the cloud. I just told him to I'm going to actually presend this like interrupt it, steer it.

**49:58** · I just told him to find a specific folder and a specific file and to open it. I'm having my hands off. Guys, I'll show you this cloud agent running in a isolated cloud sandbox because I gave it the full permissions right here and that's fully in your control. It can do stuff on your MacBook if needed. And again, it's just following my instructions for whatever task. If the task doesn't require it, it's never going to do it. But if it needs it, if you tell it to, it can get something from your MacBook. I think anthropic inference is slow.

**50:28** · Uh because again, Fable 5.5 is about to get released. So I'm not sure why uh Opus is so slow because this is very unusual. Opus is normally very fast.

**50:43** · \[clears throat\] We can try it maybe with a codeex. And by the way, you can just jump back. Let's see here. Five newest items, PDF document, image, blah blah blah. Okay, so times are based on Americ with soul. Let's do high.

**51:11** · Maybe Anthropic is rolling out Fable, which is unfortunate if I'm really missing it while recording. But hey, maybe a Fable video coming soon. Depends when it drops. I've seen some leaks on Twitter. Uh you never know if they're true or not. But yeah, Codex is working. So I don't know what's what's going on with Entropic.

**51:27** · But you can see now it's uh using the CloudMax skill to find to access my MacBook. Then it's going to find the right repo. And I don't even like honestly I overdescribe it. Like you can be even more vague, right? these powerful models, as long as you're using Frontier models, they'll just figure it out. If they need to do something, they can figure it out. And again, my hands are off. I'm not doing anything. I want to show you that this cloud agent running in a cloud thread can not only like find files and, you know, list out how many things are in my downloads, it can also open apps and fix stuff on my computer.

**51:59** · Again, if the permission level is enabled for that, boom, there it is. Selfopened. I was not touching my mouse or keyboard. It opened the logo on my computer. This is, you know, live on my MacBook.

**52:12** · And um yeah, this is a cloud threat, right?

**52:15** · Like say like, "Oh, by the way, what machine are you on?" Like, are you running right now just to confirm this is not an agent running locally. It's running in the cloud. I want a cloud \[clears throat\] on VM, not your MacBook. As the MacBook, okay, so yeah, I think you you get the point.

**52:35** · All \[clears throat\] right, that's the slow one. So, I don't know what happened. The the Opus one showed it as well. So, yeah, just uh to update you guys, I'm going to wrap up so it's not too long. Cloud Room is my next big bet. This is my uh full focus, literally where 80 to 90% of my time is going towards. This is my next AI startup. I'm going to be building it between San Francisco and Poland. And right now, we're hiring. So, I'm going to leave the email below the video. Um, so if you're actually interested, we're hiring like developer roles, you know, engineers, but also content roles, like YouTube strategists, video editors.

**53:06** · So, and honestly, anybody like if you're talented, if you're locked in, if you're serious about AI and you're hardworking, just email me, okay? The email is going to be in the description. Introduce yourself, give your experience, tell me what role you're applying in, be as concise as possible, okay? So, yeah, this is my next big project. Uh I'm probably going to raise the first I mean right now I'm fully bootstrapped right uh with a very lean team.

**53:30** · I don't need to raise money you know obviously my existing businesses are doing well but to move faster I'm think I'm going to maybe raise the first round in December or January. We're going to see how things go. Obviously the biggest cost here is going to be the cloud compute um by trying to make the free plan as powerful as possible providing kind of the superbase business model right superbase they have a free uh plan as well where you can store like I think

**53:56** · two different databases completely for free forever on superbase but then you know after you hit certain limits if you want to scale you buy one of the paid plans same idea is for cloud room and also it's fully open source just like superbase so to keep the free plan available and to make it as good possible. That's going to cost a lot of money. Uh so yes, I'm going to try to subsidize it by people who, you know, need more and buy the paid plans obviously, but these also cost money because, you know, we're providing a lot of cloud compute for these as well. I mean, I don't even know if they're going to be profitable.

**54:26** · We're going to see, I guess, after I launch this video once we have more usage data. But yeah, that would be the main argument for me raising proper venture capital in December or January is to support um the compute costs as well as you know aggressively hiring the best talent in the world. So again, if you're interested in joining me, the email for for that is going to be below the video.

**54:49** · So just be very concise, please, and introduce yourself. Bonus points if you include a short video recording of who you are. So yeah, um this is Cloud Room.

**54:57** · This is what I've been working on for the past five or six weeks. And and really more than that like probably this is like a combination of different projects because I was releasing like a small open source projects um underneath my private GitHub as well as the like vector labs for the past 3 months let's say and this is like the combination of that right the idea wasn't really clear what it's going to be over that period but over those uh over those weeks and

**55:23** · months it kind of crystallized into open source cloud agents and um you know giving it the name cloud So probably like two to three months of work of really different open source projects and working on the main issue of agents must be running right I had

**55:38** · this idea like the models are good enough the harnesses are good enough what's missing what is preventing us from running thousands of agents productively that's the important word is productively anybody can spin up thousands of deepseek v4.1 to just do random useless stuff right the key is to have them do real meaningful work that you would pay for useful stuff to actually take your life and business to the next level. So thousand like why aren't we running thousands of agents productively?

**56:06** · That was like bothering me for many many weeks because again with Fable and and Astra and Opus 5.5 the models are good enough the harnesses are good enough. So what is missing? The answer is everything else. All the other friction right your computer disconnects for internet your computer overheats. Agents are fighting because you're running too many agents. Your computer needs to be closed or agents stop running. Agents need to be running. This should be a crime. agents stop running.

**56:31** · All of these different reasons is why you cannot reach thousand thousand agents running productively and obviously many other reasons which we're going to solve along the way. But all of these kind of you know two to three months of effort culminated in this one idea of cloud room and again heavy testing over the last five weeks with my team and with around 20 beta testers. So shout out everybody who was a beta tester who got early access.

**57:00** · highly appreciate your feedback and obviously I still anybody watching this you guys will be the first wave of users you have the opportunity to shape this product so please send me feedback in fact there's a tool for this I'm going to show you it's called u you can just literally uh use it from any any uh

**57:18** · project you can do like report it back right here and using the feedback tool report the following thing to David the founder of cloud room you can literally just say that say like today the app was feeling a bit slow I don't know what's happening usually it's fast But today it was feeling slow for me in the cloud threats.

**57:33** · And you can tell your agent send this to David or send this feedback to David. It has a tool in the room CLI where it can send feedback to me. It goes to my postgress database where it's a table.

**57:43** · And then I have a cloud automation which runs every 10 minutes. Um it's paused right now because again I paused my main automations because they were leaking private info and like like customer emails. Um so I paused them before recording this. Normally I have like again 15 to 20 of these active but uh you can say like I send David your report cloud first sl even usually fast right and then within 10 minutes in my own cloud room what would happen is a new thread would start investigating that customer report.

**58:11** · So please anytime you have any issue or bug or error just tell your agent yo send this to David you know we encountered a bug or send this to David I have this feature idea and your own agent already knows what to do. This is really the future of product. And this is why, by the way, guys, all of you, no matter what you're building, you need to have these agentic loops and you need to start building your own software factory. And I'm going to be working hard to build the infra for that. So it's it's easy for you guys to to build these software factories and to really adopt the next generation.

**58:40** · I don't know what to call it like agentic engineering 2.0. It's really is the next generation of building software and of using agents. It's like orchestrating large number of agents, creating the logic and the rules. why they run and managing large amounts of agents without like starting each of them one by one.

**59:01** · So yeah, this is Cloud Room. It's really built for power users for this for the ultra power users, right? The super power users, the people who are paying $400, $600, $800 a month or more for, you know, codecs or claw subscriptions or cursor subscriptions, just AI inference. If you're spending more than $400 a month for AI inference, you are the target avatar. If you're a business owner who wants to heavily adopt AI across himself and his entire team, you are the target avatar. This is not for consumers. This is not for beginners.

**59:30** · You know, I'm not trying to compete with Muse or Instinct or stuff like that. Um, this really is for the heavy power users. And yeah, if that's you, go ahead and try the pro plan and ultra plan.

**59:41** · Again, as I mentioned, these two plans include personalized onboarding either with me or my founding engineer, whoever is available. And if you're on the ultra plan, you get a Slack channel with me in it. So you can talk to me directly and my team as well. So you know, any issues that you or your team is facing are going to get solved within a couple of hours. Um because I have a lot of agents running, right? So I can do stuff like that and have insane leverage on my time. So yeah, this is Cloud Room.

**1:00:08** · Again, if you want to try it out, go to cloudroom.dev. Uh feel free to try on the free plan and if you're a serious builder, go with the pro plan or the ultra plan. So with that being said, um thank you guys for watching and yeah, go and try it. cloud room.dev