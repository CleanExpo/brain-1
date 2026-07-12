---
title: "Can Claude Rank My Site 1 With SEO For FREE?"
source: "https://www.youtube.com/watch?v=sJkC5F-YgRg"
author:
  - "[[SEO Jesus]]"
published: 2026-07-01
created: 2026-07-03
description: "Claude SEO Audit Test: Can AI Replace Your SEO Agency? (Real Audit of seojesus.com)FREE Skool Community: https://www.skool.com/church-of-seo-jesusFREE Strategy Call: https://seojesus.com/seo-strate"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=sJkC5F-YgRg)

Claude SEO Audit Test: Can AI Replace Your SEO Agency? (Real Audit of seojesus.com)  
  
FREE Skool Community: https://www.skool.com/church-of-seo-jesus  
FREE Strategy Call: https://seojesus.com/seo-strategy-call/  
  
The presenter, who runs an SEO agency, tests how well Claude can perform an SEO audit on seojesus.com using the standard web version of Claude with MCP connectors (including Ahrefs) and evaluates the results against 10 years of SEO experience. Claude largely repurposes Ahrefs-style metrics, flags “spammy” backlinks, and recommends actions like creating a disavow file, which the presenter argues is rarely a true priority because most sites have similar spam links that Google often ignores. Claude provides some useful technical findings, including title/H1 issues after a WordPress-to-static-site migration and valid internal linking/architecture advice, but also produces generic best-practice recommendations that may not move the needle in competitive niches. The presenter rates Claude about 6/10 and explains that better outcomes come from advanced workflows and SOP-driven Claude Code automations shared in their Skool community.  
  
00:00 Testing Claude SEO Audit  
00:49 Setup Connectors and Crawl  
01:27 Why My Site Doesnt Rank  
03:24 Ahrefs Scorecard First Impressions  
04:34 Spam Links and Disavow Myth  
06:31 Fluffy Audits vs Real SEO  
08:28 Technical On Page Checks  
11:23 Content Depth and Thin Pages  
14:41 Entity NLP Coverage Approach  
16:19 Claude Rating and Takeaways  
16:53 Claude Code Skills Pitch  
17:26 Toolkit Demo and Wrap Up

## Transcript

### Testing Claude SEO Audit

**0:00** · Today, I want to see how good Claude is at performing an SEO audit. Now, obviously, don't ask a barber if you need a haircut. I run an SEO agency, and yet a lot of the hype at the moment is that you can fire your SEO agency and do it all yourself with Claude.

**0:15** · And make no mistake, you can do a lot of it. In fact, the reason I've been quiet over the last few months is I've been building and automating large parts of our workflows using AI agents. But within that learning process, I very quickly come to understand the pros and the cons of the AI tools, where they really excel, and where they tend to struggle. So, in today's video, I just want to go through with Claude and see what it comes out with and what I with 10 years of experience in SEO would both accept and push back on.

**0:42** · Now, although I'm a big fan of Claude code on a VP, for this, I'm just using the standard web-based Claude. And just to make sure you get the full advantage, you want some MP MCP connections. So, for that, we go up here to customize, and we can bring in all these extra connectors, skills, and plugins. So, if I go to my connectors, we can see we've already got Ahrefs connected. So, this is not essential, but it does help getting ranking data, keyword data. But frankly, the majority of what we're doing today is actually just with simple crawling and scraping.

### Setup Connectors and Crawl

**1:16** · What's the HTML like?

**1:18** · How's the website structured? What is the content like? So, I'm going to be using Opus 4.8 for this, and I'm just going to say SEO audit for .com. Now, this is going to be a bit of a controversial choice because it's often said all these SEO experts and agencies, they don't rank their own websites. And in my case, that's absolutely true. We've got some reasonable rankings in there. And here we are, Claude wants to use Site Explorer domain rating from Ahrefs. I'm going to say always allow.

### Why My Site Doesnt Rank

**1:43** · And the great thing about the MCP is you're basically getting access to the Ahrefs API without having to have one of the big enterprise plans. I'm going to allow that one as well. So, why don't I to SEOJesus.com?

**1:56** · Well, mainly it's because I'm an SEO public figure and well known for some slightly more creative tactics.

**2:03** · And in the past, Google has been quite well known for de-indexing the sites of SEO influencers who talk about these kinds of more creative strategies.

**2:13** · Personally, I don't regard myself as fully black hat. I don't believe in unethical practices like hacking sites, but if the algorithm yields an opportunity to play with the algorithm, then of course I'm going to try and exploit that. So, for that reason, I've never been too comfortable investing too much in seojesus.com. But there are other reasons as well. Obviously, I've got my YouTube channel. I've got Facebook ads. SEO is only the right medium or at least it works best for certain products and certain industries.

**2:39** · So, if I'm locked out and I need an emergency locksmith, then of course I'm going to Google straight away. I'm not even going to go into AI for that.

**2:48** · I'm going to do a straightforward Google search. And across all my clients, it's always these kinds of clients that are very product-based. I'm looking for an X. That's the kind of search that really works best for us. Whereas on the other hand, something like an SEO agency, a big spend over a long time, requiring a lot of trust, that tends to be a much longer purchase cycle. And often, simply doing a Google search is not likely to yield great quality leads there.

**3:11** · But nevertheless, for our purposes today on how to use Claude to actually do an SEO audit and then to evaluate those audit recommendations to see how reliable Claude is as an SEO, well, this is a perfectly reasonable case study.

### Ahrefs Scorecard First Impressions

**3:24** · Interestingly, it's looking into the backlink profile currently.

**3:28** · Now, it says spammy backlinks, that's only because Ahrefs has its own spam flag for backlinks. How much that correlates with what Google likes and doesn't like, we're not too sure, but certainly worth bearing in mind. As usual, all these things, whether you're using an SEO tool, whether you're using an AI, we're still dealing with an unknown algorithm.

**3:46** · So, it mainly comes down to I don't want to render a scorecard.

**3:50** · Okay. Most of these things are not necessarily pass or fail, but rather they're flags. They're pros and cons, points for and against. I'm intrigued this seems to be diving into Ahrefs mainly, which is fantastic tool, but I could already have done most of this myself. And even then, all we're getting is numbers.

**4:07** · Yeah, I can I can see what the organic traffic trend is like over time. So, so far we're basically just repurposing Ahrefs views, but don't go away. I'm not going to give Claude just one basic prompt and then then say it's not good enough. So, quite a damning result from Claude so far.

**4:23** · So, this is the more interesting bit, the kind of executive summary. So, strong link authority, near invisible in organic search. Your 16 keywords sit in the top three. Then, we've got some of these spammy backlinks, but everyone's got Okay, so this is number one. This is exactly the kind of sort of SEO myth I was expecting to get from Claude. And going back years, I know people who've gone into Ahrefs, they see all these spammy links pointing at their site, and they start panicking.

### Spam Links and Disavow Myth

**4:48** · They start saying I need a disavow service. Disavow. Some agency sells for a few thousand dollars where you basically go through your backlink profile, work out which of these links are toxic, and then upload those to Google Search Console, literally saying I do not want to regard these links. They have nothing to do with me, and I don't want any credit for them.

**5:08** · They're therefore take away any benefit or penalty they are providing. But, the truth is every website on the internet has got these links. Quite often, I've registered a brand new domain, and then within a week I've already got five or 10 backlinks pointing basically saying this domain's just been registered in this niche. So, if in doubt, go into your top ranking competitor and have a look at their backlink profiles.

**5:29** · But, you can see these are all SEO specific advertising links, basically.

**5:33** · These are where sites are basically scraping and mass linking out to hundreds or thousands of SEO agencies and websites promoting their Telegram profile, basically saying order from SEO cartel, because they know these SEO guys are going to be looking at Ahrefs, and they're going to see that ad in in their backlink profile. But, generally the links like this, they probably don't carry any benefit, but equally mass spam like this, most of the time it doesn't bring any negative impact, either.

**6:03** · The likelihood is Google's just going to ignore them. So, if an agency goes into your backlink profile, and really digs into this saying, "You need to do all this work to clean up your backlink profile."

**6:12** · That might not necessarily be accurate.

**6:15** · Cuz you'll probably find everyone else in the top 10 of Google is al- also being targeted with these backlinks. In fact, there we go, priority actions, disavow file. Honestly, I'd very rarely say disavow is a priority. And already we're starting to see what I often notice with these kinds of audits. It's getting very common now where clients are coming to us, they're coming to my colleagues with these extensive reports that generated with Claude, full of all these personalized audits for their site, and they're going to their agency saying, "Why aren't we doing these things?" And honestly, good for them. I don't see anything wrong.

### Fluffy Audits vs Real SEO

**6:45** · In fact, I think it's a good idea to keep your agency accountable, and getting a second opinion is obviously helpful. And this is what the AIs are so great for, democratizing access to knowledge and information.

**6:57** · But, 90-95% of that massive report is just going to be very thin waffly best practices. Because all these AIs, they're scraping all this publicly available data, so it's going to be big public-facing blogs, and therefore your audit is largely based on very clean, normal best practices, which are all a bit of vague. Things like, "Remember to use image alt text."

**7:20** · And make sure to use schema. And these things all sound very impressive to a beginner, but honestly, if you're trying to rank for personal injury lawyers in Miami, those two things are not going to move the needle barely at all. Even this idea of one focus page for each link building, guest post, CTR manipulation, these aren't really what I would call real search terms. They're not exactly the right niche bottom of the funnel opportunity.

**7:43** · So, the plain link building or guest posts is going to be really competitive.

**7:47** · So, what we would recommend with clients is go after the low-hanging fruit and dig down to really niche low competition queries. That's why we rank so well for SEO for adult e-commerce because SEO for adult e-commerce is an extremely specific niche keyword. So, adult link building, iGaming SEO, supplement SEO, that's not actually too bad. Those are pretty good, although it's already missing the fact that we do actually have a page for iGaming SEO that ranks well. Now, we should really be connecting Google Search Console for live real-time data rather than just Ahrefs data, but that's quite complicated using the API. We do already have it in-house.

**8:19** · I'll show you how to do that shortly, but first I want to keep this really accessible beginner-friendly. So, what more can we do without that kind of capability? Can we look at the site from more of a technical perspective, content quality, on-page, etc.

### Technical On Page Checks

**8:42** · Let's see what this comes back with because so far we've mostly just had a very high-level overview from it, which is no bad thing, but let's see if we can turn this into actionable recommendations. And again, it's typically these kinds of prompts which really do sound like a lot of well-known SEO blogs where someone's trying to compete in a really valuable competitive space.

**9:02** · And yet the advice they're reading is to make sure your H1s are accurate, use FAQ schema, and include some infographics.

**9:10** · Now, none of that is bad advice, but it's also not going to move the needle either, especially as in those niches there's a good chance you've already done all of those. When it comes to law, roofing, dentists, medical, a lot of the real work comes down to back links and doing aggressive backlink acquisition with a scalable system. And dare I say on-page quality as well.

**9:32** · Cuz even though we've got all these correlational tools like Surfer, Phrase, Page Optimizer Pro, that look at your competitors and what it takes to actually rank on Google. A lot of these AI tools are not really talking about. So, overall site audit scores high. That's coming from Ahrefs, though, so that is kind of static data, which I could have read myself. It has identified issues with titles, which is definitely useful. There could be a lot of hangover from when we migrated from WordPress to a static cloud code based site a month or two ago. This is a bit suspicious, though. It feels like Cloud's getting a bit confused.

**10:04** · If I just search SEO for adult e-commerce, then we have my site here, and it's clearly showing the correct title, SEO for adult e-commerce.

**10:12** · And we've got meta description.

**10:14** · That's always a classic one.

**10:16** · People flagging up you don't have a meta description.

**10:19** · Well, even if you do set a meta description, which if you're not aware, is this preview in the Google search, Google's going to choose its own anyway.

**10:28** · So, if you don't have one, Google's still just going to choose its own anyway. So, let's have a look at the actual page. This is a bit ugly the way it's migrated very roughly from the old build, but let's actually have a look at the technicals. But, actually, Cloud's right, and fair enough, if we use the the Ahrefs Chrome extension, H1 is indeed missing. Meta title is just SEO Jesus, so that's a good finding. After that, some yeah, pretty good recommendations. So, one of the issues is moving over from WordPress to static. We had a lot more pages targeting individual services and niches, but they're all a bit lost.

**11:00** · So, it's basically saying internal architecture could be improved. That's perfectly valid. Don't forget that most of your backlinks go into your homepage, but Google ranks pages, not websites.

**11:13** · So, if your best pages that could actually rank are buried deep in your site, and they're not receiving any links, you need to try and funnel some of that authority from your homepage to your inner page. Content quality, this is always a classic one, and again, it's kind of where that sort of fluffy beginner level SEO can clash with the slightly more jaded and fatigued advanced experience SEO.

### Content Depth and Thin Pages

**11:33** · This is basically saying we've done well on good intro hook, market stats, table of contents, FAQ block, real client case study, YouTube embed, lead magnet, clear CTAs, writing is human readable.

**11:48** · The weakness is depth. Most of the body is generic SEO advice. So, this is basically saying we need to go more into depth. Again, not strictly wrong. There is increasingly this idea of information gain as more and more of the internet gets with basically AI slop. But equally, fundamentally, Google is a maths problem. To rank one on Google, it literally comes and comes down to understanding Google's knowledge graph, making sure you've got all the right entities on the page, and you're using those entities the right number of times.

**12:15** · Because Google's a big machine operating at scale, and what it ultimately does is it counts all those entities, puts them into a set of numbers, and then those numbers go into a vector database. So, yes, content depth is a great additional layer. It's good for human readers. It's good for Google search quality raters as you come through. But in terms of the algorithm, you can't really measure depth at scale that effectively. So, people get hung up on trying to write the most perfect detailed content in the world, and it's very easy to get stuck. There's only so many ways you can write, "I am a plumber in Fort Lauderdale."

**12:47** · So, I wouldn't over index that. Another good one here, fatten the thin hubs. So, services and SEO packages pricing.

**12:56** · Those I would call user experience pages. They're not looking We're not looking to rank them. They're literally there just to provide some short-form information to people who are already on the website. But this is saying it's thin content that's damaging the site.

**13:08** · That's very unlikely. If you've got an e-commerce site, and you've got especially on Shopify hundreds of empty category pages from every time you add a tag or product detail, then it makes sense to do a big no indexing, where only the pages you actually want to rank that have got detailed long-form quality content on there, then that makes sense. You don't want Google indexing your whole site, wasting its crawl budget, and finding there's nothing there on all these pages.

**13:36** · You want to keep your website small and dense.

**13:40** · But, in this case, my services page and my pricing page we're not really looking to rank those anyway, and their existence is not going to be wasting crawl budget. So, I wouldn't worry about no indexing them.

**13:51** · More specific substance on adult SEO for e- SEO for adult e-commerce.

**13:57** · Again, not really a bad thing, but it's not going to move the needle massively.

**14:00** · In fact, if anything, the biggest boost is going to come from recency because rewriting and refreshing your content does give it a temporary boost. And adding more information gains nothing wrong with it, it probably will help overall, but it's not going to make a massive difference difference. You see this a lot of the time with local contractors trying to write about every single part number, model number, just to try and make sure their content is deeper and more unique, and but it doesn't really add up.

**14:25** · Or location pages, city pages, talking about plumber in neighborhood, and they're going to great depth talking about all sorts of local facts and statistics about the local area, which don't really have anything to do with actually qualifying and verifying to Google that this is a good business. So, now I've asked Claude, again, being more experienced advanced, how about I give it really quite a specific advanced technique, which is entity and NLP coverage.

### Entity NLP Coverage Approach

**14:52** · Where basically Google gives you exactly what it wants, what I said about the right entities, counting them up, and putting them into a vector database. And what you want to do is look at the top 10 results for your keyword, work out all the commonalities, and make sure you match those. And actually on Claude code, we've got this working really well.

**15:10** · So, we can now fire out an article that works extremely well. We put it into an established tool that does that, like Surfer or PageOptimizer Pro, and it scores really highly.

**15:21** · So, we're basically mirroring the algorithms that go into those tools, and it all comes down to scraping the search results, looking at the top 10 competitors, and then matching that recipe. So, if you're a plumber in Fort Lauderdale, how many times do you use the word emergency? Now, interestingly, I would say Claude's actually leaning too much on the Ahrefs MCP here, because as I've said, really this comes down to scraping the actual search results. But again, maybe because I'm using the browser version of Claude rather than Claude code. So, I've tried prompting it further and said, "Can't you scrape SERPs to find exact entity coverage required?"

**15:51** · And it's taking my link building pricing page, which isn't obviously the best one to analyze. And we've got the entities coming up here, but again, it's a bit vague. It's not bad. We've got things like E-A-T, the helpful content update.

**16:04** · So again, nothing here is wrong, but it kind of feels like the kind of correlational tool that sort of Surfer Competitor might have gotten a a lifetime deal for $50 rather than the more premium version like Surfer or Page Optimizer Pro. And it took quite a bit of prompting to actually get here. So, not bad. I think from this exercise today, I'd probably go with maybe a six out of 10 from Claude. Certainly saves you from listening to a load of podcasts and reading a load of blogs yourself, but equally, I would say the quality of the information is not that much higher than the blogs and podcasts.

### Claude Rating and Takeaways

**16:34** · There's a certain amount of, dare I say, lived experience there, and detailed that's just not coming through. As with all AI, brilliant at lifting everyone up to an extent, but thankfully, I'm feeling slightly reassured here that actually, I do still have some value for this industry. But of course, it all comes down to the prompting.

### Claude Code Skills Pitch

**16:53** · Now, everything I've been building in Claude code, I've been taking all my SOPs, all my experience, dumping that all into Claude code, building these systems, and then constantly training and evaluating it. And that's very different from just one-shotting these prompts into standard Claude. So, if that's of interest to you, then click the link below to join my school community. Big congratulations to Roger.

**17:14** · First milestone after lots of testing, tweaking, and talking to various contractors, secured a 26K contract at 10% commission, all based around the one-page principles. So, thank you for the ideas, outlines, and assets.

### Toolkit Demo and Wrap Up

**17:26** · These automations are the next level of that, and taking all my courses and processes from before, and turning them into skill files. So, if I go to the classroom here, we've got a whole toolkit for Claude optimization, everything to actually make Claude code run best for you. Then we've got SEO agency in a box. And here's what I said earlier about entity and NLP coverage.

**17:46** · Pulls SEO requirements, NLP terms, headings, word count from your optimization tool, be it Surfer or Neuron Writer, whatever, or via Chrome MCP if there's no API. It then enriches that with data from Perplexity API. You can already see how specific this summary is, and this is just the summary, never mind what the actual skill file looks like once you download it down here. So, a whole load of Claude skills there, all entirely based on my own experience, SOPs, and insights, and turned into simple Claude skills you can use today.

**18:18** · And even without Claude, if you're using Hermes, if you're using Code that skill file can easily be adapted and translated. And you can get all that in the school community.