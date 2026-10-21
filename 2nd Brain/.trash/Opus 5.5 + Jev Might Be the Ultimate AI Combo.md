---
title: "Opus 5.5 + Jev Might Be the Ultimate AI Combo"
source: "https://www.youtube.com/watch?v=_0RRAUw-mT0"
author:
  - "[[Zubair Trabzada | AI Workshop]]"
published: 2026-09-27
created: 2026-09-27
description: "Connect Claude to JEV & 9,000 apps with Zapier MCP 👉 https://bit.ly/4yhhGuV⚡ FREE (Prompt Pack - Free Community)  👉 https://www.skool.com/aiworkshop-lite🧠 Get JARVIS & AI Employees (5-min insta"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=_0RRAUw-mT0)

Connect Claude to JEV & 9,000 apps with Zapier MCP 👉 https://bit.ly/4yhhGuV  
  
⚡ FREE (Prompt Pack - Free Community) 👉 https://www.skool.com/aiworkshop-lite  
  
🧠 Get JARVIS & AI Employees (5-min install) 👉 https://www.skool.com/aiworkshop  
  
  
What happens when you combine Claude Opus 5.5 with Jev AI? In this video, I put Opus 5.5 and TypeSafe AI’s Jev head-to-head to see whether Jev can make an AI agent workflow dramatically faster and cheaper.  
We start with a live speed test comparing Claude Opus 5.5 and Jev, then run a larger 12-message stress test to see where each model performs best. You’ll see why Jev is different from a traditional LLM, how its System One decision model works, and why it can be useful for fast routing and structured decisions while Claude Opus 5.5 handles the deeper reasoning and writing.  
  
I’ll also show you how to actually build this combination inside Claude Code, connect tools through Zapier, add the Jev API, and use the setup inside my Jarvis AI assistant.  
  
Claude Opus 5.5 is Anthropic’s newest Opus model, with Anthropic reporting faster output and lower typical workload costs than Opus 5. Jev takes a different approach: instead of generating long-form text, it is designed for fast, structured decisions that can be used for routing, classification and AI agent workflows. Anthropic  
  
If you’re searching for Claude Opus 5.5, Opus 5.5, Jev AI, TypeSafe AI Jev, Jev vs LLM, what is Jev AI, how to use Jev AI, System One model, Claude Code, AI agents, AI routing, or Jarvis AI, this video shows how the two models can work together in a real build.  
  
Chapters  
  
00:00 Intro  
00:50 Setup & Test Plan  
02:08 Single Request Speed Demo  
02:52 Why Jev AI Is Faster  
04:20 12-Message Stress Test  
05:45 Speed Results & Cost Savings  
06:39 When Claude Opus 5.5 Should Write  
08:54 Build Opus 5.5 + Jev in Claude Code  
09:43 Connect Tools With Zapier  
11:54 Add Jev API  
13:54 Jarvis AI Workflow Demo  
15:43 Get the Prompt Pack  
16:57 Final Results & Next Steps

## Transcript

### Intro

**0:00** · Okay, so let's run this. Oh wow, look at how fast the right hand side is with Jeff and Opus 5.5 working together versus Opus 5.5 alone. It already processed nine requests and this side is only at five right now. This is crazy.

**0:13** · Can Jev make Claude Opus 5.5 10 times faster and cheaper? To find out, I built this real life customer request dashboard. We're putting 12 actual requests through two versions. On the left hand side, you got Opus 5.5 handling everything by itself. And then on the right hand side, you got Jev and Opus working together. We'll compare the speed, the number of claude calls, and how each version handles the requests.

**0:37** · Then I'm going to explain how this could fit into a real business workflow and show you step by step how to build something like this and give you all of the prompts completely for free. So you can just follow along and create your own version for your business or a client. All right. So, imagine this is your business support desk, right?

### Setup & Test Plan

**0:53** · You've got emails coming in into inbox.

**0:55** · You got people filling in requests on your website. You got customer complaints coming in. And everything needs to be processed and it needs to go to the right department for that particular request to be handled. So, on the left hand side, we're going to use Claude Opus 5.5 alone, which is an absolutely remarkable model that recently got released. as far as the combination of the smartness versus the efficiency and the the amount of money it costs, it's way better than any other model in the market. And then on the right right hand side, you have Jev working with Opus 5.5 together.

**1:25** · Now, if you're not familiar with Jev, Jev is essentially a new AI technology, a new AI model. It's not a large language model. So, it's not like Claude Opus 5.5. It basically is good at making quick decisions and therefore it's incredibly fast and incredibly cheap.

**1:43** · So, in this particular scenario, we're going to test a bunch of different things. First, obviously, we're going to go through one or two uh customer requests, process that so you can see in live um see which one does a better job and then go through the details. And then afterwards, I'm going to test actually 12 message sets all at once so we can see that process together and go through the entire details to see whether adding Jeff to something like Opus 5.5 will actually make a difference. All right, so the first test we're going to run is a single request item, right? So this is a checkout problem.

### Single Request Speed Demo

**2:13** · Let's say somebody named Priya Ner, owner of Juniper Candles Company, right? Uh says that, "Hey, our checkout stopped accepting payments this morning.

**2:22** · Customers are waiting, right? Let's say you have a business that is in the uh processing of payments and somebody sends a complaint like this." Now, this is very common, right? You can apply this to any sort of business there. So, let's go ahead and run the comparison, and you'll see how both of these sides handle this. So, I'm going to click on run comparison. Look at how fast Jev with Opus 5.5 is, right? It already processed everything in 0.3 seconds while Opus alone took 1.9 seconds. So now let's go ahead and compare actually what happens. If I click on this. All right. So this is essentially a classification problem, right?

### Why Jev AI Is Faster

**2:53** · A decision needs to be made whether something like this is urgent and whether this requires a follow-up, right? That's how simple that task is.

**3:03** · Now, as far as the processing, of course, Opus is going to take its time, right? because it needs to actually grab that information, process it, and then send a request outside or send an output. On the right hand side, you see Jev actually did this by itself. It didn't even call Opus 5.5 because in this particular scenario, it didn't need to, right? Since this is a simple classification and needs a quick decision, that's where Jev is really good at because there is no output. Jev does not provide any output. It's incredible at taking a set of information with a bunch of different choices and making a quick decision.

**3:36** · That's exactly why this took 293 milliseconds versus 1.85 seconds that CLA Opus 5.5 took. Right? So all it did was it made the decision that okay, this is a follow-up. Is it urgent? Yes, it is. It needs approval. No. Task saved.

**3:50** · And it said moved it to priority number one. Right? That's how simple it made this request instead of having Claude go through the whole process step by step and making a decision. And now you can apply this in a scale. So let's say you've got thousands of this type of problem that are coming in and it just needs um you know classification like this then you can imagine how much time money and most importantly how much API request let's say if you're using Opus in their API which most businesses do is going to save you. Now, let's go ahead and try let's say 12 message set, right?

### 12-Message Stress Test

**4:23** · Because this will be the ultimate test so you can see exactly how long both sides take. And then we're going to go ahead and take a look at the results.

**4:30** · And like I said, then I'm going to talk about why this could be applied to a business and show you guys how to build something like this or a version of this. Okay. So, I'm going to click on the 12 message set. So, you can see it says 12 messages, same order in both names. your domain renewal receipt, new menu for website, refund request, webinar, contact form, sends, blank emails, give Jordan admin access, site down, quick one. Right? So there's lots of different variation of requests that are coming in, not just a simple classification where we just went through with this checkout problem.

**4:58** · Right? So now you'll see how claude comes into picture here when you're using it together with Jeff. So let's go ahead and click on run comparison. Look at that. Already on the right hand side you can see it processed eight requests in under 3 seconds and Claude is still on request three process nine requests right so you can see some of these require Jev to work with claude together or with opus 5.5 together that's why this is taking long versus the one that's just very quickly just Jev is doing everything by itself right Jev is already done and Opus 5.5 is still uh

**5:30** · processing this so that's how big of a difference this makes and like I said you can apply this at a scale and you can see how much time and how much more efficient and cost-effective this becomes when you're combining something like Jev with a powerful model like Opus 5.5. All right, so they got done. So this took 33.9 seconds processing 12 requests and it made 12 Opus calls, right? This one took 9.7 seconds or 19.7 seconds and processed 12 requests. Same thing but only made four opus calls.

### Speed Results & Cost Savings

**5:58** · So if you look on top right here the first few right. So on the left hand side obviously you're going to see only Claude because Opus is doing everything by itself. On the right hand side with these combinations as you can see the first few items did not even require Claude to jump in or Opus to jump in.

**6:19** · That's why uh Jev did all of it by itself. Right. So and then on the these are the ones that require uh Jev to essentially hand it over to Claude.

**6:28** · That's why you see that the request between Jev by itself versus with Opus 5.5 together takes this one takes 3.57 seconds that takes 246 milliseconds. So if we compare this so this one let's say price for small site if we go to that one right price for small site this

### When Claude Opus 5.5 Should Write

**6:47** · requires an actual draft that or an actual response right so that's why claude is needed here obviously so if we click on this price for a small site so somebody sent a request saying I run a plumbing business and need a simple website maybe five pages what would that cost and how long does that take right so now this is something that's going to require a response back therefore

**7:10** · this Jev on the right hand side said okay this one actually needs a draft reply is it urgent no it's not does it need approval no so that's where now opus wrote the draft so this one Jeff said okay I've decided that this is not something that I could do myself obviously right because this requires a respond therefore I'm going to get opus involved so that's why the draft for both of them looks exactly the same right because same thing on the left hand side opus did this draft automatically on the right hand side the save draft was written written.

**7:37** · But of course, like I said, that quick decision was made by Jev. Therefore, this side is still way faster than your Opus. So, this side it took three three and a half seconds versus this one where it took almost 5 seconds. So, even when Opus gets involved, you can see that this side is a lot faster and a lot more efficient. Now, same thing you can compare on the bottom. So, you can see uh adding an online store maintenance after. So, these are the ones that require draft or some kind of a processing. Therefore, Claude gets involved and Jev makes that request there.

**8:09** · So, in the bottom, I'm just, you know, uh filtering these with with with different scenarios, whether something requires a task, a draft, or a review, and uh just kind of comparing the two side by side, but that will give you that essentially gives you a good idea of how good and more efficient this is.

**8:25** · Now, of course, this could be applied to any business scenario, right? You don't have to just look at it from a AI customer support perspective. This could be applied to any scenario, but AI customer support is probably the best situation for this so I can so that way we can actually see this and work. So if you want to build something like this, I'm going to show you how you can gain access to the prompt pack in a little bit. Again, it's going to be completely free. I'm going to put the link in description, but I'm going to show you exactly how to get that because sometimes people get confused there. But of course, we're going to uh build all of this. You would have to build this inside clot code.

### Build Opus 5.5 + Jev in Claude Code

**8:55** · So I'm going to show you the few tools that you need to attach in order to build something like this. So that way you can just follow along using that prompt pack. All right.

**9:04** · So I'm inside my cloud code. Of course, we're going to use the desktop app. So if you don't have that installed, please make sure you install that because that's going to be that's going to make your life a lot easier. Right. So after you're here, just go to cloud code. What we need to do is of course make sure you're using Opus 5.5 just because it's the best model right now in my opinion of how efficient it is, how fast it is, how smart it is, right? It's basically FA Fable 5.5 5.1 with half the price because the input token and output tokens are a lot cheaper.

**9:33** · Uh so once you select that I'm keeping it at max but feel free to use extra as well. Uh that works really well as well. All right so in order to build something like that what you need to do is first of all connect this to an MCP tool that could give you access to all of the tools that you're using let's say for your customer support right? So let's say you have a c a business that or if you're building something like this dashboard that we looked at. Of course there's going to be lots of tool that needs to be connected together if this is going to be a real life scenario.

### Connect Tools With Zapier

**10:05** · So uh a lot of the requests that are inside this some of them came from email some of them came from um a contact form that was sent on our website and then a bunch of other ones that was coming in from different resources. And of course for something like this it needs to connect to different tools like Zenaskk or any other support tool. So that's why we need to be able in order to do that we need to have clot code have the ability to access all those tools. Now in order to do that the great thing is clot supports connectors.

**10:34** · So you can just go to connectors right you can go to browse connectors and you can look for individual uh uh those tools that you're using right and unfortunately Jev is not part of cloth code right now but in order to connect all of there is a shortcut right so what I'm using what I use to build this and of course for anybody I would recommend using something like a zapier because that will connect everything together and you can add jev directly there. So, if you just search for Zapier, there you go. So, it's this one.

**11:05** · So, if you click on this, I'm going to put the link in the description. Make sure you click on that link because the first thing you need to do is sign up for a Zapier account. And it's going to bring you to this MCP page right here. If you click on the link, it's going to bring you directly right here. And as you can see, I have my Types Jev already connected here and all other tools that's going to require uh something like this, right? So, Gmail, Slack, uh Canva or whatever.

**11:30** · And then in your uh situation, if it's coming in through a website request or if you need to send that and follow that to your customer support team, so you're going to need something like a Zenesk or whatever else you're using, right? So, and it's very easy to look for these things. So, there you go. All you have to do is just uh look look up that app, click on this, and you just basically connect exactly uh the permissions that you want to give. As far as the tool itself to connect Jev, so all you have to do is search for Jev here. And then this this one is called type save jev.

### Add Jev API

**12:00** · You're going to click on this. I've already added mine, right? But for yours, it's going to be let me actually remove this so I can show you guys how to install this from start. So I'm going to get rid of this remove tool. All right. So now if I click on add apps and look for Jeff, click on type save Jeff. There you go.

**12:21** · So now I can click on this, right? says ask questions because it says ask yes yes or no pick one or skill questions about some text and returns each answer and that's exactly what we want right because that's what Jev is good at and that's what uh that process of first initial step uh which is classification happens all through Jev here so once you click on this you're going to click on connect and this is going to open up this page where it's going to tell you to connect your Jev account of course mine's already connected but yours is going to look something like this all you have to do is click on connect I'm going to do connect new account.

**12:51** · So, this is going to open up this uh connection where you would have to just attach your API key. Now, in order to get your API key, it's very simple.

**13:01** · You're just going to head over to typesave.ai.

**13:03** · Sign in. After you sign into your account, you're going to if you're in a homepage, it's going to look something like this. You're going to get to the API page. You're going to click on create key. Just name it something, right? Oh, that's not what I meant.

**13:16** · Right? So, bear create key. And now you can just copy it. By the way, I'm going to delete this API key. So, don't even think about using it. You're going to paste it, click on connect, and done. Right. So, now I have my uh accounts connected here. So, both of these accounts are mine, of course, but that one uses my previous API. So, now I can choose my account here. And you're going to click on add tool. And now you have your tool added on your uh MCP server here.

**13:46** · So of course you want to make sure that whatever if you're using let's say GPT codecs right so you can do that or if you want to create something custom that's exactly what you can do.

### Jarvis AI Workflow Demo

**13:54** · So for instance for my Jarvis server right so if I uh show you right here so this is Jarvis I also use Jev inside Jarvis. So if I ask him a question Jev classifies that question and then goes and uses the Opus 5.5 brain which is also inside Jarvis. Let me show you an example. Jarvis, can you pull up my free school community?

**14:15** · Look at that. Jev is doing the classification and this is what pulled up all the information sir. You can read it yourself or if you'd like say read it out loud and I shall.

**14:24** · All right. Thanks Jarvis. So it already Jev classifies the question. Hey is this a vault question? Have I completed talking the request? Am I addressing Jarvis straight or am I just narrating?

**14:35** · And is this something that's going to require some kind of a tool use and is this something that is inside my vault which is this AI second braid? Right. So this is my uh free school community and all of my business related stuff is right here, right? So that's you see a uh representation of this and Jarvis is my AI assistant that handles everything and therefore like I said this just makes something like Jarvis which again runs on Opus 5.5 even more efficient

**15:01** · because it's classifying my question and it routing it to make sure that uh Jarvis is not processing everything using its big brain which is opus 5.5.

**15:10** · So that's how you can use this practically in all sorts of application and same thing like I said uh for a real business obviously like I said you have a bunch of different tools that are working together and that's where you can now utilize uh and connect all of the tools that you're using and then of course use cloud code with this connection right so the connection is going to look something like this and if we go back click on the plus button the connector you want to make sure that your zapiers is activated and then now you can use. So, uh the prompt guide.

**15:42** · So, let me pull that up for you guys.

### Get the Prompt Pack

**15:44** · So, this is the prompt pack, right?

**15:45** · That's going to explain everything what you're building and the different instructions that you have and then also uh give you the prompt pack. So, that way you can build something like a customer support dashboard that we looked at or you can apply this to whatever you're trying to build with cloud code using these the MCP connection there. So, in order to gain access to that, all you have to do is click on the link in the description.

**16:06** · It's going to say free community, free prompt pack. You're going to come to the community here. You're going to click go because it's going to bring you to the about page. Click on join. Again, this one's completely free. You're going to go to the classroom section. Go to YouTube resources and then you will see this inside co cloud code and codeex.

**16:20** · Just go to the bottom. You'll find the prompt pack that you can download very easily and then just follow all of the directions there and you'll be able to build something similar to this or whatever it is for your business. And if you're interested in grabbing a Jarvis, a full version of Jarvis the AI assistant here, that's going to be also in the link in the description. That's going to be inside the paid community, right? So, uh, inside the classroom section, AI assistance and AI employees, you just download this really quickly, the zip file, upload it, and you'll be able to grab your Jarvis that we just saw here for your own self.

**16:51** · So that way, uh, you can utilize that. Again, all of these links are going to be in the description. I don't want to make this video too long cuz this has already gone very, very long. But again, this is absolutely incredible. I'm going to try to build more things here with this particular combination. Uh uh because I think this is going to definitely change the way we build things and it's going to make everything a lot better, faster, more efficient, and cheaper. Anyways, hopefully you guys found this video helpful. Make sure you like, subscribe so that way you have uh you can see the upcoming videos about topics like this.

### Final Results & Next Steps

**17:21** · Uh let me know if you have any questions in the comments below. Thanks for watching and I'll see you on the next one.