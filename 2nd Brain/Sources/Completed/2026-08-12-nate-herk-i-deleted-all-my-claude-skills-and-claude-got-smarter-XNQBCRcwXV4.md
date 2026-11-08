---
type: source
title: "I Deleted All My Claude Skills... And Claude Got Smarter"
published: 2026-08-12
captured: 2026-08-13
creator: Nate Herk
channel: Nate Herk | AI Automation
channel_id: UC2ojq-nuP8ceeHqiroeKhBA
video_id: XNQBCRcwXV4
url: https://www.youtube.com/watch?v=XNQBCRcwXV4
source_tier: C
status: completed
rights: internal-reference
training_eligibility: not-assessed
transcript_source: YouTube auto-generated English captions
transcript_characters: 15340
transcript_sha256: 0d23b2e9d6b828d47c0bf6fa31580e3c07c92e99e6bbb8987630cc1f0388c6f2
---

# I Deleted All My Claude Skills... And Claude Got Smarter

- Channel: [Nate Herk | AI Automation](https://www.youtube.com/@nateherk)
- Video: https://www.youtube.com/watch?v=XNQBCRcwXV4
- Video ID: `XNQBCRcwXV4`
- Published: 2026-08-12
- Captured: 13/08/2026
- Duration: 00:11:56
- Views observed at capture: 11,934
- Transcript SHA-256: `0d23b2e9d6b828d47c0bf6fa31580e3c07c92e99e6bbb8987630cc1f0388c6f2`
- Transcript source: YouTube auto-generated English captions; errors are possible.

## Transcript

[00:00:00] So, I listened to the creator of Claude
[00:00:01] Code explain why Claude has gotten worse
[00:00:03] and how to actually fix that. And I
[00:00:04] learned something that sounds really
[00:00:06] weird, but more skills and more system
[00:00:07] prompts are probably breaking your
[00:00:09] system. So, I dug deeper into this and I
[00:00:10] started doing some testing and I found
[00:00:12] that there are three super important
[00:00:13] things that everyone has to be doing
[00:00:14] right now. It's super easy to do and you
[00:00:17] don't need any technical experience to
[00:00:18] actually implement this stuff. So, I
[00:00:20] don't want to waste any time. Let's just
[00:00:21] get straight into the video. So, let's
[00:00:22] just start off with some real quick
[00:00:23] context on what they're actually doing
[00:00:24] behind the scenes at Enthropic.
[00:00:26] >> Let's talk a bit about the new release.
[00:00:29] You actually deleted over 80% of the
[00:00:32] system prompt from claw code.
[00:00:35] >> Yes.
[00:00:35] >> Tell us more about that.
[00:00:36] >> I think something that a lot of people
[00:00:38] might not realize is um clawed code as a
[00:00:42] product and as a harness is just always
[00:00:44] changing. We're always adding stuff.
[00:00:46] We're always deleting stuff. Every time
[00:00:49] that a new model comes out, we delete a
[00:00:51] bunch of the system prompt. Change a
[00:00:53] bunch of the system prompt. We change
[00:00:55] the set of tools all the time. We change
[00:00:57] the prompts for the tools all the time.
[00:00:59] And the reason is every model is very
[00:01:03] different. So something that you did for
[00:01:06] one model maybe three months ago, it
[00:01:08] just might not translate at all to the
[00:01:11] next model. And so one thing about Opus
[00:01:13] 5 is it's just really intelligent. And a
[00:01:17] lot of the stuff in the system prompt
[00:01:19] was correcting for these behaviors that
[00:01:21] the model should have known, but uh it
[00:01:24] didn't. Now, Opus 5 just does it.
[00:01:26] >> So, that's interesting. It makes you
[00:01:27] think a little bit, but I just wanted to
[00:01:29] sort of lay the foundation of they're
[00:01:31] doing that adanthropic. They are
[00:01:33] treating each different model as like a
[00:01:34] different completely different
[00:01:36] personality, different flaws, different
[00:01:37] strengths, and different ways that you
[00:01:38] should prompt it. And so, whenever a new
[00:01:40] model drops, one of the things that I
[00:01:41] tell you guys is like, hey, run this
[00:01:43] model through your skills. Make sure
[00:01:45] they all still work. Make sure they all
[00:01:46] still feel good. And for some reason
[00:01:47] with Opus 5, it's just felt degraded to
[00:01:49] the point where I'm actually going back
[00:01:50] to 4.8 every once in a while when I need
[00:01:52] to do something and I'm just getting
[00:01:53] better results. But I never really
[00:01:55] thought about, hm, maybe if I just got
[00:01:57] rid of some of my instructions and got
[00:01:59] out of the model's way, it is actually
[00:02:01] just more intelligent now and it could
[00:02:02] handle those things. So take a look at
[00:02:04] this next clip.
[00:02:04] >> Yeah. And and for people that aren't
[00:02:06] building aic products, but you're using
[00:02:08] cloth code every six months, delete your
[00:02:10] quadd, delete your skills, delete your
[00:02:13] hooks, see what the model does, and it
[00:02:15] might surprise you. And actually for
[00:02:17] Opus 5, this is something we really do
[00:02:20] recommend is just try deleting all of
[00:02:22] these things because the model might
[00:02:25] really just not need all those
[00:02:27] instructions that you needed for past
[00:02:28] models.
[00:02:28] >> So when you think about that for a sec,
[00:02:31] I feel like that almost sounds
[00:02:32] counterintuitive because what we've been
[00:02:33] told is, hey, you know, if everyone has
[00:02:34] access to the same model or some this is
[00:02:36] something that I say a lot, then
[00:02:37] wouldn't everybody be getting the same
[00:02:39] results? And to an extent that is very
[00:02:40] true. But if Boris is basically saying,
[00:02:42] hey, remove your skills, remove your own
[00:02:44] system prompts, and just see what's
[00:02:45] possible. It's a different way to think
[00:02:47] about it because the the the immediate
[00:02:49] thing that I think about is like, okay,
[00:02:51] let's say that I was teaching um a
[00:02:53] 10-year-old, a college student, and
[00:02:55] someone that's been in the workforce for
[00:02:57] 10 years how to do something, how to do
[00:02:58] something like create a slide deck. I
[00:03:00] would probably give the 10-year-old the
[00:03:02] most specific instructions. I would say,
[00:03:03] "Hey, here's exactly what you should be
[00:03:05] looking for. Here are the 10 slides to
[00:03:07] make. Here's what the title should look
[00:03:08] like. Here's the color. Here's the way
[00:03:09] that the text should be formatted." I
[00:03:11] would be super specific and I basically
[00:03:12] wouldn't give that 10-year-old any
[00:03:15] freedom really to just kind of go
[00:03:16] experiment because if it's a high stakes
[00:03:18] thing, we want to just steer it. But as
[00:03:20] you work your way up the chain in, I
[00:03:21] guess like intelligence and experience,
[00:03:23] what if you gave that same instruction
[00:03:25] set to the person who's been working for
[00:03:27] 10 years and has made hundreds of slide
[00:03:29] decks, you're going to get in their way.
[00:03:31] They're not going to be able to actually
[00:03:32] use their subject matter expertise and
[00:03:34] their intelligence to put their own spin
[00:03:35] on it. And so I'm not saying that it's
[00:03:37] always the case, but I think that there
[00:03:39] is an element of like removing some of
[00:03:41] the some of the like kind of
[00:03:42] instructions and constraints on a model.
[00:03:44] They call this unhobbling the model,
[00:03:45] which I'll play a clip from in just a
[00:03:47] minute here. But take a look at this
[00:03:48] example I ran. So after I watched this
[00:03:49] interview, I made a duplicate of my repo
[00:03:51] and I took away the cloud MD and I took
[00:03:53] away all my skills and I just started
[00:03:54] using it a little bit to see how it
[00:03:56] worked and it was okay. But what my gut
[00:03:58] is telling me about that is when we're
[00:03:59] doing something like we have, you know,
[00:04:01] um, an AI operating system and we have
[00:04:03] the cloud MD which is kind of routing
[00:04:04] around to, hey, here is Nate's business
[00:04:07] context. Here are where all these files
[00:04:08] live. Here are where the wiks live.
[00:04:09] That's important. We still need that
[00:04:11] context of, hey, Mr. Cloud Code, here's
[00:04:14] where you find your things. But when it
[00:04:15] comes to actual tasks, maybe you just
[00:04:17] get out of the way a little bit and
[00:04:18] that's where your skills aren't as
[00:04:20] important or your skills are changed.
[00:04:21] And so what I mean by this is take a
[00:04:23] look. Here is an output I ran where I
[00:04:25] took this YouTube video, this uh
[00:04:26] interview that we're watching. I gave
[00:04:28] that URL to Claude and say, "Hey, make
[00:04:30] me a YouTube resource guide, like the
[00:04:32] resource guides that I make for you guys
[00:04:33] when I have other videos." And so, what
[00:04:35] this did is it broke it down, right? It
[00:04:37] it created a nine-page resource guide.
[00:04:39] It's formatted nicely. It has like these
[00:04:41] colors. It has like these little blocks
[00:04:43] and it has my also like my header,
[00:04:45] right? It's got that header image. It's
[00:04:46] got my YouTube channel linked right here
[00:04:48] at the bottom. It links to AIS Plus. So,
[00:04:50] those are things that are like very
[00:04:51] specific. So, those are things that it's
[00:04:53] like my preferences and my styles. Now,
[00:04:55] look at this version. This is one on a
[00:04:57] fresh session where I gave it basically
[00:04:59] the same prompts, but it had no skills
[00:05:00] or no context to work from. And here's
[00:05:02] what it created. Obviously, it doesn't
[00:05:04] look as good, right? It just looks a bit
[00:05:05] messier. It doesn't have nice
[00:05:07] formatting. There's no header. But I
[00:05:09] think that this is a better output
[00:05:11] because I didn't tell it specifically,
[00:05:12] hey, for a resource guide, do this,
[00:05:14] this, and this. Here's how you break it
[00:05:15] down. This actually broke this down into
[00:05:17] ideas, which I thought was really nice.
[00:05:18] And each idea has a timestamp. So here
[00:05:21] we have prompts are disposable. Here we
[00:05:22] have rebuild from observation. All of
[00:05:24] these main ideas that it covers, we have
[00:05:27] timestamps. So arguably I like the
[00:05:29] content of this version better which had
[00:05:31] no skills, no clawmd. But what I would
[00:05:34] do is I would bake this into a skill and
[00:05:35] say, "Hey, by the way, make the resource
[00:05:37] guide however you want, however you see
[00:05:39] fit. But what I want you to do is take
[00:05:41] this image and put it in the header and
[00:05:42] link to my YouTube channel at the top
[00:05:43] and link to AIS Plus at the bottom." So
[00:05:45] those are the areas where I think it's
[00:05:47] less in my mind about deleting all your
[00:05:48] skills. It's more about really thinking
[00:05:51] about them and maybe making versions of
[00:05:53] them that aren't as specific. And real
[00:05:55] quick, as I'm editing this video,
[00:05:56] there's one other thing I wanted to
[00:05:57] throw out there that I think is super
[00:05:58] important to think about, which is you
[00:06:00] can't just take advice you see from
[00:06:02] Boris Churnney or from some other
[00:06:03] YouTuber or from me or from someone in
[00:06:04] the community and just blanket statement
[00:06:07] apply it to your work. It just doesn't
[00:06:09] work like that. Because what my gut's
[00:06:10] telling me is a lot of this advice that
[00:06:12] Boris is going to tell you or that you
[00:06:13] might see Andre Carpathy tweet about. A
[00:06:15] lot of their advice is coming from the
[00:06:17] perspective of someone who's like in the
[00:06:19] weeds designing harnesses, working on
[00:06:20] massive code bases every day training
[00:06:23] models. That's not what I do. I don't
[00:06:25] know if that's what you do or not, but
[00:06:26] you should probably be taking advice
[00:06:28] from people who are using the AI systems
[00:06:30] the same way you want to. For me, that's
[00:06:31] generally bunch of research, knowledge,
[00:06:33] work, um, creating documents, creating
[00:06:36] deliverables, but not as much like
[00:06:38] building software. that's not what I'm
[00:06:40] doing on the day-to-day. So, I just
[00:06:41] wanted to throw that out there. I think
[00:06:42] that Boris has some really good advice
[00:06:43] here, but the reason why I didn't
[00:06:45] actually go out and sweep delete all of
[00:06:46] my stuff is because based on my findings
[00:06:49] and my testings, that wouldn't be as
[00:06:51] valuable to me as just kind of like
[00:06:52] reworking them. I think people that are
[00:06:54] building products and software have like
[00:06:55] these all of these skills to like build
[00:06:57] and to orchestrate. And maybe that's
[00:06:59] where those skills should be completely
[00:07:00] deleted because the model and the
[00:07:02] harness just does that better now. But,
[00:07:03] as you saw from this demo, like I still
[00:07:05] need the skills to say, "Hey, you're
[00:07:06] going to grab this image. You're going
[00:07:07] to put that there. um you're going to
[00:07:09] use these color schemes because that's
[00:07:10] like our brand guidelines. That sort of
[00:07:12] stuff is still important context for my
[00:07:14] systems for my knowledge work. So just
[00:07:16] something important to keep in mind. And
[00:07:18] Boris seems to completely agree. Let me
[00:07:20] show you guys this next clip.
[00:07:21] >> Yeah. So hobling is this idea in a
[00:07:23] research that the model is doing
[00:07:25] something and you're just getting in the
[00:07:27] way
[00:07:29] there. There's this kind of like way of
[00:07:31] thinking about it that I really like.
[00:07:32] It's very useful when you're building
[00:07:34] product and um it's called product
[00:07:37] overhang and the idea is
[00:07:41] the model is able to do all sorts of
[00:07:44] things with today's models not a future
[00:07:47] model but today's model that we have not
[00:07:50] yet realized
[00:07:52] and there are so many capabilities the
[00:07:54] model has like this that people are not
[00:07:57] aware of so there's a couple things that
[00:07:59] I will think about one is
[00:08:03] you should give the model slightly
[00:08:06] harder tasks than what you think it can
[00:08:08] do. I think a a really common mistake
[00:08:11] that I see is people are using cloud
[00:08:13] code. They're using cloud and they they
[00:08:16] just give it like way overly specific
[00:08:18] instructions. They're like, I want you
[00:08:19] to do this, but I want you to do it in
[00:08:21] this way, this way, this way. You must
[00:08:22] do like one, then two, then three, then
[00:08:23] four. And for modern models, that's
[00:08:26] actually really not the way to do it.
[00:08:28] You want to go a little bit higher
[00:08:29] level. You want to describe the task,
[00:08:31] you want to describe the guardrails, you
[00:08:33] want to describe like the exit criteria
[00:08:34] and then just go with the model cook and
[00:08:38] come back in a little bit and I think
[00:08:40] it'll it'll surprise you like and again
[00:08:42] like this is just not something that
[00:08:43] would have worked 6 months ago but it
[00:08:44] does work today.
[00:08:46] >> So if you weren't convinced when I said
[00:08:47] that earlier hopefully you're convinced
[00:08:48] now that you've heard Boris Churnney say
[00:08:50] that and I think that there's so many
[00:08:51] things that go into this right there's
[00:08:53] obviously the balance of using your
[00:08:55] closet MD in a way that doesn't hobble
[00:08:57] the model. Same thing with your skills.
[00:08:59] And then there's also the balance of
[00:09:00] actually getting an output that you
[00:09:01] like. Because I think a lot of us get
[00:09:03] frustrated when we ask cloud to do
[00:09:04] something, it comes back and the
[00:09:05] output's just very mediocre. But maybe
[00:09:07] that was on you. Maybe it was your job
[00:09:09] to say, hey, here is what good looks
[00:09:11] like. Because if it doesn't know what
[00:09:12] good looks like, how does it actually
[00:09:13] create something that's good? So like
[00:09:15] Boris said, you give it a highle goal.
[00:09:17] You set the standard and say basically,
[00:09:19] don't stop until you're done, until
[00:09:21] you've hit this standard. So when you
[00:09:22] think of setting a SL goal when you're
[00:09:23] using these AI agents, you're not just
[00:09:25] saying, hey, here's what good looks
[00:09:27] like. You're also saying here are X, Y,
[00:09:28] and Z things that you do in order to
[00:09:30] prove that this has been reached. And
[00:09:33] you keep iterating on that until you've
[00:09:35] actually proven it. You verify yourself
[00:09:36] so that I don't have to verify. For
[00:09:38] example, something that I've been
[00:09:39] throwing at the end of my SL goals after
[00:09:40] I've given it all the standards and the
[00:09:42] verification methods. I basically say
[00:09:43] like, I'm not looking for a prototype or
[00:09:45] a proof of concept. I'm looking for you
[00:09:47] to give me something that has been
[00:09:48] tested and iterated on 10 times and has
[00:09:50] been fully QA and that's ready to go to
[00:09:52] market tomorrow. That makes it a little
[00:09:53] bit more emotional. And sometimes when I
[00:09:55] prompt things with emotion, it seems to
[00:09:56] do better. But let's take a look at what
[00:09:58] Boris said about verification.
[00:09:59] >> I I think the skill nowadays is less
[00:10:02] about prompt engineering and more about
[00:10:05] figuring out how do you give claude a
[00:10:07] hard task? That seems a little bit too
[00:10:10] hard. And then how do you make it
[00:10:12] possible for cloud to verify its work
[00:10:14] along the way? And the verification I
[00:10:17] think is probably the single most
[00:10:18] important thing that people do not get
[00:10:20] right. It's really really interesting to
[00:10:22] see how the creator of Claude Code is
[00:10:25] thinking about this because the more
[00:10:26] that I get into the space and the more
[00:10:28] that I talk to people that are starting
[00:10:29] to get into the space, the more I
[00:10:31] realize that the skills that are
[00:10:34] transferring over here, it obviously
[00:10:36] doesn't matter. They're tool agnostic.
[00:10:37] If you want to use cloud code, Hermes,
[00:10:38] agent code, whatever it is, the tools or
[00:10:40] the skills that really are important is
[00:10:42] managing AI agents. And when I say
[00:10:44] managing, I mean a similar way to when
[00:10:45] you manage people. Now, I haven't been
[00:10:47] managing people for very long, right?
[00:10:49] But what I do know is that good managers
[00:10:51] don't just micromanage, right? They're
[00:10:53] not saying, "This is what you should do.
[00:10:54] This is how you do it. Go do it." They
[00:10:56] get out of their people's way. They
[00:10:58] check in with them. They review. They
[00:11:00] have judgment. They have taste. But they
[00:11:01] also let those people use their brains.
[00:11:04] Like they were hired for a reason. And
[00:11:05] so essentially, you should be thinking
[00:11:06] about all these agents and all these
[00:11:08] sessions that you're spinning up. You're
[00:11:10] using them for a reason. Outsource the
[00:11:12] thinking to them. Let them think and let
[00:11:13] them come up with ideas, but give them
[00:11:15] an ability to have other agents play
[00:11:17] devil's advocate. give them an ability
[00:11:19] to check their own work and verify.
[00:11:20] Outsource some of the thinking, but
[00:11:22] never outsource the understanding. At
[00:11:23] the end of the day, you're still like
[00:11:24] the founder of these agents and you are
[00:11:27] driving the vision, but they're able to
[00:11:28] help you so much. So, anyways, I could
[00:11:30] talk about this all day. I think that
[00:11:31] this is super interesting. If you guys
[00:11:33] want to check out this interview, it was
[00:11:34] like a 35minute interview on the Y
[00:11:36] Cominator YouTube channel. I will leave
[00:11:38] a link to it in the description as well.
[00:11:39] These are just some of the key
[00:11:40] highlights that I wanted to pull out and
[00:11:42] break down. And let me know if you guys
[00:11:44] enjoy this type of video, if you enjoy
[00:11:45] this type of breakdown. And hopefully
[00:11:46] you found it valuable, you learned
[00:11:47] something new, and there's something
[00:11:48] that you want to try. If you did, please
[00:11:50] give it a like. It helps me out a ton.
[00:11:51] And as always, I appreciate you guys
[00:11:52] making it to the end of the video, and
[00:11:54] I'll see you on the next

## Provenance limits

This is creator/community evidence, not verified product documentation or an independent benchmark. The description promotes Nate Herk's AI Automation Society and agency playbook, creating a commercial-interest caveat. Public availability does not establish training rights.
