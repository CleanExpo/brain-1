---
type: source
title: "Cloudflare will make 1000+ AI millionaires"
published: 2026-08-10
captured: 2026-08-13
creator: Greg Isenberg
video_id: MNNfat_QP0E
url: https://www.youtube.com/watch?v=MNNfat_QP0E
source_tier: C
status: completed
rights: internal-reference
training_eligibility: not-assessed
dossier_sha256: 444ae21cb1cee34544d8d49816731895278c523b12772f8a434fdc27ee1804d2
auditable_comments: 60
transcript_characters: 31519
---

# Cloudflare will make 1000+ AI millionaires

- Video: https://www.youtube.com/watch?v=MNNfat_QP0E
- Video ID: `MNNfat_QP0E`
- Published: 2026-08-10
- Local dossier SHA-256: `444ae21cb1cee34544d8d49816731895278c523b12772f8a434fdc27ee1804d2`
- Discussion scope: 60 auditable captured top-comment entries; bounded and non-representative.
- Transcript: auto-generated captions; transcription errors are possible.

## Transcript

Cloudflare launched something huge around AI agents and I think a lot of people haven't really paid attention, but I think the people that pay attention are going to be able to create businesses that monetize in a completely new way that I think is really interesting. So, I wanted to do an episode breaking down everything. By the end of this episode, I want you to understand three things. The first is what is Cloudflare actually doing here in plain English around AI agents. The second is why does this create a new business model for the internet? And the third is startup ideas. I think you should actually build on top of this. I want to show you the wedge. I want to show you who the customer is, what the first version looks like, how I would sell it, and how I would become a real company. The opportunity is way bigger than Cloudflare launched a thing here. The opportunity is agents are going to need clean, trusted, useful resources to do their jobs. And the people that figure this out and launch things in the next 18 months are going to do incredible things. I'm going to show you exactly how everything works in complain English. I have no affiliation with Cloudflare. I just want to see you win. I'm rooting for you and I'll see you in there. Enjoy the episode. [music] >> Let's start with the old bargain. That's the way I think about the old bargain of the internet. For a long time, if for a long time, if you owned a website, you let search engine crawl it because search engines sent you traffic. And then Google would read your site, Google would index your site, someone would search, your page would hopefully show up and then a human being would click through. Once the human being landed on your website, you would monetize that attention. Maybe you show ads, maybe you'd capture their email, maybe you'd sell them a subscription or do some affiliate thing. That was the trade. So the crawler got the content, the website got the visitor, the visitor got the answer, and the model funded a massive part of the internet. Now AI agents are changing this flow because an AI agent or AI system could read your page, pull the useful answer, give that answer to the user, and the user might not visit your website. So the content still created value, but the website may lose the visit. And if the website loses the visit, it loses the ad impression, the email capture, right? The affiliate click, all that stuff, it just loses it. So that's why a lot of publishers are upset. But I actually think the publisher conversation is only the first inning. The bigger idea is that agents are going to use the internet in a way software uses infrastructure. So, uh, they'll request things, they'll call tools, they'll compare products, they'll retrieve data. By the way, I'm going to get into how CL Cloudfare plays into all this, uh, in a second. They'll buy access, uh, they'll take action, and that basically means that the internet needs a new pricing for machine usage. Obviously, a human being doesn't want to pay 0.003 cents to read a page. That would feel ridiculous. If I clicked on a recipe and it said, "Please pay 1/3 of a cent to see the sauce," I would close the laptop and probably order tacos out of spite. But a machine doesn't care if the payment is tiny and automatic. If the data helps the agent complete the job, the agent, you know, can pay. And that's really the mental model. The human web monetized attention and the agent web monetizes useful resources. So what is Cloudflare actually doing here? Well, there's actually there's a few pieces I want to go over. The first is AI crawl control, which gives site owners visibility and control over AI crawlers. You can see a crawler activity. You can allow certain crawlers to do things and you can block certain crawlers. you can understand who's accessing your content. They also announced pay per crawl and that's the direct monetization piece. That's the piece that's going to get people paid. A site owner now can charge AI crawlers when they access content. The crawler could either present payment intent in the request or receive a 402 payment required response with the pricing. Then monetization gateway is even a bigger version of that. So, Cloudflare is basically saying this should not just apply to crawlers reading pages. Any resource behind Cloudflare could have payment rules, a web page, a data set, an API, you know, an MCP tool call, basically a premium endpoint, a file, a search index, and the payment rail they're talking about is X42, which uses the HTTP 402 payment required status code. The agent requests the resource. The server says, "This costs this amount, usually a fraction of a penny, and the agent pays and retries with proof of payment." Cloudfare can verify at the edge before the request hits the origin. Basically, in plain English, CloudFire is trying to make paid access feel like part of the internet itself. So, you don't have this giant checkout flow. You don't have to create an account first. There's no sales call. there's no like enterprise procurement stuff. Basically, there's a request that becomes uh the transaction. And that's a really really big idea. Um and it's a big idea because the request becomes the transaction and then there's these tiny resources on the internet that on the internet that could become businesses. And that's what we're going to get into. That's why I'm doing this episode. I'm doing this episode not just because cloud for launch is thing. Um, it's interesting because of all the businesses that could be built on top of it. Uh, a data set could charge per lookup. An API can charge per successful call. A research archive could, you know, charge per answer. A product catalog can charge per comparison. You get the idea. And, you know, someone in the comment section is basically going to say something like, "Yeah, but you know, agents don't have wallets." Well, we're moving into a future where agents are going to have wallets. They're going to have email addresses and assuming that's true and I think you know there's a good chance that that happen is happening happens because it's already starting to happen. They're going to make transactions and Cloudflare's AI index points in the same direction. So they've talked about making websites easier for AI systems to use things like MCPS, LLM.txt, txt, search APIs, and bulk data APIs. That matters because agents need access, but they also need structure. So, humans can tolerate messy websites. It might not be a good experience, but they can tolerate it. Um, you know, we click around, we zoom in, we read the FAQ from 2019, we open a PDF. We're good at suffering human beings. But agents need really clean doors. So they need information in a format they could trust and use. So the shift is websites become resource layers, content becomes indexes, expertise be becomes scalable, data becomes metered, and tools become agent accessible. Um, and that's what I'm paying attention to as a founder because I can build on top of it. So there's this stack that's forming uh around this whole new internet and I want to go through it. It's actually simpler than we think. So, first you have a messy internet. That is PDFs, pricing pages, old blog posts, you know, YouTube videos, support docs, um comparison sites, websites that look like they were designed uh when people still said web 2.0 without any irony. Uh then someone cleans that into structured data. Then someone makes it agent readable through an API, MCP tool, search index, feed, LLM.TXT or some other clean access point, but it needs to be cleaned. Then someone adds payment rules. Some things are going to remain free because, you know, free creates a lot of distribution, but some things are going to be paid because they're extremely valuable and some things are going to be blocked because they should stay private. Um, and then someone adds trust in analytics like is the data fresh? Is the source reliable? Which agents are using it? Which requests are worth money? Which resources drive outcomes? And that stack is what's going to create this whole generation of, you know, thousands of companies. Um, when you're looking for ideas here, you know, the question really is what resource does an agent need badly enough and often enough and reliably enough to pay for? That's basically the the biggest question of all of this. That's what I'm asking myself. Um, and let's get into the the ideas or three ideas that'll get your creative juices flowing around building businesses on top of that. But before I get into it, I saw a lot of chatter on on X um Levels.io, who's an incredible indie hacker, was talking about how, you know, how hard it is now to build a business and how a lot of people's traffic and revenue has gone down. I think in large part, you know, because of AI overviews and how basically a lot of software is just not it's not useful anymore because people are vibe coding it themselves and stuff like that. My take is it's an incredible time to be uh building. In fact, it's the best time ever. Now, I think uh the types of businesses to create are businesses like this. They're not like little tools that could be vibe coded. These are startup ideas that you know could be profitable on day one. Uh that, you know, have some moat that are, you know, are reinvented for an internet that's AI native and AI and agent ready. So I don't want you to, you know, go on X and just be like devastated that there's no like entrepreneurship is done. RIP startups. No, the world is moving. The internet is changing. You have to move with it. And here's three startup ideas that move with it. Let's go. So the first startup idea is a niche data refinery. This is probably the one I would start with because it's the most practical. The idea is really simple. So uh pick one niche where value information where valuable information is messy, fragmented, uh changing, annoying to collect. Then turn that information into clean fuel for agents. I'm calling it a data refinery because the raw material already exists. So the internet already has that data. You know, it's sitting in Google Maps. It's sitting in job posts. It's sitting in reviews, in local directories, uh, PDFs. It sits in pricing pages. It's in all these places. And your job is going to be refining it. So, let's make it let's let's make it concrete. I'll give you an example. So, it drives the point home. So, imagine you pick med spas because, you know, they're growing a lot in the US. Uh, that's and that's the niche you want to pick. Great. A med spa owner wants to know what competitors are charging, what treatments they offer, what reviews uh complained about, complain about, which clinics are hiring, which services are trending, what offers are working, and how the local market is changing. So that information today, you know, lives everywhere really. It lives on Google reviews, on competitors websites, on Instagram, on job posts, uh meta ad libraries, in the owner's head, in employees heads. Uh an agent can do incredible work for a med spa owner if it had that information cleanly. Like it would be huge. It could say something like, "Your Botox pricing is above the local median, but your reviews do not support premium positioning yet." That would be super valuable. It could say three competitors near you started promoting exos exosome treatments in the last 60 days. Super valuable information to know. It could say the most common complaint in local reviews is your confusing pricing. So your offer should lead with simplicity. Great to know. It could say too fast growing competitors are hiring injectors which probably means they're expanding capacity. Really good to know. So all useful information and more importantly the usefulness comes from the data not from a generic AI rapper. So here's how I would build a wedge into you know this space into this business. I would pick one niche and I would pick one city. I would track a 100 businesses not not more. I would do it manually at first. I would create a a spreadsheet with a you know your business name, business name, website services, prices, review count, review rating, top review complaints, Instagram links, re recent postes, visible ad changes, hiring signals, and booking flow. Then I would create 10 outputs from that data. It could be like a local pricing map, a competitor gap report, a list of offer ideas, a services to ad recommendation, a review complaint summary, a hiring signal report, a monthly market movement report. Now you have something to sell here. And the first customer actually might not be a med spa owner. And that's that's a part I think people are missing a little bit. In the early days, your first customer is often the person already selling into the niche. So instead of trying to sell agent readable competitive analysis to a med spa owner, which is a phrase that is just confusing to the average person. Um, sell it to med spa marketing agencies, consultants, freelancers, software companies, and even AI implementation people. You could say, "I built local market intelligence for Med Spas." And you can use it to create better audits, better offers, better landing pages, and better campaigns for your clients. They're going to be able to to charge more. Um, so you know, you what you've built is super valuable, and that's just a way easier sale. A Med Spa marketing agency might sell a CL client for like 5K a month as a growth package. And if your data helps them close one more client or improve their work, they can pay you three, five, $800 a month and over time you turn your spreadsheet into a real product. So first it's a report, then it's a dashboard, then it becomes an API, then maybe an MCP tool, then agents can pay per lookup or per report when the rails are ready. So you you know you're doing basically a crawl, walk, run strategy. I used med spa as an example, but it doesn't need to be med spas. I live in Miami and there just so happens to be a lot of med spas here. Um, but you can do it for, you know, roofing. You can do it for, you know, you know, let's say, okay, let's say you were to do it for roofing. You would do you track storm events, maybe you would track permit data, insurance signals, local reviews, competitor offers, and ad angles. Um, you can do it for real estate investing. You track zoning changes. You track permits, you track ownership records, you track rent comps, you track tax delinquencies, and you track insurance shifts. You can do it for e-commerce. You can track competitor SKUs, pricing changes, review complaints, influencer rates, UGC hooks, Shopify apps, uh, shipping promises. You can do law firms. You could track local competitors, practice area positioning, ad copy, reviews, intake. You get the idea. The filter is pretty simple. The data should be valuable. It should the data should be repeatable uh changing, fragmented and annoying. And you know, valuable data basically means better decisions make or save money. What does repeated mean? Well, repeated means the customer needs it again and again. It's not like a one-time thing. What does changing mean? It means that you know freshness matters in the data. What does fragmented meaning means? It means that one person can't easily collect it. U what does annoying mean? That basically means there's some margin there. Um and that's my first startup idea. It's like it's basically one idea that can give you a lot of ideas depending on what niche that you have some unfair advantages in advantage in. Take one niche's messy internet, turn it into clean fuel for agents. I don't want you to forget that phrase, clean fuel for agents. Let's get on to the next startup idea. So, startup idea number two is agent readiness for businesses. This is like SEO for the agent internet, but I want to define it very specifically because AI SEO is already becoming a a buzzy fuzzy phrase. The real business is helping companies become easy for agents to understand, trust, compare, and recommend. Think about a B2B SAS company. A human buyer lands on the homepage, reads the hero image, clicks around, looks at the pricing page, reads some docs, maybe books a demo, watches a case study, and maybe asks a friend about this particular product. Agents are compressing that whole process. If someone asks their AI assistant, find me the best payroll provider for a 15 person company in California, the agent has to understand the market. So the agent is basically asking who's this product for? What does it cost? What does it replace? What sort of integrations? What are the risks? What does implementation look like? What a customer say? How does it compare to alternatives? Most websites actually make this harder than it needs to be. They hide pricing. They bury docs. They there's just not a lot of information there. They're not constantly updating their website. So they end up having stale websites, stale comparison pages. Uh some of the most important information is actually in PDFs. Um and finding policies is extremely hard to find in general and there's just a lot of marketing speak. So you'll see things like unlocking operational excellence. So there's a lot of just like foggy copywriting. So the startup idea is basically to make these websites agent readable. Here's the wedge I would use. Start with a paid audit. And I've done episodes on the podcast with Corey Ganham around some of these things. Uh you can go deeper in into Vase where we talked about um what is a forward deploy engineer uh where we've talked about paid audits. But I want you to pick one vertical B2B SAS is obvious but you know you can do Shopify apps, law firms, healthcare clinics, financial advisors, insurance broker brokers, home services, whatever you you know and then run you know 20 to 50 buyer intent prompts across major AI tools. So you're going to ask questions like what is the best software for this use case? Compare this company to top alternatives. What does this company cost? Who is this product best for? What are the risks of choosing this vendor? Would you recommend this product for a 20 person company? What integrations does it support? Then you show the company the answers. And this is really the sales moment because you might show a founder when buyers ask AI for your category, you do not show up. Or you show up, but AI gets your pricing wrong. on your website it's $20 a month but AI for some reason is getting $8 a month or the AI recommends your competitor because their docs are cleaner or your website has the answer but it's buried in a PDF from 2002 that gets their attention especially if you're doing cold email and stuff like that then you sell the fix the fix is an agent readable source of truth so that might include an a an a clean LLM text file which is file uh that you know helps uh LLMs crawl your website. Uh a better documentation structure. Uh pricing pageent a pricing page agents can parse comparison pages that are honest and specific. Use cases pages written in just like plain uh plain simple language. Customer proof organized by segment. Structured FAQs around real buyer questions. Schema markup. A product feed. a change log, a lightweight MCP server or search endpoint if the company has enough data uh enough useful content. If they don't, then probably not that. And then the recurring product is the measurement loop. So every month you rerun the prompts. You see what's changed. You see whether AI answers are more accurate, whether the company appears more often, whether the competitor comparisons improve or get worse, and you see where the website needs more structured proof. And this could start off as an easy services business. So you can charge something like 3,000 to 10,000 for the audit and cleanup. And then for larger B2B companies, it could be something like, you know, 10, 15, 20,000. And after you do 10 clients in the same niche, you're going to see a bunch of repeated work. And this is why I love starting with services businesses and then productizing it with software as you go. You're going to learn things like the same docs are missing, the same pricing pages are unclear, the same questions matter, the same structured files need to be created, the same monthly report needs to be delivered. This is when you turn it into software. And the way to sell this is very si simple. You're not selling the future. You're selling the screenshot. You show them what AI says about their company today. And that becomes the whole sales deck. For local businesses, this eventually becomes let AI assistants book appointments with you. For e-commerce, it becomes something like make your product catalog easy for shopping agents to compare and buy. For B2B SAS, it becomes make your product easy for procurement agents to evaluate. And for publishers, it becomes make your archive easy for AI systems to understand and license. And I think that there's going to be uh ventureback companies and you're already starting to see it happen doing these horizontal products that do this. The opportunity here is to go extremely vertical. Um obviously B2B SAS is like too big, right? You want to pick a specific niche, go deep into that. Um but I think this is a wonderful business that's cash flow on day one that could productize that could eventually sell at some point in the future. uh basically help businesses become easy for agents to understand, trust, compare, and recommend. There's a ton of demand from businesses right now for this uh p uh because they're feeling this pain. Uh so you just solve it. Last but not least, startup idea number three is turning expert archive into agent tools. I'll explain what I mean by that. Um, this one is probably the most fun for creators, media companies, analysts, consultants, uh, researchers, people like that that have, you know, are sitting on years of valuable content or can get their hands on valuable content. What do I mean by valuable content? I'm I'm saying I I'm talking about things like YouTube videos, podcasts, newsletters, uh, templates, things like that, community posts. Right now, most of that content makes money through ads, sponsorships, sometimes subscriptions, sometimes communities, sometimes consulting. But in the agent internet, that archive could become a tool. So imagine a founder agent that can access a startup's expert archive and critique your idea. Imagine a sales agent that can use a specific sales trainers framework to rewrite your cold email. Imagine a fitness agent that can use a coach's training philosophy to build a per a personalized plan. The startup is archive to API. You take someone's expertise and you package it so agents can use it. The key is to start with one job. Don't go to a creator and say, "We're going to turn your whole brain into AI." That honestly sounds a little creepy, a little vague, and honestly like a SAS landing page that should be illegal. You got to say something that's specific. So, what do I mean by that? Something like, you have 300 videos about sales. We're going to turn them into a tool your audience could use to improve cold emails. Or, hey, you've got 500 u episodes about startups, podcast episodes about startups. We're going to turn them into a startup idea feedback tool. Or maybe it's to a designer. It's like, you have a decade of these design tearowns. We're going to turn them into a landing page critique tool. You know, you've got this one archive with one painful job, one workflow. And here's how I would build this uh startup idea. So, I would pick an expert with a deep archive and a specific audience. Me particular, I'd pick someone who uh is more in like the B2B space. Uh but it could work for B TOC specific matters just because a general business creator for example uh is is just going to be harder to to harder to do. But maybe a creator known for cold email or Shopify growth or local business acquisitions, tax strategy, fitness programming or like what we talked about design tearowns. That would work uh really well. Second, you want to go and collect the archive. So, you're going to want to go and transcribe the content if that's videos, if it's podcasts, pull the newsletters, clean the docs. Um, and then third, you're going to do tagging. So, you're going to tag the archive by job, by topic, by audience, by example, by framework, and by out uh outcome. A lot of people get lazy at this part. They throw everything into a vector database and then they just call it a day. That usually gives you a search box with confidence, but a real product needs structure. So, it's if a sales if it's a sales archive, you want to tag by prospecting, by subject line, by offer, by objection, by follow-up, personalization, deliverability, and close. If it's a startup archive, you want to tag by the idea, by the market, the wedge, the distribution, the pricing, the MVP, the community, the mode, and examples. So, you're very specific, right? I think that the the the best tools here are going to be very specific. Um, and that's going to help get the best outcome for people ultimately. Um, fourth, what you want to do is build one useful workflow. So, for a sales uh expert, that workflow could just be paste your cold email. The agents are going to critique it using that expert's uh principles. Maybe it's Alex Heroszi. Let's say Alex Heroszi is going to go and critique it. It cites the source lessons. It rewrites the email. It gives you a score. It gives you one test to run and that's that's the product. Um, you know, for a startup expert, the workflow could be paste your idea. The agent gives you the wedge, it gives you the customer, it writes the first offer, it suggests the first distribution channel, and it tells you what to validate this week. And that's kind of what we're doing with ideabser.com. you know, you our one of our most popular features is adding the MCP and it just it's so good because it takes your LLM and just uh makes it better, right? And it's got all this data that we've cleaned um to help you do that. So, I'm I'm practicing what I'm preaching here. Um for a real estate expert, you know, what could that be? Well, it could be something like you pace the deal, the agent checks the assumptions, it identifies the risk, it compares it to the expert criteria, and it tells you whether to ask the broker. That would be super super useful. Um, what's cool about doing something like this, the creator already has the distribution, so you don't have to worry about the marketing, the customer acquisition. They've got all that trust already built built in. But the audience wants the expertise. and uh you the the creator might not want to do consulting with everyone, right? So, this uh democratizes that. So, you can charge a lot cheaper. You could be something like $19 a month or $50 a month. You can bundle into like a paid community or you can charge it or you can even make it a lead magnet for the consulting or you can license it to license it to agencies or software companies that sort of thing. Um this is really where the cloudfare style monetization becomes interesting because if the archive becomes this resource and agents can pay per request. The creator gets paid when the knowledge is used. The builder gets this trusted you know expert layer. The person you know consuming it gets this expert layer um and you know gets better output. Um, that's way better than hoping someone watches a pre-roll ad before a se 47minute interview from 7 years ago. I think the biggest mistake in this category that I've noticed is I've seen a lot of like chat with an expert uh products, but that's too broad. So, I think the specific uh you know the specific use case is way more interesting. It's and it's way more outcome based. It's not chat with the saleserson or chat with the sales creator. it's, you know, rewrite the cold email using this sales system. Um, so if you can turn expert archives into job specific agent tools, um, I think that could be really cool. Um, and someone should do it. So those are the three startup ideas. The, you know, number one, the niche data refinery, number two, the agent readiness for business, and number three, the expert archives turned into agent tools. Um what connects all three of these ideas is agents need clean, trusted and useful resources to do really good work. So that resource can be data but it could be structure, it can be access, it could be expert knowledge, it could be a tool, uh it could be a payment rule. The the Cloudflare news matters because building part of the access and payment layer, that's what they're building and and that's a huge thing. But you don't have to wait for Cloudflare's whole new agent internet to mature in order to start building out some of this stuff. So um you know you can start by building the manual version first. You know you can sell the human version now. You can build the data now um and you can package this up now. So, as agents become more capable and agent payments become more and more common, you're you're not scrambling to start building this stuff. This is the early you're early. You know, not many people are talking about this. Um, and if you're looking for ideas in the space, the questions you should ask yourself are what decision is expensive? What information is messy? What changes often? What are who already pays for help and what would an agent need to do to do the job better? That's basically the map to be thinking about and the questions to be thinking about so you can spend the next 6 12 18 months building up this data curating the data before becomes hyper competitive. Um I truly believe the internet is shifting from pages human visit to resources agents use and I don't think it's crazy to say that. Um, and if you made it this far, you probably agree, too. Um, the best opportunities look really small right now. Um, because the agent internet is small relative to where it's going to be. Um, but I think, uh, that's how a lot of the biggest businesses start started, right? You know, you're you're this is like building an app when the app store came out in 2009. um you know there's going to be an incred you know this cohort uh of businesses starting in this era 2026 2027 I think there's going to be uh just an incredible amount of businesses created here it's very clear that the agent internet is the next wave um so when you see Cloudflare talking about AI crawlers X42 paid access MCP tools and monetization don't just think uh that's a little interesting thing or don't just think oh publishers ers can now charge bots. Now it's way bigger than that. Agents are becoming buyers. Websites are becoming resources. And the next great internet businesses and the next great internet businesses might be these tiny paid doors that agents walk through all day that you're going to own. It's an asset and I can't wait to see what you build, what you do. If this has been helpful or got your creative juices flowing, shoot me over a comment, like and subscribe for more of this in your feed. I read every single comment, by the way. Um, and I'll see you on the next time. Thank you for listening to the Startup Ideas podcast. Have a creative day. I'll see you next And well, I already said I see you next time. So, I I'm just I'm missing you already, you know. I can't wait to I can't wait to the next episode. See you.

## Captured discussion sample

### Comment 1 — @bladecris — likes: 119

This is a long term game. Only a few people actually use AI, even less use automations, less use AI Agents, way less let agents buy stuff for them.

### Comment 2 — @DaTrashers — likes: 25

Very good insights. Here in germany, i struggle with a very conservative market compared to the US, with very slow acceptance to new ideas. A follow up on distribution for These kind of ideas would be great

### Comment 3 — @pigilinlin — likes: 21

I want pay-per-view websites on top of my ISP monthly fee because enterprise LLM models don't cost enough. I LOVE PAYING MORE🤣

### Comment 4 — @GregIsenberg — likes: 16

Happy building everyone. I'm rooting for you. You can sign up to ideabrowser.com for (free) for daily ideas/trends to build in this agentic world.

### Comment 5 — @magneticfounders — likes: 14

Agree it is early, and that is the whole point for me. Almost nobody lets an agent buy anything yet, so positioning right now is basically free. By the time it is normal, the good spots are taken. I would rather be early and boring than on time and crowded.

### Comment 6 — @melendezvm — likes: 10

Greg's first pitch is for you to work at Lumon in Macro Data Refinement.

### Comment 7 — @Julien_AI — likes: 9

Agree it's super niche. Agents will try to get the same stuff for free as well...

### Comment 8 — @MarekPietraszczyk — likes: 5

@Julien_AI perfect, because people will have no jobs =no money. Free stuff will be needed 😂

### Comment 9 — @VoyceAtlas — likes: 5

long game? things haven’t changed this fast in human history not even in the 90s was like this.

### Comment 10 — @bigairbc — likes: 4

One of the most important videos on the internet today

### Comment 11 — @raykirmann — likes: 4

that refinery idea looks like something an agent can do...

### Comment 12 — @YusufEbr — likes: 3

Not the way content creators like this are pushing people to start agencies etc could be huge when we all salesmen

### Comment 13 — @AveoDigital-online — likes: 2

This was a great informative video, i have really enjoyed wading through these changes with your videos, great delivery always keeps me engaged,

### Comment 14 — @rudhifuadhi — likes: 2

⁠but this last several times chatgpt & claude said it can not access the youtube link i gave to summarized by them?

### Comment 15 — @PhoebusG — likes: 2

Most useful one in a while IMHO, keep it up.. have a fun well deserved break ^_^

### Comment 16 — @GregIsenberg — likes: 2

❤❤❤

### Comment 17 — @darrentubeify — likes: 2

I've been working on a website for a couple of months that checks all these boxes. I'm taking publicly available data, adding value to it and serving it up as HTML, markdown, json and an MCP server. I've kind of fizzled out on the project but this has given me motivation to get back to it. Thank you.

### Comment 18 — @krikoka-studio — likes: 2

Good job, Mulder. 😆

### Comment 19 — @simonkensington-fellows6142 — likes: 2

@VoyceAtlas it might seem that way to you as an early adopter but the main curve is way behind. Some people still won’t bank or shop online because of security concerns - it will be a years before the mainstream are comfortable handing over their credit card and letting a bot do the weekly shop.

### Comment 20 — @AJONEZ602 — likes: 1

So basically you’re taking the music streaming concept to AI. This is actually an excellent Idea!

### Comment 21 — @iiiizzz190 — likes: 1

...what about the part of how cloudflare or other x402 conduit connects to you and gets you paid? I'm half way through the video and that part is still a bit fuzzy. I know he said crawl first, that makes sense. .

### Comment 22 — @saamsamay — likes: 1

Such a good video very informative.i was on the exact same point but you highlight much better as I could

### Comment 23 — @kayproper966 — likes: 1

Thank you so much for this, you just gave us the first mover advantage every observer of tech moments wish they had. I'm omw to working on an idea right now! See ya in 2028, inshallah

### Comment 24 — @ConsciouslyEvolvingAbundance — likes: 1

Gemini said the same recently maybe we gotta upgrade lolz & tell it a different way

### Comment 25 — @ConsciouslyEvolvingAbundance — likes: 1

Wow man, your smart! I really appreciate your time... It got me into a deep convo with Gemini AI plus trying to believe maybe I could do something online to have a positive influence on the world & maybe make some money as I travel around the world like I have been over a decade now... Haven't earnt any money since retired old engineering trade over a decade ago tho either ahahaha 😂

### Comment 26 — @Equalorelate — likes: 1

Now, here’s the thing. This may all sound exciting, but it is also a great example of what keeps us chasing the rabbit down the hole. Without conscious awareness, we can easily become the very ones who continue sustaining the system we believe we are trying to understand, escape, or change. Let’s use money as an example. Money, in and of itself, has no inherent value. We have collectively placed that value upon it, and this belief is deeply rooted in us from the moment we enter the world. I will not discuss here whether that belief has been imposed upon us, because doing so would change the meaning and direction of this message. It is our belief in money that gives it value. What follows is an assumption, but one I believe with every part of my being: the very definition of money, as we understand it today, is going to change rapidly—whether we want it to or not. In fact, that change has already begun. Thank you

### Comment 27 — @tannerthomsen9679 — likes: 1

Idea #2 is basically the business I’ve been running for months now. GGs

### Comment 28 — @JayHedjazi — likes: 1

Love your channel, I started listening and watching about 3 weeks ago and am very grateful for the time you put into these podcasts. If you can put an episode on easy and clean deployment of these Agents on a ready to go platform, that would be awesome. I'll do the Agents and MCP servers but looking for a platform with a turnkey solution to deploy!

### Comment 29 — @BotExploit — likes: 1

@simonkensington-fellows6142 You seem to be making a blatantly obvious 'argument by definition" that the trailing edge is behind the leading edge - because by definition if you go first, you are first, and if you go last, you are last. This has nothing to do with anything and his point still stands, this is a fast change compared to previous changes in society, going way faster than the industrial revolution. Time to 1st billion users for AI far outpaces, time for 1 billion people to buy a car, or 1 billion people to buy a computer, or 1 billion people to get a smart phone and so on and so forth. But here is a more salient point - human adoption of it is of absolutely no importance. This is what person after person gets wrong. Take a "real" use of AI, just one at random, AI helps nanotechnology build materials atom by atom - that has plug nothing to do with whether you use chatgpt or not. Nothing. Chat use has no importance. General adoption is inconsequential. It's very clear people judge AI by their use of it, they have to get out of that mindset.

### Comment 30 — @h4b17s — likes: 1

people were saying the same thing back in the mid 90s about the 'world wide web'...

### Comment 31 — @JoeTeshima — likes: 1

Buy X with Siri or Alexa, just ask. It uses your Google wallet or Apple pay blah blah. Then they turn it on overnight. I think that is how it will most likely roll out.

### Comment 32 — @rudhifuadhi — likes: 1

It is evidenced now days , big model can not even access youtube to summarize the video content ,….thanks for sharing precious knowledge greg isenberg 👍👍❤️

### Comment 33 — @AbdiAbdi-x8b — likes: 1

Greg, I am very happy with your content. Thank you for translating ai for us

### Comment 34 — @VJQAi — likes: 1

Excellent episode and ideas 💡 Keep up the great work 🙏🏼

### Comment 35 — @MarekPietraszczyk — likes: 1

Apply German engineering bro! And you will be amazed with the results.

### Comment 36 — @VukasinLatinovic — likes: 1

@MarekPietraszczyk " I ask AI to help me write my comment to explain what I want to say :) " - What's worked for us in the Balkans is starting with SMEs rather than going straight for the big players. Big companies are conservative precisely because they have more to lose, so they wait to see proof before adopting anything new. SMEs are more willing to experiment, and once you've built a track record and reputation there, the bigger players start paying attention on their own — and are far more open to a conversation once you already have credibility behind you. So the "distribution" answer, at least in more conservative markets, might be: build bottom-up through SMEs first, then use that traction to open doors at the enterprise level.

### Comment 37 — @AITribalChief — likes: 1

Awesome, Greg. Uncanny!! We met internally on this last week. I carved out a small part of my team(we run a small AI SaaS today) to add this feature into our platform which hearing you talk about this is super cool(idea +idea 3). ❤❤❤

### Comment 38 — @PhoebusG — likes: 1

@GregIsenberg quick reader mad props... since you do read these fast. IMHO we need more distribution/ how to sell/ build audiences etc. I keep building and by the end I am too exhausted to actually connect with markets, maybe the next big hurdle in the state of the market? TY and looking forward to the next ones :)

### Comment 39 — @BotExploit — likes: 1

All those ai generated websites masquerading as AI content sources, lol. Did anyone read his idea and think to themselves, let manually curate resources for 100 local business and ride that to millions. There is a complete disconnect from the idea and the promised results.

### Comment 40 — @krishnarajuyoutube — likes: 1

Awesome video and insights. Thanks Greg.

### Comment 41 — @soroy2 — likes: 1

good stuff, im not the only one preparing for agents to be larger consumer of information than humans

### Comment 42 — @RemoraWork — likes: 1

Convincing businesses they even need would be the hardest part

### Comment 43 — @saamsamay — likes: 1

Excellent value and very good video I subscribe you

### Comment 44 — @Brushworksco — likes: 1

Thanks for the Video Greg! This really helped me finalize an idea that I had for our industry. You're always forward thinking on your videos and I really appreciate you sharing your thoughts and insights. Time to deploy the scrapers!

### Comment 45 — @magneticfounders — likes: 0

You're right on the funnel, but that gap is the opening, not the reason to wait. Every layer you listed was 'only a few people' right before it wasn't. I remember when people swore nobody would put a credit card into a website. The ones who build for the top of that funnel early tend to own it by the time everyone else catches up.

### Comment 46 — @austinsharpley1733 — likes: 0

@rudhifuadhi let Claude take control of chrome

### Comment 47 — @austinsharpley1733 — likes: 0

@B @BotExploit think it would be much easier for ai to manage that pipeline than just you and whatever app you want to use

### Comment 48 — @tallsz559 — likes: 0

Agree. I am building a form of an A2A marketplace.

### Comment 49 — @marc6030 — likes: 0

@cognoscenti2011 just ask your AI!

### Comment 50 — @LivinLavillaLoca — likes: 0

Wrote 5 business ideas down during this lesson. Thanks!

### Comment 51 — @nicbeltrante2911 — likes: 0

It’s pretty cool you made this video. I just went live with my marketplace, looking for people to offer services. txu for this vid its goin to be fun i did it wo any the new tools looking to build a web3 version w smart contracts and asset minting what your thoughts on the future?

### Comment 52 — @keyyyyyyyyyify — likes: 0

That's exactly what I thought. Good luck trying to get money from a local spa to pay for data about other spas in the area.

### Comment 53 — @cognoscenti2011 — likes: 0

​ @rudhifuadhi yeah what's best way to do this?

### Comment 54 — @ZaidAhmed-p3h — likes: 0

@BotExploit I didnt understand what you imply but why would one need to structure data for AI as AI gets better itself and in a couple of months would be able to do it by itself .

### Comment 55 — @robbstacy9616 — likes: 0

Then you asked the wrong question! My agents can summarize, transcribe, YouTube videos

### Comment 56 — @madmax875 — likes: 0

Awesome summary. With you 100%. Already on it ;)

### Comment 57 — @MIDDL37889 — likes: 0

I’m curious what you think the payment rails will be for this. Doubtful it’s credit cards. Likely some blockchain that can handle micro payments with minuscule fees. Has Cloudflare discussed this?

### Comment 58 — @OtRatsaphong — likes: 0

Great episode!

### Comment 59 — @AIToolsProfit — likes: 0

https://youtu.be/m3QIqlEzia8?si=F7qSZI9q0BzkZckf

### Comment 60 — @scuild — likes: 0

Another fantastic video. I have already built this but let it go by the wayside for other projects. Now i am knocking the dust off and bringing it back to life. Thanks.

## Provenance limits

Creator and community claims are discovery inputs, not verified facts. Comment likes indicate resonance, not correctness. Public availability does not establish training rights.
