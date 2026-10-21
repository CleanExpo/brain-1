---
title: "I Built A Self-Improving AI Software Factory"
source: "https://www.youtube.com/watch?v=ZDOTYfJBuLw"
author:
  - "[[Owain Lewis]]"
published: 2026-09-01
created: 2026-09-02
description: "🔥 Become an AI engineer: https://www.skool.com/aiengineer/about🗄️ Get $1M+ in software deals and all my skills: https://aiengineer.co/start👋🏼 If you're new, I'm Owain. I've been building softwar"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=ZDOTYfJBuLw)

🔥 Become an AI engineer: https://www.skool.com/aiengineer/about  
🗄️ Get $1M+ in software deals and all my skills: https://aiengineer.co/start  
👋🏼 If you're new, I'm Owain. I've been building software for 20 years as a principal AI engineer and engineering director. I run my own AI consultancy, building customer software for business owners.  
  
Get free software, code, and tutorials: https://aiengineer.co/start  
  
AI Software factories give you a repeatable way to run coding agents like Claude Code or Codex, measure what happens, and improve your agentic coding workflow over time.  
  
In this video, I break down the software factory I built with Machinist, including the control plane, workers, agent harnesses, prompts, triggers, evals, and infrastructure. I also show how I run coding agents on a private virtual machine through an SSH tunnel and use historical run data to compare models, prompts, workflows, token usage, and task performance.  
  
The goal isn't to replace local coding agents. I still prefer local agents for iterative, exploratory work. Software factories are useful when you want consistent workflows, shared infrastructure, repeatable evaluation, or the ability to queue and delegate larger amounts of work.  
  
What you'll learn:  
  
\* Software factory architecture: control plane vs data plane  
\* How workers delegate tasks to Codex and Claude  
\* Running agents securely on cloud infrastructure  
\* Using GitHub triggers and automated repository health checks  
\* Measuring task time, tokens, commands, and agent waits  
\* Using evals to improve prompts and coding workflows  
\* When deterministic scripts can replace expensive agent loops  
\* Where software factories fit alongside local agentic coding  
  
🔗 Links  
Machinist: https://machinist.sh  
  
Community members (https://aiengineer.co) can get access to the full behind the scenes guide here: https://learn.aiengineer.co/youtube/build-and-evaluate-a-software-factory  
  
#AIEngineering #AgenticCoding #CodingAgents #SoftwareEngineering #AI #Codex #Claude #SoftwareFactory

## Transcript

**0:00** · Today we're talking about software factories and how they can make your agentic coding more consistent, more measurable, and more scalable. This isn't going to be one of those hype videos where I tell you to stop using coding agents locally because I think that would be terrible advice. I'm still using local coding agents for a lot of my work. But I think there are many advantages of using a software factory.

**0:16** · One of the big challenges with agentic coding is that when you change your models, your prompts, your harnesses, or your skills, \[music\] it's not very easy to know whether those things make any valuable difference. So the advantage of a software factory is it gives you a repeatable way of measuring and improving your process over time. So in this video I'm going to break down a software factory that I built. I'm going to show you how to set it \[music\] up and configure it. I'm going to show you the architecture of a software factory. And more importantly, we're going to talk about how you can use evaluations and software factories to improve your coding process over time.

**0:44** · You can make some drastic improvements in terms of your own \[music\] efficiency and learn a lot about your own agentic coding process by following some of the ideas in this video. This is going to be a big topic. So all of the resources and everything you need to get started, I'll link for free in the description below.

**1:00** · So let's get into it. I personally think about a software factory as infrastructure for running coding agents through a defined process. So what I mean by that is you put work into the system and it will run through a defined process the same way every single time and you record metrics and data about that that particular run. So this allows you to see everything that's going on to manage coding without having to think about you know work trees and branches and how to set up the local environment.

**1:26** · You just delegate the work and the factory or the system will take care of it for you. And I think about two parts of the architecture. The data plane and the control plane. So the control plane is where you manage the work. And then the data plane is made up of the workers. The workers are essentially delegating to coding agents. They're setting up your environments. They're doing the work. So the useful distinction really is between the worker and the agent harness. So the worker lives on the data plane. You could have multiple workers across multiple different virtual machines. You could run this on a Kubernetes cluster if you wanted to.

**1:56** · So you admit work to the control plane which will queue up the work. And then the workers are just going to pull tasks off the queue and then delegate those to the right coding agents and make sure the work gets done.

**2:08** · And then the workers are going to, you know, record the results of that work and then send it back to the control plane so that you can actually see what's going on in a cycle. So the way that I personally like to set this up is using an SSH tunnel because I'm just a solo developer. I don't need to deal with any security headaches or complex infrastructure setups. I just put this onto a virtual machine. I run it on the virtual machine, but then I use an SSH tunnel to forward to access this machine. So essentially what this does is we can run our software factory and our agents on a virtual machine with no public internet access.

**2:39** · So we can have these completely secure and private, but then we can use an SSH tunnel to connect to them on our local machine. So I'll show you how that works now. So I have this deployed on a virtual machine. So I can go onto the machinist virtual machine and this is just an abundu instance. And then if I type the machinist command, you can see here we have a CLI tool that has a bunch of different options. We can run our workers straight away.

**3:05** · You can see here I'm signed in with my subscription, but the agents are running on a virtual machine, not on my laptop. So when I run this command, it will allow me to go to my browser and now access the UI. So this is the machinist UI. You can see here we have a bunch of work that's been completed, a bunch of work in progress. So you can see a list of all of the stuff that we've been working on. Uh you can see analytics here about what's going on. So you can see the average task time is 18 minutes and we have 15 million tokens used so far. I only set this up yesterday. And we have workers.

**3:35** · You could have multiple different workers.

**3:39** · You could run the workers on, you know, cloud instances, Kubernetes jobs, however you want to set this up. I only have one worker right now which is running on the same virtual machine as the control plane. This is connected and the worker will then just take the tasks and dispatch them to coding agents. If you're working on many things at once or you're working in a big team, you might want to have more workers added to the pool. And then you can see here the prompts that we're running. These are the actual agent definitions.

**4:05** · So every single task when we send a task through machinist is given to a foreman coordinator. The coordinator will be responsible for taking the task and then basically working through it in a sequence delegating the work to coding agents or sub agents. The goal here is to have this one agent spin up sub aents implement the code change and follow a defined sequence. So even down to how we manage labels. It's all configured here.

**4:34** · It's all defined. But this is the repeatable process that every single coding task will go through in the system. So as you make changes to this specific prompt, every single task that you do will be using the same prompt every single time. So this is how you build the consistency. I have two triggers set up. You can define triggers within the factory. So this first trigger will monitor the repository. So every so often it will run a health check.

**5:03** · It will scan the codebase using a cheaper model, find bugs, find issues in the codebase, and raise tickets. And then the other trigger that we have is a GitHub watching trigger. You can configure all kinds of different triggers within your repositories. And this will then monitor for a specific label on a task. When the agent sees that there's a particular label, it will then pull that work into the factory. So it's a way of getting work into the system. And so the nice thing about having a factory system like this is you get a historical record of all of the work that you've been doing.

**5:35** · And so you can see as you start to change your models and you start to change your prompts, you can see the difference it makes on the system overall. So if you want to make a change or use a different model, you can run that for a couple of days, collect a bunch of data, and then start to see what difference it makes in terms of the cycle time, how effectively the tasks are being completed. So this is kind of a way of experimenting a lot with your coding setup. So just quickly within the codebase, you can see here that we have our configuration. So let's go ahead and take a look at some examples. So this is the configuration for the server.

**6:06** · So you can see here we have the database which is just using SQite. So we have the max concurrent jobs. Then we have a forman job or a foreman agent. And this is a prompt definition. We're using codecs. And then we have a audit job as well. Again these are just prompt definitions.

**6:24** · And if we go into the worker configuration you can see here we're configuring the executors. So we're using codeex or claude and we've defined the models that are available to the executor. You can build in any executor here. You could have multiple different coding executors and you can start experimenting then with different setups to see what makes a difference. This is the foreman prompt. This is the prompt that every single task inside the system is going to be running through. It controls the workflow and it delegates work to sub aents. So we're just working on a single GitHub issue.

**6:52** · I also have a bunch of somewhat deterministic evals as well. So I can do automated checking and automated testing to make sure that the the right labels the right workflow is being followed. So you can also define a bunch of automated tests as well in the spirit of like evaluating and improving your system over time. So when it comes to software factories, you can either run your infrastructure locally or you can run it in the cloud. I've chosen to run my infrastructure in the cloud. So both the control plane and the workers are running on virtual machines. You could also run this using things like Kubernetes containers.

**7:23** · You can run these using Cloud Run jobs. You can run this in a million different ways. I like to keep it simple and because it's just me working on this, I'm using a simple virtual machine setup. If you're working in a team environment, you might do this differently. Taking a look at the pricing across all of these different providers. There are a whole bunch of options when it comes to this. I personally use Google Cloud for almost all of my professional work, but I find that the virtual machines are pretty expensive. You can see here even for like an E2 medium in London is $32 a month plus the disk usage.

**7:56** · So this starts to add up quite quickly. Whereas if you use a Hetsner virtual machine, it's significantly cheaper. So you can see here I'm now running an Iuntu 16 gig in Helsinki. So this is just a cheapish virtual machine. Like I said, if cost is a concern, you can just run this locally. You don't need to run it in the cloud. But I find running these agents in the cloud helps me think better about the infrastructure. It helps me kind of separate out my local development environment from the the infrastructure that where I'm running my coding agents.

**8:27** · So Google Cloud is where I run most of my infrastructure, but I find that the virtual machines are relatively expensive when compared with something like HTNA where you can get a bigger virtual machine for much less money. The next thing I want to show you is the idea of eval. And this is kind of where I started with this whole experiment.

**8:43** · the idea that I want to start improving my process over time and experiment with different models and see with data what's actually working. You can obviously do this with your local coding setup. So all of your coding agents will emit logs or JSON files containing a bunch of metadata that an agent can interpret. The difference here with a factory is that we're using the same prompt every single time. So every single task that runs through our factory goes through exactly the same series of steps. So this was a very simple example.

**9:10** · I just said, "Can you connect to the remote virtual machine instance, review the outputs of the latest coding runs, find ways to improve our prompt to make it more efficient in terms of token usage?" And so the agent then would SSH into the machine. It's reviewed all of the output and the data in the database. And you can see here we have a bunch of interesting data. So you can see here the the times taken for these particular issues. You can see here the number of tokens used, the number of commands run, the number of agent weights as well. So what I'm thinking now is I might actually experiment with using more deterministic Python scripts.

**9:42** · So within the machinist setup, you can run an agent, but you can also run a script. And so what I might do is experiment with something like this where we have a essentially a deterministic script that will monitor CI delegate to an agent. And this might be a lot more token efficient generally when working with agents. So by moving this to a script, it's going to be cheaper, more predictable, more testable, and gives the same structured output every time. And so I think this is something that I'm going to do next.

**10:12** · So this is useful feedback just by analyzing our runs, looking for ways to improve. Now, what I can do is go ahead and write a script to improve. So I'm going to go ahead and cut a task to do this, and then I'm just going to go and try experimenting with this now over time. So now we found a very specific improvement to my workflow. And this would improve everything about my workflow to be honest because I'm using the same coding loop on every single task every single day.

**10:37** · So if you can imagine that implementing this one change to my workflow could save me, you know, a significant number of tokens every single time I use a coding agent.

**10:48** · This is going to be a massive improvement to my overall workflow. So you can see that this could save you a ton of money, make your process more reliable. Having this ability to do this in a in a kind like a repeated way is super useful. So what I'm going to do now is add a label as before. So we're going to add a machinist cued uh label or requested label, sorry. And then we're just going to basically get the agents to go and build this for us and then start to measure and experiment and see if this makes an improvement to our overall workflow.

**11:17** · If this does make an improvement to the workflow on the factory instance, I will then also incorporate the same code, the same workflow on my local development setup as well, just day-to-day. So when it comes to software development, there's a big difference between working by yourself as a solo developer or working in a team environment. So I personally work both as a solo developer. I run my own AI business. I do a lot of side projects, but I also work in a large enterprise environment with, you know, hundreds or thousands of developers. And there's a big difference between those two situations.

**11:46** · In a team environment, I think there's a lot of benefits from having shared infrastructure where everyone is using the same workflows and systems to implement code changes. That way, as a team collectively, you can make changes to your setup, your prompts, your configuration, and those changes benefit every single person in the team. This is far better, in my opinion, than every single developer in the team. Using different models, using different harnesses, using different prompts, different skills.

**12:11** · There's no way to kind of have consistency across the team in terms of the workflow or get any kind of repeatability and it's just very hard to make improvements in that situation. With a software factory, everybody is using the same process. Any change you make to your software factory configuration benefits every single person in the team. And this is the same going back to the analogy about CI/CD.

**12:34** · It's the same idea that the system can be improved and it benefits everybody so that you have massive massive leverage compared to individual people doing everything completely differently with different agent harnesses and different skills, different prompting abilities, different techniques, etc. I much prefer this idea of a common systems approach to implementing software. So I personally found it really valuable to be using a software factory.

**12:58** · I think this idea of experimenting and trying out different techniques and seeing what works and then improving your process is probably the most valuable part \[music\] of the software factory process as well as having a very repeatable and reliable way of working with these coding agents.

**13:12** · So, I'm going to be using this in my own workflow, but like I said, you don't need to use a software factory for everything you do. If you're working on design or iterative work, it doesn't make sense to me to be using a software factory cuz you need to stay close to \[music\] the code. You want to iterate.

**13:25** · You want to go back and forth. if you want to see things in the browser and move very very fast. So I don't think that's a good use case. I think I'm still going to be using coding agents locally but in conjunction with a software factory. So I'm going to be using software factories for things like queuing up large amounts of work that happen overnight and then just delegating those and sequencing them and making sure they run repeatedly and get done. And then in the morning I can review those tasks. But any kind of work where I need to do experimentation, you know, I need to talk to an agent, think through a problem, um, anything like that, then I'm going to still use a local coding setup.

**13:56** · I hope you found the video useful. If you did, please remember to like and subscribe. It massively helps out the channel. And I'll see you in the next one. Take care.

**14:04** · \[music\] If you want to go deeper on building AI systems, using Aentic coding tools, leveling up your career as a consultant, as a freelancer, or inside a company, I cover all of those things inside my community. I've been a software engineer for the last 20 years.

**14:17** · I've been both an independent AI engineer. I've worked as a director of engineering in a large organization. And I've also freelance and build software every single day. So, if you need help with any of these things, you can check out the link in the description below.