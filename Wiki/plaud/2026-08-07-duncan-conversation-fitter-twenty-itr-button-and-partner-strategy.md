---
title: 2026-08-07 Duncan conversation — Fitter Twenty, ITR Button and partner strategy
created: 2026-08-09
source: plaud-share
tags: 
---

# 2026-08-07 Duncan conversation — Fitter Twenty, ITR Button and partner strategy

**Participants:** Duncan Perkins (identified from the supplied context; Plaud labels him “Speaker 1”), Phill McGurk, and an unidentified third speaker  
**Recorded:** 07/08/2026 at 14:56 AEST  
**Duration:** 1h43m17s  
**Source:** [Plaud shared recording](https://web.plaud.ai/s/pub_440fd0d8-ed6d-4363-8d04-ce5d2e2ad083::H52gfI__zhEMB_E7LM_bAJFVrFxe5axV3i4XmrCSamPT4BPiLBnM3MAOezLar8znufsHyIMNtyhgDPQJ14yqCwI)

> [!note] Transcript status
> Plaud generated the transcript and summary automatically. Speaker labels, names, punctuation, figures and product names may contain transcription errors. The source recording remains authoritative.

## Rana handoff

The conversation materially extends the earlier [[2026-06-20-06-20-the-itr-button-a-referral-based-financial-ecosystem]] concept:

- **ITR Button acquisition:** surface a low-cost, AI-guided tax-return pathway from search and partner websites. Dimitri guides the user and builds the client record while the user performs the regulated submission steps.
- **Single Sheet (SS):** maintain one evolving client data record covering the 20 Rules, equity/deposit, stability, credibility, ability and professional relationships. Access is client-approved and role-restricted; TFNs must not be stored.
- **SRT accountability:** generate a Summary, Recommendation and Timeline for the client and accountant, keep it open, record task completion and use recurring reminders when actions stall.
- **Satellite model:** surround each client with one accountant, mortgage broker, lawyer, financial planner and real-estate professional who refer within the satellite.
- **Platform direction:** Supabase/SQL is proposed for the SS, diary and SRT state; APIs to Xero Practice Manager or the ATO portal are preferred over manual accountant data entry.
- **Operating candidates:** Suneer was discussed as a possible ITR Button pilot partner. A formal disengagement from Blinx was discussed but not decided.
- **Open product choices:** Fitter Twenty/Wealth Twenty/Orbit naming, Wix versus another front end, Dimitri/Fitzy/Noah role boundaries, SS permissions, referral logic and partner enforcement remain unresolved.

## Follow-up actions captured by Plaud

- [ ] Send the 20 Rules to Phill.
- [ ] Define the SS data model and access controls for every satellite role.
- [ ] Implement SRT generation and the accountant/client email workflow.
- [ ] Define accountant action tracking and recurring SRT reminders.
- [ ] Decide whether Noah is deprecated and formalise Dimitri/Fitzy responsibilities.
- [ ] Define referral logic for accountants, mortgage brokers, lawyers, planners and real-estate professionals.
- [ ] Review the shortlisted names and check trademark/domain conflicts.
- [ ] Validate whether Duncan Perkins’ Wix site can support the required database, cron and access-control design.
- [ ] Contact Suneer about an ITR Button pilot.
- [ ] Make a formal decision on the Blinx relationship and any replacement partnership.

## Plaud summary

Date: August 07, 2026

Location: [Insert Location]

Participants: [Speaker 1] [Phill McGurk] [Speaker 3]

Meeting Notes
Frustration with Blinx and Seeking New Partners

[Speaker 1] expressed frustration with "Blinx," who have been unresponsive regarding a Teams meeting to discuss the ITR button.

Due to the lack of follow-up, [Speaker 1] is considering finding another partner.

Two potential new partners were mentioned:

Charlie, a recently retired acquaintance.

Suneer (also referred to as Sunea), a former employee who now has a tax agent's license and works from home, with prior experience managing an overseas back-office team in India.

Client Management and Service Gaps

An accounting practice that took over clients is reportedly not serving smaller clients well (e.g., those with a $200 value).

Approximately 10% of those clients have contacted [Speaker 1] for assistance.

The practice is perceived as missing the "bigger picture" — for example, failing to advise on superannuation or tax on savings interest.

An example was given of a client with $5 million in loans needing restructuring, but progress stalled due to a lack of communication.

The "Fitter Twenty" / "Satellite" Business Concept

The core brand concept discussed is "Fitter" — an acronym for Finance, Insurance, Taxation, Trust, Estate, and Retirement planning. Brand names considered include "Fitter Financial Services" and "Fitter Twenty."

The model builds a "satellite" of financial professionals (accountant, mortgage broker, lawyer, financial planner, real estate agent) around each client.

The entry point is typically completing a tax return with an affiliated accountant, which triggers delivery of a free book outlining the methodology.

Each satellite contains one professional per field to avoid internal competition. Professionals must refer back within the satellite, keeping the network self-contained.

Potential named satellite participants: Michael Neville (lawyer), Gemwealth (financial planner), Robbie Dunn or Michael Hajduk (real estate), mortgage brokers via Mortgage House.

Client Journey Example: "Kai"

Kai starts by getting his tax return done for a higher fee (e.g., $200 instead of $30) but receives more direction and advice.

He is introduced to the First Home Super Saver Scheme by a satellite mortgage broker, helping him build a deposit more tax-effectively.

Over time, Kai engages other satellite professionals (e.g., a lawyer for a basic will).

The system prompts the client annually about relevant services, building financial literacy at little or no cost.

After ten years, Kai has a double income, a strong deposit, and buys a property using the same satellite professionals.

The "ITR Button" and Customer Acquisition

The "ITR button" is envisioned as a tool appearing in search results when users Google questions such as "How much does it cost to get a tax return?" or "How do I file my tax return?"

Competitors like H&R Block and ITP appear in results with prices around $120–$220 and complex onboarding processes.

The system offers a lower-priced alternative (e.g., $30–$60), where a chatbot (Dimitri) guides users through the process, with the user completing much of the work themselves.

The ITR button can be placed on the websites of various satellite professionals (lawyers, accountants, etc.), directing users to the central Fitter Twenty system and initiating client onboarding.

Suneer is seen as a strong candidate to pilot the ITR button project given his back-office experience.

The Single Sheet (SS) — Core Client Data File

The Single Sheet (SS) is the central data record for each client, created by Dimitri during initial onboarding.

It is structured around five key areas:

The 20 Rules

Equity/Deposit savings

Stability (3 years of accommodation and employment history)

Credibility

Ability (income vs. outgoings, including credit cards and loans)

The SS also records professional relationships (mortgage broker, accountant, lawyer, etc.).

Satellite professionals receive controlled, client-approved access — with privacy controls (e.g., real estate agents should not see sensitive income data).

The SS grows more valuable to professionals as more client data is added over time.

Data storage proposed in Supabase SQL; tax file numbers must be excluded from the SS for privacy compliance.

A front-end portal (potentially hosted on the Duncan Perkins Wix site) allows clients to update their SS; professionals access it via a back-end system.

The SRT (Summary, Recommendation, and Timeline)

The SRT is generated by Dimitri from the SS and sent to both the accountant and the client (e.g., Kai) for transparency.

The SRT is an ongoing, never-closing item with recurring prompts to ensure follow-through.

The accountant must "tick off" actions to remain active in the satellite — an accountability loop.

Cron jobs will automate recurring SRT notifications (e.g., follow-ups after three months of inaction).

A diary system tied to the SS/SRT will be stored in Supabase SQL.

The "CTT" principle applies: set clear expectations, then exceed them by delivering earlier and at a better price.

Workflow: Onboarding a New Client

Example of onboarding a disorganized new client ("Phil the barber"):

Create an SRT document.

Send to the back-office team (India), who handle AML checks, client system setup, and data cleanup.

The timeline section specifies who is responsible, when work will be done, and estimated cost.

Chatbot Roles: Dimitri, Fitzy, and Noah

Dimitri: Front-end advisor; handles initial client tasks (e.g., basic tax return for ~$60); gathers data to build the SS; generates the SRT and coordinates with the accountant.

Noah: Originally intended to handle back-and-forth with satellite professionals to build the client's professional network. Now under consideration for deprecation to reduce redundancy — Dimitri may absorb this role.

Fitzy: Background chatbot; acts as controller of the satellite when client needs extend beyond accounting; manages broader referrals, diary management, and chases data from clients or professionals to complete process "rules" (e.g., home loan checklist).

Automating Data Collection from Accountants

One proposal is an accountant-facing portal with simple checkboxes, but there is concern accountants won't engage for small fees like $200.

Preferred solution: automate data extraction via API connections to systems like Xero Practice Manager or the ATO portal, avoiding manual entry.

Obsidian and the "Second Brain" Concept

A similar concept to what is being built exists in the market: Obsidian, which uses markdown files to capture and organize data wiki-style, using agents to retrieve information.

[Speaker 1]'s personal version is called "Second Brain" — a data library. The goal is to build "librarians" (agents) to retrieve necessary data from it.

Naming and Brand Strategy

Names under debate: DIY Home Loan, Super Home Loan, Your Loan, Hub/Spoke, Satellite, Orbit, Path, Trajectory, Voyage, Wealth Twenty, Fitter Twenty.

Feedback from Mortgage House (Bob and Rujie) disliked "DIY Home Loan."

"Orbit" appealed but has conflicts: Orbit Homes, Orbit Financial Services (Gold Coast), and Orbital Advice.

"Wealth Twenty" / "Fitter Twenty" concept centers on the "20" motif: 20-minute consult, 20 days, 20 weeks, 20 rules.

Preference for clear, easy-to-spell names; avoid confusing spellings.

Potential segmentation of branding by audience (e.g., "Super Home Loan" for certain demographics).

Personal Updates and Anecdotes

Phill McGurk mentioned his son getting his first job and needing to file two years of taxes.

Discussion about caravans: features, high prices (up to $300,000), and the bankruptcy of a caravan firm.

[Speaker 1] is looking for a place to park his parents' caravan; Gold Coast storage bays cost ~$500/month.

Phill McGurk shared personal family updates, including his wife moving out and his sons living in shared accommodation.

Next Arrangements

Send the 20 rules to Phill.

Define and document SS data model and access controls for all satellite roles.

Implement SRT generation by Dimitri and email workflow to accountant and client.

Build accountant action tracking (tick-box) and cron jobs for recurring SRT reminders.

Decide whether to deprecate Noah and formalize Dimitri/Fitzy roles.

Create referral logic for expanding satellites (mortgage broker, lawyer, financial planner, real estate).

Conduct naming review; shortlist "Orbit" and "Wealth Twenty/Fitter Twenty" variants; check for trademark and domain conflicts.

Validate hosting feasibility on the Duncan Perkins Wix site or select an alternative platform.

Contact Suneer to propose the ITR button pilot collaboration.

Make a formal decision on disengaging from Blinx and formalizing a new partner arrangement.

[Insert more]

AI Suggestions

AI Suggestions

AI has identified the following issues that were not concluded in the meeting or lack clear action items; please pay attention:

There is no formal decision or action item to disengage from Blinx; the consideration of new partners (Suneer, Charlie) remains at a discussion stage only.

The plan to have Suneer pilot the ITR button has not been communicated to him; a next step to contact and propose the collaboration is needed.

The "Satellite" and "SS" business concepts are still largely theoretical; no action items exist for developing the front-end, back-end, or formalizing partnerships with satellite professionals.

The exact mechanism for connecting the ITR button (being built by university students) with the main system (Dimitri/Fitzy) is not clearly defined — it is unclear whether they will be integrated or operate in parallel.

The SS data specification (fields, permissions, structure) has not been formally documented; a technical specification is required.

The accountant compliance mechanism ("must tick to remain in satellite") lacks enforcement details and legal/engagement implications.

Brand naming remains undecided; potential conflicts with Orbit-related names require trademark and domain checks before proceeding.

The decision on chatbot roles (deprecating Noah, formalizing Dimitri/Fitzy responsibilities) is pending; a governance and maintenance plan is needed.

Hosting choice (Wix vs. alternative) may limit technical capabilities; evaluate constraints for cron jobs, databases, and secure access control.

The issue with the other accounting practice mishandling former clients is unresolved; it is unclear whether any action will be taken to address the service gap.

[Speaker 1] needs to find a parking solution for his parents' caravan; no definitive resolution was reached.

## Full transcript

**[00:00:02] Speaker 1:** So the I T P, I T R. The guys at Blinx, I've asked them a couple of times. I've sent them through the sandbox. Did you see my podcast the other day? With Andrew Wright, I just sent him an email. It came out pretty good. There is a little podcast studio down at Burley that he does it at.

**[00:00:58] Speaker 1:** Two microphones, two cameras, pretty good setup. Quiet room. Got the special lights and all that sort of thing. Sit on the lounge and have a bit of a chat type of thing. Oh yeah, it was and then it came up pretty good anyway. So with the ITR button, I am very frustrated with the guys at Blinks because they just go. Looks great.

**[00:01:30] Phill McGurk:** But I thought you had a lady there that was going to April.

**[00:01:35] Speaker 1:** So they were going to have a Teams meeting with me. They were going to hook up weeks ago and nothing came from it. I followed them up on it, but nothing came from it. I just go well, I'm at the point now where I just go well, fuck off. I'll just go and find another one.

**[00:01:51] Phill McGurk:** Time to find your own little networker.

**[00:01:53] Speaker 1:** I'll just find my own little accountant. There is a guy I know, Charlie. He's just retired, and then there is also Suneer. Do you know Suneer who used to work for me? And Suneer has now got his tax agent's license. He's doing shit from home, and he rang me the other day and he said, "Oh, do you know any accounting practices looking to sell their book?" And I said, "You don't want to go buying a book, mate. Take it from someone that bought a book. You want to build your own book over time."

**[00:02:25] Speaker 1:** And then you are not taking on the headaches, and you are starting fresh. And then people know, this is how you operate. I said the other thing is that you've got a great job. It's a corporate role, and you don't want to put that damage by running around trying to help people with their mum and dad tax returns. So I was thinking about him the other day, and I thought well he would actually probably pilot it. The ITR button, and he would. And he's dealt with overseas teams before as well through my team called back office who were based in India. The back office team in India, they do a lot of the more intricate, detailed, mind-numbing repetitive jobs.

**[00:03:23] Speaker 1:** That are required with tax returns. To give you an example, I would speak to Phil. Phil says, "I cut hair; I am a barber. I've got three staff." Here is my zero. Here is my bank statements. It's a mess. Please help me clean it up." And I'd go, "Yeah, it is a mess," but we can get this back into tow for you." What would happen then is I would then put together that SRT summary recommendation timeline, and in that SRT, I would then send that off to the guys in back office. And they would then go, "We've got we understand what the situation is. Phil's a barber; he's got three staff; he's got statements; he's got zero; he's got no bank links; he's got all shit going on everywhere." And then they will put together.

**[00:04:17] Speaker 1:** So my recommendation is that my team will do the ID for you, the anti-money laundering. They'll pass it, they'll clean you up, they'll get you in the system. They'll filter down through what you've done so far, and then they will clean it all up for you. Then in the timeline, there's three areas to that. That's who's looking after you, when they're going to have the work completed by and roughly what the cost will be.

**[00:04:47] Speaker 1:** And then CTT falls into that, which is set expectations and then exceed them. If you are going to set those expectations, be specific in your expectations. So make sure that you don't say 'soon' in your timeline; you say 'when.' You don't say 'someone will help you'; you say that Jack will help me or Sonia will help me. So be very specific and then you exceed those expectations. You do it before the timeline that you mentioned and you bring it in at a price that is actually better than what you quoted in the first place. You are setting expectations and then you are exceeding them. Or, in other words, if someone said to me one day, 'Oh, so you are lying to the client?' Well no, you just setting expectations, but then you always strive to achieve them.

**[00:05:45] Speaker 1:** What would happen? In my world, the way I think is that the ITR button comes to life in front of that person because they've asked the question of Google.

**[00:05:58] Phill McGurk:** What's that question?

**[00:06:01] Speaker 1:** How much does it cost me to get a tax return? Where do I get my tax return done?

**[00:06:04] Phill McGurk:** How do I file my tax return?

**[00:06:05] Speaker 1:** I need to do my tax return. How quickly do I need to do a tax return? What's the average tax refund? What's the average tax fee? Who, what, where, how, and why? And what will come from those questions is H and R Block. I T P Phil might be paying for some advertising, so it's Phil the accountant. And they're all going to come in around about that one twenty. Some might be ninety. But they'll come in around about one twenty to two twenty. And then that person will filter down and they'll go.

**[00:06:40] Speaker 1:** I know that name, ITP. I'll go through them.

**[00:06:42] Phill McGurk:** They're local. Whatever.

**[00:06:43] Speaker 1:** I know H and R Block. I know Phil the accountant and they filter their way down to that website. And then it's up to that business to then say, 'Tell me a little bit more about you, Mary.' What do you want to do? How do you want to do this? Do you want to come and see us? We can do it over the phone. We've got to go through AML. We've got to go through ID. Oh shit. And there's a lot of work involved in that. And I doubt very much that ITP or H and R Block or Phil, the accountant will make a buck out of Mary. Because if Mary then next year she would just ask the same question next year. She goes and gets a tax return done, so she sees thirty bucks, which is Dimitri sitting there going, 'Hey, I'll do it for thirty bucks for you,' as little as thirty bucks.

**[00:07:32] Speaker 1:** She then goes there. What's the catch? There is no catch. I'll just help you do it. The catch is that you have to do the work.

**[00:07:38] Phill McGurk:** It's manual. You do it. I walk you through it.

**[00:07:42] Speaker 1:** Oh, okay.

**[00:07:44] Phill McGurk:** How hard is this? Dimitri's talking to you.

**[00:07:47] Speaker 1:** Well. So you've ideally got this chatbot, that's helping you through shit, right? And so well that That's pretty cool right. And then Dimitri then says.

**[00:08:00] Speaker 1:** There is a shitload of stuff going on here that you should really be talking to someone.

**[00:08:05] Phill McGurk:** There is another level behind this.

**[00:08:07] Speaker 1:** So soum so let me introduce you to

**[00:08:12] Phill McGurk:** Prime example of someone. Was my son nineteen years old. Got his first job. Hasn't done his tax in two years. Perfect.

**[00:08:21] Speaker 1:** It's not going to be sixty bucks. It's not going to be two years at thirty dollars.

**[00:08:27] Phill McGurk:** But again, he calls me. Who do I go see?

**[00:08:30] Speaker 1:** That's right. So Dimitri goes, mate, give Phil the accountant a call.

**[00:08:38] Phill McGurk:** To save some money, do some work beforehand.

**[00:08:42] Speaker 1:** absolutely. But this is the guy to talk to. And, that I wanted that to be blanks. But honestly mate they're not helping themselves.

**[00:08:54] Phill McGurk:** It not only puts a sour taste in your mouth because it's taken so long for them to come back to you, the expectation when your customers go to them. I mean absolutely. That's the part they're not understanding.

**[00:09:05] Speaker 1:** Soum and again, they've gone on board another accounting practice after me. Soum I am sitting there going.

**[00:09:15] Phill McGurk:** Sinead should go and take their don't wants because there is a lot of don't wants by the sounds of it. They don't want the two hundred dollar client.

**[00:09:24] Speaker 1:** They don't. And so but it's frustrating the shit out of me because a lot of those clients are then ringing me. Maybe ten percent of those clients are ringing me. The rest of them are going

**[00:09:36] Phill McGurk:** Hate job lot.

**[00:09:37] Speaker 1:** I'll just go down the road.

**[00:09:39] Phill McGurk:** So they're not seeing the bigger picture either, and that's the problem.

**[00:09:42] Speaker 1:** No. One of my clients rang me the other day. They have about five million dollars worth of home loans and super loans and all sorts. It's a big file, right? They're existing tax clients, Blink's clients, right? So I sent them a letter and an email saying, "Hey Tom and Vicky, they want to do a heap of restructuring. I can't do that without their tax returns and trusts and super funds and everything being sorted out. Can you guys get on to them and chase them up?" And get going. They've been in contact with us.

**[00:10:19] Phill McGurk:** So why are they contacting me then? Something's missing.

**[00:10:22] Speaker 1:** Hello, why didn't one of you guys tell me that they're like that? It pisses me off. Sunia's got a good network of Indian community. Doctors, small business people, lawyers, accountants. There is a lot of them. He's got a really good community contact there just like Branco did. Branco had a very big community.

**[00:10:52] Speaker 1:** Contact with the Serbian and Croatian community. And I think that if someone like Senea got onto this, he'd actually pass it through that community. Not just to the community but anyone coming in, like your son. Dimitri. Oh fuck, this is all there's a lot more going on here than you. That I can help you with as Dimitri, I need to step it up and get Suneia to help you. So Suneia might be open to this, and I go, mate, you can get Dimitri free of charge for at least twelve months. And with Dimitri, you get this satellite of all of these other businesses that are helping you.

**[00:11:49] Speaker 1:** Build wealth for that client because, without a word of a lie, Cenya is terrible like most accountants are at looking at the bigger picture. In other words, if your son went to Cenya, Cenya would help him knock out his tax returns, but he wouldn't talk to him about 'Hey, you've got fuck all in your super, or you've got you are paying interest on you know you are paying tax on the interest that you are earning in your savings.' He just wouldn't do any of that. He doesn't do any of that. But that's when I like Noah to then go, 'Hey, you've done your tax return with Sanea. These are some of the things that Dmitri and Sanea have picked up on: You're earning interest and paying tax on it. You've got quite a low superannuation balance for someone your age on your income.'

**[00:12:47] Speaker 1:** Need to speak to someone else in the satellite. I think I've spoken of the satellite. So, you know how the concept of the satellite works? What would then happen is Nawa would start talking to your son and would send an SRT to Jack.

**[00:13:19] Phill McGurk:** And so, I am working on your project as we're talking.

**[00:13:22] Speaker 1:** You are right. So I only threw it in the bin the other day. I don't know why I did that.

**[00:13:31] Phill McGurk:** Was it a drawing?

**[00:13:33] Speaker 1:** It was another one of my drawings. What I did with that drawing is...

**[00:13:49] Speaker 1:** Explain that full drawing and then email it to Gordon. Did I email it to just Gordon? Gordon is the tutor at Fuller University Students.

**[00:14:21] Speaker 1:** Oh. I'll send this through to you. Feel good. Gotta sense.

**[00:14:54] Speaker 1:** Something should have come to you there.

**[00:15:07] Phill McGurk:** Toby wants to talk to you about something too. I said, mate, come down today because I can't. So he wants to catch up with you about something that he's moving on.

**[00:15:21] Speaker 1:** How's he going with the caravan? You've got two caravans now out the back there.

**[00:15:26] Phill McGurk:** So I've got ours cleaned up. I've just got to get yours.

**[00:15:31] Speaker 1:** Is a pop top or yours is a

**[00:15:33] Phill McGurk:** It's a pop top as well. I've just got to get the electrician and plumber, gas fitter, whatever you want to call him. Oh it's second hand?

**[00:15:47] Speaker 1:** second hand.

**[00:15:48] Phill McGurk:** so and then I've got to seal up, Couple of leaks on the roof. Butum

**[00:15:55] Speaker 1:** So then you are going to have two caravans.

**[00:15:58] Phill McGurk:** Toby will obviously have his, and thenum so he wants to go for a little getaway with some mates shortly.

**[00:16:10] Speaker 1:** So get out of it.

**[00:16:11] Phill McGurk:** So get out of it in other words, which is fine like it's like it's almost.

**[00:16:16] Speaker 1:** Is it a four wheel drive? So you can take it on a beach.

**[00:16:20] Phill McGurk:** Off road sort of thing. Mine's just a normal cheap one.

**[00:16:26] Speaker 1:** You should see this one around the corner. I was talking to them the other day about theirs. It's a pop top, but it still has a two point seven meter clearance.

**[00:16:38] Phill McGurk:** Fuck

**[00:16:40] Speaker 1:** So it still goes higher than that once you park anyway. He's thinking of selling it. And I said, "Oh, pop top." And I said, "This is what my mum and dad are looking to downgrade to, so they can get in a garage." And they said, "Oh, you'd never get this thing in a garage." So I said, "What?" He said, "Oh no, this is a three hundred thousand dollar caravan," so what the fuck? Because it doesn't have a motor in it. Oh no, it's a caravan. Jesus! But it was from that caravan firm that went bust for eighty million dollars.

**[00:17:15] Speaker 1:** Code. There is one every couple of months. I said three hundred thousand. He said we paid two hundred and twenty, but for the same caravan today, it's over three hundred thousand dollars. Jesus. He said they've just gone up a lot in price like that.

**[00:17:33] Phill McGurk:** And the quality's gone down.

**[00:17:34] Speaker 1:** He said, but this firm up at sunny coast. He said, I said, that's really sad. I said eighty million bucks. He said, "You imagine all those people that put their deposits down on those?" And I said, "Yeah." I said, "The deposit on a three hundred thousand be like ten percent. So that's like thirty grand." Some people. He said, "No." He said, you've got to pay for eighty percent of the build before it comes off the lot. He said, those people have lost two hundred thousand.

**[00:18:07] Phill McGurk:** Two hundred million dollars gone.

**[00:18:09] Speaker 1:** He said sixty million dollars of deposits has just been ripped up. Someone came in and bought that firm for eight million dollars.

**[00:18:18] Phill McGurk:** See, that's see, that was the thing. That's the shit that you know

**[00:18:23] Speaker 1:** And that money makes money.

**[00:18:25] Phill McGurk:** Doesn't it?

**[00:18:28] Speaker 1:** Criminal efforts make money. I've told you about the book that I am writing.

**[00:18:37] Phill McGurk:** I was interested in it. Maybe you started telling me the story. I go, "Oh, this is bloody good." When's it ready?

**[00:18:42] Speaker 1:** Soum I loaded it up into Claude, and it said you better run this by a lawyer, because I am working out who you are talking about anyway. So see if just pause with on that one. Mum and dad are selling their caravan. But if they don't sell it, I've got to try and find a home for them to park it. If you know anyone that's got room to park a bloody caravan because there is caravan holding bays here in the Gold Coast, and they're five hundred dollars a month.

**[00:19:31] Speaker 1:** Just to leave your caravan there. I've got a mate down in Coyogal that's got property farmland. He said you can leave it down here. You just put a cover on it like that. That's fucking Coyogal. Probably.

**[00:19:48] Phill McGurk:** The same for my place here.

**[00:19:51] Speaker 1:** No Ballina, so it'd take you a good two hours and two hours soum. I've got that lined up at the moment. We've got a mate that's got a property out west here. He hasn't asked them directly; he's asked the owner's parents because he's friends with the parents. And I said, 'Just ring the daughter up and ask her.' Her husband died of a heart attack eighteen months ago now, and she's got this big acreage property. Where is that at Logan Village?

**[00:20:27] Phill McGurk:** That's not too far.

**[00:20:29] Speaker 1:** Ducks and chickens and all that sort of stuff. And I, and she said, Mum and Dad said, oh look, she's thinking of selling it. I said, yeah, but until then park your bloody caravan there. They've been family friends for sixty years. Dad, you were there for a christening. They're going to look after you. She's there on her own. How old is she? Sixty two.

**[00:20:57] Phill McGurk:** She might be looking at downsizing then.

**[00:20:59] Speaker 1:** Husband's died.

**[00:21:01] Phill McGurk:** Sixty two. I thought she might be in the forties. Sixties.

**[00:21:06] Speaker 1:** Her husband was sixty one, retired, and a week later dropped dead from a heart attack. She's single.

**[00:21:18] Phill McGurk:** Is that what we're saying? Sandra.

**[00:21:21] Speaker 1:** You don't want to go tapping that.

**[00:21:23] Phill McGurk:** They don't have to tap it mate, but I might get a house out of it.

**[00:21:25] Speaker 1:** Oh. That's right. That's right. True. She's lonely.

**[00:21:30] Phill McGurk:** Well, man, I'll find out if I am single this weekend.

**[00:21:34] Speaker 1:** Okayum so

**[00:21:36] Phill McGurk:** We're not talking. She hasn't talked at all.

**[00:21:39] Speaker 1:** Oh right.

**[00:21:41] Phill McGurk:** So I left some suitcases out for her to grab all the stuff. If she doesn't grab it, then she's gonna pack it all up and take it to where she's staying. See you later at the house? She's staying at a friend's place.

**[00:21:52] Speaker 1:** She's staying at a friend's place, but what about your house? It's sold. It's done.

**[00:21:55] Phill McGurk:** It's done. No money.

**[00:21:56] Speaker 1:** And what about the boys?

**[00:21:58] Phill McGurk:** They're living together in a share accommodation.

**[00:22:00] Speaker 1:** And they're okay with you or they're not talking to you? They're fine with me.

**[00:22:05] Phill McGurk:** So

**[00:22:06] Speaker 1:** That's just me and them. So Bronwyn's gone, mate. Angry. Whatever. Angry. Well there is seven emotions, isn't there.

**[00:22:14] Phill McGurk:** There is denial not with women. That's just the start. That's the first kick.

**[00:22:21] Speaker 1:** They think denial is a river in Egypt.

**[00:22:24] Phill McGurk:** That's right, or a drink, red wine of some sort.

**[00:22:28] Speaker 1:** Denial. So back to me because it's all about me. So I am thinking. What I'd sent you there was an email that I sent to Gordon and the uni students? The PD have a look at that PDF there.

**[00:22:53] Phill McGurk:** I've already got it in the system.

**[00:22:55] Speaker 1:** Oh you've already got it in the system have you?

**[00:22:58] Phill McGurk:** What do you want me to do with it?

**[00:23:04] Speaker 1:** I don't think that's it. It's this one here.

**[00:23:13] Phill McGurk:** Jeez, now you're filling up your buddy.

**[00:23:16] Speaker 1:** No. I know this one here. This one here may help a little bit more.

**[00:23:46] Speaker 1:** This one may help a little bit more. There's this thing called the SS, which is the summary sheet. And my summary sheets for clients, most of them are in here. What's with the gay flag? I know. Their little binder markers. Nice.

**[00:24:16] Phill McGurk:** That's what you call them these days.

**[00:24:17] Speaker 1:** If you're buying a marker, you just take it out and replace it.

**[00:24:21] Phill McGurk:** That's what you call them these days. Bind a marker is right.

**[00:24:24] Speaker 1:** So what an SS looks like?

**[00:24:31] Phill McGurk:** All these drawings in this one. This is the one I like.

**[00:24:34] Speaker 1:** So what an SS looks like? It looks like that. All right? It gives me a spot position of what the client's up to know who they are like that.

**[00:24:47] Speaker 1:** They vary in their depth and color, but they're usually a single sheet, so that's why I call it an SS. The SS in Fitzie's regard, but also with the ITR button will have an SS. The database that holds the information on any client that goes to the ITED to Versell or wherever Superbase or wherever that data is held.

**[00:25:18] Phill McGurk:** Bloody old teams.

**[00:25:19] Speaker 1:** It's all these uni students because we have a meeting once a week, and they're talking about super basin, Vercel, and the snake one Python and MDs. Vercel was another one.

**[00:25:39] Phill McGurk:** So Vercel's a landing page.

**[00:25:43] Speaker 1:** Oh, and they're talking about front ends and back ends.

**[00:25:47] Speaker 1:** One of the students, I pulled him up and said, "Look, you're talking front end back end. I'm not quite what are you talking about?" And he said, "Look, the front end is like what you see. It's the dashboard. It's the speedo. It's the steering wheel. It's where you're sitting and you're looking out and you're looking at where you're going." But he said, "The back end is what drives it. It's the motor." I was like, "Oh okay, well that makes sense."

**[00:26:14] Phill McGurk:** It's a trailer pulling all the bloody data in it.

**[00:26:17] Speaker 1:** The SS sits in the back end for the chatbot to so in the ITR button situation. Theum so Dimitri would build an SS with the client Mary or your son, for example, right? He'd go, name, date of birth, income, investments, superannuation. You know fairly rough information. And. So the SS would have that at a spot check that you could see. The client can update that SS at any time.

**[00:27:11] Speaker 1:** They want.

**[00:27:12] Phill McGurk:** So they get a portal?

**[00:27:13] Speaker 1:** But yes, they will go through the front end and they will be able to update their data. Dimitri has access to the SS limited to what the program designers limit Dimitri to, and also limited to what the client, the owner of the SS, wants Dmitri to see. Who else has access to that SS? Other people in the satellite. This is what the guys at the uni are building. They're building this.

**[00:28:10] Speaker 1:** They're building a satellite around the client. If you can imagine the Earth and all of the little satellites spinning around the Earth, the moon being one of them. It's got all of these satellites spinning around it. So you've got the moon and that might be the mortgage broker. And then you've got another one that might be the lawyer. Then you've got another one that might be the accountant. And so this is the client. And so in here is the SS, the single sheet of information. What happens is

**[00:29:09] Speaker 1:** The SRT, the summary recommendation and timeline, is created. The SRT is created by the chatbot. The chatbot in this example here is the mortgage broker. The chatbot initially has the conversation with the client and does the tax return. What it does is it does an SRT summary recommendation to the accountant. The chatbot builds the SRT from the S and sends that to the accountant. The accountant ideally does the tax return.

**[00:30:08] Speaker 1:** And then updates the SS with other relevant information, not what their tax file number is, not what their exact income is. It just fills in enough information to fill in the chosen fields in the SS. And so when that's done

**[00:30:35] Speaker 1:** By the accountant, They don't send an SRT back because I believe that's too difficult for accountants to do. They just basic they're very good at filling in boxes, and so then that updates the SRT. And that's so with the what I've added into the SS is the twenty rules. On an SS, I suppose to explain the SS. I've got it in there. I've sent it to you. The SS has it's kind of like it's got five parts. One is the twenty rules. One is the equity deposit. One is the stability where you know how long they've lived in their place for and how long they've been in their job for, one is their credibility.

**[00:31:34] Speaker 1:** And one is their ability, their income versus outgo. You've got five clear areas filled out on the single sheet. What would happen here is the tax returns done.

**[00:31:54] Phill McGurk:** You're supposed to be working here today. I am working here today. Fair enough.

**[00:31:58] Speaker 3:** I'm just in my pajamas.

**[00:32:02] Speaker 1:** So what happened? I go down and see Mum. She says, "Oh, didn't you go to work today?" I said, "Yeah, Mum." She says, "Oh, don't you go to work?"

**[00:32:11] Phill McGurk:** You should do it like this, but just put it like a title.

**[00:32:16] Speaker 1:** You didn't go to work today? No.

**[00:32:18] Phill McGurk:** I got the title.

**[00:32:21] Speaker 1:** So there is these four years. Basically in the rules section, that's pretty much what the accountant would then fill in. It would just tick the box, 'Have you done your tax return?' And there's the tax return rule. These rules. Some of these rules are in relation to the F in FIDA. Some are in relation to the I in insurance in FIDA, and the T taxation and the T trusts. That would be baby blue boxes. Something very easy for the accountant to go in.

**[00:32:59] Speaker 1:** To the back end

**[00:33:00] Phill McGurk:** You're expecting a lot from accountants. I know they can't even return a phone call.

**[00:33:04] Speaker 1:** I know.

**[00:33:05] Phill McGurk:** So how do we automate this? Where is this data if an accountant does their job and collects the data? How do we extract that data through an API connection instead of getting the accountant to do it? Is that data in Xero?

**[00:33:23] Speaker 1:** It will be in the it'll either be inum.

**[00:33:32] Speaker 1:** It'll be in XPN zero practice manager through the API lodgment tool that then sends that straight up to the ATO. To have an API link to the ATO portal.

**[00:33:48] Phill McGurk:** But do we need to do that? I don't think so.

**[00:33:50] Speaker 1:** So the SRT should go to the accountant. This is the summary of the situation. Mary wants to do a tax return. She's a nurse. Recommendation: we referred her to you.

**[00:34:06] Phill McGurk:** I think that's a very good idea. It's not a blank slate that makes a phone call; they've got something tangible.

**[00:34:13] Speaker 1:** And then so the possibility of responding back to that SRT with an SRT.

**[00:34:21] Phill McGurk:** That's the problem. I'm thinking it's going to be difficult.

**[00:34:23] Speaker 1:** So I think that ideally what the accountant could do is just go, Tick. In the recommendations, tick. I've done that. I've completed it because the recommendations from Dimitri is going to be: Can you complete their tax return for them? Can you call them back? Can you da? And when you've done those things on the task list

**[00:34:43] Phill McGurk:** It's almost like a KPI that they've got to do. That's why I'm coming back to the same issue that accountants don't want to do this stuff right for two hundred bucks. They don't want to do that. How do we take away that sticky? How do we take away the having like well

**[00:35:04] Speaker 1:** It's a lead referral system.

**[00:35:06] Phill McGurk:** I get that.

**[00:35:07] Speaker 1:** It's really valuable to maybe the mortgage broker or the lawyer that wants to do wills or the finance financial planner that wants to do financial planning.

**[00:35:20] Phill McGurk:** Should the accounts be the first point of contact, then should Jack be the first point of contact?

**[00:35:28] Speaker 1:** So this is what I am building with these guys. What I think we could do is have the I T R button literally link up to what these university students are building, so that they all sort of work together. I don't think we need both.

**[00:36:08] Phill McGurk:** So what you're talking about is called Obsidian. It's already out there. We've got Obsidian. Someone's already doing this? It's a product and I use it right here right now. Let me throw up the ticket. Obsidian. Okay, so all Obsidian is a markdown file that captures the deep dark data as a markdown file. Then it puts it into a skill or a wiki, a folder of yours, and then you create an agent with a skill that goes, okay, well, that's what it needs. Go and collect the data from the source.

**[00:36:47] Speaker 1:** So I haven't heard that name.

**[00:36:49] Phill McGurk:** So that's all they're doing is they're building an agent around Obsidian. And there is a few of them on the market, but that's the. So mine just called Second Brain.

**[00:37:01] Speaker 3:** Second Brain Oh,

**[00:37:04] Phill McGurk:** It's the library, you just capture that data. So we just stock up that library with all the data that we want, and then we need to build the librarians that are smart enough to go and grab the data that we need without going through everything. That's already in your program under Dimitri, under one of them anyway. That's what they're building towards.

**[00:37:33] Speaker 1:** So whatever they build, whatever they do, it's a project for them. It gives them the marks. There is no cost to me. I put sixty dollars into something the other day, which was maybe an API key. API key, yeah. So I put sixty dollars into an API key so that they can

**[00:37:59] Speaker 1:** Use tokens to build the LLM or other. It's all a little bit of black science to me. I don't quite understand.

**[00:38:08] Phill McGurk:** Keep talking because I am recording this.

**[00:38:10] Speaker 1:** So the single sheet has enough information on it to give a pretty good SRT to the mortgage broker, to the lawyer, to the accountant, to the builder, to the financial planner. There was someone that I thought was a good person for the real estate agent, and so on and so forth. What I am looking to do is build several satellites that has one.

**[00:38:57] Speaker 1:** Profession in that satellite group. So you wouldn't have two mortgage brokers in that satellite. What happens is your mortgage broking client says, 'I want to do my tax return' because they discovered the ITR button on your mortgage broking site.

**[00:39:27] Speaker 1:** That mortgage broker is Phil's Finance with a P, finance P H I L A N C. But Phil's Finance and you're based up there in the Sunshine Coast. The accountant that Phil's Finance would refer to

**[00:39:58] Speaker 1:** Maybe Sunea, who's in this satellite, and the mortgage broker in this satellite is Jack Perkins. What you would do is you've now created a person in one satellite to be in your satellite. In this SS, it also has who the professions are of what satellite they're in. So, therefore, the system can't have any information that is not relevant to the task at hand.

**[00:40:54] Speaker 1:** They must refer back to the satellite. To Phil, does that make sense?

**[00:41:00] Phill McGurk:** It makes sense to me.

**[00:41:01] Speaker 1:** What happens is: at the end of the day, you want the client's SS and their rules to be ticked off by the professions here and Dimitri and Noah.

**[00:41:21] Speaker 1:** Are kind of part of this, so I am trying to think. The DIY and the ITR button are all one and the same. The ITR button is what they're building at the uni. My suggestion originally was Fitzy is like the concierge to the DIY.

**[00:41:51] Speaker 1:** Home loan program. And what happens is, Fitzy runs around ticking off all of these rules for the clients. And usually forces the client to find the data information etcetera to tick off these rules. But my suggestion back to them and then they said so you want a chatbot for finance. You want a chatbot for insurance. You want a chatbot for taxation. You want a chatbot for trusts, I said, well, And they went, How about we just have one chatbot called Fitzie, and he chases up all of this data with the client or from the professionals in the satellite? And then so then I said he.

**[00:42:48] Speaker 1:** I don't think the chatbot will be knowledgeable enough to grab data from clients in regards to accounts, trusts and taxation. So it got me thinking, why wouldn't the ITR button interact with this system here? Can they all be working together?

**[00:43:15] Phill McGurk:** But what's the connector like? There has to be a place. That's where the information is going to be stored, minus the tax file number, minus the stuff we don't need. We have to get that data into our system away from human interaction. That's going to be the sticking point.

**[00:43:41] Speaker 1:** so what happens is Phil oh, Mary, Mary, Mary comes to.

**[00:43:48] Phill McGurk:** So let's just think of it as Kai, my son. First tax return. His information isn't anywhere.

**[00:43:56] Speaker 1:** So he hasn't got home loans, wills, or any of that stuff.

**[00:43:59] Phill McGurk:** He has an account that doesn't have these stuff in the zero. So I guess the first stage that we need to look at is a two hundred dollar tax return.

**[00:44:11] Speaker 1:** But we want to turn that client.

**[00:44:13] Phill McGurk:** We need the four or five things we discussed. Those five things are the way the system needs to be triggered. Those five things are the KPIs that have to be drilled into whoever receives this in the satellite. As you said, this could be some of it, like the mortgage guy. But I think the accountant is a bit confused here. However, if we could just give them five things, I don't think that's too hard to ask.

**[00:44:44] Phill McGurk:** If you want to be a part of this, there's only five things. Keep it nice and simple.

**[00:44:47] Speaker 3:** But from there, our system extrapolates more data based upon research that it does. Is that what you're saying? Or what is the connection?

**[00:45:02] Speaker 1:** So the single sheet has enough information about them to have Noah contact Fitzy.

**[00:45:19] Speaker 3:** Let's get a bigger piece of paper. I'm not like you, mate. I don't need that.

**[00:45:28] Speaker 1:** Where is my bloody notepad?

**[00:45:31] Phill McGurk:** So we've got Dimitri to Noah to Fitzy. Dimitri is the front end.

**[00:45:43] Speaker 1:** Advisor.

**[00:45:45] Phill McGurk:** That's all they are. Dimitri's just a thirty dollar. I am going to help you. Trigger. I better introduce Noah.

**[00:45:59] Speaker 1:** Because Noah does the back and forth between the accountant.

**[00:46:03] Phill McGurk:** Because we don't have access to these other than through Dimitri. At the moment, we don't have a separate program designed for Noah or Fitzie, right? So it's a it needs a trigger. So we in that Dimitri, what are the five things that's going to trigger Noah? I am a first time tax person.

**[00:46:28] Speaker 1:** So you are a first time tax person. I think it's turned into two tax returns. It's a little bit more complex than um.

**[00:46:40] Speaker 1:** Maybe not. So it's this time of year, right? You are doing your son's, doing twenty five, yes and doing twenty six. So doing twenty five and twenty six tax returns, Dimitri can handle that, and that's cost him sixty bucks.

**[00:46:57] Phill McGurk:** So before we go on because I want to get this right? So it's lodged. He doesn't know what to claim.

**[00:47:03] Speaker 1:** Exactly, but Dimitri will help him through that.

**[00:47:05] Phill McGurk:** Dimitri helps you with the claim.

**[00:47:07] Speaker 1:** Claims. There's not much I can do, mate. You know the year's finished twenty five's finished twenty six is done.

**[00:47:14] Phill McGurk:** So uniform. Do you work outside? Sunscreen maybe. Do you drive a car to work? Vehicle shoes whatever okay perfect text done. What is the trigger out of all that gets nowhere involved? Is it a questionnaire? Are you thinking of have you looked at your super thinking of buying?

**[00:47:41] Speaker 1:** So it's the SS.

**[00:47:43] Phill McGurk:** The SS. So that's the trigger. So triggers SS.

**[00:47:50] Speaker 1:** So now the SS is there forever in a day. It's now sitting in.

**[00:47:55] Phill McGurk:** So it starts at SS. It's a folder about Kai. That's his folder. It's filled in stored done.

**[00:48:03] Speaker 1:** And it's a pretty basic looking SS. Because there is not a lot of

**[00:48:07] Phill McGurk:** There is not much on there.

**[00:48:08] Speaker 1:** But all of the boxes are pretty much filled in. It's got his income, his outgo. Dimitri has asked enough questions.

**[00:48:16] Phill McGurk:** To fill this down because this is what we need.

**[00:48:19] Speaker 1:** It's the five things. So it's equity No.

**[00:48:23] Phill McGurk:** It's Dimitri. This is Dimitri. Don't forget.

**[00:48:25] Speaker 1:** This is the SS

**[00:48:27] Phill McGurk:** But this is we're in Dimitri So. Dimitri has to get this information. We must have these questions.

**[00:48:33] Speaker 1:** Equity deposit. So it has an equity deposit.

**[00:48:38] Phill McGurk:** Cause nineteen, he doesn't have an equity deposit exactly

**[00:48:41] Speaker 1:** So it's nil, nil. So he's got. You get no savings plan.

**[00:48:45] Phill McGurk:** Tick, no, Perfect.

**[00:48:48] Speaker 1:** or and it needs a specific money, so oh, now, I've saved twenty grand. How long have you saved that over for right? So

**[00:48:57] Phill McGurk:** Said, So the five questions have.

**[00:49:01] Phill McGurk:** A structure of why behind it.

**[00:49:04] Speaker 1:** So what are you looking to save for? You don't really need that much. Just the equity deposit. Do you have any money saved? Have you done a budget before?

**[00:49:19] Phill McGurk:** Yeah, okay.

**[00:49:20] Speaker 1:** Do you have any money saved? No. Have you ever done a budget before? No. So there's some triggers there for it to go. Maybe want to talk to someone. You don't need to speak to a financial planner, But you might want to speak to a mortgage broker. Find out what your goals are, right? What's the next thing you want to achieve in life?

**[00:49:35] Phill McGurk:** How much does a mortgage broker cost? Nothing. I am just saying, you could talk to a mortgage broker. They give you advice. It's free in our satellite.

**[00:49:46] Speaker 1:** What do you want to save for? Oh the next thing I want to do is a car. All right well, have a talk to the accountant again, you know and expand on that but, the next thing for your son Kai. The next thing for Kai would be also it would so the SS would have his name, email, mobile and then it'd have one two three four five All right? And the five things it wants to know is who's your mortgage broker? Don't have any. Who's your accountant? Don't have one yet. Don't have one.

**[00:50:23] Speaker 1:** Who's your financial planner? Don't have one. Who's your lawyer? I don't have one. Do you have a real estate agent relationship? So they're sort of five potential satellites. Okay and they would all be nil, maybe nil, right? So this is. You've got to have one of these in the satellite somewhere, otherwise there's no point to have an SS. That's right. The most basic one is an accountant, and that would probably be the first place of call for a client. Build a relationship with an accountant.

**[00:51:01] Phill McGurk:** And that's what I said, just get a block, whatever, get it done.

**[00:51:05] Speaker 1:** So the num fitzy or Dimitri would recommend.

**[00:51:15] Speaker 1:** And so, my thoughts are: is this now in the hands of Noah because of notice of assessment? That's right. That's being done. So Dimitri goes, I only look after people to help them get the tax returns done. As far as getting people around you like satellites, getting people around you that's Noah's problem. That fits his problem.

**[00:51:39] Phill McGurk:** That's the trigger.

**[00:51:40] Speaker 1:** You need to start building the satellite, right? And bang, we get one in there. Once we get one in there, then they can start building some sort of relationship, right? So now you've got this equity deposit question done. The next one is stability. Now, stability. Stability. Stability. Now stability has two parts to it: one is accommodation.

**[00:52:08] Speaker 1:** Any lender, anyone that wants to deal with you in the future, they want someone that's stable, not moving around all over the place. So we want three years of accommodation history and B, we want three years of employment history. As, those triggers start to get filled in the SS. It's becoming more and more attractive to a mortgage broker.

**[00:52:39] Speaker 1:** Then you've got ability. With ability, it's all income and outgo. And with outgo, we want to know credit card, personal loan, home loan. There might be yes, I've got one limit two k debt. On average, nil. I never use it. Personal loan might be a car loan, twenty thousand dollars. Whatever. And then there's the home equity line of credit. So I think that's about it. Okay, so let me try to explain this in simple terms.

**[00:53:32] Phill McGurk:** All right So that then goes back adds onto the assets.

**[00:53:37] Speaker 1:** And then another area that rules. Now with the rules here are the twenty rules. I'll send them to you, and they get ticked off as time goes on. You're not part of the DIY process. But you can have the rules in front of you, and you can actually just play around.

**[00:54:11] Phill McGurk:** One of them's a budget.

**[00:54:13] Speaker 1:** Do a budget. These are things and you might ask a few questions like that. You can just go into the DIY website and find out about it. Now you're learning about home loans and savings and all sorts of stuff. This is just okay.

**[00:54:33] Phill McGurk:** So the DIY website URL is the client portal.

**[00:54:43] Speaker 1:** Real clients that actually do take up the DIY. All that the Ky would use it for at the moment is just information.

**[00:54:50] Phill McGurk:** So what I am saying is we've already built in the SS. We're building that data backlink. If he has his own portal, he can then get the twenty.

**[00:55:01] Speaker 1:** He can get from twenty questions, he finds out how it works. And then all of a sudden, Fitzy pops up.

**[00:55:07] Phill McGurk:** He's updating his folder. So is that URL the client portal in the DIY home loan? Or is that in a different place? Where do you want that?

**[00:55:17] Speaker 1:** That will be because.

**[00:55:19] Phill McGurk:** Paper's not going to work because you can't just send it by mail.

**[00:55:22] Speaker 1:** No, so some Jack has. Hey, Dallin. Probably with Grandma and Grandpa. They're gardening. Probably out there helping them in the garden, helping dig big holes. So I think that's a good idea. All right, let me know if you need anything else.

**[00:56:01] Speaker 1:** Process he's building his SS. I think that Dmitri, Noah, and Fitzy all have access to the SS wherever the SS is.

**[00:56:18] Phill McGurk:** That's what we have to figure out.

**[00:56:19] Speaker 1:** And well, I think the SS would have a

**[00:56:27] Phill McGurk:** Wouldn't it be just on the Duncan website then?

**[00:56:32] Speaker 1:** If I am going to die one day and I would like this.

**[00:56:37] Phill McGurk:** Why aren't you doing the Duncan Perkins dot com dot au?

**[00:56:40] Speaker 1:** I've done that already. That's a Wix website.

**[00:56:42] Phill McGurk:** It's so why don't we make the portal there?

**[00:56:45] Speaker 1:** Okay, so my thoughts are that there is this place where your SS sits. And then the satellite, the folks in the satellite are given access to all of this, limited by the client. The client may go, 'I don't want my lawyer knowing about my everything.' That would be stupid because the lawyer is trying to do your will, it's trying to do your job, and you're just going to have to deal with it. I mean, it's not like it's a big deal. It's just part of the process.

**[00:57:29] Speaker 1:** The client would not want any of those in the satellite to know about this. Maybe the real estate agent. They don't want the real estate agent to know their income or that sort of stuff.

**[00:57:45] Phill McGurk:** Thumbs looking for you.

**[00:57:47] Speaker 1:** Where'd she come from? She just ran upstairs.

**[00:57:50] Phill McGurk:** Did she go downstairs? She's looking for you. She's in a room getting dressed. I thought she went downstairs.

**[00:57:58] Speaker 1:** Hey George! Jojo! She's maybe in the shower. She can smell her. She's just looking for her now. That lump's up.

**[00:58:16] Phill McGurk:** And she snuck in by me. Where was I?

**[00:58:19] Speaker 1:** How dare she? So you gotum, back to Dimitri. Dimitri's had the interview, knocked out two basic tax returns, completed an SS with Kyle, and now has sent an SRT off to the accountant. He has basically said, Kyle, I am actually going to send this off.

**[00:58:53] Speaker 1:** Also, Noah would contact Kyle. And this is up to us. You go dunk. Let's just kill Noah off. Dmitri can look after all of this, right? Why would one chatbot need to pass all of this information on to the other chatbot? Let Dmitri be the king, right? So Dmitri hands it over to Fitzy who is.

**[00:59:20] Speaker 1:** Pretty much the controller of the satellite. Once the client has a little bit more need than just the accountant, so Dimitri and Fitzy are chatbots that serve as a diary management system for the client. The diary management system is another part of it. My thoughts are that the SRT is created from the SS. The SRT is a summary recommendation timeline. The SRT is created by, let's say in this case, Dimitri. Dimitri sends an SRT off to the accountant.

**[01:00:14] Speaker 1:** In the SRT, the accountant receives the SRT and it's a summary. Saw this nice young fella Kyle Lyle Kyle Kai K A I saw kai completed his tax returns, twenty five and twenty six. You should reach out and offer some tax planning before the financial year finishes.

**[01:00:50] Phill McGurk:** Is that something?

**[01:00:52] Speaker 1:** That's the recommendation part. Under the timeline, the SRT is also sent to Kai's email. It says, here is a copy of the email that I am sending through to the accountant. So the accountant receives the SRT, and then they must action that to stay in satellite.

**[01:01:25] Phill McGurk:** That's the biggest thing. I've never owned a practice but I've had staff. I know what staff are like.

**[01:01:37] Speaker 1:** and so there must be a force.

**[01:01:41] Phill McGurk:** On the accountant side, they must tick it off. They must

**[01:01:45] Speaker 1:** There must be some box that they have to tick. My thoughts were that the accountant would be involved in the process.

**[01:01:54] Phill McGurk:** It'll auto go back. It'll have to auto go back.

**[01:01:58] Speaker 1:** So what happens is the SRT is sent by Dimitri when he triggers. It's sent to and then the accountant receives it. So let's say Sunia receives it now.

**[01:02:12] Speaker 1:** What happens is there's got to be a box that the accountant ticks off. Once an SRT is created, it never closes. There's only one SRT, and once it is sent, the accountant does the specifics in there: who, how much, and how long. Tick done all of that. It goes back to the user, but I think it's okay. Yeah, for that SRT to now push back out to the accountant for the next day.

**[01:03:08] Speaker 1:** As I said, it never closes. SRT never closes.

**[01:03:11] Phill McGurk:** So in terminology for what we do, it's called a cron job C R O N cron job. So it needs to build cron jobs.

**[01:03:24] Speaker 1:** So, then boom, the accountant then gets another SRT, and it might be three months down the track, and it says g'day Saniaum. Recommended that you speak to Kai. Three months ago. The SS has no indication that you've spoken to Kai yet. You can see that I've sent an email to Kai asking him to asking you to reach out to him. Again just to see how he's tracking with his budget. He showed a bit of interest in saving.

**[01:04:06] Phill McGurk:** Did you find her?

**[01:04:09] Speaker 3:** I don't know if she was down at Grandma and Grandpa's. I reckon she could smell me.

**[01:04:15] Phill McGurk:** She came up here looking for you.

**[01:04:16] Speaker 3:** I reckon she sniffed me out.

**[01:04:17] Phill McGurk:** You found her. Are you so clever? You clever girl, aren't ya?

**[01:04:25] Speaker 3:** Get up!

**[01:04:26] Phill McGurk:** Get up! Ready? Get up! You get up!

**[01:04:31] Speaker 1:** So. So. So that SRT never closes. And. So there's got to be a diary system in the whatever system it is that's holding the SS. And the SRT.

**[01:04:50] Phill McGurk:** That's it. That's the SQL.

**[01:04:53] Speaker 1:** So the SQL.

**[01:04:55] Phill McGurk:** Superbase SQL.

**[01:04:56] Speaker 1:** Superbase SQL. Yes, no, yeah, super. Okay, so super. They all spelled it bloody business is stupid. It was the one that I heard this or the other anyway. It was Zed. I think it might be called SQL. So it was ZS QL. Yeah, and I said what the hell's that? And they said, oh, that's SQL.

**[01:05:26] Phill McGurk:** Excel Group E X L Group X L o zero.

**[01:05:33] Speaker 1:** X E R O. What the fuck is that? Mind your own business. So, but it's just the new wankness of naming businesses. No wonder kids can't spell. So you with me? So, Your son Kai has spoken to the accountant, so this is now the second SRT that's been sent. And the accountant goes, "Right, This kid's renting ;, he's got a job ;, he's done his last two years' tax returns. His next tax return is still going to be pretty small, but he's shown that he wants to build a bit of a."

**[01:06:32] Speaker 1:** Savings in the right place because he wants to buy a property in the future. There is not much more I can do for him, but I will introduce him to a mortgage broker. So now the second satellite is in play. Now that accountant can recommend his mortgage broker or.

**[01:07:04] Speaker 1:** Dmitri will slash Fitzy. So if one hasn't been created in this satellite, then Fitzy will then basically go, " T, he se is who we recommend you talk to because we want to start forming some satellites around you."

**[01:07:34] Speaker 1:** And so it then will drop in Michael Neville, the lawyer. It'll drop in Gemwealth, the financial planner. It'll drop in and these will just be real estate sites and it'll drop in Robbie Dunn, the real estate agent or Michael Hajduk. It might drop in a builder. So what happens? I did what I am ideally trying to get is whenever someone thinks about, Building wealth, they think about going back to you know this SQL. Now the conversation that I had with Bob and Rujie at Mortgage House the other day, they said got with you, don't like the name DIY Home Loan. I said, well, you came up with the name like I originally had this I originally had the Super Home Loan.

**[01:08:34] Speaker 1:** Because I thought one day it would be funded by superannuation funds because it's building superannuation for people and building their wealth. He said, "Oh, well, that's a better name." I said, "Yeah, but your boss came up with DIY." He said, "Oh, right." He said, "I don't like it." I said. Well so. so I've bounced around a few names. I think I came up with Your Loan? Not spelt stupidly, just Y O U R. Not Y W R or anything like that. So your loan, but because thinking about high. It starts with your accounting and so I am back to the terminology fitter.

**[01:09:33] Speaker 1:** Path, journey, wealth path. Dollar direction, money direction. The satellite. The village because it's the village.

**[01:10:03] Speaker 1:** So whatever the name is, I think that the I T R button can live in there. The D I Y home loan can live in there. The all of these services they live in this super base. Except I, just you know, the name of it is not really that important. It's so.

**[01:10:29] Phill McGurk:** Can have can we have different, Instead of just having one name, can we have different names for different levels of clientele you are chasing, like you've got the. Like the what was the super one? Super loan. Super home loan. Super like that was good, for that person in that thinking I am super.

**[01:10:58] Speaker 1:** Well, yeah,

**[01:10:59] Phill McGurk:** But then the nineteen year olds not thinking about super;, they're thinking about when I'll get my next car. And so all I am thinking about is you know the dollar might account. So dollar something.

**[01:11:10] Speaker 1:** So a really successful financial planning model at the moment is Hub, Twenty, Four and another one, and they're all financial planning type models. And they all focus around hub, right? Hub and spoke.

**[01:11:31] Phill McGurk:** Satellite twenty. Satellite twenty.

**[01:11:34] Speaker 1:** Well satellite highway or satellite twenty Oh. Satellite twenty Satellite twenty So satellite twenty well you. So to me. So to me, a home loan is something that gets you from point A to point B. A car is something that gets you from point A to point B. They both one sits on a physical road.

**[01:12:25] Speaker 1:** The other one sits on a hypothetical journey.

**[01:12:29] Phill McGurk:** The road to journey

**[01:12:30] Speaker 1:** But again, the satellite concept is good because the client's in the middle. And you've got all of these. And every now and then you need to beam into that satellite and every now. And then you need to beam into that satellite. But you know, are going through this journey so I don't know what.

**[01:12:56] Speaker 1:** You call it when a planet is on a direction. What do they call that direction? Orbit. So because it's your orbit, right? And so you know which is the same. The orbit of the Earth is the path that the Earth takes around the sun. So it's the orbit, And it's easy to spell. Check.

**[01:13:32] Phill McGurk:** It if it's Orbit Twenty or Orbit something. Orbit Twenty. See what's taken? I think it's a very easy name to remember as well.

**[01:13:44] Speaker 1:** Orbit Oh we got Orbit Homes orbit

**[01:14:04] Speaker 3:** Wealth. Wealth twenty. Oh

**[01:14:09] Speaker 1:** You is all the wealth.

**[01:14:11] Phill McGurk:** All the wealth financial planning.

**[01:14:13] Speaker 1:** Wealth twenty refers to a twenty minute no obligation phone call or virtual consultation by Australian boutique.

**[01:14:20] Phill McGurk:** Not actually that's not a bad idea. You could do everything around that twenty number. Twenty minutes, twenty days, twenty weeks. Twenty rules.

**[01:14:33] Speaker 1:** Twenty rules.

**[01:14:35] Phill McGurk:** Yeah.

**[01:14:38] Speaker 1:** Oh orbits, So it's so your orbit. Your orbit.

**[01:14:54] Speaker 1:** You'll roll the ball. See ya. You start here? Bye. So you might get away with your orbit. So there's one called the orbit groove group.

**[01:15:23] Speaker 1:** Orbit FS, Orbit Financial Services. They're down on the Gold Coast here. And so you've got Orbital Advice.

**[01:15:47] Phill McGurk:** So Other words for orbit are path, trajectory, course, circuit, track. Circle, revolve, encircle, circumnavigate, sphere, scope, range, domain.

**[01:16:14] Phill McGurk:** Um. Uh. It's going to take you down a pathway isn't it? Yeah. Um.

**[01:16:26] Speaker 3:** Um. Yeah,

**[01:16:44] Speaker 1:** So you got route, trackvoyage. Voyage.

**[01:16:57] Speaker 1:** Voyage twenty. Voyage twenty. Voyage twenty wealth. There'svoyage wealth.

**[01:17:22] Phill McGurk:** What about Saturn, twenty like that? The first rocket.

**[01:17:29] Speaker 3:** What.

**[01:17:39] Phill McGurk:** Does Elon Musk call his rockets?

**[01:17:41] Speaker 1:** Starlinks. I don't know. There's a lot of voyages.

**[01:17:51] Phill McGurk:** I like the word Voyager.

**[01:17:53] Speaker 1:** You don't like Voyager? No

**[01:17:56] Phill McGurk:** You know what Voyager is.

**[01:17:57] Speaker 1:** That's the one. Wasn't that the one that went down?

**[01:18:01] Phill McGurk:** The Voyager is the guys that like perv on women too. Voyager.

**[01:18:05] Speaker 1:** Voyeur. V O Y.

**[01:18:09] Phill McGurk:** E U R.

**[01:18:10] Speaker 1:** No. Wasn't it thevoyager that went down? Could have been You know this That's when the joke came out. What does NASA stand for Need another seven astronauts. That.

**[01:18:24] Phill McGurk:** Doesn't seem right.

**[01:18:26] Speaker 1:** What was the last thing said on the Voyager? What's this button for?

**[01:18:32] Phill McGurk:** What's the last thing that went through their mind? Their arsehole, their earwax. Another seven astronauts. That's fucking that's bad.

**[01:18:50] Speaker 1:** You all is you could probablyum.

**[01:19:00] Speaker 1:** So you could get. You could probably go. What about?

**[01:19:27] Speaker 1:** So the I mean, the satellite it's basically the fitter satellite. It's finance, insurance, taxation, trust estate and retirement planning. That's all there. That's what the satellite of you know, five or six in the satellite. That's that's what they're all about. They're all about finance insurance tax It, you know It's just about The Fitter Home Life You know The Fitter Journey Fitter Twenty. Fitter twenty, Fitter twenty. And I've, I've got the name Fitter Financial Services, so there is going to be no.

**[01:20:08] Phill McGurk:** I am just thinking Gold Coast Titans Fitter Twenty. That's how I look at a business name. So.

**[01:20:17] Speaker 1:** and what's Fitter Twenty? So well, I've written the book. I've done v seven version seven of Fitter Financial Services. And that's kind of got the methodology in there. And so, with this. So with the S R. So with the S R T Dimitri says here is the book.

**[01:20:53] Speaker 1:** And so, The first tax return that you do with the fitted twenty accountant in the group, in the satellite, the book gets sent out to you. And so I don't care if the books are free. ; I don't really give a shit. So if the guy that did what's what's The Barefoot Investor's name?

**[01:21:25] Speaker 1:** What is the name of the book in this store? Scott Pape. If Scott Pape came out with this, it would be known as.

**[01:21:55] Speaker 1:** The barefoot line, or the barefoot path, or the barefoot investor, or the way. The barefoot way, right? And so. So you could have the Fitter Orbit or the Fitter Twenty. That's by the by. So let's call it the Fitter Twenty, right? The.

**[01:22:25] Speaker 1:** Fida twenty. So the Fida twenty, what happens? Kai goes in. He's he's now on he's we the his orbit is away, right? He, he's away and of the first driver of his wealth orbit, or whatever you want to call it path journey, Is going to be the accountant. The accountant says, "Mate, Your twenty seven tax return is not going to be much sexier than the twenty six and the twenty five, but at least you've got a little bit of direction. You are not going to get your tax return done for thirty bucks. ;, you are going to get it done for two hundred bucks." But you got all of this free advice from Dmitri and.

**[01:23:25] Speaker 1:** You got a few tips from the satellite because one of the people in the satellite was the mortgage broker, And they gave you a few tips of where you should be saving your money, which is great. And so Jack contacts Kai and he says, "Mate, if you do want to save money, save it in your super first home saver scheme. It's much better than you saving it in a savings account. You might be paying tax on it; your superannuation fund will. You can build it up in there." Oh, great! Send me a few links up. Bank, there is some more information now that's built up on the SS. Another year goes by. Kai's situation probably wouldn't have saved too much, But at least we now know that he's got a bit of a deposit being built up, and it's in his super. And, he's getting a better tax return each year because he's actually making concessional contributions to his super, which he is getting as a tax return, which is part of his super saver scheme. So now he's building a saving scheme up in his super.

**[01:24:22] Speaker 1:** And again, He's getting better tax returns because he's now getting a little bit more advice from his accountant. And also the mortgage broker. And he may have actually set up, A few more of these ticks on the thing because one of his mates might have passed away tragically and didn't have a will. And so now we've got a lawyer in here. Talking to him about, he's got a basic will done up. Right. So he's actually

**[01:24:55] Phill McGurk:** He's actually that's right.

**[01:24:56] Speaker 1:** You know he's getting. And so the system every year is also prompting him about these rules. You know I don't know what that's looking like, but I am just saying that you've got an SS, which is a fairly basic sort of aum single sheet information. Dimitri can filter down through that. Any of those in the satellite can look at that, and you know, even if there was a real estate as part of this, The real estate agent might just send a little article out to Kai every now and then and get him a bit. I didn't know he might get a girlfriend.

**[01:25:35] Phill McGurk:** I didn't. I didn't know about that or I didn't know about this or whatever the case is. So he's building his financial literacy and it's costing him.

**[01:25:46] Speaker 1:** Little to nothing every year, and whatever advice that he is getting, he's getting it from his accountant, which is tax deductible anyhow. So at the end of the day, he's kind of getting pretty good value for money. And there's no need for him yet to see a financial planner. And the satellite's still buzzing around him. Um if you go ahead ten years totally different situation right? He's got a girlfriend, he's got double income um.

**[01:26:17] Speaker 1:** He's got a deposit towards a serious deposit now towards a purchase, and he buys himself a little unit. This is where the mortgage broker steps in. That same lawyer that did his will up all of those years ago, they step in and do the conveyancing for him. And so everyone's holding his hand through the whole process. And he's now considering this line of credit thing, Maybe two years down the track when he's built some equity up on it and other things like that. Now he's building wealth and doing things like that. And it's all Being driven by this one system. So the There's probably two chatbots. One is Fitzy because he's more of the lending and the other things, and Dimitri's there very specialized in the accounting side of things. Fitzy's more of the But I think it could all be held under the one website.

**[01:27:16] Speaker 1:** The Fitter Twenty, but the ITR button is this. It's could the ITR button live in the let's call it the Fitter Twenty? Could it live in the Fitter Twenty, their ITR button? And then because I personally, i think that t here is a lot of kais out there. And then the next level up. I s, there's a lot of Marys out there that are living at home with their parents saving There's all different levels.

**[01:27:53] Phill McGurk:** There is. There is, But I believe that a lot of them initially build their education or have the opportunity to build their education, initially through the accountant through the tax agent.

**[01:28:15] Speaker 1:** And it can be something as basic as H and R Block, I T P, as complex as Mum and Dad's accountants at Blink's. And again, That self employed person that has little to no direction doesn't know what the hell's going on. If they've got a satellite of people around them, helping them. It's the plumber that's got the million dollar home and the five hundred thousand dollar debt. And goes, I don't, I don't need a line of credit for shares. No mate, you don't. But you need a line of credit for your business. but I don't want to invest in ETFs. No but I want you to invest in your business. Oh but I do that through my offset account Yes you idiot, But any of the interest that you're paying on your home loan is non tax deductible. So therefore, it would be deductible if we restructured your lending properly.

**[01:29:13] Speaker 1:** Why are you telling me this? You're my accountant. I'm not your accountant. I'm a mortgage broker who was referred to you by your accountant. Fuck. How did you come on the scene? Well.

**[01:29:24] Phill McGurk:** I'm in the satellite mode.

**[01:29:25] Speaker 1:** I'm in the satellite mode. That's right. so. The ITAR button can be on a lawyer's website, an accountant's website, da, da, da andum.

**[01:29:45] Speaker 1:** That's the bit. So is the ITR button an API?

**[01:29:55] Phill McGurk:** Or an MCP?

**[01:29:58] Speaker 1:** What's that one? What's the MCP? Cron job.

**[01:30:06] Phill McGurk:** That's a different one. MCP. What's that? You have to look that one up.

**[01:30:10] Speaker 1:** MCP or API.

**[01:30:15] Speaker 1:** API, yeah, or API. Or I know what an API is. I kind of do. So so whatever these uni students put together, I think it's going to be a place where the SS sits, where the SRT is generated from, and where the um SS is accessible to the client but also.

**[01:30:46] Speaker 1:** The SS is accessible to those satellites, and it can be updated and modernized, and it's evergreen. The SS has no storage of what your income was five years ago when Kai came in and did his first tax return. Because on the SS, it has what his income was the last time that he spoke to us. So that SS is constantly being updated and written over, but it's not overly sexy information. The overly sexy information like tax file numbers and exact income and expenses and deductions and superannuation and concessional contribution limits.

**[01:31:43] Speaker 1:** That's all held and accessible by the accountant. But the mortgage broker may need some of that information, not tax file numbers, But may need some of that information to help that person get their home loan.

**[01:31:58] Phill McGurk:** That's right. Three years'income stability, where they live for three years minimum, all that sort of stuff.

**[01:32:04] Speaker 1:** So the mortgage broker will from the SS discover, A lot of that information, but it's raw data. But, what the great thing that the accountant I am not the accountant that the mortgage broker will see is that in the satellite is the accountant. So they will basically say, "Hey, You are the chosen person for me to deal with to try and get this over the line." For in this example, Kai.

**[01:32:41] Speaker 1:** And then that that's so that accountant goes, "Oh no, sorry, we deal with Phil's Phil's finance." And you go, "Well, no," because Kai put me in the satellite. Oh shit. Righto. I don't like that. You go well, Tough luck mate. You know you are in the satellite. You are supposed to look after Kai. So.

**[01:33:12] Speaker 1:** Pull your head in, right? That's that's the way it works, right? So what I am trying to do is I am trying to get that ITR button on as many people on their websites. And that's the bit that I think that there is great potential in because. That ITR. That ITR button. Has to have a home, doesn't it? It has to have a garage. It has and that garage couldn't that garage be, you know this the Fitter twenty or whatever we're calling it, this. And so over here, it sits on I T R button sits on this website. And as soon as someone clicks that button. It then.

**[01:34:10] Speaker 1:** Drag Dimitri out and it says g'day. Then it does it. Wouldn't it then drag that client over here and say, let's complete the task.

**[01:34:22] Phill McGurk:** That's the thing. That's what you're discussing there.

**[01:34:25] Speaker 1:** So this is the SQL

**[01:34:26] Phill McGurk:** That's the SQL.

**[01:34:27] Speaker 1:** So it basically and this other one here, this is Google wow.

**[01:34:35] Phill McGurk:** So this is no. So what you're describing there is a backend. That's the back end. These are front ends. So Google's a search, yes. So you need a URL for Google to search. So that's what I'm saying, like what's the website that this is going to be on?

**[01:35:00] Speaker 1:** So it would be Fitter Twenty, the Fitter Twenty.

**[01:35:06] Phill McGurk:** Dot com dot u

**[01:35:08] Speaker 1:** But then in there.

**[01:35:10] Phill McGurk:** That's just that's just the forward. What people see right? The back end is your SQL right? The library of information, the data that's saving. That everything now has to connect because everything that goes out, the metrics going to collect information, it's got to come back somewhere so something else can grab it.

**[01:35:29] Speaker 1:** So Kai goes. Who does the best value tax return?

**[01:35:38] Phill McGurk:** So he's not searching for Dimitri. No. He's looking for he finds fit a twenty dot com dot u.

**[01:35:47] Speaker 1:** But he won't find, no, he won't find Dimitri.

**[01:35:50] Phill McGurk:** But what you'll find on there is, are you after this or this? And he clicks on Dimitri or the twenty dollar package, thirty dollar baggage. My tax returns clicks on that. And then it opens up that side of it. Someone else goes on there and finds home essentials.

**[01:36:09] Speaker 1:** I want a DIY home loan.

**[01:36:10] Phill McGurk:** I'll click on that button.

**[01:36:14] Speaker 1:** So you're in here now. You're in the Fitter Twenty.

**[01:36:41] Phill McGurk:** And you want me to fucking code this? Thanks, David.

**[01:36:44] Speaker 1:** So you got a website there called Home LoanEssentials. It's a proper website; it's running. Have a look: Home LoanEssentials. Jack's done a pretty good job; it looks all right. So he's taken it off.

**[01:37:11] Speaker 1:** Web page or WordPress. I think it was a WordPress site originally. Think he's taken it off there. And now he's got it on Vercel.

**[01:37:25] Phill McGurk:** Home loan essential, home loans essential.

**[01:37:28] Speaker 1:** Home LoanEssentials

**[01:37:30] Phill McGurk:** It's offline then www dot homeloanessentials dot com dot au Is it. Com. Au Jack?

**[01:37:40] Speaker 1:** Home, www dot homelife essentials dot com dot a u. Essentials. At the end. Homelife essentials dot com dot a u. So see I don't know see there, you got a button there. So couldn't you just have another button, That's yellow and black, and it says I T R You know I T R button.

**[01:38:12] Phill McGurk:** You got what does ITR mean?

**[01:38:16] Speaker 1:** But the ITR button will pop up there, right? So it'll it'll say do my tax return.

**[01:38:20] Phill McGurk:** But do you want it on Home LoanEssentials?

**[01:38:22] Speaker 1:** Yes. So the reason I want it on Home LoanEssentials. So why wouldn't you just have the Dimitri button up here then? Click.

**[01:38:32] Phill McGurk:** For Dimitri.

**[01:38:34] Speaker 1:** It'd be a button somewhere that says do my tax return or then that wakes Dimitri up. Then he takes you from this website.

**[01:38:49] Phill McGurk:** H one header, tax returns.

**[01:38:54] Speaker 1:** Do my do. So that's where I am coming up with the name ITR button because on. And so Jack would pay to have that button on his website because he's getting leads from it. He's getting invited into the satellite.

**[01:39:11] Phill McGurk:** But this is, Jack's website. This isn't your website. This is Jack's website, right?

**[01:39:15] Speaker 1:** It is Jack's website.

**[01:39:16] Phill McGurk:** Okay, so where does your website live?

**[01:39:20] Speaker 1:** Duncan Perkins dot com Wix Duncan Perkins dot com And so on this one. Like again, the buttons over here. There'll be a button that says" do my tax return,"" help me do my tax return."

**[01:39:48] Phill McGurk:** Nice AI photo of you, Duncan.

**[01:39:50] Speaker 1:** A beauty, isn't it? Not bad. And so you can see the fit up finance insurance taxation. That's actually pretty good, man. Sitting down here in a dirty old thing like this, and George has just gone click. And then three minutes later he's brought that up. I thought, jeez, that's pretty good.

**[01:40:28] Speaker 1:** So if you scroll back down. Keep going. Oh! And so what are these?

**[01:40:39] Phill McGurk:** YouTube's Podcast LinkedIn, the undoable done.

**[01:40:44] Speaker 1:** Get a financial book.

**[01:40:49] Speaker 1:** That won't be there though. Holistic.

**[01:40:53] Speaker 3:** Financial advice while your business might be What's that one? What's that? Twenty four.

**[01:41:24] Speaker 3:** I just brought up mine.

**[01:41:27] Speaker 1:** Oh. So it needs work, right? I just I did that in a day, just mucking around. Umum you know, the logo needs to be done, and I was just mucking around. That's all. Just it was so that I could knock outum text returns. Oh not text returnsum Peter.

**[01:41:55] Speaker 1:** Twenty. The twenty, or twenty.

**[01:42:10] Phill McGurk:** Twenty Is free.

**[01:42:13] Speaker 1:** Because I've got that as well now, real estate license. So that should go on the website as well. So I just.

**[01:42:27] Phill McGurk:** Okay, I see. So, like, if you think AI is going to make things quicker for you, it just gives you more things to do.

**[01:42:32] Speaker 1:** It's just still my head in soum.

**[01:42:50] Phill McGurk:** Once you start getting into it, the back end of fucking this coding stuff just takes so fucking long. Yes.

**[01:42:58] Speaker 1:** But the ITR button is great. What I want it to do is, as soon as you click that button, it then takes you here and starts building your SS.

<!-- second-brain-mcp:related -->
## Related
- [[plaud/2026-06-20-06-20-the-itr-button-a-referral-based-financial-ecosystem]] (unite_group)
- [[plaud/2026-06-19-06-20-consultation-gavin-watts-diy-home-loan-strategy-superannuation-growth-and-etf-investment-plan]] (unite_group)
- [[knowledge/agent-engineering/varick-agents-vasuman-moza]] (unite_group)
