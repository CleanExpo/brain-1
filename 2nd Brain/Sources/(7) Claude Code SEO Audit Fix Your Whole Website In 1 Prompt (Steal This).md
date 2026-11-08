---
title: "(7) Claude Code SEO Audit: Fix Your Whole Website In 1 Prompt (Steal This)"
source: "https://www.youtube.com/watch?v=M2KJ5-sFbbg"
author:
  - "[[Jono Catliff]]"
published:
created: 2026-09-02
description: "Enjoy the videos and music you love, upload original content, and share it all with friends, family, and the world on YouTube."
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=M2KJ5-sFbbg)

## Transcript

### My SEO Score Was 61/100 (Here's How I Fixed It)

**0:00** · What we're looking at here is an SEO audit of my marketing agency and I'm not really happy with this, but I got 61 out of 100, okay? Now, I used Claude, specifically one prompt, and I got this up to 97 out of 100. And I did that by using Claude to, first of all, identify every single problem with the website and let me tell you, it identified a tremendous amount of issues. And then, after identifying those issues, it went ahead and fixed it. Now, today we're going to be doing the same thing for your website.

### What You Get For Free In This Video

**0:28** · This is going to be completely for free and I'm going to give you the blueprint on how you can do exactly that. But, I do want to preface that this might just be the biggest and quickest win you will ever have with SEO because this is literally going to go through your entire website in one prompt and fix pretty much everything for you. I don't even want to imagine how many hours it would take myself or you to go through this whole process and do it manually, but I can tell you right now, it's so much work we probably wouldn't do it and if we did, it would be horrible.

**1:00** · Every second would be awful, okay? So, we are going to be doing all of that in this video. For those of you who do not know me, my name is Jono and I've created two seven-figure businesses, one of which I've sold. And the one I sold, I was able to generate 50,000 clicks every single month using SEO, which generated around half a million dollars over that in revenue since the time I actually started tracking this kind of stuff. And today, we are going to be focusing on building out this audit that tells us exactly what's wrong with our website and then fix it as quickly as possible.

### How I Got 50,000 Clicks/Mo and $500K From SEO

**1:33** · Now, we're going over five things specifically and if you're unfamiliar with these five things, no problem whatsoever because we're going to be covering it later in this video at a deeper level. The first thing is on-page SEO. This is essentially, does Google understand who you are and what you do?

### The 5 SEO Problems This Audit Fixes

**1:47** · Then, we have technical SEO, which is like, how fast is your page load and can Google actually view your page? Then, we have AI overviews, which is essentially being featured in this section when somebody makes a search on Google. Then we have doorway pages, which is essentially duplicate content. And then we're going to be going over an optional step, which is your Google Business Profile. This is technically SEO, and it's the cheapest and fastest and easiest way to acquire leads, okay?

**2:13** · A lot of business owners will either not create this, or if they do create it, they will quickly go through the process and then forget about it for 10 years.

**2:23** · We're going to optimize this so that you can start reaping the benefits. Okay, so there is going to be two deliverables that I'm going to hand you at the end of the video. The first one is going to be a beautiful report that you can take and see all of the issues with your existing website. And then the second deliverable is going to be fixing every single one of those issues, okay? Now, the caveat here is, and it's a pretty big caveat, is that CloudCode technically can only fix the things that it has access to fix. And if it doesn't have access to a website, it can't fix it, right? So, not all websites are created equal.

### Which Website Builders Claude Code Can Actually Fix

**2:55** · Some connect into CloudCode, and some don't.

**2:59** · So, if you have a custom-coded website, you're going to be able to do this no problem. Same with WordPress. And for Shopify, Webflow, and Duda, my assumption is you're going to be able to do this as well. I don't use these web builders, but Claude said that it should be pretty much good to go. It has an integration that allows you to handle most of this stuff. Now, on the flip side, if you're using Squarespace or Weebly or Unbounce or GoDaddy or Wix or GoHighLevel or Framer, your options might be more limited. You might have to fully do everything yourself once you get the report, or you might only be able to automate a portion of the work.

**3:30** · I just want to be up front with that as well. So, if you get the report, you can either implement the solutions yourself and have Claude walk you through the process, or you can hand it over to a team member or freelance to get the results for you. So, the first thing we're going to do in order to run this report is get data from four different locations, okay? We're going to get data from our website, that's mandatory. Then we're going to create a free trial on Semrush and we are going to generate an entire report of our website.

### The 4 Data Sources You Need Before You Start

**3:57** · We're going to generate the before where we can see our site health is not perfect or AI search health is not perfect and we have a bunch of errors and warnings and then we're going to automatically fix all of this kind of stuff. So it's pretty much 100% across the board. Then we're going to be connecting in our Google Search Console. We're going to get to that in a second and then our Google Business Profile as well. But before we can do any of that kind of stuff, we actually need to get Cloud Code set up and if you haven't done so already or if you've never used Cloud Code, let me give you a 15-second crash course on how this works.

### Claude Code Setup In VS Code (Beginner Crash Course)

**4:28** · We need to download a free tool called VS Code which is a coding editor which makes it sound very scary but is actually super simple and you don't need to have any technical background at all. I'm going to walk through this click by click so you can follow along and get the exact same results as me. The first thing you need to do is download this for your computer and then once inside, it's going to ask you a bunch of onboarding questions and once you go through that, you can see on the left-hand side these four squares here. We're going to click on this. This is the extensions tab.

**4:57** · Cloud Code is an extension that lives inside of VS Code so we need to go ahead and download it. We can search it up, click on the first result, install it and then open it up right over here.

**5:08** · Now, this is a paid subscription so you will have to go ahead and subscribe to it if you haven't done so already, okay?

**5:15** · The next thing we have to do is hit this paper icon over here. The deal is with Cloud Code in VS Code, every single time you build anything, it has to be contained in a project kind of like Google Drive, right? You have a folder and it has all the project requirements in it, okay? In order to do this, we're going to open a folder. I like to go into documents here and keep everything nice and organized so I have all of my Cloud Code projects in a folder called Cloud Code. Inside of this, we're going to create a new folder here and this is going to to called actually screw it.

**5:46** · I'm just going to name something completely new here. Like that. This is going to be an empty folder, okay? And we're pretty much good to go here. We can close this chat. This is the VS Code version of Cloud Code, and it's absolutely horrific, and I would never recommend using it unless you absolutely have to. We're going to open up the Cloud Code chat over here by clicking the widget.

### Cloning The Free SEO Audit Repo From GitHub

**6:08** · Okay, we're pretty much there. Now, what we need to do is head over to the link in the description of this video. It'll take you to my free school community, and in my free school community, there's going to be a link to the GitHub repo.

**6:20** · This is going to be exactly what we're using to run this whole audit.

**6:24** · Essentially, all this is is I've already built the project. You're just going to copy and paste it into Cloud Code. That is it. So, it's going to send you over to a link like this. You're going to hit the green button, copy this, okay, link right over here. And inside of Cloud Code, just hit get clone and paste the link. What this is going to do is it's going to copy this whole project that I've created. Took me a very, very, very long time to build this out. And then it's going to add this into your folder right over here under SEO audit, okay?

### The One Prompt That Runs The Entire Audit

**6:54** · Now, we have to write one prompt in order to generate this whole uh audit of our website, and it's also going to go ahead and fix it with that one prompt as well. Now, I also included this prompt in here for you to go ahead and copy and paste, okay? So, we're going to paste this in here, and there are four things that we need, and these four things correspond to this slide right over here. The first one is the website.

**7:16** · We need to go ahead and choose our website here, and I'm going to use my uh marketing agency where I generate leads from YouTube, okay? And then we're going to go ahead and grab these other things.

### Running Your First Semrush Site Audit (Free Trial)

**7:30** · The first thing we're going to start with is Semrush. Now, in order to get started, you can head over to their site and start with a free trial. There is you get a 70-free trial on their website. The link down below in the description will give you access for 14 days for free. So, if you want to double the time, I recommend going through that. And once inside, we're going to head over to home. We're going to create a folder, and we're going to give it a nice beautiful name, uh and enter in our website, of course.

**7:57** · And we're going to click into that folder we just created, okay? It's going to direct us over to SEO dashboard. Now, we're going to hit site audit. And from here, we're going to create an SEO project one more time. Just go ahead and enter in the name and start the audit, okay? That is all we need to do. This is going to, first of all, audit our website and give us an overall health score, AI search score, and show us any errors, warnings, or issues with our site.

**8:25** · This is what Claude's going to use to fix pretty much everything, okay? In order to connect Semrush into Claude Code, what we need to do is head over to Claude.ai, okay? And head over to settings. So, I think my face is Canadian and they blocking that, but there's settings right down here. And once you head over to settings, we'll go to connectors here and add a new one, and this is Semrush, okay? Once this is good, we're all set, and Claude can grab that report from Semrush.

### Connecting Semrush To Claude Code (MCP Connector)

**8:52** · Just one small tweak here is that we may want to copy this prompt and actually enter it into a new conversation, cuz anytime we add a new MCP connector, it only works on new conversations moving forward. Once we've opened this up, we are good to go. The next thing is we need to grab a report from Google Search Console. Again, this one is optional, and I say it's optional just because really, if you don't have a Google Search Console account already, then there's no point in using this because you need to populate it with data, and that takes time.

### Exporting Your Google Search Console Data

**9:22** · But essentially, the Google Cloud Console is a free Google tool in order to help you essentially track your SEO progress, your impressions, your views, all that kind of stuff, and improve your performance, okay? Once inside, you can head over and export your entire account in a CSV file. It's going to download as a zip. We can go ahead, open that zip up, and then just paste it into our Cloud Code instance. And all we're saying is we went ahead and we've added in the report here.

**9:49** · Please go ahead and read all the data and fix everything that you see that's wrong with our Search Console. And then lastly, what we're going to do is audit our Google Business Profile so that we can improve this immediately and start seeing better results really, really quickly. Again, this is optional and this is for local service businesses. If you're not a local service business, you can go ahead and skip over this. We're doing this manually. The reason why is because you can't really integrate it in via API unless you want to go through a 14-day manual review process and the juice is just not worth the squeeze.

### Adding Your Google Business Profile To The Prompt

**10:19** · All we're going to do is copy three parts of this, okay? Part number one is the business information. We're going to paste it down below, okay? Everything here by clicking the edit profile section. Then we're going to do the same thing for edit products. We're going to copy everything here and then paste it in.

**10:37** · And then lastly, we're going to do the same thing for edit services here and we're going to copy in all of the services that we have and paste in here, fire off the audit, and I'm going to return back when this is done. So, Cloud Code has gone ahead and generated the entire audit and fixed everything for us. Now, I want to say in advance this could take a long time and the time it takes is proportional to the size of your website. So, if you have 1,000 pages, this is going to take a very long time.

### Running The Audit (And Why You Re-Run It 2-3 Times)

**11:04** · However, with that being said, the longer it takes, the more you should appreciate the fact that you don't have to do it manually because it would be a freaking nightmare if you'd had to do with this whole audit manually. It would be so much work that you either wouldn't pay somebody to do it cuz it'd be too expensive or you just flat out would not do yourself. But, all of this is going to help you stand out through SEO and hopefully acquire more sales and customers. Okay, so for the remainder of this video, what we're going to do is kind of walk through how this works.

**11:32** · Just one final point here is that the first time you run it, it may not be perfect, okay? And if it's not perfect the first time, all you have to do is come back and ask it to rerun the same thing again and again and again. And it'll slowly get better every single time you run it. And here's the reason why. If I asked you, "Hey, can you do 500 things and do it all perfectly?"

**11:55** · Chances are most people wouldn't be able to do that.

**11:57** · You might get to like 400, okay? And then the next time, 450, and then 480.

**12:02** · And what makes this especially difficult is sometimes when you update one thing properly, it breaks another thing. So, Cloud has to go back and forth and fix it. If we take a look at the Semrush audit over here, we were able to get it from decent to perfect across the board, okay? Which is great, great progress.

**12:21** · So, anytime you're running this, just make sure to be patient with it and ask it to go again and again. And one of my favorite things to say down here is do not stop until you've checked your progress and you've made sure it's pretty much perfect. Okay, we're going to talk about SEO really quickly here.

### On-Page SEO Explained: Titles, Meta, Internal Links, FAQs

**12:37** · So, our on-page SEO. So, there's 80 different things that this report is checking when it comes to on-page SEO, and it's doing that across, mind you, your entire website as well, okay? I'm not going to go through the whole thing because this would turn into like a boring dry lecture, which would take like 2 weeks. But essentially, what's happening is we're telling Google about our business so it can understand us more easily. So, if I type in here Toronto uh plumber, okay?

**13:06** · Essentially, we have links like this. We have the title and we have the description, okay? We need to make sure that that's actually there. And that's one of the first things we're doing is adding a title tag and a meta description and making sure it's the right character length and so on and so forth. That's two out of 80. And then we have additional things like for example, internal linking and preparing the images properly and making sure that we have an FAQ block that's written properly and so on and so forth.

**13:37** · Okay, so that's really on-page SEO. Just know that Claude can pretty much do everything out of the box right away and that's exactly what just happened. Next thing is technical SEO. This is more or less how long does it take for your page to load and is Google able to even reach your page in the first place. Okay, do you have any technical issues with it? Now, what we're using here is something called Google Lighthouse. This is a Google product for free that will measure your website across four different metrics here.

### Technical SEO + Google Lighthouse Scores

**14:07** · Performance, accessibility, best practices and SEO. And what we're going to do is have Claude, very similarly to on-page SEO, go through this as many times as required until it gets it to a near perfect score and that's technical SEO out of the way, okay? And it's going to do that again across every single one of your pages. Okay, next thing is AI overviews and that is getting in this overview section here which is really important because if you get into this overview section here, you're going to get way more clicks.

### How To Get Featured In Google's AI Overview

**14:38** · Like for example, Safari Plumbing over here because they're being featured by Google is probably getting a tremendous amount of clicks here by people doing exactly this. They open up the page and then probably the next step is they see two happy people smiling. They think that's definitely not a stock image. I trust this company a lot. I'm going to go ahead and pay them money. Essentially more or less is usually like what this is going to lead to.

**15:00** · I'm being obviously a bit facetious when I say that but more or less having your website appear in these AI overviews is ultimately going to lead to more traffic which is ultimately going to lead to more paying customers. And how we do this is by structuring our page in the right way to actually appear there, okay? And there's multiple ways we can do this. I'm just going to go over a handful. There's pages There's sections of a blog post or a website where Google will lift the text off of your website and have it display in this AI overview section.

**15:30** · The sections include the first 40 to 100 character words on your website, underneath any of the H2 headers, okay, or the header sections. Then, if you have structured data like tables, it's easy to have that data lifted onto the AI overview section. And then lastly, having an FAQ block at the bottom. These are some of the best places that Google will take your info and then place it in that AI overview section. Next thing is doorway pages, okay?

### Doorway Pages: Why Duplicate City Pages Kill Rankings

**15:59** · Let's say you're a service business and you're a plumber and you have three pages: plumbing in Los Angeles, plumbing in San Francisco, and plumbing in San Diego. And all the pages are the exact same. The only difference is is the name. Go- Google's going to crawl your page. They're going to look at that and be like, "Hmm, something seems a bit fishy and off here." I think it's because literally freaking identical, okay, except for the name of the city. Now, imagine it's not three pages, but it's a thousand pages like that.

**16:29** · They're not going to like you very much because it's going to appear like spam because all the pages are essentially the same. And so, if Google thinks it's spam, well, you're not going to really get good results through SEO.

**16:41** · And so, how you fix that is by making sure the content in the pages are unique enough that Google doesn't think they're spam. And so, this report is going to automatically pull out all doorway pages that you may or may not have and it's going to give you the list of them so that you can change that, okay? Next thing on this report is your Google Business Profile and again, this is for local service businesses.

### Rewriting Your Google Business Profile In 5 Minutes

**17:03** · But essentially, we are going to generate a report that you can automatically use to be able to copy and paste into your Google Business Profile. So, this audit is going to generate all this text. All you have to do is just copy the section and then head into your profile and then paste that section into the corresponding field and then you're done. Should take about 5 minutes. It will regenerate this entire Google business profile automatically for you.

**17:32** · Now, the other really cool thing is that Claude's going to detect other errors with your website in large part thanks to SEMrush and the errors that it discovers down here. But things like for example, do you have issues with Google actually crawling your page?

### Crawling, Indexing and Sitemap Fixes

**17:46** · If Google can't find your page, it can't index it on Google and if it can't index it on Google, well, you can't generate leads and ultimately money, which is the most important part of why you're doing SEO in the first place. It's going to help you with for example, uploading your site map or making sure you're indexed or making sure for example, I don't know, it's just it's just going to go through a lot of different things that we didn't even cover and fix all of them. And if you're interested in nerding out on this, you can read the report. Otherwise, just know that it's fixing a lot of things for you that you probably didn't even think about.

**18:16** · If there's anything manual that needs to be addressed, it's going to give you a list over here for you to go ahead and implement or pass off to somebody else.

**18:26** · And then it's going to tell you what was not ranked at all like for example, backlinks or competitor research and so on and so forth. Now, a really cool thing is is that we ran this audit so far and we did it for ourselves. But let's say you sell SEO services, you can go ahead and generate an audit like this for your clients with the idea of turning them into paying customers.

### How To Sell This Audit To SEO Clients

**18:47** · Essentially, you can tell them how much their SEO sucked. You can tell them how much money they're leaving on the table by having bad SEO. You can even compare their progress towards their competitors. You can give them a graph on how well their search performance has been over the last 12 months compared to their competitors and so on and so forth. This as well as another 16 modules on this kind of stuff are going to be in my paid community.

**19:12** · So, if you found a lot of value in this free audit here, just know that this is literally one out of 16 things that I go over in my paid community. You can get started on a 70 7-day free trial and go through a tremendous amount of this content in that time period. In the meantime, guys, thank you very much for watching. The blueprints are going to be down below for free for you to grab, and I'll catch you in the next video. Have a lovely day, and I'll see you soon.