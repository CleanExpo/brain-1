---
title: "Claude Code Makes Cinematic AI Ads From Any Website"
source: "https://www.youtube.com/watch?v=ZwgUSt72hw0"
author:
  - "[[Duncan Rogoff | Learn Claude Code]]"
published: 2026-06-30
created: 2026-06-30
description: "Get the skill. Learn Claude Code. Only $9.👉 https://www.skool.com/claudecodeclubSummary ⤵️Think AI cinematic ads only work for physical products? Think again.In this build, I take the Claude Cod"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=ZwgUSt72hw0)

Get the skill. Learn Claude Code. Only $9.  
👉 https://www.skool.com/claudecodeclub  
  
Summary ⤵️  
Think AI cinematic ads only work for physical products? Think again.  
In this build, I take the Claude Code + Higgsfield workflow I used for product ads and retool it entirely for SaaS — no physical product, no hand-held item, just a website URL.  
  
Try Higgsfield today:  
👉 https://higgsfield.ai?fpr=duncan26  
  
I'm building a reusable Claude Code skill from scratch called SaaS Ad Studio, walking you through every decision, every prompt, and every storyboard revision in real time. By the end you'll have a repeatable pipeline that turns any SaaS website into a polished cinematic ad.  
  
⏱️ Video Timestamps:  
00:00 - Introduction  
00:35 - The SaaS Ad Problem  
01:14 - Tools for Today  
02:04 - Studying the CRM Example  
02:38 - Three Pieces to Build  
03:35 - Opening Claude Code  
04:32 - Prompting the Skill Build  
05:27 - Connecting Higgsfield MCP  
06:51 - Claude's Game Plan  
08:11 - SaaS Ad Studio Ready  
08:34 - Running the Skill  
09:02 - Brand DNA Extraction  
10:07 - First Storyboard Review  
11:23 - Refining Shots and Transitions  
12:25 - Final Ad Result

## Transcript

### Introduction

**0:00** · We're going to do things a little bit differently today. In one of my recent videos, I showed how to make beautiful cinematic AI ads from a single prompt like this. This ad started with a \[music\] single product photo and we extracted the brand color palette, research about the audience. We created a hero shot and a full story board to work from before turning everything into a final polished video.

**0:20** · But one of the most common questions that I got was, "This is great for if you have a product or something you could hold in your hand, but what do I do if I have like a SAS company or a website, something that isn't tangible?" So, today we're going to start completely from scratch. I'm going to show you how I think about the pieces of this puzzle and how we can put them together to create a skill or a prompt for Claude Code. We're going to extract info or screenshots from the website. We'll create a story board and then we'll stitch everything together to create the final video.

### The SaaS Ad Problem

**0:50** · Today, we're going to take my website for the Claude Code Club, which is my community where I teach people how to build cool things with Claude Code and earn income. And hopefully, some of the skills you learned today, you can apply to your own products or websites. So, focus in, close all your open tabs, and let's build. If you want to get access to the Claude skill we built today already done for you, just check the link in the description. Today, we're going to be using a platform called Higsfield to do this. They are the sponsor of this video, but they have some of the best image and video generation models around.

### Tools for Today

**1:18** · But like I said, I wanted to do something a little bit differently because what I have found is there are a lot of creators on the internet who tend to show you a finished final product, but they don't always show you how they got there. And so, while Higsfield is the sponsor of this video, they didn't tell me exactly what to create, but they did give me some cool pieces to pull from. So, this is the actual brief that Higsfield gave me. It tells me all about their product, what makes it different from some of its competitors, how to set it all up, and things like that. But the thing that's really interesting is they actually gave me some of these sample use cases.

**1:48** · So if we come down here, the one that I thought was the most interesting was this Higsfield CRM. The reason that I thought this was cool was because a CRM is a SAS product. It's a digital product. It's not a jacket or a tumbler that you hold in your hand. Like it's a little bit different. And so if we open this up here, the thing that was the most interesting to me was this 60-second product launch video. So let me open this up real quick. And so I'm just going to scrub through this.

### Studying the CRM Example

**2:10** · You can see it has some screen capture and some clicks and it's definitely not 100% perfect, but that's why I wanted to do this video today to show you what it's like to truly create something from scratch and then kind of have to test the end result. And then from there, we can figure out how we want to improve it. So, if we come down all the way to the bottom, they actually have this master prompt for recreating all of these assets, but for a different product. So, like for a different website. So, I'm just going to make note of this down here in red, and I'm just going to say we have the Higsfield master prompt.

**2:37** · Because the more that you start building with claude code, the more you start to collect all of these different pieces and you begin to see how they fit together. There's another piece that I thought might be interesting. I saw this video the other day about using Higsfield to create these really highquality motion graphics. Things that look like this or things that look like this or something that's a little bit more UIUX focused that looks like this. So, I thought this was pretty cool and I thought maybe there's a use for this skill as well.

### Three Pieces to Build

**3:03** · What's cool about Higsfield is that if you come into their blog, they give you access to all the skills that they create. So you can just come in here like totally for free and you can download this to start testing out motion graphics. So we can just go ahead click download and we're good to go. So I'm just going to add this here and just say mograph skill. So that's piece number two. And I guess really the third piece is the cloud code club website. So I think we kind of have the pieces to get started.

**3:25** · So remember the first thing that we want to do is we want to take what exists and we want to try to create some sort of skill that we can reuse anytime we want to make a video featuring our product. So, we're finally ready to come into Cloud Code. I'm going to open this up. I'm going to create a brand new folder on my desktop. And I'll just go ahead and name this CCC for Cloud Code Club. And we're all ready to get started. And I don't know what I don't know at this point. And that's okay. One of the most common things I hear from people is like, can I do this or should I try this? Or what if I break it? And the answer is like, yes, you should try it.

### Opening Claude Code

**3:57** · Yes, you can probably do it. No, you're most likely not going to break it. All you need to do is tell Claude Code what you are trying to accomplish and then have it back and forth from there. You can think of it like a chatbot that can actually do things for you. All I've done is added the motion skill that we downloaded to this folder. And if you open this up, you can see this is just like a motion design skill. And so basically, this just figures out like the style of the ad, the length, and the format if you already have any existing assets, and it generates the storyboard. And then from there, it actually creates the video for you. And the other thing is I'm just going to add this PDF into the folder as well.

**4:28** · So now we can just talk to quad to tell it what we are trying to achieve.

### Prompting the Skill Build

**4:33** · My goal is to be able to create a high quality professional cinematic ad for a SAS tool or a product. Not a physical product that you hold in your hand, but actually a website or something like that. I need you to create a skill so I can redo this over and over again. We will use the Higsfield MCP. Inside of your folder, you have a CRM PDF and at the bottom of that is a master prompt for creating this style of ad. It has some things that you maybe don't need like UGC and things like that. Can we make use of this?

**5:02** · There's also a motion design skill that I thought might be helpful as well. Read through that, see what you have access to, figure out if we can make use of it. Again, our goal is to be able to take a website for a SAS company or a product and turn it into a high quality cinematic ad featuring UI.

**5:18** · I'm going to send this to Cloud Code and see what it comes up with. So, while Cloud is doing its thing, I might as well show you how to connect Higsfield to Claude Code. It's super super easy.

### Connecting Higgsfield MCP

**5:27** · So, all you want to do is come to higsfield.ai and you can click up here to MCP and CLI. And you can see that all we need is this URL right here. So, I'm just going to copy this. And if we come back into Claude, you can click the plus. You can go over to connectors and you can click manage connectors. I already have this set up, but for you, you're just going to click the plus, click add custom connector, name this Higsfield, paste in that URL, and click add. From there, it's going to ask you to sign in to your Higsfield account with your name and password. And just like that, in about two seconds, you'll be connected and ready to go.

**5:58** · This MCP will give you access to every single thing you can do inside of Higsfield.

**6:04** · You can generate all your images, video, and audio from directly inside of Cloud Code. So, check this out. This is how I like to work, and I recommend that everybody just read everything if you're trying to learn Cloud Code. So, the PDF documents a Higsfield launch package pipeline. The master prompt at the bottom covers a lot, but the part I care about is the 60-second locked frame UI reveal. So, we can see that the UGC stuff is what I want to cut. It's not needed right now. And we can see that it read through that motion design skill and it figured out that this is that skill that creates a storyboard and all the video and sea dance. This says I've got everything I need to design this.

**6:37** · There are just basically two decisions that we have to make. So, how should the default sound design work? Should we have music and on-creen text? Do we want music and an AI voiceover? I think for this probably music and on-screen text makes the most sense. So, I'm going to select this. Or you can tell it something else. And then once the skill is built, do you want me to run one full end toend test render to prove it works?

### Claude's Game Plan

**6:55** · This is going to use credits or not. I'm just going to say no, just build it for now. So I'm going to have it build the skill. We're going to give it the website and we're going to try it with the Claude Code Club website and then refine from there. So Claude put together this big ass game plan for me.

**7:08** · It says, I want a repeatable way to turn any SAS or website into highquality cinematic ad that features the real UI.

**7:14** · So this is not a physical product ad or UGC. Pretty cool. So the skill is going to package this into a pipeline. That's great. It's going to use sound. It's going to use the Higsfield MCP server.

**7:24** · It's going to generate any images or things like that that I might need using Nano Banana Pro. I might actually instruct this to use GPT2. Can I actually leave a comment here? Uh, use GPT2 image model instead because I think that one does a better job of preserving text, which is great. And so this is the part that's kind of the most interesting. It's just basically the whole pipeline, right? So what are we going to give it? It's just a product URL. It's going to actually look at and extract the brand DNA. like any colors or fonts or things like that. It's going to figure out a concept for me with a strong hook and a strong problem that it solves.

**7:54** · It's going to put together a shot list and hero frames. It's going to animate all of the shots. It's going to do all the music and assemble everything together and then at the end deliver a final product. So, this is awesome.

**8:05** · Other than this one thing, I'm pretty happy with this. I'm just going to click revise. And that's really it. And we should be good to go. So, Clog did its thing and it says the skill is ready to run with SAS Ad Studio. And then all I have to do is put in the URL for my site. If you just created a skill, you do need to restart the desktop app to have access to it. So, I'm just going to close this down, reopen it, and let's try it out. All right, we're back. I can type in slash and then SAS to bring up the SAS ad studio. And all I need to do is give it a product URL.

### SaaS Ad Studio Ready

**8:33** · It's cool because it says I can give it a couple of optional parameters, like if I need like login credentials for the site, if there's a certain aspect ratio, a particular duration, or any brand colors that I already know. So, first things first, I'm going to give it the cloudcode club.ai URL. And I think the other thing that I want to do is give it the aspect ratio. And I'll just say 16 by9 aspect ratio. And so maybe I'll just do like a 15-second ad for now so I can just save on credits while we're testing. So that's all I said. Let's see what happens. So let's take a look at what's happening.

### Running the Skill

### Brand DNA Extraction

**9:03** · So basically, it went through and extracted all the brand. It actually took like a full page screenshot of the site itself. extracted all of the colors like the content of the site and it just asked me like a couple of questions. So one is like which 15 second concept do we want to build because we just got to start with one for now.

**9:20** · So this is the recommended concept which is the core promise which is this idea that you can go from not knowing anything to building with claude and getting paid something that's proof first like lead with receipts like anything that our members have actually built or one of the talking points like the number one community. Let's just go with the user to paid cuz that's what it recommended so why not? So, this is already pretty cool. This is starting to build out this little brief for us with all of our colors like some of the like key stats right here like any of the actual screen captures that it's going to use in the video like presumably.

**9:49** · And then even the three concepts it presented to us along with the recommendation. Okay, cool. So, this finished and actually updated the storyboard in the brief on our little website and we can just go through it and now's the time for us to make some decisions. So, we start with this little kind of orange bloom in the corner and little like confetti pixel things.

### First Storyboard Review

**10:08** · That's cool. All right, we have a couple of screenshots like the real hero with like a slow push. Another push in on some of the member wins and then kind of this transition here to the logo. So again, this is just like a 15-second video. It's not a lot, but like I do think we can do better. And so this is your opportunity as the art director to decide, is this good enough for you?

**10:27** · Like if we come back into Claude, you can see this says, okay, here's the storyboard. Do we want to approve and render this and animate everything or do we want to make some adjustments? And so what's great about working with Claude is not only can you improve on the existing storyboard, but you can actually use your feedback to improve the skill. So anytime you use this in the future, it's just going to be better. So this is where I just want to give you permission to try stuff and test stuff and just let it not be perfect the first time because it's not going to be. So personally, I'm okay with this opening shot. I do know that we're going to want to think through like transitions between the scenes.

**10:57** · I think there's too many screenshots here for like a five shot sequence. I do think with like a total run time of 15 seconds, we probably could actually have like eight to 10 shots in here. Maybe closer to eight. I don't mind this logo at the end so we can keep it. I do think there's a world in which like maybe we want to show this on a laptop or maybe we want to show something abstract. And I'm not sure what that is. So, let's just talk with Claude Code to refine the storyboard one more time before we go into production on the actual video. So, I'm just going to come in here and I'm going to say we need to adjust this a little bit more. Like I think we should probably have eight total shots.

### Refining Shots and Transitions

**11:28** · We want this to be fast-paced. I do think we are overindexing on screen capture. There's three in a row. Is there something more interesting we can do? Can we maybe show one like inside of a laptop screen? Is there a person holding it? Is there something abstract that represents the Cloud Code Club? And we also really need to think about the transitions between these scenes because we don't just want like hard cuts cuz that's kind of boring and not polished and professional enough. Okay, cool. So, this did a revision and honestly, I think it is much better. Is it perfect? Maybe not.

**11:59** · But we're much closer. We now have the shot of like me typing on a laptop. We still have our product shots. We have some cool text call outs like $400 in your first client paid or 200k views in 4 days based off of actual member proof points. We have this abstract representation of a community that ships and then the logo at the end. I'm happy enough with this to send it off and see what we get. And of course, if you're doing this for yourself, you can give it a lot more specific details on how you want these shots refined. So, our video finished. Let's give it a look.

### Final Ad Result

**12:37** · \[music\] So, is it perfect? No. But is it pretty cool for just a couple of minutes work?

**12:47** · Absolutely. Of course, you now have the foundation to really turn this into anything you want from here and to add any type of improvements that you want. If you want to get access to the skill we built today already done for you, just check the link in the description. If you want to see how I built my own agentic OS using cloud code, check out this video right here. I'll see you over there.