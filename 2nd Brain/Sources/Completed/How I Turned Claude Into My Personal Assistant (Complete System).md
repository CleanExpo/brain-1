---
title: "How I Turned Claude Into My Personal Assistant (Complete System)"
source: "https://www.youtube.com/watch?v=gUv7VqcRzok"
author:
  - "[[Chase AI]]"
published: 2026-07-15
created: 2026-07-15
description: "⚡Master Claude Code, Build Your Agency, Land Your First Client⚡https://www.skool.com/chase-ai🔥FREE community🔥 https://www.skool.com/chase-ai-community💻 Need custom work? Book a consult 💻htt"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=gUv7VqcRzok)

⚡Master Claude Code, Build Your Agency, Land Your First Client⚡  
https://www.skool.com/chase-ai  
  
🔥FREE community🔥  
https://www.skool.com/chase-ai-community  
  
💻 Need custom work? Book a consult 💻  
https://chaseai.io  
  
Turning Claude into your personal assistant is one of the easiest ways to give yourself 5-10 hours back each week. In this video, I show you my setup so you can learn how to create it yourself.  
  
⏰TIMESTAMPS:  
  
0:00 - Intro  
1:07 - Productivity / Sales  
6:39 - Research  
12:44 - Content  
17:15 - Obsidian + UI  
22:06 - Outro  
  
RESOURCES FROM THIS VIDEO:  
➡️ Master Claude Code: https://www.skool.com/chase-ai  
➡️ My Website: https://www.chaseai.io  
  
  
#claudecode

## Transcript

### Intro

**0:00** · Claude should be running your life, or at least all the boring parts. And it's actually very easy to turn Claude into your own personal assistant, saving 5 to 10 hours every single week, just like I have. Now, we've talked about creating your own cloud OS on this channel before, whether that's a web-based setup like this one that includes voice or an Obsidianbased command center, but in all those videos, we tended to focus really on system design, how we should create our skill architecture and how we should set up the actual Obsidian vault. But today's video is going to be a little different.

**0:31** · This one is going to look at my exact personal assistant setup, the skills and automations I use to run my business, my channel, my research, all of it, so you can get a good idea of what you need to do to recreate it yourself. Now, when it comes to these custom fancy dashboards and command centers like you see here, we will get to that at the very end because there is some value in creating these when it comes to personal assistant setup. But the first thing we need to establish is what the heck is this personal assistant even going to be doing? What is the boring redundant work that we can automate and turn into skills?

**1:02** · Well, for me, there's really three different buckets that I operate in that has a lot of like sort of drudgery, right? That takes up a inordinate amount of time, doesn't really require a lot of decision-m, but it's just like grunt work that I offload to claude code. And those three buckets are productivity and sales. I kind of put that in the same category, research, and then content.

### Productivity / Sales

**1:24** · So, the productivity and sales stuff has a lot to do with my AI agency business.

**1:28** · And then the research and content kind of fall in sort of the social media sphere. Makes sense. Now, the nice thing about this is a lot of what you're going to see here, I think, does translate to almost everyone outside of the content stuff. I know a lot of people aren't creating content, but chances are you are working in some sort of sales or marketing environment where you have information coming in from clients or customers and you need to respond to them and you need to be able to do some sort of daily research to stay on top of whatever it is you're staying on top of.

**1:57** · So, a lot of what you see here, while it's specific to me, is something that can translate to you. Now, what we will look at here is probably what's going to give you the most immediate value. And this is sort of the productivity section. And it all spawns from this, the email triage automation. Now, the email triage skill does the following.

**2:13** · Every morning at 8 a.m., it takes a look at my Gmail inbox. It uses the Claude connector to do so. It takes a look at everything that's come in over the last 24 hours and it puts it into a series of buckets, either leads, urgent, warm, sponsors, meetings, or noise. Once it has all the emails broken out into those specific buckets, it then does different things depending on the bucket, specifically the leads bucket and the sponsors bucket.

**2:40** · Now, if it's a sponsor, Claude then automatically drafts up a reply with a boilerplate response and a link to my media kit saying, "Hey, here's what the prices are, X, Y, and Z." However, if it's a potential lead, we then begin a process that is a little bit more in-depth. So, on my website, every lead fills out a form saying essentially their budget, what they're looking for, their timeline, all the standard stuff. All this information is picked up by Claude Code in this inbox triage.

**3:04** · From there, what it does, if it thinks it's a real query, so the email makes sense, they actually spent time on their response, the budget aligns, and it wasn't someone just putting in random nonsense, Claude then kicks off a web search. So, just some background on who their company is, takes a look at their email, basically tries to get me just some preliminary information so I know what I'm doing if I walk into a potential discovery call with them. From there, Claude then gives me a recommendation saying, "Here's what I found out. Here's what they want to do.

**3:33** · Should you move forward? Should you not?" I'm still the arbiter here of whether we go forward or not. Obviously, if I say, "Yeah, let's do it." It then creates a draft email with a response as well as a link to my calendar so they can set up a meeting for me. If not, it just skips them. For all the emails in other buckets, if it's urgent, it's going to give me a potential drafted reply. But for everything else, it's just kind of marking them. And what it also does is it gives me a full report, a written markdown file that goes into my Obsidian vault that acts as a summary that I can read in a glance.

**4:00** · That report looks something like this. and then also lists all the noise that I don't really care about. And so with the simple setup, I save a ton of time every single day because I don't have to read all my emails. I don't have to manually filter every single lead. And if it thinks the lead makes sense, it's already done some preliminary research and drafted the response for me. And this is something you can very easily adapt for your own purposes. What sort of emails do you normally get? How can you put them in different buckets? And then more importantly, what do you want Claude Code to do with the information it has once it's sorted everything?

**4:29** · Now, the other half of the equation that saves me a ton of time is proposals and follow-ups. And this is what I do with clients after we've already had the discovery call. So, I use calendar. So, post discovery call, what I get in my inbox is a recap. Calendari automatically gives me a summary that includes all the key points of everything we've discussed. That recap then gets sent to Claude Code. Claude Code takes that recap and generates a branded PDF breaking down here's essentially the what we're going to create. Here's the scope of work.

**5:00** · Here's the pricing. Here's the form for you to sign. Let's go ahead and move forward.

**5:05** · Now, obviously, I'm going to take a look at all that, but that saves a ton of time versus, you know, having to manually create some sort of proposal.

**5:12** · From there, it generates a drive link that is sent to the client and the draft that includes the link itself. Now, this is what the proposal looks like. And this is just a dummy version, so I don't show any like client information on here, but breaks down the engagement, shows the timeline, and then shows the investment. And then at the very bottom, it just has some room for signatures.

**5:30** · Now, lastly, in regards to follow-ups, that's a little more specific to some of like the AI audits I run. So, I'm not going to go deep into that here since it's kind of technical and really won't apply to 99.9% of you. But that in a nutshell is kind of the productivity sales side of my Clawude Code personal assistant. Again, it doesn't have to touch every single thing you do, but like you saw here, a lot of this is just boring stuff that otherwise I would be spending hours a day on. So, what are you spending hours a day on or hours a week on that we can offload to Claude?

**6:00** · You should be doing it. Now, before we move into the research portion of my personal assistant, a quick word from today's sponsor, me. So, I just released my cloud code masterass, which is the number one way to go from zero to AI dev, especially if you don't come from a technical background. We focus on real use cases like the personal assistant stuff we're talking about today and I go over other AI tools. I also have a codeex master class in this community as well. So if you want to get serious about learning AI, this is the place to be. I'll put a link to it down below.

**6:32** · And everything you see here, my exact setups, the Jarvis system, the Obsidian Command Center can also be found inside this community. So now let's talk about research. Now obviously mine is going to be all AI focused and yours may or may not be. So, what you need to keep in mind is the idea that all of this spawns from knowing where your information originates in the AI space. That's really a handful of places. It's like Twitter, GitHub, and then sometimes things will merge on YouTube first. But that's kind of it. Those are kind of the big three.

### Research

**7:02** · So, that's where we're going to go for information where you need to find your information for your niche.

**7:08** · You got to figure I I can't tell you that. So, you got to figure that out.

**7:11** · But once you know that sort of source of knowledge, the setup is exactly the same for how I do it. So first things first, my main automation is my daily brief, right? And my daily brief goes out to those wells, those sources of knowledge and figures out what the heck is going on. And so for me, like I said, that's really X, that's YouTube, and that's GitHub. Now, the GitHub setup is simple enough for me. Here's one from last week. And what it does is it uses the GitHub API to find the top trending AI GitHubs. And it breaks it out into a few categories.

**7:42** · I look at like the top 10 trending for the week. So what was created this week? I look at the top five trending from those that were created within the last 30 days. And then I look at the fastest growing over the last 24 hours and the last 30 days.

**7:57** · So what's new and growing and then what's kind of been around and it's kind of like shooting up the charts. This gives you like a good idea of like, okay, what are people actually playing around with these days in the AI space?

**8:05** · because this changes literally daily and it's impossible to like know about it unless you're actually looking at GitHub. And then we have Twitter, YouTube, and also a general web search.

**8:14** · So, I'm able to pull the big headlines.

**8:16** · I can see what's trending on YouTube.

**8:18** · Importantly, it shows me the creator and the views and their subs. So, that kind of gives you a good idea like I don't care if someone with a million subs gets 10,000 views, but if some dude with 2,000 subs has 10,000 views, then clearly he's talking about something that people care about. And then also, we look at Twitter. And beyond that, it does some basic analysis on like, hey, here's some content opportunities. But to be totally honest, when it comes to figuring out, hey, here's what the research shows and here's what we should actually talk about. AI is pretty hit or miss with that. What we really care about here is sort of just the raw data it's able to bring.

**8:48** · And again, what's the big cell here? The big cell is I don't have to do all that myself. Am I still manually going to go on Twitter and YouTube and go through my subscriptions for, you know, 5 10 minutes a day? Sure, of course. But this stops that from being like a 30 minute process and saves me a ton of time, especially on the GitHub side. To do that manually would be terrible. And of note, this research daily brief and this email triage brief we spent a bunch of time on, these are actually combined into a single automation that I just call like my morning automation. And this is set up as a routine inside of Claude Code.

**9:21** · So it's a local routine runs on my computer as long as it's open. It just fires off those automations automatically. Now, as for the rest of the research side, I have what I call my expulse, or this gets kind of a pulse on Twitter, as well as my YouTube dives, which are on demand, and deep research, which is on demand.

**9:37** · Now, the Twitter setup is something that is actually an app that I built that lives on railway. So, this lives on Railway. It's working 24/7, and what it does is it sends me messages on Telegram every hour or so, showing me the top tweet in the AI space that's trending.

**9:56** · And this is also tied to a lot of the major creators, especially ones who are on like the claw dev team and the open AI team. So if something is popping off, something big has opened up in the AI space, I know about it immediately. I don't have to sit there on Twitter refreshing all the time. So the first half, the daily brief and the expulse are, you know, those are automated.

**10:17** · These two are automated. I don't have to think about them. These two, YouTube dives and deep research, these are specific ondemand skills I can use whenever I find some topic that I care about and I want to learn more about.

**10:28** · Now, deep research is super basic. And by basic, I mean it's already a command set up inside of everybody's baud code.

**10:35** · So, if you do for/deepressearch, that is a essentially preloaded dynamic workflow. It will spawn, if you just let it go nuts, up to like a hundred sub agents that do like adversarial essentially information gathering. like they'll go on the web, they'll find information, then they'll test it against each other to see if it's right and do some synthesis versus your standard web search where you just send Claude code. If you say, "Hey, Claude, go find me information about, you know, Fable 5. It's just going to send a couple sub agents to browse the web."

**11:01** · This is that on steroids, but it eats up a ton of tokens, but it's something like a lot of people don't actually use. I also have what I call my YT pipeline skill. And so what that does is it then searches YouTube to find videos that are relevant to whatever I'm asking about.

**11:20** · It then sends all those URLs to notebook LM. Notebook LM itself then takes all the transcripts, does all the synthesis and sends that to me. Now I do that using a specific CLI which is the notebook LM PI CLI which actually gives Claude code essentially an unofficial API to notebook LM. And being able to do that means I get all the power of notebook LM. But it doesn't cost me tokens to have Notebook LM and Google servers do all that synthesis on YouTube transcripts, which again, what are we doing here? We're trying to save time. I don't want to watch 10 YouTube videos about a specific topic.

**11:50** · Just give me the summary. Do the syn synthesis. Tell me what's the throughput between all 10 videos. Tell me where they aren't aligned. And then tell me why I should care. And you put all that together and essentially what you get is a research setup that saves me undoubtedly 5 to 10 hours by itself minimum from this. If I try to do all this research on my own, I'd be dying. You know, I would be seriously struggling.

**12:14** · And I think for a lot of people again whether you're doing AI um based searches or not I think the productivity side and this research side should really go hand inand there's a ton of places I imagine in your domain where the sort of emails you respond to the sort of things you're creating are based on certain research.

**12:33** · So why aren't we sort of combining these things again especially if these are like lower level you don't really have to make decisions type tasks and just hand it over to a personal system of claude code and have it do that for you automatically. Now, the last bucket here is content. And I'll spend the least amount of time here because I think this is the least relevant for most people, but just for those of you who might be doing content and want to know how I do it. For me specifically, when it comes to scripting hooks and outlines, this is simply a single ondemand skill. Now, I really like Callaway, super good creator on YouTube.

### Content

**13:04** · So, I essentially trained Claude on a bunch of his videos to create those skills in terms of here's how you should do a hook, here's how you should think about transitions and that sort of thing. But to be honest, I'm not someone who really does scripts. So, this is just more of a brainstorming tool for me. But, it is useful. I don't rely on AI to come up with the words that I say, but oftent times it's nice to have a back and forth where you have some semblance of an idea. You bring it to AI, it's been trained on certain skills, so it's not just giving you generic garbage. And through that back and forth, some ideas, you know, kind of coales for you, the actual human being.

**13:38** · So, in terms of hooks and outlines, that's how I approach it. I know some people have everything scripted, just not how I work. Then we have packaging.

**13:45** · Again, similar to my hooks and outlines, I don't have it just create the titles or create the thumbnails. The thumbnails I pretty much do all on my own. And then in terms of the titles, yes, it uses those same sort of like Callaway things where it's like, hey, here's the sort of words that you use as sort of like psychological triggers, however you want to say it. But at the end of the day, it's more of a back and forth. I have it look at what titles I've done well and why. And it just again, if it's just you and a piece of paper and you're trying to come with everything 100%, I think you're going to struggle.

**14:11** · And I think you also struggle if you just try to offload all creative purpose to AI because it's just not that good at these things that require quote unquote taste.

**14:20** · But I think some sort of mixed approach helps a lot. But lastly, where AI really comes in handy for me is content repurposing. Now, this goes beyond just like dropping a video in a folder and it puts it across a bunch of different platforms. What this does is every day, twice a day at noon and 8:00 p.m. It looks to see if a new YouTube video has been posted by me.

**14:39** · From there, it runs this content cascade skill where it then fetches the transcript from that video and then it rewrites a blog, a LinkedIn post, and a tweet based on that transcript. Now, that skill took some time to get together because it's all about getting your voice correct, and your voice is your voice. It's unique.

**15:03** · No one can tell you how to create a skill that's going to like work best for that. My suggestion if you want to do something like this and have it do these sort of things is you need to have examples of your own writing that you've done 100%. And what you do is you have a consistent back and forth and it's kind of like a cycle, right? So I give Claude examples of my writing. I then say turn that into a skill. Okay? It's then going to run that skill and it's going to give you its example. And what are you going to do? You're going to destroy their example. You're going to absolutely eviscerate it and say this is wrong.

**15:34** · This is wrong. This is wrong. This is right. Here's how I would change this.

**15:38** · So then you give them the updated example. It updates the skill. It gives you a new example. You destroy it. You do this over and over again for like 10 times. And then you continue to do it over and over again when you do it live.

**15:50** · And over time, you will eventually get a skill that works for you. That's really the only way to do it. There's a huge human in the loop component if you're doing any sort of like humanizing or in your voice type writing. So don't listen to anybody that says, "Hey, here's like just here's this one-shot skill that's self-improving." No, no, no. You have to be in the loop and that's the way to do it. And so in this case, I did it for a blog because it's a little different voice for a blog versus a LinkedIn post versus a tweet. And to be honest, I'm very lazy in terms of actually posting these tweets. But LinkedIn and the blog post totally viable.

**16:22** · And again, it comes from a single YouTube video. I don't even have to think about it. It's automatically posting these things, putting it in my voice because otherwise I just wouldn't do it. So, that is the meat and potatoes of my personal assistant setup with Claude, the automations and skills that I actually use. Now, what I think what I hope you got from that is that this is unique.

**16:41** · Like, these are the things that I've identified that I don't really want to spend time on. So, I can spend my time doing things that I consider higher leverage. I don't want to do emails. I don't want to do a ton of research in the morning if I don't have to. And I don't want to repurpose my content. I don't want to have to manually write every proposal or filter every lead.

**16:59** · only you can identify what those sort of issues are for you. But the point is once you identify them, you simply turn them into a skill. You make sure they work. You automate them and you do that a few times and all of a sudden like you are saving 5 to 10 hours a week with that simple setup. Now to turn that into a more advanced coherent system, however, requires some sort of structure. Cool. We're creating all these briefs. It's doing stuff with emails. It's creating content. Well, like how do I give it like a brain? and how do I make sure it's able to reference things it's done in the past?

### Obsidian + UI

**17:29** · How can I take all these briefs? How can I put them on a single dashboard? That's where we start start to get into like the Claude OS type videos and the Claw OS type lessons. And in this last part of the video, we'll touch on that briefly because that is something we have done a plenty of content on in the past and I'll link that here as well.

**17:45** · Now, this is where you hear everyone talking about Obsidian and a second brain with Claude Code. Why do we care about Obsidian? Is Obsidian in itself necessarily changing the way claude code works? The answer is not really, right?

**17:58** · Even something like this is just sort of just a fancy visual knowledge graph. But what Obsidian can do is allow us to organize everything that's created in our personal assistance setup, which over time creates a map that we hand to claude code so we can quickly and correctly truthfully answer our questions. So, how do we set up obsidian in a way to do that? Well, luckily, it's pretty simple. The Carpathy method is the most common one you will see. I want you to imagine all of these things simply as folders.

**18:28** · Okay, these are all just folders. At the top, we have the vault. This is the folder we have designated as the Obsidian vault.

**18:36** · Underneath the vault as subfolders, we have multiple sections. We have the raw section, we have the wiki section, and we have the output section. We just need places to put information that makes sense. So raw is unstructured data. Like hey, we had clawed code do a bunch of research on stuff. It hasn't done any synthesis. It's just dumping all that raw information here. Well, after it's, you know, gotten all this information, we probably want to turn it into some sort of report. Well, that goes into the wiki section. And hey, we have that report. We want to turn this into a slide deck. Well, that goes into the output section. Simple enough.

**19:07** · Now, underneath all those folders, we are going to have more subfolders because, hey, if I have a wiki folder, but I have a million different reports. How does Claude Code know where it needs to go to find information? Well, underneath every folder, we're going to have an index document, which essentially is like, you know, the table of contents for that subfolder that says, "Hey, here's where this is, here's what that is, etc., etc."

**19:31** · So imagine we had you know essentially reports about AI agents and rag systems and content creation and under those reports were even more detailed reports about specific things like autonomous coding and tool use patterns. So in those subfolders what would you have? You would have index. So you kind of get where I'm going with this. We have things broken out into different subfolders that make sense depending on their use case. And in each subfolder, we have an index file that says, "Hey, here's everything in the subfolder." So that cloud code always knows where it's going.

**20:02** · It can never get lost. Now, when I say get lost, is cloud code actually getting lost? No. But if it's not organized, what happens is we're going to increase the token cost, right? If we just rely on GP for everything, that isn't necessarily the most efficient way to do it. So, if we don't have an efficient setup, it's going to increase the token cost. It's actually going to decrease the accuracy over time as you get bigger and bigger file structures and you have more and more things in there. You need some form of organization.

**20:33** · This is essentially a filing cabinet for cloud code. And yeah, we get these cool knowledge graphs, but that sort of idea of the filing cabinet of the map is the real value play. And the second half of the equation is these sort of like command centers and dashboards. Like cool, cloud code is my personal assistant. It's grabbing emails. It's doing research on content.

**20:50** · It's repurposing stuff. But like where does that information go? Where does it live? Where can I see it? More importantly, can I see everything in one place? Yes, we can totally set that up.

**21:01** · Now, can that place be the terminal?

**21:03** · Not really. That's like not the purpose of the terminal, and it's not even really the purpose of the cloud code desktop app. So, when we talk about these command centers or we talk about some web app dashboard like this, that's the value, right? It's the one-stop shop that you really can't get anywhere else because it needs to be 100% customized.

**21:20** · And you can really see that shine in the Subsidian based setup, right? I have all my metrics here, my token burn, I have all these different automations that we've talking about are here. I can essentially run them at a click of a button. The audience section here is essentially a different breakdown of that morning report. And the same sort of stuff lives here in the web app version as well. I got the metrics, I got the skills, down here. I have the documents. So, I can pull up those reports. And this is the exact same thing I would find inside of my Obsidian vault. Like it's all connected. So these dashboards give you the observability.

**21:50** · Obsidian is what allows you to keep it all organized. And it's these sort of skills and automations that are actually saving you time and doing the work as a personal assistant, as an executive assistant. And so you put that all together and you have a way to make Claude actually work for you.

**22:04** · Essentially totally hands-off. So that's where I'm going to leave you guys for today. I hope that was somewhat eye opening in terms of how you should approach Claude as a personal assistant.

### Outro

**22:13** · If you want to get your hands on the cloud code masterass or the skills I talked about today or any of these sort of dashboards, my exact setups can be found inside of Chase AI plus. There is a link to that in the pinned comment.

**22:22** · And as always, I'll see you