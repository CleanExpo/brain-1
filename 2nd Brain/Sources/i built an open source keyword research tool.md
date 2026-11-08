---
title: "i built an open source keyword research tool"
source: "https://www.youtube.com/watch?v=i7dggzKIA7o"
author:
  - "[[Agrici Daniel]]"
published: 2026-09-01
created: 2026-09-02
description: "I built Keyword Pro because I wanted one place to see what people search for, why they search, how difficult the keywords are, and where the useful opportunities are.Keyword Pro is a local, open-sou"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=i7dggzKIA7o)

I built Keyword Pro because I wanted one place to see what people search for, why they search, how difficult the keywords are, and where the useful opportunities are.  
  
Keyword Pro is a local, open-source keyword research console. Give it a seed keyword and it turns DataForSEO data into demand trends, search intent, keyword difficulty, CPC, competitors, audience and regional signals, opportunity maps, and a research table you can filter, save, and export.  
  
Get Keyword Pro on GitHub:  
https://github.com/AgriciDaniel/keywordpro  
  
Join the free AI Marketing Hub community:  
https://www.skool.com/ai-marketing-hub  
  
Join AI Marketing Hub Pro:  
https://www.skool.com/ai-marketing-hub-pro  
  
In this walkthrough, I show you how to:  
  
\- run a guided keyword report  
\- read search demand, intent, difficulty, CPC, and historical trends  
\- find easier keyword and content opportunities  
\- inspect competitors, autocomplete, People Also Ask, and related searches  
\- filter the full keyword table and open detailed keyword histories  
\- save reports locally and export the research as PDF, CSV, or JSON  
\- install and run the app locally with a coding agent, then use the exported research with Claude, Codex, Roo Code, or whatever agent you prefer  
\- connect your own DataForSEO credentials  
\- bring the exported research into your SEO and content workflow  
  
Important: Keyword Pro itself is free and open source. Live research uses your own DataForSEO account and is pay per use. The app displays an estimated cost before a guided run, and completed reports are saved locally so reopening them does not make another paid API call.  
  
There is no Keyword Pro signup, hosted account, or monthly billing layer. It is a local, single-user tool, and your DataForSEO credentials stay under your control.  
  
If you test it, tell me what breaks and what you want me to build next. Subscribe for more open-source SEO tools and practical AI marketing workflows.  
  
Chapters:  
  
00:00 meet Keyword Pro  
00:23 why I open sourced it  
00:50 run your first keyword report  
01:46 read search demand  
02:48 understand search intent  
03:19 find opportunities and easier keywords  
05:19 explore trends, history, and audience data  
06:47 inspect competitors and search discovery  
08:34 filter the full keyword table  
11:19 export and save your research  
11:48 get the GitHub repo and set it up locally  
13:07 connect DataForSEO  
13:45 use keyword data in a real SEO workflow  
14:59 join the community  
  
#keywordresearch #seotools #opensource

## Transcript

### meet Keyword Pro

**0:00** · Hey there, guys, and welcome.

**0:01** · Today I'm presenting you Keyword Pro, your ultimate keyword research application.

**0:06** · Keyword Pro is a standalone local keyword research console.

**0:10** · It combines a guided keyword report with an advanced endpoint explorer, saved research sessions, charts, and exports.

**0:16** · So this is an example of how the application itself looks, and just let me show you how it works.

**0:22** · And by the way, guys, I open-sourced it.

### why I open sourced it

**0:24** · Yes, I heard you.

**0:25** · And this is the open-source version of Research Pro, the keyword research part.

**0:30** · Yeah, you will find it down in the description.

**0:32** · But in the meantime, also, you can put me on the side here, and I will explain exactly how this whole application works, and how you can use it in your workflows, in your research, because a good keyword research is needed.

**0:44** · I hope you have used different keyword research applications, but at the same time, let me just show you how this one works.

### run your first keyword report

**0:50** · I'm going to put here, let's say, AI SEO.

**0:53** · Let's go for marketing, right?

**0:55** · Marketing.

**0:55** · Just a simple, classic, one-word keyword here.

**0:58** · Here, I can choose, by the way, between advanced or normal mode, and here I can choose the country.

**1:02** · In my case, it shows the United States, and in your case, maybe something else.

**1:07** · And the language is English.

**1:08** · Well, without that setup, without advanced mode, this overall keyword research costs around 50 cents.

**1:14** · Here, you can see also how the price is increasing, because here we're calling multiple endpoints, around 25 of them.

**1:21** · And if you want to go for full and raw mode, like maybe cheaper perhaps, you can go also for these modes, and you can select them manually yourself.

**1:28** · But here, I have put the default mode to avoid overlap, so for us to be able to squeeze everything we can about the keyword.

**1:35** · Now, how can we use that to our advantage?

**1:38** · Why is keyword research needed?

**1:40** · Now, let me show you why.

**1:42** · First things first, this.

**1:44** · Now, this is very important, right?

### read search demand

**1:46** · The search demand over time.

**1:49** · If you're running a business, and you're targeting something, maybe a product, let's say shower filter, and if the search demand over time is going down, then of course targeting that business is a no-go, right?

**1:59** · Why?

**2:00** · Because people will not search that.

**2:01** · But if the demand over time, let's say, you can see that the graph is increasing, let's say, for example, like here, boom.

**2:08** · Now, that's a good thing.

**2:09** · So, currently, we are AI marketing, that's why also we are targeting marketing.

**2:13** · But the marketing keyword here is just an example.

**2:15** · You can put two words, three words, even a long tail.

**2:17** · Here, it's going to tell you exactly what the overall is.

**2:20** · At the same time, here, I can just put even AI marketing.

**2:23** · But let me show you around exactly what data, what it shows, and how and when.

**2:28** · Maybe you can even use this whole thing to your advantage, because that's exactly where we are going.

**2:36** · So, once again, first things first, I mean, search demand over time.

**2:39** · If it's going down, then maybe try a different keyword, perhaps, or a different strategy.

**2:43** · Here, we have a good one, so we can just move on.

**2:46** · Now, marketing, right?

### understand search intent

**2:48** · The keyword.

**2:48** · The search intent for this specific one is informational and also commercial.

**2:52** · Now, if you have maybe a product, let's say, like shower filter.

**2:55** · Let me just refresh this.

**2:56** · Like shower filter.

**2:57** · For example, here, I have run a query.

**2:59** · You're going to see here that we have more transactional, let's say, search intent and why this is required.

**3:03** · So, your overall context and overall keyword to be, you know, properly categorized.

**3:09** · So even the system and the algorithm can find the relevant persona for you.

**3:14** · This can be used to your advantage, knowing the search intent.

**3:18** · And also here, you can see straight away, we have also the opportunity map.

### find opportunities and easier keywords

**3:23** · Now, here, we have a sweet spot.

**3:25** · So, it's auto-calculated.

**3:26** · So, review it first.

**3:28** · Basically, here we've got the top relevant keywords based on, let's say, in this case, marketing.

**3:33** · And it's plotted by search volume and keyword difficulty.

**3:36** · And here, you can see, I can just hover.

**3:38** · So, eBay chief marketing officer.

**3:40** · Okay, jobs about marketing.

**3:42** · Staples printing and marketing services.

**3:44** · Marketing AI jobs.

**3:45** · So, these are sweet spots that we can just easily target in our content, perhaps, or something else.

**3:49** · But at the same time, here, we have relevant data about any other keyword.

**3:53** · We have difficulty spread.

**3:54** · So, based on what exactly we want to target.

**3:56** · So, let's say, if you want to target something, maybe some content, perhaps.

**4:00** · Some blogs, articles, pages, pillar pages, product pages.

**4:03** · Even updating older ones.

**4:05** · Now, it's very good to go, maybe, for very easy, easy, and medium ones.

**4:09** · Because going for the hard and difficult ones, I mean, if you want to go for a war with the guys, if you don't have enough authority, then good luck with that.

**4:16** · For now, we're going to go just with easy SEO tactics.

**4:18** · We're going to grow the E-E-A-T of our business.

**4:20** · And what I recommend: Let's say, when you're doing this overall keyword and research, and then you're sharing it with your agent, perhaps, right?

**4:27** · Because you can just easily connect it with your agent.

**4:29** · Be it Claude, Codex, Roo Code, or whatever you're using.

**4:32** · And like that, you can just find full-on opportunities exactly where you should go.

**4:37** · Let me just open this in a new window.

**4:39** · Now, going back to the main keyword, which is marketing, right?

**4:42** · Because I'd like to explain overall what everything is.

**4:46** · So, we were at difficulty spread like that.

**4:48** · The system shows you, like, if it's easy to rank on this keyword.

**4:52** · So, if everything is red, of course, good luck.

**4:54** · I mean, better maybe try something else or try to compete.

**4:57** · Here, we have the highest volume based on this specific keyword, which is marketing: American Marketing Association.

**5:03** · Wow, look at this.

**5:04** · Keyword difficulty: 42.

**5:05** · Not very difficult.

**5:06** · At the same time, 1.2 million in search volume.

**5:09** · Now, that's something.

**5:11** · We have farmers marketing, eBay chief marketing, but it shows general keywords here.

**5:15** · Can we narrow it down?

**5:17** · Absolutely, yes, with a simple long tail.

### explore trends, history, and audience data

**5:19** · Easiest wins for this specific keyword, we have interest over time.

**5:23** · Once again, from Google Trends and also from DataForSEO Trends, just to confirm exactly how everything goes.

**5:29** · So far, that's a big win.

**5:31** · How the keyword got here.

**5:33** · So, here we can see the history.

**5:35** · Let's say in September 2021, it was around 110,000 searches and almost $6 CPC, which is cost per click, and competition 12.

**5:48** · And now this is $21, here's $7 cost per click.

**5:55** · And the searches, although they are lower, are at 90.5K.

**6:00** · Interesting.

**6:01** · Now, this is very interesting.

**6:02** · But you still can see here that the trend is growing.

**6:05** · Now, who is searching?

**6:06** · Wow, very good for identifying personas.

**6:08** · So, let's say maybe if you have a product store or a service or whatever, even any sort of business you have, local business, even international business, you have a specific age group for your business.

**6:21** · So, that being, let's say maybe you're selling, let's say, t-shirts, right?

**6:25** · What sort of t-shirts?

**6:27** · What's the age?

**6:28** · So, between maybe 25 to 40, for example, or 50, or all age groups.

**6:33** · So, that you can identify, like, which age groups are interested in this specific keyword more.

**6:39** · At the same time, by genders, I think you can understand it.

**6:41** · Also, where the demand is based on the country that you have selected.

**6:45** · So, just to know your regions.

### inspect competitors and search discovery

**6:47** · Also, who ranks today in marketing in general?

**6:50** · Just imagine it as a simple Google search query.

**6:53** · Of course, can we give it a long tail?

**6:55** · Absolutely, yes.

**6:56** · We're going to try that also in a bit.

**6:58** · Now, if you want to know your competitors, so maybe if you go for a deeper, as I mentioned, research, you can definitely review exactly their strategy and everything else they have, guys.

**7:10** · I mean, it's simple as that.

**7:11** · Your agent can easily handle this whole thing.

**7:14** · I mean, this is the good thing about it.

**7:17** · Now, we have autocomplete.

**7:18** · So, I hope you know what autocomplete is.

**7:24** · It's when you go to Google, for example.

**7:26** · And I'm writing marketing, right?

**7:28** · So, we have these autocompletes here.

**7:32** · And for us to avoid that hassle, you have straight it away here.

**7:35** · And like that, it knows exactly.

**7:37** · Also, we can understand the algorithm and also what is being pushed to people based on also the search.

**7:42** · That being search volume and the search demand.

**7:44** · So, that's how the algorithm.

**7:45** · Google is doing it.

**7:46** · And are many people using Google search?

**7:48** · Maybe.

**7:49** · Yes.

**7:49** · But still, we're targeting that one also.

**7:51** · I mean, also GEO, AI, AEO.

**7:54** · I mean, all of those things.

**7:56** · In general, it's SEO.

**7:58** · So, People Also Ask.

**7:59** · Easy.

**8:00** · Create content around that.

**8:01** · Maybe even some blogs.

**8:02** · Boom.

**8:03** · Easy rankings.

**8:04** · Combine it with easy search-volume keywords and with opportunity keywords.

**8:13** · you And can like that, just easily rank some pages and some blogs.

**8:15** · And make, of course, content relevant and professional and proper for people to read.

**8:19** · Not AI slop.

**8:21** · Related searches and also related to the current subject.

**8:24** · Now, this is the juicy part.

**8:26** · Till now, it was nice.

**8:27** · Just overall information.

**8:28** · Now, this is the fun part.

**8:30** · And this is where everything prevails.

**8:32** · Because, of course, first, we're going to have our main keyword with its volume.

### filter the full keyword table

**8:36** · And here, first, we can see the history.

**8:40** · Monthly, quarterly, and yearly search trend.

**8:44** · Difficulty and intent.

**8:45** · Now, these ones are the first.

**8:46** · Of course, we have much more here.

**8:49** · Let me just even try to maybe make it like this.

**8:54** · So, imagine, through here, we have so many of them.

**8:58** · Of course, we can have even more collapsible pages.

**9:00** · But we don't want, because this is too much for us.

**9:02** · I would say, of course, if you want to do a full-on investigation.

**9:04** · I mean, sure, please.

**9:06** · But here, what we want is basically this part, I will say.

**9:10** · Yeah, till here.

**9:11** · Till here.

**9:12** · And if you want to click on a keyword, we also can go into depth.

**9:14** · If you want to go full-on technical.

**9:16** · But if it's too much for you, it's totally fine.

**9:17** · You don't need to open this.

**9:19** · Now, what we want.

**9:21** · We can click here and maybe try.

**9:22** · We may want to identify trendy topics.

**9:26** · Something that is trending and is growing.

**9:27** · So, we can also rank for that.

**9:28** · We can press on yearly search trend.

**9:30** · Boom.

**9:30** · You can see that only this one.

**9:32** · Digital marketing platform for small businesses.

**9:34** · Now, will this application be useful for small businesses?

**9:37** · Absolutely yes.

**9:39** · Because like that, by using this keyword right now, even in specific blogs, perhaps.

**9:43** · Like that, we're going to have a lot of clicks.

**9:47** · Because look at that search volume.

**9:48** · Look at that history.

**9:49** · And the intent and the difficulty are just 13.

**9:51** · It means if I create right now a blog about the current keyword, I can just easily get a piece of this pie.

**10:00** · Maybe that being 1%, 2%, 3%, 4%, depending on my domain authority and other domains' authority.

**10:06** · Now, let's go for maybe also for difficulty for easy ones that we can just scale straight away, right away, maybe in the next week.

**10:12** · I can just press on difficulty.

**10:13** · These are super difficult ones.

**10:15** · But I can also go for easy-peasy ones.

**10:17** · I can combine these with the ones which are growing, for example, in demand.

**10:22** · And like that, I can just create authority in the space.

**10:25** · But of course, depending.

**10:27** · And that's why you, as a human reviewer, as an expert in the field, you're going to review each and every one.

**10:32** · And just pick the ones that you like.

**10:34** · And based on the ones that you like, all the information is there.

**10:37** · And your AI agent can just take care of your content, of your SEO practices, updating your pages, so people can really find your business.

**10:50** · Now, going also for intent.

**10:51** · Of course, that depends.

**10:53** · Again, the shower filter example.

**10:56** · What do you want?

**10:57** · Are you here to sell something to people?

**10:59** · Are you here to share knowledge?

**11:00** · Let's have, for example, even intent of the current video.

**11:03** · So, very good also for AIs to identify specific content.

**11:08** · Also, cost per click.

**11:09** · Very good for ads.

**11:10** · So, I think for anyone that wants to go for full ads, I mean, this is going to be super useful for you.

**11:16** · Disregard that.

### export and save your research

**11:19** · And guys, all of these can be downloaded as a CSV.

**11:23** · I mean, the keyword research itself can be.

**11:25** · So, you can just have it for reference, maybe in your vault or somewhere else.

**11:29** · I'm really sorry if I blinded you.

**11:30** · But, you can do that also if you want to share it with an agent, perhaps, or with your team.

**11:36** · Also, you can download this whole report as a PDF.

**11:39** · So, you can just press here.

**11:40** · Download as a PDF.

**11:41** · And again, if you want to have it for reference in the future.

**11:43** · It'll also be saved in your local session, in your chats.

**11:47** · And guys, once again, I want to mention, this application is open source.

### get the GitHub repo and set it up locally

**11:51** · It is there.

**11:52** · For you, you'll find it down in the description.

**11:55** · But before I'm going to close it, let me just show you how you can set it up.

**11:58** · So, you're going to have the GitHub repo.

**12:01** · So, basically, it's the GitHub repo.

**12:03** · And we're just going to copy the link.

**12:05** · You will need to open a Claude session.

**12:08** · Or Codex, or whatever agent you're using.

**12:11** · I'm just going to put it here nicely.

**12:14** · Here, I'm going to summon, let's say, Codex.

**12:16** · I'm going to put permissions.

**12:18** · Full access, just for now, for this scope.

**12:20** · And right now, I'm going to put, hey, let's install this application and open a local dev server.

**12:29** · Just an easy voice to text.

**12:30** · I'm going to put here the link of this GitHub.

**12:32** · And you just press Enter.

**12:34** · But because I have already installed and I have opened, then it will just open for you a local session on your computer.

**12:40** · Let me just close this.

**12:42** · It will open for you a local session like this.

**12:45** · So, as soon as you have done that, I mean, it will install.

**12:48** · Just leave the local session open with your agent.

**12:52** · And you can even work on top of this application.

**12:54** · I think many of you are just going to port it into your own application, into your own SaaS, perhaps.

**12:58** · You can even build a SaaS out of this.

**13:01** · You can join our community if you want, our Pro community, if you make good money with this thing, you know.

### connect DataForSEO

**13:07** · Connections, very important.

**13:08** · So, when you install this application, when your agent is installing the app, you will just need to go to Connections, basically here.

**13:14** · And here, you will need your DataForSEO API login.

**13:18** · Because I made it for now.

**13:20** · Because why is it the cheapest so far?

**13:22** · I mean, there's so many apps there.

**13:24** · And so far, I got this one.

**13:26** · So, the guys are doing a very good job.

**13:28** · I mean, all endpoints are okay.

**13:30** · They're relevant.

**13:30** · They're working.

**13:31** · So, we're just getting the full-on data.

**13:33** · We are a pay-per-use model.

**13:35** · And you just connect your API login and password here.

**13:39** · Press on save.

**13:40** · And afterwards, you can go and run your keyword research.

### use keyword data in a real SEO workflow

**13:45** · So, you can just check, okay, this is trending.

**13:48** · Good.

**13:48** · You want to go for something else?

**13:49** · Let's say what is not trending.

**13:50** · So, I'll tell you a good example.

**13:52** · So, why we are AI marketing?

**13:54** · Because we have the AI Marketing Hub community.

**13:56** · But why we are not AI SEO?

**13:59** · I'll tell you an example.

**14:00** · So, this is a good example for this.

**14:01** · So, let's say AI SEO.

**14:03** · I opened one session.

**14:04** · Here, we have search demand over time.

**14:07** · But here, I can see the total search volume for this keyword, which is 446.

**14:11** · But we are AI marketing.

**14:12** · And that's why here, we have a total search of 2.5 million.

**14:16** · So, that's a good, you know, 5x.

**14:20** · I would increase by targeting only this keyword.

**14:22** · Because I could have even named the community AI SEO if I really wanted to.

**14:25** · But that's going to have five less, for example, people inside it.

**14:29** · That's why I went for a broader subject.

**14:32** · And, yeah, this is just one example.

**14:34** · Of how you can use these tools and how you can read them.

**14:36** · You can just try to understand this whole graph.

**14:38** · You can just talk it with your agent.

**14:41** · Like, where you can use it.

**14:42** · How you can use it.

**14:43** · You can combine it with Claude SEO.

**14:47** · Really.

**14:47** · You can just download the report and combine it even with your agent, with this skill on.

**14:53** · And then you can just cook and get those rankings.

**14:56** · Easy peasy, everyone.

### join the community

**14:59** · So, join our community.

**15:01** · You're going to find the links down in the description.

**15:03** · It's there.

**15:03** · Free and open-source Keyword Pro for you guys.

**15:07** · Thank you so much for watching.

**15:08** · My name is Daniel.

**15:09** · And have a great day ahead.

**15:10** · Ciao, ciao.