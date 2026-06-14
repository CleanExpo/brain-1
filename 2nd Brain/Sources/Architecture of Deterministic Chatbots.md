---
title: "Architecture of Deterministic Chatbots"
source: "https://www.youtube.com/watch?v=pZttsrLV0W4"
author:
  - "[[Olio Apps]]"
channel: "Olio Apps"
published: 2026-06-12
created: 2026-06-12
description: "Most AI chatbots look impressive in a demo. The real challenge begins when they're expected to operate inside a real business.In this episode of Code & Cognition, we discuss why AI systems often str"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=pZttsrLV0W4)

Most AI chatbots look impressive in a demo. The real challenge begins when they're expected to operate inside a real business.  
  
In this episode of Code & Cognition, we discuss why AI systems often struggle in production and the architectural patterns that make them more reliable, observable, and trustworthy.  
  
We explore common challenges like inconsistent responses, unreliable routing, and policy compliance, and why the future of enterprise AI isn't just about chatbots, but building systems businesses can actually trust.  
If you're building AI products or exploring how AI fits into real business operations, this episode is for you.  
  
Chapters  
  
0:00 LLM as Judge, LLM as Shakespeare  
1:02 Intro & Meet the Team  
2:07 Workflows vs. Agents  
4:05 Why Enterprise AI Needs Workflows  
8:25 Moving from Chatbots to Business Outcomes  
9:00 Real-World Example: Patient Outreach System  
11:00 How Deterministic Workflows and LLMs Work Together  
13:40 LLM as Judge, LLM as Shakespeare Explained  
14:45 Why Production AI Requires Engineering  
16:10 Why You Can't Train Away Business Logic  
17:05 Can LLMs Handle Every Scenario?  
18:00 The Challenge of Human Nuance  
19:10 Programming Around Ambiguity  
19:20 Outro  
  
Olio Apps can help you build your app: https://www.olioapps.com/contact-us  
Subscribe to our monthly newsletter: https://www.olioapps.com/newsletter  
  
For the algorithm:  
#EnterpriseAI #AIChatbots #ArtificialIntelligence #LLM #LargeLanguageModels #AIAgents #AgenticAI #AIEngineering #SoftwareArchitecture #WorkflowAutomation #BusinessAutomation #CustomerExperience #HealthcareTechnology #MachineLearning #TechPodcast #CodeAndCognition #OlioApps

## Transcript

### LLM as Judge, LLM as Shakespeare

**0:00** · LLM as judge and LLM as Shakespeare, right? It's kind of like those are the two bits that are really good. And then your business, their business logic, the sequences of things to do, when to do it, what type of business rule to activate is in the workflow.

**0:17** · I think the main word we've probably used when making this chatbot is nuance.

**0:21** · And I feel like we've always come back to like, well, there's a lot of nuance and a really interesting exercise trying to program around that and prompt around that. I hope you can see now this is very high level like how we could use what the LM is good at which is like taking unstruct taking structured data unstructured data sorry and producing structured data for inputs into a classical workflow engine right and then

**0:44** · take the outputs of that and give it back to the LLM which is really good also at making up things right so composing messages so that way we use the right tool for the right phase uh to get the right business outcome.

**1:00** · Welcome back to another episode of the code and cognition podcast. Today I have three software engineers sitting with me who have been day in and day out working on agentic systems both on LLM workloads and workflows as well as uh as agents themselves. And today we're going to be talking about specifically deterministic workflows and how to refine a workflow utilizing an LLM. And Scott, Daniel, Aaron, thanks so much for being here.

### Intro & Meet the Team

**1:33** · Uh, I'm Scott and I'm the founder and one of the principal engineers at Oolio Apps.

**1:38** · I'm Aaron. I am a I am a principal engineer and the architect of the project we are going to discuss at Olio Apps. Uh my name is Daniel. I've been a software developer. I've been with Olio as a software engineer for a few years now and working on this project since it came to Olio.

**1:57** · Fantastic. Again, thank you all so much for taking the time to chat about this today. Now, I'm going to want to start first about the architecture of the system that you have built and what's making it uh deterministic. However, something we were just discussing was a little bit this idea that the the language and the terminology of LLM development, agentic AI development is not just evolving but also solidifying.

### Workflows vs. Agents

**2:23** · It's a very specific terminology. And this is, I think, a great thing because it means we can be consistent in what we're talking about. Training means something very specific when it comes to an LLM. And it means something very different when I'm at the gym and I'm training. So we want to make sure that we align ourselves uh properly. So I don't know if there's any any terms that you're thinking that you're going to be using a lot and make sure people who maybe who are listening that are very new just they immediately can get caught up to speed.

**2:49** · Yeah.

**2:49** · I mean we're we've been calling it a deterministic chatbot but maybe Scott there you've you've heard other terminology the published philanthropic that can describe it a little bit more recognizably.

**3:03** · Yeah.

**3:03** · In the paper u building effective agents by enthropic they kind of distinguish between workflows which are kind of deterministic workflows where you farm out part of the logic to an LLM and agents which is more like where you give it a prompt and you give it some tools and then but then the a and then the LLM or the agent is kind of self-determining what it's going to do.

**3:28** · So workflows versus agents. So I guess our project would be more accurately described as a workflow powered by an LLM, right? To do the various aspects of it.

**3:42** · Yes, deterministic chatbot is how I call it, but actually it matchs nicely to that the way they describe it at at anthropic.

**3:49** · Yeah, it's like a deterministic chatbot workflow engine.

**3:54** · Yeah.

**3:56** · Excellent. Thank you for thank you for uh you know teaching everyone especially even me uh something new today. So this is this is quite great. Now maybe let's have like one more like foundational or remedial question which is like for someone who's very very new like why do we even need workflows? uh potentially

### Why Enterprise AI Needs Workflows

**4:16** · maybe we were all given this idea or some companies were given an idea that you can just have user sends a request to your uh open AI endpoint for chat GPT and get a response and hey we can put this into production and everything will be fine. Um why doesn't why doesn't something like that work or what have we learned from trying that over the past several years?

**4:39** · We being the marketplace rather than than us but the world what has the world learned?

**4:45** · Yeah.

**4:45** · I mean basically you need a workflow to create a business outcome that is desirable right and usually that's not just by asking one question and getting something back. that's actually as part of your business, you have very specific sets of steps or communication pathways or um or even effects that happen as a result of responses from, you know, whoever you're trying to get the outcome from.

**5:08** · So, uh it's often a business specific secret sauce, right, that you need to then automate in order to get the outcome from it. So, yeah. So uh and we've had workflows for automating outcome you know outcomes forever.

**5:29** · It's just that how do you inject an LM into right places in that workflow and it's where it's appropriate and where it's not appropriate is is actually what we're discussing here and and yeah and if you don't if you uh do that incorrectly right or less skillfully then your business outcome is not as likely to s to succeed. So that's what we've learned specifically. What do you guys think? Yeah.

**5:57** · Also, I think if you have a strict process, business rules that you need to follow, for example, if you have something that needs to occur over multiple days and this thing needs to occur on this day and this thing needs to occur on that day. That's a good example of where you might want, you know, more of a deterministic workflow versus, you know, you need these things to happen. Um, versus you're going to just let an LM decide what to do when, right? What to do, when to do it, and how to do it.

**6:27** · Just describing that in a giant essay to an LLM is less effective than you'd like and maybe less reliable.

**6:41** · less reliable. Yes. Over all the very many different scenarios that can happen, it may deviate from your curated set of steps and sequences of things to do that should produce the desired business outcome. It could very well do that. And actually, the larger the thing that you send it, the less awesome it gets. We found that out. Yeah.

**7:06** · Yeah.

**7:06** · I'd say it's also just to add on. It's kind of the same thing with a human. If you give a human 40 or 50 pages of business rules and tell them, "Go figure out how to respond to this, it's going to be very difficult for a human to go dive in and do that." It's the same thing for an LLM. So, yeah, compacting what we actually send to it is more accurate.

**7:24** · Yes.

**7:24** · And in fact, it's probably better to have three or four humans doing separate tasks and having something coordinating what they do, right? and when they do it versus just one person doing everything like you said.

**7:39** · Excellent. So, so one thing I'm hearing kind of in in summary is that if there's specific rules or or guidelines around what when and how a process needs to be done, then the LM can benefit from some structure uh regarding that regarding that and and to the degree that you know many individuals like there's maybe a

**8:00** · maybe a lot of listeners have some experience of quering LLM or using them personally, but it's different when you move out of this world of like entertainment or one-off projects. to needing uh or like a repeatable business outcome. And if you're looking for a repeatable business outcome, congratulations. You've graduated to the world of of workflows and needing a work a workflow developed for your LLM.

**8:23** · Yeah, that's a that's a fair assessment.

### Moving from Chatbots to Business Outcomes

**8:26** · Yeah.

**8:27** · Yeah.

**8:27** · you're moving out of the world of chatting and just like talking to an LLM and like you need every day your business needs to wake up and do this thing at 8 a.m. or 9:00 a.m. and then and then after this is done do that thing. So that's where workflows are handy a billion%. So where do these workflows particularly live or how do they interface with the with with the chatbot itself?

**8:51** · I guess in in context of the entire architecture. Yes. In the context in the context of the architecture.

**8:57** · Yeah.

**8:57** · So the project we were working was a is a basically a patient outreach um project.

### Real-World Example: Patient Outreach System

**9:07** · I'm just going to I'm going to to protect my customers privacy. I'll just describe it as like a dental you know dental clinic for example right. Um so then in this in this uh project a patient would leave the clinic and the outcome is that we wanted to get information back from that patient to figure out if they had a good time at the clinic or at least did not have a terrible time in the clinic and uh that's we need to understand how well their experience went.

**9:38** · So like that's the outcome like to get that automatically we wanted they wanted to use um uh uh messaging composed by the bot sent out to the patient. Right?

**9:55** · So the when we actually the types of messages we send to the patient um varied from varied in in terms of like the the time we would send it happens in sequences right maybe the initial message and then a follow-up right the bot would send different messages based on where they are in the message sequence right in terms of the initial respon initial reach out and then the um and you follow-ups and all that stuff.

**10:28** · So, that's that's a that's a just a classical business problem, right? It's a workflow issue. We need to know how long it was since we reached out.

**10:40** · There's no LLM LM in the mixture deciding the workflow is time based. However, what we do when the patient responds is now we're starting to mix the LLM with classical workflow things, right?

**10:58** · So, when the patient responds to the initial reachout, we will use the LLM to analyze structured data and features from the response in the first phase. Then based

### How Deterministic Workflows and LLMs Work Together

**11:17** · on the content those that structured data we would feed it to a classical algorithm which determines what is the nature or the style of this of the response we're going to compose and and then marry and then maybe decorate that initial structured data with additional structured data from the database.

**11:38** · Right? Um so now what we have is we have coded structured data derived by the LM given to a classical workflow function right which then says you need to create a message of this type of response.

**11:54** · Then we turn around and give that to the LLM in a third phase that says this uh looks like the structure data says the patient is not very happy right and you need to send a I'm sorry type message then we can use the LLM to compose

**12:19** · a message that matches their tone but maybe uses a template, right provided provided to it by the rest of the system in order to you know um reply in a business relevant and uh standardized way. So like the it' be a the composer would use um improvised uh composed messaging and marry it with a template and send it out.

**12:50** · You may need that for compliance for example. You have to say certain things, right? So I hope you can see now this is very high level like how we could use what the LM is good at which is like taking unstruct taking structured data unstructured data sorry and producing structured data for inputs into classical workflow engine right and then

**13:14** · take the outputs of that and give it back to the LLM which is really good also at making up things right so composing messages so that way we use the right tool for the right phase in the uh to get the right business outcome.

**13:31** · Yeah, I think hopefully this illustrates where like a workflow or deterministic logic is helpful in kind of uh coordinating calls to an LLM to like you know farm out the judgment of like what kind of message this is and then once we and then take that back.

### LLM as Judge, LLM as Shakespeare Explained

**13:54** · Okay, this is a complaint or no, this is like something else and then then farm out the composing of the response to an LLM again using like this template plus this person's information, you know, make something natural sounding.

**14:12** · I love that it's really LM LLM as judge and LLM as Shakespeare, right? It's kind of like those are the two bits that are really good. And then your business se your business logic, the sequences of things to do, when to do it, what type of business rule to activate is in the workflow, right? So, exactly.

**14:34** · That's that's the promise, right? Uh being able to have your LLM be Shakespeare or highly highly sophisticated as a judge. That's great.

**14:42** · One thing that I've that is very evident from what you're saying is that there isn't just some magic button you can press and say now have we have a deterministic workflow with my LLM inside my business use case. It requires this a it's very contextual to the process that you're that you're using in this client-f facing example. There's a lot of additional context around the sentiment of the potential customer or client, what they where they sit in relation to the business.

### Why Production AI Requires Engineering

**15:10** · First time returning, maybe they haven't chatted in a while. Is it urgent? Is are they in an urgent situation for, you know, in the dental situation? It's like, oh no, my root canal went bad or I'm a new patient. and being able to artfully understand which parts of those interactions which the business already knows about and to feed that into the LLM as this structured knowledge um take

**15:36** · some real engineering and I know and take some real engineering which uh I'm excited to get a little bit deeper into in terms of how to be talking about it but I think it's evident based off of what you were just saying Arin too about uh utili utilizing conventional algorithms and using the structured data from these interactions and feeding it back into the chatbot and how you also summarize Scott. So this is this is good that the good I think for everyone to hear that it's it requires some some sophistication. It's not just out of the box and that's okay.

**16:05** · And I'd like to like to add that what you really can't do before having that system in production and having all the production data is to hope to train all these this business logic have the LLM like derive

### Why You Can't Train Away Business Logic

**16:21** · all the nuance business logic from millions of millions of data points right which you don't have in the beginning so you can't just like pour a bunch of messages and hope that the LM will do will will figure out well given this thing and you have to do this thing next right um so so yeah it it um

**16:43** · yeah but it requires an engineering effort and last last highle question kind of on on this on the architecture of the workflow is that how mature of a perspective of it this is how I'm I'm phrasing it because I think I have my own biased opinion on on the answer so this is how I'm phrasing it but how mature do you think the perspective is to like maybe hoping or

### Can LLMs Handle Every Scenario?

**17:08** · having an idea where you can just make a variety of queries to the LLM directly and just have it spit out the exact answer that you're wanting or being able to really train something that's so perfected based off of your use case data. Do you see any problems with that with that idea or approach?

**17:31** · Well, the the problem is uh if you're dealing with like humans and what they say, right? The complexity and nuance in the human in English language. I mean, humans will get confused reading in between the lines of what's said and what is not said, you know, and how you say it and not to mention all the various random idiosyncrasies everybody has when you're communicating about something important like you know like their experience in the dental office.

### The Challenge of Human Nuance

**18:10** · Uh I would say it would be very difficult to uh to get a deterministic answer all the time, right? like determining what to do in every given situation and how to respond also like the actual composed message. It'd be very difficult to get something that will be the same all the time for all the different varieties of ways human beings can say it. I know what you guys agree or disagree.

**18:41** · I absolutely agree. I mean, there's like a thousand different ways you can say a single sentence, you know, and so like it's it's impossible to prompt for all that. Um, yeah. So, I I completely agree. It's just I think the main word we've probably used when making this chatbot is nuance. And I feel like we've always come back to like, well, there's a lot of nuance. Um, it's it's been a really interesting exercise trying to program around that and prompt around that.

**19:05** · And I later if you want I like show you examples of like you know how how why the English language makes it kind of difficult you know. Thanks for listening to code and cognition. If you like this episode be sure to subscribe, leave a review and share it with someone else who's also building the future of software. We'll see you next time.