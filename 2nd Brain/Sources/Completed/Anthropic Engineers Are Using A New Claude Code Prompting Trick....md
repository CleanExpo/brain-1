---
title: "Anthropic Engineers Are Using A New Claude Code Prompting Trick..."
source: "https://www.youtube.com/watch?v=PqlnPcae5OQ"
author:
  - "[[Dream Labs AI]]"
published: 2026-07-15
created: 2026-07-15
description: "The head of product at Anthropic just shared a simple trick that makes Claude compete against itself until it hands you the best result possible.⚡ Join the Dream Labs Community: https://app.joindrea"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=PqlnPcae5OQ)

The head of product at Anthropic just shared a simple trick that makes Claude compete against itself until it hands you the best result possible.  
  
⚡ Join the Dream Labs Community: https://app.joindreamlabs.com/join?v=compete  
  
In this video we put Angela Jiang's tournament strategy to the test live, spinning up three independent Claude sub-agents to build the same landing page in isolation, then having a blind judge pick the winner. We compare it side by side against a standard one-shot prompt so you can see exactly what the difference looks like and whether it's actually worth it.  
  
In this video we cover:  
🏆 What compete mode is and how Angela Jiang described it  
🧪 The live test: control vs tournament competition  
🎯 How the blind judging works and what scores each contestant got  
🌐 The winning page compared to the control side by side  
📊 Where this strategy ranks against loops, context and omnipresent AI  
  
⏱️ Timestamps:  
0:00 Intro  
0:40 Angela's Strategy  
1:46 Setting Up the Control  
2:23 Setting Up the Tournament Competition  
4:07 Control Results  
5:25 Tournament Results and Blind Judge Scores  
6:02 The Winning Page Compared  
7:23 Our Verdict and Where This Ranks  
  
#ai #claudecode #anthropic #aitools #aiautomation #artificialintelligence #productivity #nocode #aiforbeginners #business

## Transcript

### Intro

**0:00** · So, this is Anthropic's latest round table where the top AI engineers in the world sit down to tell us how we can get 10 times better results out of our own personal Claude's. And this is Angela Jain, head of product at Anthropic, who shared in this round table a simple but powerful tip that she believes could be a game changer. Because Angela has a brand new way to prompt Claude that forces it to compete with itself until it has the best result possible for the task you gave it.

**0:26** · So, I decided to dig deeper and put Angela's prompt to the test to see if we can 10X Claude results with one small change. Hit that like button below. Let's jump straight in.

**0:37** · Let's start with exactly what Angela says in this video.

### Angela's Strategy

**0:40** · So, for example, we've seen people do really innovative stuff where multiple agents actually compete to go try and solve the problem together. And there's another instance in which you spin up two of them and one of them generates an idea and then the other one's adversarial to it.

**0:52** · So, what Angela says, for example, if you need a website for your business, instead of going to your Claude code and just being like, "Hey, can you please make me a website with this criteria?"

**1:00** · You go to it, you put it in compete mode, then you give it the criteria, and your Claude code will spin up three sub-agents in parallel. They won't be able to see each other's work, and they will all build you the website you need for your business. And then the best thing is you have a judge. Your original Claude code will look at the three websites and see which one is best and hand you back that as a finished product with notes. You might want to incorporate little parts, maybe the footer from number two, maybe the header or the title from number one, and combine them together to get the best product. in theory, this sounds fantastic.

**1:30** · Instead of just having one instance and hoping it's the best one, you're going to spin up multiple instances and take the best from the pack. So, the odds will be in our favor that this compete function will actually get us a better product, right? Well, grab your lab coat cuz we're going to put Angela's strategy to the test. Okay, so I've opened a new instance of my Claude code and I've pasted in this prompt. So, we are This is the control of the group. So, we're not doing the competition in this one. We're going to run it against this control. So, we're basically saying this agent has to do the task themselves. Do not create sub agents. Do not create variants, judges, or critics.

### Setting Up the Control

**2:01** · The business brief is build a conversion-focused landing page for Night Owl, which is a fictional AI receptionist for independent plumbers, electricians, and HVAC businesses. The core problem that they have, we've got the product in here, what that we actually want it to do, the target customers, the call to action, and then basically a little bit about the design of the website. So, we're going to send that off as the control. And then in a second completely independent CORD code session, I pasted a similar prompt but with Angela's trick infused into it. So, you are a tournament controller.

### Setting Up the Tournament Competition

**2:33** · Create the best Night Owl landing page possible by running an independent design competition. Spawn the isolated contestants and blind judge and complete the page without asking me for creative direction. Do not design the initial page yourself. Preserve contestants in isolation and blind judging throughout the experiment.

**2:50** · Then it's the same prompt as in where she's still creating the uh auto answering machine for the HVACs and the plumbers and the sparkies, but when you come down here, you can see we are using Angela's strategy to spawn three independent sub agents using the same model, making sure they're obviously on the same model, uh complete business brief constraints, and output requirements. Then we have contestant A, an operator, and an explanation about them. A contestant B is a strategist, and contestant C is a skeptic. Of course, we've got the isolation rules to keep them all in isolation.

**3:20** · And then we go on to phase two, which is the blind judge. A non-biased judge who's going to use our criteria that we're giving it to see what webpage is the best. So, we're going to send that off and then compare our results between the control and this one. So, you can see we're now 7 minutes in. I just want to show you how this compete feature actually works. So, we have three background tasks right here.

**3:43** · If you click on it, you can see three running tasks, and you get this sidebar that gets pulled up. If you're in the terminal, they get dropped down into little dots. Contestant A is the operator, contestant B is the strategist, and contestant C's the skeptic. They've been working for different amounts of time. They've been set off on their journeys one by one.

**3:58** · And you can view the individual transcripts by clicking on that view transcript tool. But you can see they're all using their own amount of tokens. They're all using their own tools. They're all building in parallel. So, let's start with the control results.

### Control Results

**4:11** · Claude has a lot of text for us back here, some screenshots as you scroll down, but it has finished the job and made us our landing page. And so, this is what we got, which, let's be fair, it's pretty decent, especially for a one-shot on one prompt. We have the incoming call here from an unknown number and an example of how the answering machine would answer it. The some of the design things are a bit off, like here the demo up here, it's like white text on a bright yellow box is not great. And even the hover over it seems a bit quick, weirdly.

**4:41** · Um these hovers, these look good over here. Never lose a job because you couldn't answer the phone night out is an AI receptionist that answers every call day and night mid-job. So, it's got the basics here. It's also somewhat iconic or graphical over here. A lot of the times I ask Claude to spin something up and it has no visuals at all. So, it's actually mastered that. These boxes look a little bit generic, but not bad.

**5:02** · This is interesting. Here's exactly what lands on your phone, so it's an example. But it seems like it doesn't Oh, the booking confirmed worked. It's a little bit clunky. It's not perfectly smooth.

**5:14** · It does actually play a call, which is kind of cool, but I don't know if we need too much info. Powerful software but you're still the boss, which is a little bit texty, but not bad down to the footer. So, I mean, AI is powerful, and this is a solid sales page. But what if we had three AIs running in parallel?

### Tournament Results and Blind Judge Scores

**5:31** · What would they create? Our Angela strategy, the tournament competition, has also finished. So, you can see we've got three results. I've still got the screenshots here, and it went into phase two, which was the blind judging. So, the blind judge has returned with a rigorous verdict. It's called candidate A operator 91, candidate B, which was the strategist at 93, which ended up being the winner, which I'm about to show you in a second, and candidate C a skeptic 92. So, you can see the strategist won by one point.

**5:56** · So, it's not a crazy difference in how good the pages were, but the real trick about this comes in when the championship gets to revise their website based on the judges feedback. So, you can take the best of the two losing pages and merge it in or even just be like, "Oh, the judges just like, "Oh, this wasn't good enough in the winning page. Can you change this?" And we can get that score up to a 98. And so, this was the tournament winning page. Where we have a little night owl logo up here. We actually have a favicon on the website.

### The Winning Page Compared

**6:26** · You can see the here the 60-second demo is a a way nicer color with the black text, which you can actually read. You can see the phone in the header is actually interactive and will take you through an example on what the uh AI answering machine will do. Um you can actually hear it. It's got what we do up here. AI receptions for plumbers, electricians, and HVAC. We got a nice background on the header here, where this one obviously was just a plain blue. Uh here the 60-second demo. Hear how it works. You can see much more graphical here. Uh and it's subtle, but it's so much better, in my opinion.

**6:56** · And I also think that Angela's \[snorts\] right that there's a lot less waffle on this page and it's sort of honed down what is important. So, it answers, it qualifies, it books, it summarizes. It doesn't go into these long, big, texty paragraphs like the other one did.

**7:10** · Here's a cool summary of what you'll get. You can play the recording, open in a calendar. Nice and interactive. We've got some nice interactive buttons over here to know that we can set up in our rules. And then that's the footer right here with a nice moon icon. So, a few thoughts on this. I believe the website and the page was much better, but it takes a lot longer and it also takes more tokens. So, I would save a competitive tournament for something that's really meaningful for your work.

### Our Verdict and Where This Ranks

**7:33** · I also think as the models get better and better, it will become less impactful on the results, but it's not harmful for us to go and test if there's an important thing that we're working on. So, this strategy is impactful. I give it about a 90, but it's not as impactful as the omnipresent setup. It's not as impactful as the supercharging your AI with context, which we've also tested. And it's nowhere near as powerful as Boris Cherney's loops. So, we're going to rank it fourth on our strategies that we've tested.

**7:58** · And we are constantly testing the best strategies from the top AI engineers and the top business operators in the world inside our Dream Labs community so that we can be using the cutting-edge systems, the same ones that the top people are using, so we can 10x our Claude outputs and crush our competitors. If that sounds good to you, come and join us. The link is in the description below in our Dream Labs community, where you literally can get one-on-one support from people like me and our head AI researcher. And if you're okay just using Claude out of the box, keep enjoying the free content.