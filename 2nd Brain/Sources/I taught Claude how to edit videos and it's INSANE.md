---
title: "I taught Claude how to edit videos and it's INSANE"
source: "https://www.youtube.com/watch?v=REAOFI534lk"
author:
  - "[[Duncan Rogoff | Learn Claude Code]]"
published: 2026-10-21
created: 2026-10-21
description: "Master Claude Code in 45 days + all my resources. Only $9.👉 https://www.skool.com/claudecodeclubI taught Claude Code to edit my videos, and I never touched an editing timeline. I walk through the"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=REAOFI534lk)

Master Claude Code in 45 days + all my resources. Only $9.  
👉 https://www.skool.com/claudecodeclub  
  
I taught Claude Code to edit my videos, and I never touched an editing timeline. I walk through the six jobs I gave it, one step at a time, and what to try in your own project for each one. You'll also see exactly what this edit cost in tokens and hours. The starter version of my editing skill is inside the Club.  
  
0:00 Claude Edited This Video  
1:51 Step 1: Hooks and Script  
2:20 Step 2: Cut the Raw Footage  
3:03 Step 3: Design  
4:17 Step 4: Build With Subagents  
5:45 Step 5: Check the Work  
6:18 Step 6: Learn From Notes  
7:04 What This Edit Cost  
  
#ClaudeCode

## Transcript

### Claude Edited This Video

**0:00** · Claude Code edited this entire video and people are racking up tons of engagement across social media with systems like these. The captions, the motion graphics, the cards flying out from behind me. I didn't touch an editing timeline once. I was a video editor for 15 years for brands like Apple, PlayStation, and Nissan, so I know what a cheap AIE edit looks like, and this isn't one. So, here's the part that you can copy today. I stopped asking Quad for a finished video, and I gave it six jobs, one at a time.

**0:27** · In this video, I'll walk you through all six step by step, what to tell Claude, what to check, and what to do in your own project. And at the end, I'll show you exactly what this edit costs. Now, is it perfect? No. A great human editor would still beat it on some shots, and you'll need to give notes and try again like the same way you would with a person. But this is the worst it will ever be. Every video you make teaches the system something so the next one comes out better, faster, and cheaper. So, here's why it takes six steps.

**0:58** · When I first asked AI to edit one of my videos, I could tell right away that it just looked cheap. If you've ever tried it, you know exactly what I mean. Most AI edits have that same generic AI look, and I kept at it for about 5 months, and two things finally changed. The quad models got a lot better, and I built a better system for making polished videos. But one thing made the biggest difference. I stopped trying to oneshot everything. It was too much for Claude to handle, so it just made bad choices. Instead, I split the work into six jobs.

**1:28** · Scripting, editing, design, motion graphics, review, and feedback. Then, I saved all six into a skill. A skill is a safe set of instructions that teaches Claude how to do one job. And mine gets better every time I use it. If you want to get access to the Claude editor starter kit along with all my other skills and resources already done for you, the link is in the description. A cool video won't perform well if the script sucks. So have Claude study the best videos in your topic and pull out the hooks and formats that they use.

### Step 1: Hooks and Script

**2:00** · Then save those in a library that you can use over and over again. So try this. Ask Lad for the hooks and format from three videos in your niche that beat their channel's usual views. Save them in a library and then have it write your scripts the same way. When the script is done, you read it to the camera, which is exactly what I'm doing right now. Next comes the footage. And raw footage is a mess. you trip over a word, restart a sentence, or sit in silence. So, give Quaad your raw footage and ask it to transcribe it using Whisper.

### Step 2: Cut the Raw Footage

**2:30** · Quad will download Whisper from the internet on its own, and it's free to use. It's going to create a timestamp for every single word that you said, and now Quad understands how to do the edit.

**2:42** · It's going to keep your last clean take of every line and cut the rest using another free program called FFmpeg. So, try this. Film one short take with a few mistakes on purpose. Give Claude the file and ask it to transcribe it with whisper, cut the retakes, and list everything it removed. But a clean take is still just me talking. So, next is the fun part. Step three is design. If you ask for graphics with no plan, you get boring PowerPoint slides. Claude does that because nobody told it what good looks like.

### Step 3: Design

**3:11** · So, pick videos from editors you love and tell Claw to take screenshots of them. Then, ask it what makes them work. It will notice things like how text moves in and how one scene transitions to the next. A really good place to find examples is a site called promptmotion.com. It's full of motion graphics people made with Claude, and each one actually shows the exact prompt behind it. Once you have the design, Claude now needs a game plan called a beat map. A beat map is just a list of every idea in your script and what's on screen while you say it.

**3:42** · So, make Claude build that map before it builds any graphics because changing a plan costs almost nothing and changing a finished graphic costs a lot. I actually recently added a new rule that came from the comments on my last video. Before, nearly every sentence got its own graphic and many of you said it was just too much. So now instead, each idea gets one graphic and it stays up long enough to read. So try this. Take screenshots of the things you love and either have Claude write design guidelines from them or have it mimic what it sees.

**4:11** · You can also give Claude a screen recording or a video file. Once the plan exists, the work piles up fast. A long video can have dozens of graphics. So, I split the video into sections, and I tell Claude to give each section to its own sub agent. A sub agent is just a helper, which is another copy of Claude, but it has one narrowed job. This lets Claude work on many things at once. They don't open any editing software. Each graphic is built with code using a free tool from Hey Genen called Hyperframes which turns a web page into real video.

### Step 4: Build With Subagents

**4:43** · That's also how you get captions that light up word by word. I put the stronger more expensive models like Claude Opus and Fable on the thinking. So the planning and the creative direction like all the design choices. The cheaper faster models like Sonnet do all the building.

**4:59** · There is one big thing to watch out for and it almost crashed my computer. So, a render is the moment that code becomes actual video, and it can really slow your computer down. I once let nine sub aents render at the same time, and they maxed out my machine and started canceling each other's work. Now, the system only renders four at a time, and I also render overnight so my machine isn't bogged down while I'm trying to work. Also like to keep my drafts small, so while I'm giving notes, Quad will render everything at half size, so the drafts come out much faster.

**5:27** · Full quality renders only happen after I approve the whole cut. So try this. Ask Claude to build one graphic as a web page first, then turn the rest into a storyboard. Look at it, fix it, and only then turn it into video. This will save you a ton on time and tokens in the long run. Step five is arguably the most important part. Have Claude check its own work. So here's how I do it. Claude checks 10 frames every second, and there are six mistakes that it looks for.

### Step 5: Check the Work

**5:54** · An animation that plays twice, a graphic that flashes for a split second, text that lands too late to read, a graphic sitting on my face, a word I said two times in a row, and my lips drifting away from my voice. Make Claude check like a person, not like a computer. So, try this. Write down the three mistakes you always catch when you watch your own videos and hand that checklist to Claude to watch out for. The last thing that Claude does is save all of my feedback and improve the skill with each round.

### Step 6: Learn From Notes

**6:22** · So, every time you watch a cut, you're going to have notes, the same ones that you would give to a human editor. Quad fixes the video and then it goes one step further. It finds the instruction that should have prevented the mistake and it rewrites it so future videos won't have the same problem. No single prompt made this video. About 5 months of notes did. So, try this. After your next cut, give Claude your notes and ask which instruction would have prevented each one. That's the whole system.

**6:48** · Scripting, editing, design, motion graphics, review, and feedback. I still film every video and I make the final call because your choices and your taste was what's going to set you apart. But I never have to open an editing timeline or After Effects again, which feels crazy to say after 15 years. So what did this actually cost? Well, Quad used about 600 million tokens. Roughly 100 million of those went to Opus, which did the planning and the design direction, and about 500 million went to Sonnet, which did all the building. At API prices, that works out to about $160.

### What This Edit Cost

**7:19** · But I'm on the Quad Max 20x plan. So for me, it's just part of the monthly subscription. So from the first bit of research to the final video, Quad worked for about 6 hours. Doesn't count the time I spent watching cuts and giving notes. My first AI video took about 1.4 billion tokens and about 12 hours. So this video used less than half the tokens and about half the hours because I reused a lot of the graphics, the tools, and the skill from the first one.

**7:45** · So here's a tip. build a library of reusable assets as you go. It will cut down on your costs and tokens on every video after that. So, compare this with doing video editing the traditional way.

**7:57** · Someone has to write a script, map every beat, create a story board, do designs, animate each graphic, mix the audio, and add sound effects. When I did that for a living, a video like this would take 3 days to a week, and I was pretty fast.

**8:10** · If you're a professional video editor, you'd still probably do some of these shots better, and I would, too. But this is the worst it will ever be and it's already good enough that I keep handing more and more of my editing over to AI.

**8:22** · Honestly, it's fun and I like a new challenge. If you want to try it for yourself, the starter version of my editing skill is inside the Cloud Code Club. It does the same jobs but in a simpler way. It cleans up your recording, adds wordbyword captions, builds simple graphics, and checks its own work. It won't look like this on day one because mine took 5 months of notes, but it keeps your notes the same way.

**8:44** · So, it improves each time you use it.

**8:45** · And it's all tailored to your brand and your taste. If you want to master Claude Code in 45 days and get the starter kit, plus all my skills and resources already done for you, come join over 8,000 builders inside the Cloud Code Club.

**8:58** · It's only $9 a month, and the links in my description. If this helped, hit like and subscribe. It really does help the channel a ton. I'll see you in the next one.