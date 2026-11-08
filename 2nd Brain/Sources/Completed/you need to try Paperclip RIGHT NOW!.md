---
title: "you need to try Paperclip RIGHT NOW!"
source: "https://www.youtube.com/watch?v=7RVf25Rg0Mc&t=301s"
author:
  - "[[NetworkChuck]]"
published: 2026-09-24
created: 2026-09-25
description: "Try Flare for free: https://ntck.co/flareI gave my AI agents a company with Paperclip. Paperclip is an open-source app for managing a team of AI agents, with shared goals, assigned tasks, budgets,"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=7RVf25Rg0Mc)

Try Flare for free: https://ntck.co/flare  
  
  
I gave my AI agents a company with Paperclip. Paperclip is an open-source app for managing a team of AI agents, with shared goals, assigned tasks, budgets, and human oversight. Their first job: figure out why flushing the studio toilet keeps disconnecting everyone from the NAS. I hired a Claude Code CEO, brought in my existing Hermes agents, and added Codex and agents running local models to build an IT department that can actually work together. Then I handed them the ticket and watched them investigate my real network, question each other's work, and come back with a verdict I still want to blame on the toilet.  
  
In this video you'll learn how to install Paperclip, connect remote Hermes agents, build a team across different AI harnesses, automate checks with routines, and use approval gates and watchdog agents to review decisions and check whether stopped tasks are genuinely finished or blocked. Whether you're trying your first AI agent or already juggling a bunch of them, we're taking those separate chat sessions and giving them jobs, managers, and a shared place to get things done.  
  
Join the NetworkChuck Academy!: https://ntck.co/NCAcademy  
  
RESOURCES / LINKS:  
my guide: https://github.com/theNetworkChuck/paperclip-guide  
📎 Paperclip: https://paperclip.ing/  
💻 Paperclip on GitHub (star the repo!): https://github.com/paperclipai/paperclip  
📖 Official Paperclip documentation: https://docs.paperclip.ing/  
📺 Set up your own Hermes agent: https://www.youtube.com/watch?v=QQEgIo4Juxg  
  
  
  
FEATURING:  
👤 Dotta (creator of Paperclip): https://x.com/dotta  
Site: https://paperclip.ing/  
  
\*\*Sponsored by Flare  
  
SUPPORT NETWORKCHUCK:  
☕☕ COFFEE and MERCH: https://ntck.co/coffee  
  
  
READY TO LEARN??  
🔥🔥Join the NetworkChuck Academy!: https://ntck.co/NCAcademy  
📚 CCNA Course: https://ntck.co/ccna  
  
FOLLOW ME EVERYWHERE:  
Instagram: https://www.instagram.com/networkchuck/  
X/Twitter: https://x.com/networkchuck  
Facebook: https://www.facebook.com/NetworkChuck/  
Join the Discord server: https://ntck.co/discord  
  
Some links in this description are affiliate links. If you buy through them, I may earn a small commission at no extra cost to you. #sponsored  
#paperclip #aiagents #networkchuck

## Transcript

### Paperclip: managing my AI agent company

**0:00** · So, we're all using agents, right? Lots of agents. Hermes, Codex, Claude Code, Open Claude. In my company, I have eight. It's great, but managing them, that's hard. How does everyone talk to them? Can they talk to each other? Who does what? Who's keeping track of that?

**0:13** · And what about security? We've seen attempts at this, but it's really not it. But, I think I found something that is. It's called Paperclip. It's a meta harness. You bring Claude Code, Codex, Hermes, Open Claude into Paperclip. By the way, this is Doda, creator of Paperclip. This is also the first time he has shown his face in public. Our first interview looked like this. But, he's pulling a dream so he can put a personality behind this project. In Paperclip, your agents become employees.

### Dotta's face reveal and how Paperclip agents work together

**0:37** · You give them managers, you assign them tasks. They can talk to each other, but it's not what you think. It's through the task, intentional and focused.

**0:45** · I haven't seen a lot of super value out of like agent conference room or an agent town where you just set your agents to sit there and talk to each other.

**0:53** · And it doesn't matter what harness you have. Everyone can be brought into this company. Isn't that amazing? And by the way, my agents have stand up with each other every single day, and it's awesome. So, in this video, we're actually going to solve a weird problem I have. So, here at Network Chuck Studios, anytime someone flushes the toilet, everyone is disconnected from the NAS. Me, the editors, I don't know.

**1:14** · It's so strange. So, to solve this, we're going to do something I've been trying to do for a long time, set up my agentic IT department. All AI agents. Network and systems engineers, storage, security, a legit company running on Paperclip. Get your copy ready. Let's go. Okay, we're setting up an AI company from scratch. Here is our battle plan.

### The battle plan: local installs, VMs, and remote agents

**1:36** · Now, listen, even if you don't have a company you want to start, this is actually pretty fun to play with. With Paperclip, you do need something to run it on. Where are you going to put it? In most cases, if you just want to try this out, the computer you're using right now. If you're using Mac or Linux, or WSL2 on Windows, that's probably the fastest way to get spun up and just start playing with it. If you want to commit, do what I'm doing. Put that sucker on its own server. This could be a virtual machine, like on Proxmox, or a VPS in the cloud. I'm going to show you both, and by the end of this video, you're going to have your very own paperclip company running agents. You want that, right? Yes, you do. Let's take a sip of coffee real quick.

**2:06** · All of us together, you ready?

### Meet the AI IT department: Ron, Fred, and George

**2:11** · Now, here's my absolute favorite part about this. For my employees for my IT department, I'm bringing in three Hermes agents. Ron, the CTO, Fred, the network engineer, and George, the storage engineer, for obvious reasons. Now, here's why this is amazing. These Hermes agents, they're pre-trained. They already exist.

**2:28** · They live on their own VMs, and they already have every skill they need to help me solve my problems. They are fully functional employees. I just hired them off LinkedIn, essentially. So, we're going to set up paperclip, we're going to hire our employees, which just sounds so fun. Which the uh org chart will be like this. Ron, the CTO, Fred, and George report to him, and then just above Ron, I'm actually going to hire a CEO, which I'll actually have running Claude Code, and not Hermes. And just for fun, I'll hire some more employees, too. Probably a security engineer running CodeX, and let's say a helpdesk engineer running a local model.

**2:57** · Once we've hired our team, we will then assign a task, a task to solve our toilet problems, and we'll watch them go to work. Now, I want you to pause here for a moment and think about what we're doing here.

**3:09** · We're harness maxing. No matter what new harness comes out or model, paperclip is a meta harness. We can bring any other harness or model to it. Paperclip can use it. Paperclip is our company, and it's a company that can run the greatest and latest models, and the greatest and latest harnesses, and all the features they come out with. Just think about that. Doesn't that make you excited to try this? It does. Coffee break.

### What Flare found about my exposed credentials (Sponsor)

**3:31** · Okay, so this IT department's going to take care of what's inside my network, but what about outside? What about things that are already exposed about me and my company? Have I already been hacked?

**3:40** · That's where the sponsor of this video, Flare, comes in. Don't you dare click away. This is actually really cool. I know you're tempted. Get your finger off that right now. Take a sip of coffee and enjoy some cool stuff. Flare is an identity-focused threat intelligence platform. It's going to watch the dark web. It's going to watch Telegram, the hacker forums, and it tells you if your company's stuff has been out there. Credentials, access, sensitive files.

**4:02** · And I plugged my stuff in. They let me try it. Oh, it's so bad. Like I'll be the first to admit I probably don't have the best opsec, but I'm not that bad, right? No, I am. It's bad. Can I I'm going to show you a little bit of it. Right here.

**4:18** · Check it out. 76 leaked credentials, ransom leak, 390 chat messages, 23 look-alike domains, 32,000 infected devices. Now, what does that mean? I didn't know at first. It's actually crazier than you think. This infected devices thing is actually real people. People who have signed up for my academy, and their credentials have been leaked. Now, it's not like my academy got hacked. The academy's fine. But it's that these people and their credentials have been stolen. They're sitting on Russian markets in Telegram right now.

**4:48** · 10 bucks a log. One of those machines had 300,000 saved passwords in it. It found Telegram bots with cookie sessions from my academy people posted on the dark web, which means you don't need credentials. You just use those cookie sessions. Skips two-factor. So, listen up. We know how breaches happen now. It's not a mystery. Attackers don't hack in. They log in. Infostealer malware grabs everything. Passwords, session cookies, MFA tokens.

**5:13** · 54% of ransomware victims had their info sitting inside stealer logs way before they ever got hacked. And most companies take 36 hours before they even notice something has happened. Attackers only need 48 minutes. But with Flare, you realize things happen within seconds.

**5:31** · They have real-time detection, and actually checks against Entra ID whether an account is actually real and active, and it can kill a session before anyone opens a ticket. Look, I'm a business owner. I know how it feels to be sitting here wondering, am I about to get hacked? Have I already been hacked? What's going on out there?

**5:48** · Try Flare out to see where you're at.

**5:50** · Get a baseline. See how they can help you. You can try Flare for free at my link below and you'll get a chance to see what attackers see. So, a massive shout out to Flare for sponsoring this video and also what I'm excited to try here in a moment. I'm going to connect this sucker to Paperclip. There's an API. I want to have my agents handle this stuff for me.

**6:08** · Step one, let's install Paperclip and it's going to be fast. Here I have my Ubuntu VM and I'm going to install it with two commands. And it should be pretty similar whether you're on Mac, Linux, or WSL 2. Detailed steps below. First, we'll download the installation script and then, second, we'll run it. Little coffee break while it's running.

### Installing Paperclip on an Ubuntu VM

**6:25** · Now, because I'm installing Paperclip on a VM, I'm doing the advanced setup. For most of you, quick start is the way to go. So, I'm going to jump through a few of these settings. I'll make sure I can access Paperclip over my local network without any issues and then get that bad boy started up. Okay, our install is done. Now, for you, you'll have to go out to localhost or your IP address or maybe your domain name if you set it like me and make sure you're going to port 3100. And then you'll onboard your company and set up your first account.

### Hiring Dumbledore, our Claude Code CEO

**6:48** · What should we name our CEO? Dumbledore. Duh. But for my CEO, I want to run it with Claude code. Now, keep in mind, Paperclip itself is not an agent harness. It's a meta harness. So, as we set up Claude code or Codex, that's going to actually be running on that Paperclip server.

**7:06** · Or if you're installing Paperclip on your machine right now that you're using and watching me on, it'll run on that machine. So, I'll choose Claude code per our plan.

**7:14** · It said already.

**7:15** · But But I got a bunch of error messages. What happened? I don't know. We'll figure it out in a second. But look how cute Dumbledore looks. Oh my gosh. Get started. Now, it's going to fail because I haven't installed Claude code yet. But this is your first glance at Paperclip. I just hate it's going to be on a failed thing. Let's go to our inbox.

**7:34** · Failed. Let me install Claude code on that box real quick. Just copy and paste the command. We'll run Claude code.

**7:41** · Get logged in. And with it we can now go back to Paperclip, and hey, what do you say we click on retry right here?

**7:50** · And I'll go back to the dashboard here. Not sure what's happening. It's running Paperclip onboarding. Oh, there's the task. So, let's click on the task. Welcome, I'm Dumbledore, your first agent teammate. Oh, it's actually going to walk us through the onboarding. So, what you're seeing right here is actually really neat. It thrusts us right into a task. Notice we're on the tasks side or tab of the work.

**8:11** · And we're here. Look at the commands it ran. It's running a lot of commands here. And it finished. And now we have an inbox item. Let's go see what our inbox is. Okay, Paperclip onboarding, click on that. Now, as soon as you set up your company, your CEO's going to be like, "Hey, let's go. Let's onboard. Let's actually make some things happen." It'll do a little questionnaire for you.

**8:28** · I don't need that right now. I know what I'm going to do. So, I'll skip that and just get straight to hiring my employees. First, we're going to hire our CTO, Ron, our remote Hermes agent. So, really, all I have to do is copy this prompt and feed it to my first Hermes agent hire, which would be Ron.

### Bringing remote Hermes agent Ron into Paperclip

**8:42** · Actually, I want to give him a message cuz like he knows me. So, this point, I'm just waiting on Ron to come to the door. And he does. I get a request to approve Ron's hire.

**8:51** · And when I click approve, boom, he's hired. He's an employee. Now, notice what Ron says to us. He's like, "Hey, I'm waiting on board approval." Who's the board?

**8:59** · That's you. Look at us on our company. We're the board of directors. Look how far we've come. That's where we sit in this Paperclip organizational hierarchy. Our agents are the employees. Whoop, we're up here. We're calling the shots.

**9:11** · Here, what you're about to see is one of the most powerful parts of Paperclip, and it's how we talk with our agents, how we interface with them. And that's through tasks. Now, we're about to assign our toilet task. But first, I want to just test this and make sure it works. Cuz so far, we haven't even talked to our agents, and our agents haven't talked to each other. We're going to do both of those right now. So, we'll set up a task and assign it to Dumbledore. Just to say, "Hey, why don't you talk to Ron? Test Ron, make sure he works." So, we'll set up our task and go. And within moments, watch what happens here. Boom, Dumbledore assigns a task to Ron. And that right there is our first moment where we talk to an agent and then an agent talk to another agent.

### My first agent-to-agent task delegation

**9:44** · And they're both working here. Dumbledore is actually waiting and then when Ron finishes his task, Dumbledore is like, "Hey, we tested, we're good."

**9:51** · Isn't that sick? Now, some movie magic's about to happen. I'm going to hire George and Fred. You ready? Set. Boom, we've got Fred, network engineer, and George, storage engineer. Look at our org. Look at that. I'm actually going to have Dumbledore hire the other employees. So, I'll set up a task for each one and just go. Put Dumbledore to work. And also while we're here, notice the different options we have in a task.

**10:13** · We have different modes, we can set projects, we can do lots of stuff. Anyways, Dumbledore is working. All right, we got all the agents hired. Check this out, my org chart. We got George and Fred on Hermes. Arthur Weasley, which I did not choose that name. I love that the agent chose that. He's on Codex. Watchdog is on Pi.

### Hiring Codex and local-model employees

**10:42** · Help desk is on Pi. And by the way, Pi is another harness. And I chose that because it's pretty good with local agents. I'll show you what model they're running here in a second. Then we got Mad-Eye Moody, our security reviewer. I love that choice, on Codex. And finally, our scanner on Pi. Now, we're almost there. We're about to assign our toilet task and solve all our toilet problems.

**11:00** · But first, look at this. You don't even have to come to this Paperclip interface. You can actually talk to your agents and they can do stuff in Paperclip. Like I'm asking Ron right now to assign a task to Mad-Eye Moody through Hermes. This works because they all have a Paperclip skill. Isn't that awesome? Also, look at this organization stuff. We got an org chart, of course. Activity. We have timelines.

**11:18** · Everything's trackable, everything's traceable. And that's important when you're about to solve a big toilet problem that we're going to solve right now. Get your coffee stinking ready. Let's assign that task.

**11:30** · Uh first, I'll actually set up a project for our toilet issues. I imagine there might be a lot of tasks that are going to go into this project to find to solve it. So, we set up our project and then I'll set up a task and put it in that project. I got all the details here, everything I know about the issue so far.

### Giving the AI team the toilet and NAS ticket

**11:44** · I'm going to give it to Dumbledore and say, "Go, buddy. Figure this stuff out for me. Please help." And he's off to the races. And there he goes. Now, Dumbledore actually does something here I did not expect. He used an experimental feature I enabled called cases, which might be live right now. He creates a case for us. He's on the case. Oh, things just started happening. He assigned out all the tasks to everyone.

**12:04** · Arthur's got something, George, Fred.

**12:06** · That's awesome. Let's look at the main task. And I think we can go up here and view at the top we have like options to do things with that task. I click on these little buttons here. Let me zoom in a little bit. I can pause subtree, cancel, hide the task, click on properties. I can see a lot more things going on with this. We got blocking tasks, parent tasks, reviewers, approvers, monitors, watchdogs, cases.

### Watchdogs, approvers, and blocked tasks

**12:29** · Dude, are you seeing the power of this?

**12:31** · Now, one thing to note, what's really cool about all this is that if any of these agents have an issue, they run into a block or something, they're not going to come bothering me with it immediately. They're going to kick it back to Dumbledore. It's like, "Dude, it's not working." Dumbledore is going to work on it. If he can't solve it, he's going to kick it back to me. Board member. Check this out, the scanner's being used, which his only job I think is just to scan the network. That's cool that that happened that way. Full transparency, I think they're figuring it out, but they're figuring it out. Things aren't running perfectly.

**12:59** · Like this guy, he keeps timing out. I think. But he's scanning, he's finding stuff. I mean, look at that. I mean, he's doing good work. Looks like Fred just finished. Now, while we're waiting, I want to show you something that I hadn't talked about just yet. Over here on the left, under work, you'll also see something called artifacts. What is that? Let's jump in there.

### Inspecting agent artifacts and the network map

**13:17** · Artifacts is anything that the agents end up making. For example, uh let's go to map the studio network. Fred made a report that I can download and take a look at. Actually, let's take a look at the uh markdown file I made here. And I'm going to have to hide a lot of this, but he did find a lot a lot of stuff and figure some things out. I mean, look at this.

**13:39** · He's logging into my switches. Making things happen. And now all these agents are going to work together to figure this out for me, hopefully. Okay, something cool is kind of happening right now. Arthur Weasley built a harness to capture when something happens, and then he assigned a task to Mad-Eye Moody to review the security.

**13:56** · Okay, they finished and now I have apparently a decision to make. And also I want to point out that if I go to cases, cases, I guess, closed.

**14:07** · Is that how we say it? I don't see the case anymore. Okay, so let's go to decisions and see what we got. So he's got one question and what he'd like to do next. This is Dumbledore talking after using all the agents to figure stuff out. When the nest drops, does everyone lose it at the same instant or does each person lose it at their own separate moments? Same instant. And question two, he said one question.

### Reviewing decisions from the network investigation

**14:25** · Liar. Okay, question two, control flush test. Nah, they're not all here. It only happens when they're all here, which is weird, I know. That's another part of the mystery here. Replace the optic. I want to say other. And I'll say I suspect it's the optic.

**14:40** · Let's just see what the report says and I may replace them today. Then question three, if you approve the flush test. All right, sending it to Dumbledore now. Now while he's thinking, I want to go to the timeline to see how this looks. Um a lot more stuff going on today.

**14:58** · Let's zoom in.

**15:00** · Look at all that. Oh, I love it. I love the tracking. Let's go look at the artifacts. I think some cool things were made while we weren't looking. Um artifacts. Ooh, an audio or a not an audio, a studio network map. Let's take a look. Wait, where did it go? How do I view it? Okay, it took me to the task. That's annoying. Oh, open it. Oh, there we go.

**15:20** · I've probably got to have to hide this from you, but this is very accurate. So, leading a fault signature is that my SFP on my Mac logged six link up down events today, and storage shows no matching events. So, it's not storage. Okay, stuff's happening now. Um he has signed a lot more things out. He's having Fred look at spanning tree and Mac table flashes.

**15:46** · Having Ron correlate some stuff and checking on NAS clients do they all disconnect at the same time? Oh my gosh, this is so cool. Okay, I got another decision to make here. They're still working though. They're still going.

**15:57** · Uh do I want to replace the optic today?

**16:00** · Um I think Ron's investigating thermals right now, so I'm going to replace it, but hold until that report. Skip the flush test. Uh when failovers happened yesterday, that's news to me. What the heck? Yeah, open a ticket for it. This is already paying dividends. I love this. Now, while Dumbledore's still working, I do want to show you one thing. Routines. Routines are actually pretty sick. Let's create one right now.

### Scheduling a storage-check routine in Paperclip

**16:25** · You can think of a routine like a scheduled task, right? It's going to run on a schedule that you set, and we can do a ton of things with this. It's actually pretty powerful. Uh let's go ahead and create one. Got the option up here at the top right, create routine. And I'll do something basic just to illustrate what we can do.

**16:40** · Check storage. And I'm going to voice dictate this because I'm lazy. Every day, check the storage on the SEF server and check for any health issues. I'll have you report back the amount of storage we have left. And if there's anything that's low, you need to create a decision for Chuck.

**16:59** · Okay, I would make that obviously a lot better if I had time, but let's make it Fred responsible, no project. Uh we have some advanced stuff. Not worried about that. Ooh, Dumbledore finished. He already finished the failover stuff anyways. Creating the routine. Then we have triggers to make this thing happen. Oh, we also have secrets and variables. We can't do that. Can't do it right now. We got to focus.

**17:20** · So, our triggers, I could add a schedule. It's like every day at 10:00 a.m. Add trigger. Boom. It's active. It's saved. If I go to routines, I see it sitting right there. You can also run it at any time. By the way, this is how I run my stand-ups. Run now. Run the routine. And Fred's running. Dang, Fred already finished the storage check. I got my decision in here.

**17:41** · SSD tier capacity is low. Only 20 terabytes available, which sounds like a lot cuz it is a lot. Why is it so low? I can review and plan SSD capacity relief. I'll defer for now. But, how cool is that? Now, did the network drop issue finish? I think it did. So, this is like Dumbledore's last answer. Final report.

**18:00** · It's right here. Okay. So, it's not the NAS, not the router, not spanning tree, blah blah. And importantly, it's not one bad port dragging the others down. Okay, this is getting interesting. NAS never went down. Neither did the router, MicroTik device switch. Nothing was changed in any machine. They went deep. Look at this. So, their honest report is that they can't name the trigger.

### The agents' first report: the NAS never went down

**18:23** · So, not established that it's the toilet. A flush does fit everything we see, though. But, so would a door, HVAC compressor cycling, or someone's chair hitting the cabinet near the patch field. But, I do want to point out, it did say a shared external physical event drops four specific fiber runs on flue powder, which is my switch, within 2 seconds.

**18:44** · 36 times in the retain week. But, this is sick that we got all this data. And you know what? It's all stored here within the company. It's all like artifacts. It's all findable and traceable by every agent. And right now, Ron's working on the other issue, which is cool. Okay, some time has passed, and the issues still persisted, but now I have a real verdict. I was tempted to let this issue just kind of go, but no.

### The real network verdict: failing fiber links

**19:07** · It got annoying. Like, literally today I I in a meeting. Boom, my connection goes down. I stop and I walk out and I go, "Did someone just flush the toilet?" And Mike was like, "Yeah, it was me." Mhm, it's still here. I'm not crazy. So, I had them dig deeper and this is the official verdict. It's not the toilet. I don't believe him though.

**19:29** · And it's not a mystery. Then what is it?

**19:32** · Four links on flu powder have been broken for 15 months. Flu powder is my MicroTik switch we're talking about. Anything that disturbs the building knocks them over. Nothing else in that switch ever notices. So, my theory, when someone flushes the toilet and specifically Mike, cuz Mike, you always know Mike's around because he's always banging stuff around. He's he's Mike.

**19:53** · I think when he uses the bathroom he flushes it very forcefully, he opens the door very forcefully, and that motion causes something in the adjacent room where my server room is to jostle things. But that alone is like, "Okay, but how does that Why just those four links?" It's two faults stacked on top of each other. Ports 3, 5, and 13 and 19 have no margin. They lose sync 56 times a day. Port 5 is logged 20,052 link downs since the switch has booted. A comparable port has only done 123.

**20:22** · I think they're clocking at like 40 something out of odd disconnections a day. And dude, I know my editors are cursed, but they're not flushing the toilet 40 times a day. And something occupancy linked, meaning like people being there, knocks two to four of them down in the same second, seven times every working day between these hours. So, only four of the ports are close enough to the edge to fall over. So, what is it? What do I do?

**20:50** · It comes down to the transceivers. So, I have these SFPs. They are these third-party SFPs I bought off Amazon fairly cheap. I bought them in different batches over time as I've added more employees. And apparently the The ports are all in one of the batches.

**21:08** · Whatever this is, this batch has a 50% in-service failure rate, and every port we've chased is in it. So, the answer is this. I actually bought some brand new SFPs. These are not third-party. If you look at them here, they are MikroTik branded SFPs.

**21:26** · I only bought three. Actually, I can already tell these feel good. So, the solution, the real solution, is replace the modules and patch these guys. Different vendor, different batch. I went with the official vendor. Let's go replace them right now. All right.

### Replacing the suspect SFP modules

**21:42** · Let's go.

**21:46** · Hey.

**21:48** · You may get disconnected for a moment while I replace some stuff in there.

**21:53** · In the toilet room?

**21:55** · Yeah.

**21:56** · Okay.

**22:10** · Okay, I did it.

**22:13** · Wasn't this whole thing just crazy?

**22:15** · Like, we set up a company, we had employees, they were doing work, they were talking to each other, commenting on the each other's tasks, and they were all simultaneously working to solve this problem. Gosh, who wrote this? I still think it's the toilet. The correlation still so strong. It might be surrounding the events surrounding the toilet thing, but I still think it's funnier and too coincidental for it not to be the toilet flushes.

**22:46** · It's a better story, anyway.

**22:47** · We'll see if this solves it. I'm going to let it run for a week or two before I say done, this is a verdict. You have to subscribe to find out if that is indeed what solved my toilet problems. Now, could we go deeper and try to do some environmental testing around it? Try to, I don't know, do some crazy stuff like electromagnetic whatever. Sure. I don't have time for that. And why do these all come in different packaging?

**23:14** · Maybe I'm screwed. I don't know. Now, I know you probably thought I forgot about this, but I didn't. During that Flare ad that you watched in its entirety, right? I said I was going to connect Flare to paperclip. And I'm going to do it in kind of a fun way. So, first I'm going to have Dumbledore hire somebody cuz now I'm so lazy. Hire this dude, Dumbledore. Have him use clock code opus five. So, check this out. I'm going to go to settings, go to secrets, create a new secret, call it Flare API key, paste it, and create it.

### Connecting Flare to Paperclip and hiring Filch

**23:43** · And I'll give it access to my agent that I haven't created yet. And then I'll finish creating our agent that we were creating before with that task. Dumbledore's got this. Go, go, go. Oh, snap. I was not ready for this. He already hired Filch. He's going. I don't think Filch has access to my secret though. Let's go back to the secrets. Filch, let me give you a secret, dude. Here you go, Filch.

**24:07** · Add. Okay, Filch has it now. That's actually really sick. I just gave it to you, buddy. He's saying fail. I gave it to you. It is here. You don't have to worry about this. I'm going to verify if it's actually in his secrets. It is. It shows up right there. That's awesome. He also has a Flare skill that I created without you looking. And we'll see what he comes up with. Okay, I got a decision.

**24:29** · Uh oh, he's like, "I'm missing it." Flare tenant ID. I didn't set that. Yeah, that was my bad. I didn't set that. But they already knew it, and that's so cool. New secret. Flare tenant ID.

**24:42** · Create.

**24:43** · Give it to Filch. There you go, Filch. Go to my decisions. Both set. Run the sweep. Boom. This is actually pretty fun. Credentials are present. Reading the skill. All right, we'll wait till he's done. Okay, I didn't ask for this, but Filch found stuff and he's got Ron doing some forced password resets on things. He's got Mad-Eye Moody checking some stuff.

**25:04** · What did he find? Short answer is he found a lot and he assigned lots of tasks. You got Mad-Eye judging. I don't think Ron has the ability to do that. So, let me show you this actually real quick. If you're like, "Oh, they shouldn't be doing this task. This is crazy." You can go over here and like pause the work. So, like you don't need to do this.

**25:22** · Pause it. Also, one more thing. Just one more thing. If I go to my org option here, notice at the top I can import or export my organization. So, everything we've done here, everything, every agent, every routine and task attachment we can export that. This is ours. This is our company. We can export and import somewhere else.

### Exporting your Paperclip organization

**25:48** · Oh, man, I forgot to show you how what I do my stand-up everyday. So, I do have another paperclip I've been running for a while. Oh, and Oh! The stand-up is running right now because it's 5:00. Uh literally happened. So, all my agents are running their stand-up.

### My AI agents run their daily stand-up

**26:06** · It's actually a routine and each agent will go through and talk about what they did that day. They will also talk to each other if there's anything that's not clear about what they heard from other people. You know what? I forgot to mention I have an agent named Luna.

**26:19** · She's my thumbnail agent. I have 10 agents in this. I'm going to show you the result of the stand-up. And it's actually been a pretty light day because it's a holiday and only I've been here working. Ah, so here's what I was waiting for right here. There's a Q&amp;A between some of the agents because they had questions about what each other were doing. I check that out. Here's a a question Taylor had for Hermione.

**26:40** · Look at that. Taylor's trying to make sure that we have backups for our footage because we have restream recordings being expired. How sick is that?

**26:48** · Ooh! I love that example.

**26:51** · Here we go.

**26:52** · I got to find that brief. Yeah, and they did all the work. It's super cool. Let me know what you think of Paperclip in the comments below.

**26:59** · Are you going to use it?

**27:00** · Are you going to star that repo cuz you should cuz uh Dota is amazing. And please let me know what other things you want me to try, what other harnesses or AI tools out there that you think are interesting. Maybe you have one. Comment below. That's it. That's all I got. I'll catch you guys next time.

### A prayer for you

**27:17** · Hey, you're still here. At the end of my videos, I like to pray for you, my audience. I put it at the end cuz I know prayer isn't everyone's thing. But if you made it till the end, that's not an accident. Chill out with me for a little bit and let's um let's pray. Let's go with it. 1 2 3, pray.

**27:34** · Uh God, I ask in your name that you bless the person on the other side of this camera. That you would help them right now with any stress or anxiety they have. I know for me today, I had a ton of anxiety. And just praying through that, giving it to you, Lord, helped me so much. So God, I pray peace and stillness over the person on the other side of this camera.

**28:00** · Peace still peace and stillness over you right now. Whatever is bothering them, whatever is controlling them, whatever is overwhelming them, let it become small in their mind. Let it become manageable. Let them just sit down with it and write it down and and turn it into smaller pieces that won't overwhelm them. And just Father, give them peace beyond all understanding.

**28:23** · I thank you for who they are and what they're about and that they're passionate for IT and just continue to just make them excited for this. Uh light them up, God.

**28:35** · Give them opportunity.

**28:38** · I ask this in your name, Jesus. Amen. All right, that's it. Thank you for letting me do that. That's all I got. I'll catch you guys next time.