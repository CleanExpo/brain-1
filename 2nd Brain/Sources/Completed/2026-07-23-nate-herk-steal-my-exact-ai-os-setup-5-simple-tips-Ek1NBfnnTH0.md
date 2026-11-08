---
type: source
title: "Steal My Exact AI OS Setup (5 simple tips)"
published: 2026-07-23
captured: 2026-08-13
creator: Nate Herk
channel: Nate Herk | AI Automation
channel_id: UC2ojq-nuP8ceeHqiroeKhBA
video_id: Ek1NBfnnTH0
url: https://www.youtube.com/watch?v=Ek1NBfnnTH0
source_tier: C
status: completed
rights: internal-reference
training_eligibility: not-assessed
transcript_source: YouTube auto-generated English captions
transcript_characters: 31609
transcript_sha256: 6d59ebc4ddedda15bc06cfc2301413f20e60981091f5c916d1cb2c33e63e3193
---

# Steal My Exact AI OS Setup (5 simple tips)

- Channel: [Nate Herk | AI Automation](https://www.youtube.com/@nateherk)
- Video: https://www.youtube.com/watch?v=Ek1NBfnnTH0
- Video ID: `Ek1NBfnnTH0`
- Published: 2026-07-23
- Captured: 13/08/2026
- Duration: 00:25:03
- Views observed at capture: 38,881
- Transcript SHA-256: `6d59ebc4ddedda15bc06cfc2301413f20e60981091f5c916d1cb2c33e63e3193`
- Transcript source: YouTube auto-generated English captions; errors are possible.

## Transcript

[00:00:00] The number one most common question I've
[00:00:01] been getting lately is about how I have
[00:00:03] my AI operating system organized.
[00:00:05] Questions about how I should be routing
[00:00:07] files and how I should have wikis
[00:00:09] organized and folders organized and
[00:00:10] where do I put client projects and so
[00:00:12] many questions around the organization
[00:00:14] of it. Because the problem is if you
[00:00:15] don't have it organized, then your agent
[00:00:17] is going to start to hallucinate things
[00:00:18] not only to you, but potentially in your
[00:00:20] skills and when you're having it build
[00:00:22] automations and stuff like that that
[00:00:23] could get pretty bad. So today I want to
[00:00:25] talk to you guys about these five
[00:00:27] different tricks that I've been using
[00:00:28] that have helped me keep my AI operating
[00:00:30] system super accurate, super upto-date,
[00:00:32] and it allows me to add more and more
[00:00:33] data every week without sacrificing
[00:00:35] quality or memory. So let's not waste
[00:00:37] any time and just get straight into
[00:00:38] today's video. All right, so here is an
[00:00:40] older version of my Herku project that I
[00:00:42] pulled in just to show you guys a quick
[00:00:44] skill that I built that I'll be giving
[00:00:45] you all for free. So look at this. I'm
[00:00:47] going to go in here and I'm going to run
[00:00:48] this OS audit skill. Now what's going to
[00:00:51] happen here is it's going to look
[00:00:52] through my entire project. It's going to
[00:00:53] read everything. It's going to look at
[00:00:54] all of the routing rules, and it's going
[00:00:56] to tell me all of the areas where there
[00:00:58] are things that are weak, where I need
[00:00:59] to make some improvements, where I need
[00:01:01] to update some data, that kind of stuff.
[00:01:04] Essentially, the deliverable of this
[00:01:06] audit is an audit. It says, "Hey, here
[00:01:08] are 10 things I noticed. Here are the 10
[00:01:09] fixes. Do you want me to do them? Yes or
[00:01:11] no." It won't actually do anything yet.
[00:01:13] This is just kind of an exploratory
[00:01:15] phase. It will also create this folder
[00:01:17] at the root of your project if you don't
[00:01:18] have one. If you do, it's called audits.
[00:01:20] and then it will just chuck in a
[00:01:21] markdown file that tells you what it
[00:01:22] found and what the fixes are. And by the
[00:01:24] way, if you guys want to get this skill
[00:01:26] for free, just go to my free school
[00:01:27] community. Link for that is down in the
[00:01:28] description. Come into here, click on
[00:01:30] classroom, click on all YouTube
[00:01:31] resources, and you'll find it in there.
[00:01:32] So, while this is running, what I want
[00:01:34] to do real quick is talk about why this
[00:01:35] is so important, and then we'll come
[00:01:36] back and we'll look at the actual audit.
[00:01:38] So, what I want to talk about today
[00:01:40] before we get into these five tips are
[00:01:42] the different methods of context
[00:01:43] failures. So, four different failure
[00:01:45] modes of context and then two different
[00:01:47] context types. So understanding these
[00:01:49] six different things is going to make
[00:01:51] the audit make more sense and it's going
[00:01:52] to just help you in your day-to-day when
[00:01:54] you're using your AIOS way more. So the
[00:01:56] first thing is the four failure modes,
[00:01:58] poisoning, bloat, confusion, and clash.
[00:02:00] Basically meaning when your agent tells
[00:02:02] you something that you know is incorrect
[00:02:03] or maybe you don't even know, maybe you
[00:02:05] find out later that it's incorrect. When
[00:02:06] it makes a mistake because of the
[00:02:07] context, there are these four reasons.
[00:02:09] So let's start with poisoning. Poisoning
[00:02:11] means you have a false fact somewhere in
[00:02:13] the context. So imagine this is the
[00:02:15] context. Imagine this is a false fact
[00:02:17] that gets dropped in amongst these green
[00:02:19] facts which are the right ones. The
[00:02:21] agent looks in there and it will display
[00:02:23] that back to you or put it in the email
[00:02:25] to the customer or whatever it is
[00:02:26] because it was in the context. So the
[00:02:28] agent inherently is not going to
[00:02:30] intentionally lie. It's probably going
[00:02:32] to grab something and then use that as
[00:02:34] data. But the problem is the data set
[00:02:36] was poisoned with an incorrect fact. Now
[00:02:39] luckily poisoning is the easiest one to
[00:02:40] fix because basically it's just a matter
[00:02:42] of having some verification. So making
[00:02:44] sure that it fact checks everything with
[00:02:46] a web search or maybe two web searches
[00:02:48] or fact checks and cross- checks across
[00:02:50] your live database or maybe if it's not
[00:02:52] 100% confident it has to just human in
[00:02:54] the loop. You know what I mean? So
[00:02:55] poisoning is the easiest to fix. Now
[00:02:57] let's take a look at bloat. Bloat is
[00:03:00] when there's so much stuff. There's just
[00:03:02] way too much data. And this is what I
[00:03:04] think a lot of you guys start to feel as
[00:03:06] you scale up your AIOS's and you start
[00:03:07] to use them more and more. Now, this one
[00:03:09] is tough because as you can see, we all
[00:03:11] know about context rot as far as the
[00:03:12] window, but we also know about the idea
[00:03:14] of needle in the haystack, right? The
[00:03:17] agent is going to look at the data that
[00:03:18] it's currently loaded in in order to
[00:03:20] make some sort of decision. And if it
[00:03:22] has way too much to look at, then it's
[00:03:24] going to be really hard for it to
[00:03:24] actually pull out what's relevant and
[00:03:26] what's not. And there's just going to be
[00:03:28] some stuff that bleeds in, and you
[00:03:29] probably don't want it to. The tough
[00:03:31] thing about bloat is that it's a little
[00:03:32] bit harder to fix. But when I talk about
[00:03:34] expertise versus situational, that's
[00:03:36] something that's really going to help us
[00:03:37] out here. So just hold on to that
[00:03:38] thought for a sec. So anyways, that's
[00:03:40] bloat. Then we have confusion. This is
[00:03:42] where there is something in the
[00:03:44] database. So it's a little bit like
[00:03:46] poisoning, a little bit like bloat, but
[00:03:47] it's basically an irrelevant fact or
[00:03:49] something is completely missing. This is
[00:03:51] more of the classic hallucination
[00:03:52] because it tries to fill in the wrong or
[00:03:55] missing data with its own, which is I
[00:03:57] know it sounds very similar to
[00:03:58] poisoning, but poisoning is more so it
[00:04:00] grabs a fact that is just inherently
[00:04:02] wrong and confidently delivers it.
[00:04:03] Whereas this one is it gets confused
[00:04:05] because of the facts that it sees and
[00:04:07] because of facts that it potentially
[00:04:08] knows are missing and it just answers
[00:04:10] instead. And then the last one is a
[00:04:12] clash. Basically meaning you've got old
[00:04:14] data or you've got two different data
[00:04:16] sources that have clashing information.
[00:04:18] So it doesn't know which one to choose
[00:04:19] between. Very simple example. In March
[00:04:22] your policy was always refund. In June
[00:04:24] your policy is now to never refund. So
[00:04:26] when a refund question comes up the
[00:04:27] agent doesn't know which source to
[00:04:29] trust. So maybe it will trust the old
[00:04:30] one. Maybe sometimes it trusts the new
[00:04:32] one. maybe it just makes something else
[00:04:33] completely up. Now, this next piece that
[00:04:35] I wanted to talk about is expertise
[00:04:38] versus situational context and this is
[00:04:39] also very important and it relates back
[00:04:41] directly into these four things. So, if
[00:04:45] you guys remember when you think about
[00:04:46] the whole idea of your second brain and
[00:04:48] if you use my framework on building your
[00:04:49] AOS which is the four C's where we
[00:04:51] basically split this up into having
[00:04:53] context, connections, capabilities and
[00:04:55] cadence and you think of the context and
[00:04:57] the connections as the second brain
[00:04:59] piece of your AIOS. I think of context
[00:05:01] as expertise and I think of connections
[00:05:03] as situational. So let me break that
[00:05:06] down so it you know actually makes more
[00:05:07] sense. So expertise context is the
[00:05:10] things that you actually need all the
[00:05:12] time. So you know who are you? What are
[00:05:15] your goals? What does your business do?
[00:05:17] That's expertise context. The way I like
[00:05:19] to think about this is an analogy of a
[00:05:21] principal and a teacher. Pretend they're
[00:05:23] trying to make a seating chart. The
[00:05:24] principal knows how classrooms should
[00:05:26] run. They know where the whiteboard is
[00:05:29] and where the, you know, the door is and
[00:05:30] they understand how you should build a
[00:05:32] good seating chart, but the teacher has
[00:05:34] the situational context of every
[00:05:36] student. Which student has bad vision
[00:05:38] and needs to sit closer? Which two
[00:05:39] students are loud and if they sit next
[00:05:41] to each other, they're going to laugh
[00:05:42] the whole class. The teacher has that
[00:05:43] situational context that you load in
[00:05:45] just in time. So here, the way I think
[00:05:47] about this is expertise context is the
[00:05:49] rulebook, right? Your policies, your
[00:05:52] pre-loaded information that needs to be
[00:05:53] in every single run. Sort of like the
[00:05:55] system prompt. Whereas the situational
[00:05:57] context is things that you need just in
[00:06:00] time. So for example, let's say you have
[00:06:02] this AIOS and you're curious about um
[00:06:04] you know a customer support ticket that
[00:06:05] came in yesterday. You don't need that
[00:06:08] customer support ticket to always live
[00:06:09] in the context. There's just no reason
[00:06:11] for that. What would that do? Well, that
[00:06:13] would add in probably a bunch of bloat
[00:06:15] and confusion, right? Or maybe even some
[00:06:17] clashing, too. So, what you do is just
[00:06:19] in time when you realize you have to
[00:06:21] answer something about this customer,
[00:06:22] for example, like Thursday at 2 p.m.,
[00:06:25] then you would go use that live lookup,
[00:06:27] pull the data in because you need it,
[00:06:29] and then you'd actually be able to
[00:06:31] enhance or augment the agent's response
[00:06:33] because it had real-time situational
[00:06:36] context. So, hopefully those six
[00:06:38] different concepts make sense. All of
[00:06:40] that contributes to this audit that
[00:06:42] we're currently running right now in my
[00:06:44] AIOS. And besides that, it just really
[00:06:46] helps you think about the way you prompt
[00:06:48] your agent, you organize your agent, and
[00:06:50] what you give your agent as far as like
[00:06:52] here's data you should always have in
[00:06:53] AIOS and here's data that you only need
[00:06:55] to grab every once in a while. Real
[00:06:57] quick guys, a quick message from today's
[00:06:58] sponsor, Hyper Agent. So, a couple of
[00:07:01] videos back I showed you the council
[00:07:02] that I built on Hyper Agent and enough
[00:07:04] of you guys asked for it that I actually
[00:07:06] put the whole thing up there for you to
[00:07:07] just go and grab. So, a quick refresher,
[00:07:10] Hyper Aagent is built by the Air Table
[00:07:12] team, and it spins up a real cloud
[00:07:14] machine for every single agent. You get
[00:07:15] a full browser, a shell, and all the
[00:07:17] tools to go do actual research. So, I
[00:07:20] used that to build a council of five
[00:07:21] agents, each with its own persona. So,
[00:07:24] for example, this week I dropped a
[00:07:25] course idea into Slack, and then the
[00:07:27] council went at it. One played the
[00:07:29] skeptical buyer, one pulled what
[00:07:30] competitors already charge, and one
[00:07:32] stress tested the math. Then they came
[00:07:34] back to me with a verdict, where it was
[00:07:36] weak, the cheapest way to test it before
[00:07:38] I build anything, and a few things I
[00:07:39] honestly didn't want to hear. Now, you
[00:07:41] could go build this council yourself,
[00:07:42] just like I did, but now you don't have
[00:07:43] to because I published my exact council
[00:07:45] on the Hyper Agent Marketplace. So, you
[00:07:47] can sign up, you can install it, and you
[00:07:48] can run your own idea through it in just
[00:07:50] one click. And my link gets you $1,000
[00:07:53] in free credits to start, which is down
[00:07:54] in the description. So, go get your
[00:07:56] ideas roasted, and let's get back to the
[00:07:58] video. Okay, so this audit finished up
[00:08:00] in about 2 minutes. So, let me go to the
[00:08:01] top and let's just read through this
[00:08:03] real quick. So, here is the OS audit on
[00:08:07] um July 22nd. It was my third run today.
[00:08:09] I was testing it out, making some
[00:08:10] tweaks, but anyways, the knowledge here
[00:08:12] is current through June 29th, so almost
[00:08:14] a full month ago. What we have here is
[00:08:16] the routing integrity is red. There's an
[00:08:18] OTAA mis route and upped.
[00:08:21] We have index truth also red. Red being
[00:08:23] bad, green being good. Index says 55
[00:08:26] folders, but disk has 79. Index has 52
[00:08:29] rows. You can see freshness is a red,
[00:08:31] bloat duplication is a yellow, hygiene's
[00:08:33] a red, context placement red. A bunch of
[00:08:35] problems that we need to solve here with
[00:08:36] our AIOS. It tells us basically why it
[00:08:39] found all of this information. And what
[00:08:41] would wrong answer you today? So any
[00:08:43] postjune 29th business questions would
[00:08:45] give me a confident June state answer,
[00:08:47] which would be wrong. If I asked about
[00:08:49] how Q3 OTAAS are going, it would misoute
[00:08:51] and it would give me wrong info. If I
[00:08:53] asked what's in the projects, it would
[00:08:55] give me stale data. So, it's showing me
[00:08:56] all of these issues that are currently
[00:08:58] living because it did a full audit of
[00:09:00] our OS. And then it gives us a fix list
[00:09:03] which says await approval. But we could
[00:09:05] say, okay, yeah, let's go do A, B, C,
[00:09:07] and D right now to get everything back
[00:09:09] up to date and everything actually
[00:09:10] working the way that it should be. So,
[00:09:12] look what it recommends. Finish
[00:09:13] inflight. So, commit the cleanup
[00:09:15] decisions. Rename the row scale blah
[00:09:16] blah blah. Those are all things that we
[00:09:18] could say, "Yep, Opus 4.8, go ahead and
[00:09:21] do that." We have routing plus index
[00:09:23] truth. So, just fixing some of the
[00:09:24] stuff. We have data catchup. So
[00:09:26] ingesting more wiki from my Q&As's and
[00:09:29] from my meetings and stuff like that.
[00:09:31] And then it also suggests durability. So
[00:09:33] having a weekly cron for fireflies which
[00:09:35] is you know my meeting transcripts,
[00:09:37] YouTube polls, archive sweeps, quarterly
[00:09:39] reruns. So it's helping us constantly
[00:09:41] build this thing to make it better and
[00:09:43] better. So that was the actual audit
[00:09:44] deliverable. Let me real quick show you
[00:09:46] guys the actual skill. So in mycloud in
[00:09:49] my skills, if I go to my OS audit and I
[00:09:51] pull up the skillmd, I can do control
[00:09:53] shiftv. if you guys are in Visual Studio
[00:09:55] Code, so we can just preview it a little
[00:09:57] bit better. We have the skill, the
[00:09:58] description, and the argument hint. And
[00:10:00] basically, I'm not going to read all
[00:10:01] this, but let's take a look at what I'm
[00:10:02] telling it. So, OS audit, is your AIOS
[00:10:05] still true? This is your operating
[00:10:06] manual. Indexes and wiks are claims
[00:10:08] about what exists and what's current.
[00:10:10] The audit checks every claim against
[00:10:11] reality. Read only, never fix, or rename
[00:10:14] or delete. Just give a report of what
[00:10:17] needs to be changed. And this works on
[00:10:18] any cloud code project. So, here is why
[00:10:21] I wanted to tell you guys about those
[00:10:22] different things. Here it goes through
[00:10:23] the difference between poisoning, bloat,
[00:10:25] confusion, and clash. And then it also
[00:10:27] goes through expertise versus
[00:10:28] situational context. And then we get
[00:10:30] into the actual steps that this audit
[00:10:31] will be running. So step zero is prior
[00:10:34] report and recent evidence. So look for
[00:10:35] earlier reports inside of the audit
[00:10:37] folder. If one doesn't exist, then
[00:10:39] create that audit folder real quick. You
[00:10:40] can see that for a large project of 100
[00:10:42] plus folders to fan out one explore sub
[00:10:45] agent per check below, giving each the
[00:10:47] checks instructions verbatim plus the
[00:10:49] project route, and then you merge their
[00:10:51] reports. So utilizing some sub aents
[00:10:52] here the bigger that your project gets.
[00:10:55] So the very first check is routing
[00:10:56] integrity. Basically does everything it
[00:10:58] points to exists. So it will read
[00:11:00] through the cloudmd the local the agent
[00:11:02] MD. It'll read through these different
[00:11:04] routing projects or sorry routing files
[00:11:06] that are basically a table of contents
[00:11:08] because it's probably more than just one
[00:11:10] that you have in here especially if
[00:11:11] you've added in some things like a
[00:11:12] karpathy wiki or even multiple karpathy
[00:11:15] wikis. It will also look in the reverse
[00:11:16] direction. It will see if there are
[00:11:18] things that are completely misouted,
[00:11:19] which sometimes happens, and it will
[00:11:20] spot check everything. Then it will go
[00:11:22] to index truth. Do the indexes match the
[00:11:25] disk. Then it will go to freshness. Are
[00:11:27] all the data feeds current? So it will
[00:11:29] look and see if they are fresh,
[00:11:31] drifting, frozen, retired, or if they're
[00:11:33] on demand. And it will go through all of
[00:11:35] your different connections and
[00:11:36] understand when do you need to pull
[00:11:38] things in or, you know, do you only do
[00:11:40] that when kind of like a situational
[00:11:42] context presents itself. It will look at
[00:11:44] memory. it will go into looking for
[00:11:46] bloat, duplication, organization. So,
[00:11:48] that's basically how this works. I'm not
[00:11:50] going to read this entire thing out, but
[00:11:51] the skill is downloadable for free
[00:11:53] inside of my free school community. The
[00:11:54] link for that is down in the
[00:11:55] description. Okay, so now that we've
[00:11:57] seen a quick example and some background
[00:11:59] context on why I built it like this and
[00:12:01] why that's important, let's talk about
[00:12:03] these five hacks. So, this first one is
[00:12:07] CloudMD as a router. So, a lot of you
[00:12:10] guys are probably when you're building
[00:12:11] very specific projects, you're using
[00:12:13] CloudMD sort of like a system prompt.
[00:12:14] sort of like, hey, here's your
[00:12:16] background. Here's what you do, blah
[00:12:17] blah blah. And for the most part, that
[00:12:19] is correct. But the way that I have my
[00:12:22] um Herk 2 AIOS set up is I have it all
[00:12:26] under one massive folder. So, if you see
[00:12:28] right here, let's just call this one my
[00:12:30] Herk 2 project. Now, what I have inside
[00:12:32] of Herk 2 is a bunch of folders.
[00:12:34] Literally, just a bunch of folders. And
[00:12:36] then some of those folders have their
[00:12:38] own folders inside. And some of those
[00:12:39] folders have their own folders inside
[00:12:40] there. And that's how I have mine set
[00:12:42] up. And the reason I like to do it this
[00:12:44] way is because I like to just be able to
[00:12:46] push this main folder to GitHub and
[00:12:49] everything backs up. So for me, that was
[00:12:50] the easiest and I like it that way. You
[00:12:52] don't have to do it, but that's honestly
[00:12:53] the way that I recommend. That also
[00:12:55] means I could CD into this directory and
[00:12:57] this has its own cloudmd and so does
[00:12:59] this one and so does this one. So that's
[00:13:00] where I can set more like specific
[00:13:02] project level sort of system prompts if
[00:13:04] I want. But this main cloudmd that I use
[00:13:06] up here, I treat this almost purely as a
[00:13:09] router. So let me show you guys that. If
[00:13:11] I go into my Herk 2 and I go to the
[00:13:12] cloudMD and I preview this here, what do
[00:13:15] we see is basically this is routing. So
[00:13:17] I start off saying, "Yeah, hey, you're
[00:13:18] Nate Herk's AI operating system. Your
[00:13:20] job is to help him spend less time in
[00:13:21] operations, blah blah blah." But here is
[00:13:23] where you actually go to find data. You
[00:13:25] know, here's where things live. If you
[00:13:26] need this, you go here. If you need
[00:13:29] this, you go here. If you need this, you
[00:13:30] go here. If you need this, you go here.
[00:13:32] All of this is basically just a routing
[00:13:34] table. And then I get into like the
[00:13:35] knowledge base. Here's the wiki path.
[00:13:37] Here's the hot cache. Here's the index.
[00:13:38] Here's the GP fallback. Right? Here's
[00:13:40] the memory system. Here's this. Here's
[00:13:41] this. Here's this. Here are the tools.
[00:13:43] Here's this and this. You know, there's
[00:13:44] obviously more than this, but here's
[00:13:46] where my API keys live. Here's where
[00:13:47] skills and agents live. Here's where
[00:13:49] decisions live. Here's templates. Here's
[00:13:51] references. Here's projects. Here's
[00:13:53] other worlds. And other worlds are
[00:13:54] basically massive other repos that all
[00:13:57] that all have their own individual
[00:13:58] GitHub repo because I like to keep
[00:14:00] everything synced, right? And so, as you
[00:14:02] can see, my cloudmd is essentially just
[00:14:04] a master routing file, just a master
[00:14:07] table of context. And so I just wanted
[00:14:09] to show you guys like the way that I
[00:14:12] kind of have mine set up with my main
[00:14:13] folders. And once again, this isn't the
[00:14:16] most optimal way and there's probably
[00:14:17] some ways that I could change this up,
[00:14:19] but this works for me right now. So in
[00:14:21] my Herk 2, right, I've got obviously a
[00:14:22] clamd I've got my cloud with all of my
[00:14:25] pretty much global skills and global sub
[00:14:28] aents and my settings here that apply to
[00:14:30] basically this whole project, unless of
[00:14:32] course I CD into one of these projects.
[00:14:34] But, you know, I've got my brainstorms
[00:14:36] folder, which is anytime I run a grill
[00:14:38] me session, it saves it here. I've got
[00:14:40] the herk brain, which is like my first
[00:14:42] overall wiki. I've got my other worlds,
[00:14:44] which are all of my other worlds. These
[00:14:46] are massive projects that I would
[00:14:48] consider standalone cla projects. So,
[00:14:50] maybe if you have clients and stuff,
[00:14:51] this is where you could put that sort of
[00:14:52] stuff. And then I've got a folder called
[00:14:54] projects, which is the largest one.
[00:14:55] Every single little time that I spin up
[00:14:57] a new chat and I start brainstorming
[00:14:59] about something or I want to create some
[00:15:00] sort of deliverable, it will save it in
[00:15:02] here. So, I'll show you guys that in a
[00:15:03] sec. And then I've also got at the root
[00:15:05] level something called brand assets
[00:15:06] where I have like brand guidelines,
[00:15:08] logos, pictures of me, things like that.
[00:15:10] So just to show you guys that in here,
[00:15:12] I'm on the desktop app this time.
[00:15:14] Obviously got, you know, different
[00:15:15] things. I've got agents, I've got cloud,
[00:15:17] I've gotcodex. So keep in mind all we're
[00:15:19] building here is a bunch of files and
[00:15:20] folders, which means you can plug in
[00:15:22] Hermes, you can plug in codecs, you can
[00:15:23] plug in anything else. So just keep that
[00:15:25] in mind. Right now obviously we're kind
[00:15:26] of focusing on claude. But either way,
[00:15:28] here's the brand assets one, right? I've
[00:15:30] got some fonts, I've got some pictures,
[00:15:31] I've got, you know, PGs here, stuff like
[00:15:33] that. If I go to my brainstorms, this is
[00:15:35] where I have some of my brainstorming
[00:15:37] sessions from the grill me. I can see
[00:15:39] I've got some audits, I've got my
[00:15:40] decision log, I've got other things
[00:15:41] here. Here's my herb brain wiki. Here is
[00:15:44] my other worlds with all of these other
[00:15:45] projects. And pretty much all of these
[00:15:47] other projects have their own GitHub
[00:15:49] reposiated with them. And let's see,
[00:15:52] here's my projects one. So, this is
[00:15:53] where it starts to get big, right? Like
[00:15:55] I said, almost everything that I do
[00:15:57] inside of this project goes in here. So
[00:15:59] that's why there's so many things in
[00:16:00] here. And what you'll notice, guys, is
[00:16:02] there's also one right here called
[00:16:03] YouTube videos, which if I open this up,
[00:16:06] this is also massive because every
[00:16:07] single one of these videos, obviously,
[00:16:09] I've got different things. So, you know,
[00:16:10] in here, I've got like transcripts, I've
[00:16:13] got, you know, scripts, I've got tests,
[00:16:15] I've got, you know, sometimes I run a
[00:16:16] bunch of um like research and I run a
[00:16:19] bunch of like Python skills for this
[00:16:20] kind of stuff. So anyways, the point
[00:16:22] being there's just so many ways I can
[00:16:25] drill down in here. This is the way that
[00:16:26] I currently have mine set up. Obviously,
[00:16:28] I'm trying to optimize it every day and
[00:16:30] playing around with different things,
[00:16:31] but this is the way that I've got it set
[00:16:33] up with one big projects folder with a
[00:16:35] lot of my work in there. And then I save
[00:16:37] other things where it makes sense. But
[00:16:39] like I said, it doesn't really matter if
[00:16:40] you have it super flat, so you've got
[00:16:42] tons of projects at your root, or it
[00:16:44] doesn't matter if you have one main one
[00:16:45] that you drill down everything into. All
[00:16:47] that matters is that you have the right
[00:16:49] routing rules in place so that you and
[00:16:51] your agents can find it. Now, moving on
[00:16:53] to number two, have AI audit itself. So,
[00:16:56] just what I did there, as you guys saw
[00:16:58] with this audit, just do this. I
[00:17:00] obviously built a skill around this, but
[00:17:01] what I used to do is like at the end of
[00:17:03] every week when I made a bunch of
[00:17:04] changes or the end of every month, I'd
[00:17:05] be like, "Hey, look through everything.
[00:17:08] Like, open up every file, look through
[00:17:10] my routing rules, and just make sure
[00:17:12] that everything's still accurate. Make
[00:17:13] sure that this all makes sense. And you
[00:17:14] know what? If you don't like how this is
[00:17:16] set up based on your best practices or
[00:17:18] based on the way that I talk to you
[00:17:19] every day, then suggest some changes and
[00:17:21] let's just, you know, keep iterating and
[00:17:23] keep scaling this thing up because I
[00:17:24] know I add a lot of data to you every
[00:17:27] single week. And right now, you guys
[00:17:29] probably know that I have a few
[00:17:30] different capacity wikis. I've got my
[00:17:32] two main ones, right? I've got my main
[00:17:33] one for my YouTube transcripts and I've
[00:17:35] got my main one for my meeting
[00:17:37] transcripts. And I originally had all of
[00:17:39] that in one master wiki. And then it was
[00:17:41] actually cloud code that suggested, hey,
[00:17:43] you know, I've noticed that you're
[00:17:44] putting in these two specific types of,
[00:17:47] you know, meeting transcripts or
[00:17:48] specific types of data every single
[00:17:50] week, like on a specific cadence. You
[00:17:52] might as well just split those up so
[00:17:53] that it makes it easier for me to search
[00:17:55] through data. So, I'm getting less of
[00:17:57] that, you know, what do we call it? I'm
[00:17:59] getting less of that bloat. I'm getting
[00:18:00] less of that confusion. And I'm able to
[00:18:02] answer you not only quicker and more
[00:18:04] accurately, but also cheaper because I'm
[00:18:05] not spending so many tokens, so many of
[00:18:07] your tokens looking through everything.
[00:18:09] So yes, I've made sort of a more formal
[00:18:11] audit process with that skill that you
[00:18:13] guys can check out, but you can also
[00:18:15] just have a conversation, right? I think
[00:18:17] a really important mindset shift is to
[00:18:18] realize that everyone's building their
[00:18:20] own second brains. Everyone's doing a
[00:18:21] little bit differently and there's not a
[00:18:23] right way. There's the only way that
[00:18:25] you're doing this wrong is if you're
[00:18:27] constantly getting wrong answers and
[00:18:29] you're not doing anything about it. But
[00:18:30] besides that, like don't get so stressed
[00:18:32] out about, oh, you know, I saw Nate do
[00:18:34] it this way or I saw this other YouTuber
[00:18:35] do it this way. Just do it however it
[00:18:37] works for you. I think a really good
[00:18:38] test is could you pull up your file
[00:18:40] explorer, you know, could you pull up
[00:18:42] your file explorer right here? Could you
[00:18:44] find like think of something that you
[00:18:46] did and see if you could find it without
[00:18:47] searching, without asking Claude, see if
[00:18:49] you could find it. And if you can follow
[00:18:51] your different folders and you can find
[00:18:52] the path yourself, then it's probably
[00:18:54] set up pretty intuitively where an agent
[00:18:56] could also do so, especially if it had
[00:18:57] some routing rules in place. So, I'm
[00:18:59] constantly making deliverables in here
[00:19:01] and then I'm just finding them manually
[00:19:02] because I want to make sure that this is
[00:19:03] still intuitive to me and that I
[00:19:05] actually understand my own second brain,
[00:19:07] my own AIOS. Okay, moving on to number
[00:19:10] three. Build automations to update data.
[00:19:12] If you guys remember here, right here in
[00:19:15] the audit, it said durability weekly
[00:19:17] cron for these different things. What
[00:19:19] you'll notice is as you start to use
[00:19:21] this thing more and more, you're
[00:19:22] probably going to be telling it
[00:19:23] frequently, hey, can you go pull that
[00:19:25] data or hey, can you go do this? And you
[00:19:27] might realize that this isn't sort of
[00:19:29] like a just in time sort of situational
[00:19:30] context thing. Like for my wiki, every
[00:19:33] single Monday I have a Q&A, I want that
[00:19:35] in there. Every single Tuesday when I
[00:19:37] meet with my leadership team, I want
[00:19:38] that in there. So why not just set up
[00:19:40] crrons to automatically pull that stuff
[00:19:41] in there so that if I for some reason
[00:19:43] forget to after one of my meetings, I
[00:19:45] don't have to worry about it. And next
[00:19:46] time I go talk to my agent, it will
[00:19:49] already be there. And I know that sounds
[00:19:51] simple, but it's something that I've
[00:19:52] noticed a lot of people aren't doing. So
[00:19:54] definitely set up some sort of crons to
[00:19:56] pull in the data that you want to always
[00:19:58] be living inside of your local project.
[00:20:01] As you guys know, that's super simple.
[00:20:02] All you need is basically the API key
[00:20:04] and you can say, "Hey, you know what,
[00:20:05] Claude, go do this for me. Set up this
[00:20:07] cron, set up this routine or help me
[00:20:09] push this, you know, script onto modal
[00:20:11] or whatever it is." You can set that up
[00:20:13] really easily with natural language.
[00:20:15] Number four is to segment knowledge. So
[00:20:18] as you guys know, I have two different
[00:20:19] wikis. I've got my YouTube one, I've got
[00:20:21] my U meeting transcript one, and I
[00:20:23] segmented them because they were both
[00:20:25] starting to grow, and I planned to keep
[00:20:27] growing those and growing those. So, the
[00:20:29] more you can segment stuff out, the
[00:20:31] better. If you find yourself having
[00:20:33] little like nodes of knowledge that are
[00:20:35] going to keep growing that are very
[00:20:36] distinct and different, then it's so
[00:20:38] much easier to split those up because
[00:20:40] now your agent knows, okay, if I have to
[00:20:43] find something related to, you know, um,
[00:20:45] Apify for some reason, let me check if
[00:20:47] Nate's ever made a video about that. and
[00:20:49] I know exactly to go to his YouTube
[00:20:51] video transcripts wiki rather than
[00:20:53] having to search through potentially
[00:20:54] five or 10x more files in order to find
[00:20:57] what I'm looking for. So, it's just
[00:20:58] about how can you narrow the actual
[00:21:00] context that your agent is going to be
[00:21:02] looking through? And a very common
[00:21:04] question I get around this whole
[00:21:05] segmenting knowledge idea is where do
[00:21:07] client projects go and like should I put
[00:21:09] everything under one folder? And the way
[00:21:12] that I answer this question is basically
[00:21:13] that if I was working with a bunch of
[00:21:15] different clients, I would 100% keep
[00:21:17] information internally inside of my AIOS
[00:21:20] and I would segment that by client. So
[00:21:22] I'd probably have one folder in here.
[00:21:24] I'd have one folder here called like,
[00:21:25] you know, clients. And then I'd have
[00:21:28] client A, client B, client C. And then
[00:21:31] in there I'd have different files that
[00:21:33] refer to what I'm working on with this
[00:21:35] client. But the caveat here is if I was
[00:21:38] working on something like a very
[00:21:39] specific deliverable for this client, I
[00:21:41] would probably build that out over here
[00:21:44] because this would maybe be like my
[00:21:45] client-f facing you know um repo and
[00:21:49] what I do is I would say okay in here
[00:21:52] this is where it lives right this lives
[00:21:53] in my it's typing in a different color.
[00:21:56] This lives in my C users you know Nate H
[00:21:58] whatever inside of a folder called
[00:22:00] client A. But what I'd have in here
[00:22:02] would be the internal knowledge like,
[00:22:03] hey, you know, we started working with
[00:22:05] this client on June 22nd. He signed the
[00:22:06] contract on June 25th. This was our
[00:22:08] project price. Here are the, you know,
[00:22:10] discovery calls. Here are the here's the
[00:22:12] scope of work. But here is where I'd
[00:22:14] have the external stuff, which would be
[00:22:16] like the actual deliverables that I'd be
[00:22:18] giving this client so that I could, you
[00:22:19] know, potentially have him be a
[00:22:21] collaborator on this repo or I could,
[00:22:23] you know, push this to a certain
[00:22:24] environment, whatever it is. I would
[00:22:25] keep it segmented a little bit away from
[00:22:27] my actual internal AIOS, but I would
[00:22:30] 100% still be giving my AIOS context of
[00:22:32] this because it still needs to know
[00:22:34] about this engagement. It just maybe
[00:22:36] doesn't need to own all of the stuff
[00:22:38] inside of it when I'm pushing my whole
[00:22:39] repo, things like that. So, it's very
[00:22:41] situational and hopefully this is, you
[00:22:43] know, hopefully you understand like that
[00:22:44] there's no right or wrong way to do it.
[00:22:47] There's just wrong answers that you can
[00:22:49] get and that's wrong. And then what I
[00:22:51] have here for number five is to
[00:22:52] backtrack. I've I've obviously stressed
[00:22:55] the importance of like when you realize
[00:22:57] something is wrong, when you realize it
[00:22:59] searched for five minutes for something
[00:23:00] it should have found instantly or it
[00:23:01] searched and said, "Hey, I don't have
[00:23:03] access to that, but you know it's in
[00:23:04] there." You have to correct it, right?
[00:23:06] You say, "Hey, you know, you actually
[00:23:08] have access to that, so please make sure
[00:23:09] that never happens again. Make sure
[00:23:10] you're checking things first." But more
[00:23:12] importantly, have it backtrack. I found
[00:23:14] a lot of success in that when I say,
[00:23:15] "You know what? You told me you didn't
[00:23:17] have access to this, but I know you do."
[00:23:19] So, go look through what you did, where
[00:23:22] you searched, and help me figure out why
[00:23:24] you didn't find that data right away.
[00:23:27] And then once it does that, it says,
[00:23:28] "You know what? I made a mistake. I'm
[00:23:29] sorry about that. This is what I did.
[00:23:31] This is where I should have looked, and
[00:23:32] I would have gotten that much faster."
[00:23:33] Now that you've had it prove its own
[00:23:35] mistake and tell you what it did wrong
[00:23:37] and how to fix it, then just have it fix
[00:23:39] it. Have it update the routing. Have it
[00:23:41] maybe even move stuff or reorganize
[00:23:42] stuff based on what it found when it was
[00:23:44] backtracking. And that works a lot
[00:23:46] better than just saying, "Make no
[00:23:48] mistakes. Don't let that happen again.
[00:23:49] So anyways, I know that second brains
[00:23:52] and AI operating systems very very hot
[00:23:54] topic right now and as they should be
[00:23:56] and a big problem that we're looking at
[00:23:58] we're talking to businesses about that
[00:24:00] obviously I know every business is
[00:24:01] having is once people start building
[00:24:03] their own second brains and their own AI
[00:24:05] operating systems how do you sync all
[00:24:06] the data together at the team level at
[00:24:09] the department level and that's
[00:24:10] something that I'm looking into very
[00:24:11] actively and playing around with. I
[00:24:12] don't have a great answer for you guys
[00:24:13] right now besides the fact that I don't
[00:24:16] think it's a tech problem. I think it's
[00:24:17] a people problem. I think that you could
[00:24:19] do this with Google Drive, with Notion,
[00:24:21] with GitHub. I think the problem is
[00:24:23] having people habit shift to syncing
[00:24:25] data, knowing what to pull in, making
[00:24:27] their agents read stuff, permissioning.
[00:24:29] I think it's a people and a habit
[00:24:30] problem that we need to figure out
[00:24:32] before we start pushing like, hey, this
[00:24:34] is the right way to do it. So, anyways,
[00:24:36] like I said, looking into it. I'll
[00:24:37] definitely be bringing more content on
[00:24:38] YouTube as we start to, you know, figure
[00:24:40] this out a little bit more. But that's
[00:24:42] something to be aware of. But I do think
[00:24:44] that the best thing you can be doing
[00:24:45] right now is mastering and understanding
[00:24:47] your own systems so that when you do
[00:24:49] start to bring this to a team level,
[00:24:51] it's a bit easier because you've already
[00:24:52] walked the walk. So, that is going to do
[00:24:55] it for today. I hope you guys enjoyed
[00:24:56] this one and if you learned something
[00:24:57] new, please give it a like. It helps me
[00:24:58] out a ton. And as always, I appreciate
[00:24:59] you guys making it to end of the video
[00:25:01] and I'll see you on the next one. Thanks
[00:25:02] guys.

## Provenance limits

This is creator/community evidence, not verified product documentation or an independent benchmark. The description promotes Nate Herk's AI Automation Society and agency playbook, creating a commercial-interest caveat. Public availability does not establish training rights.
