---
title: "How I’d Start a 1-Person Local SEO Business With Claude AI in 30 Days"
source: "https://www.youtube.com/watch?v=OgPrkwqPsko&t=4s"
author:
  - "[[Nico | AI Ranking]]"
published: 2026-06-20
created: 2026-08-03
description: "Get All Assets From The Video 👉🏼 https://clicktrack.nico-510.workers.dev/30-daysRank #1 In AI Search  👉🏼 https://clicktrack.nico-510.workers.dev/30daysVideos & Platforms Mentioned:DataForSEO:"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=OgPrkwqPsko)

Get All Assets From The Video 👉🏼 https://clicktrack.nico-510.workers.dev/30-days  
  
Rank #1 In AI Search 👉🏼 https://clicktrack.nico-510.workers.dev/30days  
  
Videos & Platforms Mentioned:  
DataForSEO: https://app.dataforseo.com/?aff=182182  
Zernio: https://zernio.link/nicolas-gorrono  
How to Build A Local SEO Website https://www.youtube.com/watch?v=2Rj69MhAyds&t=2333s  
Writing Content that ranks with ai https://www.youtube.com/watch?v=yPnOFURJM-A  
  
Local businesses pay $1,000–$2,000/month to rank on Google, and almost nobody does it right. In this video I show you how to run a complete, one-person local SEO agency where Claude does the actual work, end to end with nothing left out.  
  
You'll learn how to wire up your data (Google Search Console, Analytics, DataForSEO, Zernio), onboard clients, audit and fix their SEO, automate reviews and Google Business posts, send weekly reports, and charge a monthly retainer. I also cover how to niche down, price it, and land your first clients.  
  
Time Stamps  
0:00 INTRO  
0:56 PART 0 - Claude Set up  
1:27 PART 1 - Connecting Google Cloud Console  
5:04 PART 2 - Set up Data For SEO  
7:17 PART 3 - ZERNIO CONNECTION  
9:32 PART 4 - Onboarding  
9:36 CTA 1 - LOCAL SEO  
13:20 PART 5 - Fathom install  
16:46 PART 6 - Onboarding Instructions  
19:45 PART 7 - Audit and Diagnosis  
25:09 Part 8 - Fixing Errors from the Audit  
25:13 CTA 2 - AI SEARCH LOCA  
29:18 PART 9 - Automations  
36:28 PART 10 - GMB Social Media Acc  
39:44 PART 11 - Repurposing IG photos to GMB  
42:54 PART 12 - Reporting  
43:31 CTA - IN VID  
46:13 PART 13 - Offers  
48:05 PART 14: Niche down  
49:48 PART 15 - How to get clients  
  
#seo #howtodoseo #aiseo #seowithclaudecode

## Transcript

### INTRO

**0:00** · Right now, millions of local businesses are desperately trying to rank \[music\] number one locally on Google. And they will happily pay someone one to $2,000 every single month to make that happen.

**0:10** · The crazy part is that almost nobody is doing this correctly. Everybody assumes you need to be an SEO \[music\] expert or run an entire agency to do this, but you don't. Claude does the actual work, so one person can deliver what agencies charge \[music\] thousands of dollars for. So, in this video, I'm going to show you how to start a one-person local SEO business with Claude end to end with nothing left out. How to set it up all correctly, how to get clients, how to onboard them, how to audit and fix their SEO, automate the repetitive stuff, and of course, charge a monthly retainer for all this work.

**0:41** · By the end, you'll have a complete business \[music\] you can run entirely on your own. So, let's get to it. This whole video is going to be made of different phases. We'll get started with the first one, which is actually phase zero, the work we need to do before we actually do any work. And that is wiring the data sources into Claude code. Without getting this right, nothing else works, so let's get to it. There are three main data sets that you need to have with Claude code in order to make this happen.

### PART 0 - Claude Set up

**1:09** · One is the Google Cloud Console, then is Data for SEO, and then Zone Hero, which you probably haven't heard of before.

**1:16** · Now, connecting Google Cloud Console allows us to have for free Claude code connected to Search Console and Google Analytics. These are the most important data sets, apart from Data for SEO, that we'll be needing. So, let's start with the first one, connecting Google Cloud Console. This might look a little bit difficult, but trust me, it isn't, particularly if you just follow this exactly as I'm doing it at the moment.

### PART 1 - Connecting Google Cloud Console

**1:36** · What I would recommend that you do is wherever you're doing your client work with Claude code, you start a folder, and you can either start a new terminal at the folder here.

**1:46** · I like prefer using uh C marks, but for this tutorial, I'm going to just use the dirty terminal here, which I actually don't mind. I'm going to open up Claude code here and get it started right away.

**1:57** · Perfect. You need to have an account with your Google Cloud. You do need to be the admin for your Google Cloud console account. With that, you can see that I've created a project. If you haven't created a project, I recommend you do so. You can click the create a new project button. In this project is where we're going to select all the right API keys, which we're going to give Claude code access to. So, with your project created, you're going to go to the quick access here and go to APIs and services. And there's two main APIs which we need to enable.

**2:31** · You want to go to enable API services up here, and then we want to look for Google Search Console. And here, you we want to select the Google Search Console API. You'll see mine will be already enabled. All you got to do here is yours will say enable and enable it instead of manage. With that enabled, you want to go back to the product details.

**2:51** · And you need to search for the next data set, which is Google Analytics. And now we want all these three: Google Analytics Admin API, Google Analytics Data API, and the Google Analytics API.

**3:03** · You need to click on all of them and enable them. Again, you see that I've already got enabled them here right away. Same thing with Google Analytics Data API. This one is enabled. You can see that here. I've got the the little click and Google Analytics Data API.

**3:16** · Perfect. So, they're all enabled. So, now what I'm doing is to this Google Cloud console project which I've named Hermes SEO. This might be a little gateway to a video that I'm preparing in the future. I can now give all of that access to the API to the selected APIs to Claude code. So, with that selected, I can go back to the API services, and I need to make the credentials. With the credentials, we want to create a credential create a credential, and we want to go to OAuth client ID.

**3:40** · We want to configure consent screen, get started, and the app name you want to name it something that you will recognize. So, I'm going to go Lord abode Google data. Support email, you choose whichever one you want. This is going to be all internal data. We're not submitting this to anyone else outside the organization. I'm going to put an email here.

**4:05** · Uh finish and continue. I'm going to create. Okay, now we're nearly done. We got to create the off client. This is the final section. The application type is going to be a desktop application because essentially Claude code is accessing all this from the desktop.

**4:21** · Uh the desktop client name, I'm going to leave it as it is. And this is going to give me this really important thing. So, this is the JSON file that we're going to give to Claude code to be able to access the API data from Google Search Console and Google Analytics. So, we're going to download that JSON file. Make sure you store it somewhere. Back in your Claude code, you want to drop that entire JSON file in there. And all you need to do is tell it something like, "With that JSON file, you should have all of the authentication you need to access both my Google Search Console and my Google Analytics.

**4:51** · Can you please test it?" And hopefully, you should have a success message saying, "Yep, Google Search Console connected and Google Analytics connected. You are good to go." So, now we've got one data set connected. We need to go on to the next one. And in our beautiful diagram, the second one here is Data for SEO. You just need an API key.

### PART 2 - Set up Data For SEO

**5:08** · The reason why we need the Data for SEO API is because we need some way to give Claude code data like keyword research, backlinking data, keyword difficulty, estimated monthly search volume, and a bunch of different things so Claude can make the right decisions. Because no matter how smart these models are, they need more context. And in this instance, context I mean high-quality data. If you prefer Ahrefs or SEMrush, you can connect those, but I don't like how expensive those applications are, and they're not really even getting that better.

**5:39** · Whereas Data for SEO allows you to do a pay-as-you-go model. It's extremely cheap. So, if you don't use it, you don't pay for it. I've been using it for quite a while. You want to make a free account with the link that I'm going to give you for DataForSEO below.

**5:53** · Everything is in the video description.

**5:54** · You're going to get a dollar free credit when you sign up. You want to log in and you need two certain assets here. We are looking for you to go to the API access and we need the login information and the API password. I'm going to blur both of these things just from a security perspective, but you need to save those two things somewhere that you can access it and we're going to give those to Claude Code. So, with the email and the API password somewhere, you want to give Claude Code this simple prompt. Um, I'll leave it in the links below as well.

**6:24** · I've done detailed videos on how to connect Claude Code with DataForSEO, but essentially you want to say, "Hey, here are the instructions to connect DataForSEO with Claude Code." And I've just given you a link to the official instructions from DataForSEO \[snorts\] and said, "Here are the credentials."

**6:37** · You can copy and paste that into Claude Code just like this. Hit enter and you should be set to go. You do want to run for example, so you can say things like "Using the DataForSEO MCP, can you tell me what are all the ranking keywords for the website that you had a look at for Google Analytics for?" So, now I'm seeing if I can also link the data, but I just want to test essentially if the DataForSEO connection is working. And with a quick test, we see that great, I have the rank keywords for the website for which exact page as well.

**7:10** · So, it seems to be working. Fantastic. When nearly there with all the connections, we just have one more to go. The last connection to make this whole thing work is with Zonio. This is an incredible just API kind of collector where you just have to authenticate yourself once essentially and you can access practically every single social media profile as well as Google Business Profiles. You can actually run an entire social media agency from this.

### PART 3 - ZERNIO CONNECTION

**7:33** · Now, I've tested a bunch of these types of platforms and Zonio by far are the cheapest and the easiest to integrate with Claude code. So, let's go and get a free account with that. Using the link below, make sure that you create an account. I'm going to continue with Google and go directly to the account that I've got. So, when you first log in, you won't have any of these, but you see that I've connected the my Facebook, my LinkedIn, TikTok, YouTube, and a bunch of different things. I've got a lot of different connections.

**8:01** · I can go and make a new connection and you can see they've got Instagram, Twitter, Threads, Blue Sky, Pinterest, Telegram, Meta Ads, LinkedIn Ads. You can actually run your ads directly from this. They give you the first three connections completely for free, which I think is very generous. And then for extra any extra additional connection, it's just $6. Correction, two free connections and then uh, $6 for for every connection.

**8:27** · With the account authenticated, which is really easy to do, so let's for example connect your client's Google My Business account. I'm going to walk you through the onboarding session and the instructions that you need to give them so they give you access to all this stuff, but just nice and quickly, let's pretend you already have access to that. I'm going to create a new connection. I'm going to go to Google My Business and I'm going to authenticate it right away. You need to select the Google account that has access to that Google Business profile.

**8:57** · In this case, it's this email here. I'm going to continue. Uh, I'm going to allow it to see, create, and delete Google Business listings. And here it'll give you an understanding of which one you want to pick. I'm going to pick this one here, which will be the tutorial example one. Fantastic. And you go through the same connection example if you want to connect to anything else.

**9:16** · What I would recommend is you also connect to the client's Instagram because that connection to Instagram is really going to help us in a few chapters further down in this video.

**9:24** · Congratulations, you've done phase zero, which is all the connections that you need to make this happen to Claude code.

**9:31** · Now, let's move into phase one. The next section here is all about onboarding. Hi guys, just a quick one here. If you want to learn how to rank your website number one in the local map packs and organically like Will here, one of our community has already done, the AR ranking school community is for you where we'll teach you and we'll support you to do this so you can rank number one in the AI search engines. Link below, back to it. How do we make sure we collect the right and all the right information from the client so that we don't fumble this and make the process not as efficient as it could be.

### PART 4 - Onboarding

### CTA 1 - LOCAL SEO

**10:02** · And yes, don't worry, I'm going to walk through how to reach and get clients and how to pick the right niche later, but I want to get down to the nitty-gritty right away. I'm going to assume for this example that I've got this as a potential client and we're having the first type of discussions. We're going to have an onboarding session with them.

**10:23** · The first thing that I really want to do is do a bit of a what I'm calling SEO recon and I'm going to give you the skill that I'm using for this down in the video description below where I want an initial assessment of where the website is from an SEO perspective. By the end of this recon, what I want you to have is these two main assets. One is a their local SEO recon, which just tells you where the website is and if anything we need to work on right away.

**10:47** · It gives me, you know, the pages and overall SEO on-site audit, whether where where the website's kind of genuinely built well or not, the core issue, keywords are you ranking for, the standings of those keywords, from the outside how everything's looking, if your mobile is loading okay, and how's your desktop doing, and a bunch of different things. Now, this will change depending on the website that you are obviously providing Claude code to do this recon on.

**11:15** · And then from this, we're going to generate a second document. And this is going to be a question document. And we can only get this question document from the initial local SEO recon. So essentially here, what we're doing is, all right, we got a lot of information from the local recon where we scraped the website, we found out what key keywords they're ranking for, but there are questions that we need to ask the client that can't be answered through a simple scrape and can only really be answered by the client itself.

**11:42** · These questions, again, will change drastically depending on the results of that initial recon. For example, here, I've got some questions that we need to ask. Are you asking clients for your Google reviews and why? Because we figured out that their Google Business Profile has no reviews.

**11:58** · You know, which services matter the most? You know, mental health support, why is it not a category? If it's a category on Google Business Profile, why don't you have a page for it? And a bunch of these different things. Again, these questions are going to change drastically depending on the the results of the first recon, but it should because it wants to ask you the right questions. So, how do we get these first reports and then how do we use the question one for the onboarding? Let's do the first section of this. I've got Claude Code open and I've got the skills packages here that I will provide you in the link of the video description below.

**12:30** · The first one that we're going to use is this one here, the local SEO recon. You can give this to Claude Code or practically any other large language model, uh and I'm going to say essentially, "Hey, use the local SEO recon skill on this website." So, let's do that right now. So, I'm just going to say, "Install that skill and please use it on this site." And I'm going to paste the website there. Now, that skill has an understanding that you already have DataForSEO connected.

**12:58** · The skill won't work, at least not well, without access to DataForSEO cuz that's going to give you a lot of information that you need to get that. Natively, Claude Code won't be able to get access to things like what are the keywords you're ranking for, schema data, and a bunch of different things. Whilst that initial audit or the recon is happening, what I want you to do is make an account with Fathom.

### PART 5 - Fathom install

**13:23** · If you don't know, what Fathom allows you to do is just to connect with you into a Google Meet or a Zoom or whatever type of online meeting and record it. And I find this such an incredible time saver and a lifesaver a lot of the time. I forget what we touched on about in the meeting. The best thing is that the free version is honestly very, very generous. But also, you can go into each one of the recordings and it has the meeting completely transcribed.

**13:51** · You can go to transcript and you can see all of the information that you had previously. I think this is one of the most powerful ways to have a really natural meeting with a client, particularly an onboarding session, and extract all the information that you need from them. One little extra little benefit is that if you go to settings and you scroll down, you can connect it to Claude. Meaning that if I connect it, you can connect it directly to your Claude account application, or you can even just give Claude code, which is what I do. Uh I give it an API key. So, I go to add, generate an API key.

**14:25** · I give that API key to Claude and say, "Hey, can you connect to Fathom, please?" We're going to use that in a second, but make sure that you can do that. You don't have to connect Claude to Fathom. You can just copy the transcript a little bit manual, but I like to automate as many things as I can. Okay, so now the first project has been finished. If I go to that folder now again, I see that I've got some additional files in here, my inclusion, and I've got the questions here.

**14:52** · Perfect. And I also have the recon.

**14:54** · Obviously, this is going to be very similar to the last things I showed you here because it should be the same. But let's just have a quick look here. Let's go through the recon. It's going to be a local SEO health check. So, it understands what it's about. And yeah, yes, disability support. Your website is healthy. What's holding you back is your trust signals. Google can see.

**15:11** · Fantastic. We already have a bit of an understanding of what we need to do. And again, the same report as previous, given the fact that it's the same business. So, what I would recommend is once you go on to the onboarding live meeting with the client with Fathom, remember we just got that, you go and you show them this, but you ask them these questions here. Because you're going to have two documents, two HTML documents that this is going to give you. And these are the questions you want to ask during the meeting.

**15:37** · When you do that, make sure that you kind of indicate within the session something like, "Hey, I'm going to ask you these questions out loud. Please answer them to the best of your abilities. This is being recorded so we can capture all this data." And then you just naturally ask the questions. You just need to remember that when when you're in a Google Meet meeting, my generally use Meet, I'm not 100% sure how it work with Zoom, you going to press this button here, which is the Fathom logo, which calls in the little AI agent from Fathom to join the meeting.

**16:08** · You can see now that it says it's waiting here for the meeting. I can admit entry, and then you can start and having a conversation with the client about this. That way this whole meeting is recorded. You go through the transcript and it's nice and saved there, and it's information you can go and look at later down the line.

**16:27** · So, still in this onboarding phase, we have done this local SEO recon. We've got the questions. By this stage we've already had the meeting with the client recorded on Fathom, remember that. Now, there's one thing that you need to get as well before we go into like a deep audit of the website, which is the next layer or phase of this, and we need to give your client really easy-to-follow instructions on how to give you access.

### PART 6 - Onboarding Instructions

**16:52** · Because you're watching this video, I've no doubt that you're quite a technically kind of savvy person, but that's not the case for most people, trust me, I've been there.

**17:02** · And there are two things that I do to make my potential clients' life a lot easier to give me access to the things that I need, like Google Search Console, Google Analytics, and Google My Business. I love this application, it's called Scribe. I believe there's another one called Tango. Tango works incredibly as well as Scribe, but essentially what you can do is you can send your potential client really simple to follow instructions on, for example, how to add a user to Google Tag Manager. And it goes and navigate to this link. Click on admin.

**17:33** · Uh click on user management. Click add and all these other things and it works very, very easily. You can give this link, this whole thing to your client.

**17:42** · In addition, I would also record a video of you on Loom going through the same thing. I know that seems overkill, but trust me when I say this that leaving the user with as much information and easy to follow instructions as follow doing this whole process makes you look very professional and it stops everything from slowing down, right? Because sometimes you spend a week with just a client trying to give you access to everything that's going to slow down your service to them, which just isn't good for anybody.

**18:09** · So, my recommendation would be go and use Scribe and let me show you how to use that now. So, let's say I'm in Google Search Console. Now, I have the I need to place in the Scribe Chrome extension, apologies. So, I've got it here now. I click on this one and I'm going to go to start capture. This now starts capturing all your steps here. I'm going to go to settings and you can see it starts copying the steps here. I can go to users and permissions. I can go to add user and I can add the email here and click add, for example.

**18:39** · So, then I can go complete capture and this will give me the entire capture of the step-by-step focus of me going through everything. The beautiful thing that I can do here is if I didn't click something correctly, for example, on this step I actually clicked on ownership verification where I should have clicked on users and permissions, I can just delete these steps and I can also add more information in there. So, that is the first set of instructions that you're going to give to client your client. You need to do this with Google Search Console, Google Analytics and your Google Business Profile.

**19:10** · In addition, what you can do and what I highly recommend you do as well \[clears throat\] is get Loom or Tella. I prefer Tella these days, but they're both practically the same application, is you record a video with Loom of you going through the same instructions.

**19:26** · Trust me, this will make you feel a lot more professional and the client will think you're a lot more professional for giving them two sets of instructions on how to connect everything. By the way, you can also reuse these set of instructions. You don't have to create a new one for each one of your clients.

**19:40** · Reuse the Loom video, reuse the Scribe, and you will find that things go a lot more smoother. Okay, now move on to the next layer, which is the audit and the diagnosis. This is where we get into the nitty-gritty, where we're actually doing some pretty hardcore SEO stuff or hardcore SEO SEO work, sorry. And for that, there is a skill that will help you kind of figure out the nitty-gritty, this the kind of under the website stuff that you need to fix. We're going to use the local SEO citation skill.

### PART 7 - Audit and Diagnosis

**20:07** · Again, I'm just going to give it to the skill here and go, "Can you use that skill for the same website, please, and give me the report back?" Perfect. And that's going to take a while, and again, it's going to save all these reports in that folder as well, which is what you want. While this is running, I just want to kind of say a bit of word of warning here. You can see here that this skill um also tells Claude to use the agents feature or the team of agents feature. You can see that it actually spawned 104 agents.

**20:36** · Now, that's not going to use all my token usage right away. I'm on the $200 a month plan, which I think is more than fine if I'm running a whole SEO agency from that one subscription. But, if you're on like the $20 a month plan, that run by itself probably is going to eat up all your credits on the one go.

**20:55** · So, just for full transparency, I am paying the most that I can for um Anthropic, which whether it's a good thing or not, I don't really know, but keep that in mind as well. This research isn't just traditional SEO research as well, because we've connected it to data for SEO. I'm actually getting it to do research for things like fan out queries. Fan out queries are things that only the AI search engines do. For example, when you ask ChatGPT or Google AI mode a question, it doesn't just grab that question and go and does some research on it.

**21:24** · It actually does itself or does itself some more questions about that question so that it can do additional research, synthesize all that research and come back to you. One of the things that really helps us get seen in the AI search engine is understanding what those fan out queries are, so we can answer those in depth. And here we go, here is our report done. So, the local citations SEO skill ran and a bunch of different things as well.

**21:52** · Now, the local SEO audit skill should ask you or should demonstrate that it's actually looking through the Google Search Console data and the Google Analytics data.

**22:00** · This plus the data for SEO data is what's going to give you an actual in-depth audit that you're going to be able to follow because it's going to tell you what's wrong and what you need to fix. Okay, after a couple of minutes, you should see that it's completed the complete local SEO audit for the website. This is critical in this whole step. It's going to really tell you what you need to do in order to fix this exact website. So, opening the folder that I'm working in, let's go to the client and here I see the audit, the questions, the recon.

**22:30** · If I go to audit here, I've got the entire website audit. Perfect. Okay, so let's take a look here.

**22:38** · So, it gives me a bit of an understanding right away that I need to just optimize the website, not rebuild anything. What this uh skill is instructed to do is to look at the whole structure of the website because that might be wrong as well, and it'll change drastically again depending on the site that you give it. Has Okay, it's showing up on Google around, you know, 4,200 times, but earned 29 clicks, so there's something going on here. There's a couple of non-branded clicks. Uh you know track leads, so no conversion tracking set up yet. Let's see. Plenty of demand, and almost no clicks reaching you. Critical highest impact.

**23:08** · So, nothing is measuring. Telling us to cool, set up the tracking phone tabs and the form submissions. That isn't done.

**23:17** · And we wouldn't have known that unless we really have access to their Google Analytics. And you find a lot of people don't have the tracking set up correctly, and this is not a good thing because it doesn't allow you to do the correct path moving forward. If you have no good data, you don't know what kind of do you don't know what to do well moving forward. A few other websites only linking to you. No Google Business Reviews. Important as well. Cool. There are four suburb pages that aren't in Google, so they don't they're not indexing. We might have to fix those later on. Your best search is just sits out of reach.

**23:48** · Your homepage is slow and jumpy. We kind of knew that already. So, we have a lot of information that we wouldn't have been able to get without access to Google Search Console and Google Analytics. And within the reports, there's always just an MD file that we want to keep available for Chloe to kind of reference later down the line. And we also have obviously the HTML doc that we want to show the client front facing if you think it's necessary for you to do so. And all these other assets are part of the data that it found.

**24:18** · Again, it'll have the date with the data as well, so you can reference that later on. And you can also show the improvements as we make other reports down the future, which is exactly what we want to do. We want to demonstrate that our, you know, work is having improvements on the website overall. So, now that we've done the audit and the diagnosis, the diagnosis tells us a couple of things. Well, you know, nothing is measuring, so we need to fix the Google Analytics data. We need to make sure that we get more links. We're going to fix that in the next step here.

**24:48** · And no Google reviews. So, these are the first three critical things we need to start fixing. All right? And again, this is going to change drastically on the website that you're reviewing if you're doing this as I'm doing it. But I know that I need to fix the tracking, I need to get more websites linking to me. From a local perspective, this is also known as local citations, and I need to get more reviews. Layer three is all about fixing the errors that was found by that local SEO audit. Hi guys, just a quick one. Ranking in the AI search engines like Google AI overviews doesn't have to be complicated.

### Part 8 - Fixing Errors from the Audit

### CTA 2 - AI SEARCH LOCA

**25:18** · Inside the AI ranking school community, I learned how to do that for multiple of these clients, which are now ranking for the right service keywords in the right locations inside Google AI overviews. And if you want to learn how to rank in this new age of AI search engines like Google AI overviews or GPT search, the AI ranking school community is for you. Link below, back to it. Which will differentiate lastly depending on the website. And if it's slow, you'll need to speed it up.

**25:44** · If you need more pages, for example, like local pages, you need to fix those up. If the pages don't have schema, whatever that is that the report tells you, you will need to fix on those. For this instance, it's telling me that I've got no reviews. I'll fix that in a second, but I've got no links as well.

**25:59** · This is called local citations when it comes to local SEO as well, and really, really important. There's a lot of ways that you can get local citations. If you're just starting out, I'm going to recommend you do the following. So, there's a skill there called local citations. You can drop that in there and say, "Hey, can you find me all the local citations for this business?"

**26:15** · Once you run that skill, what it's going to do is understand what the business is about and then recommend a few local online business listing citations that you can get on, for example, obviously Google Business Profile, Bing, Yellow Pages, Knoxbiz, and then some very specific industry related ones like NDIS Provider Finder, Disability Support Guide, and all these very specific ones that we probably need to create a lot of listings in this. I'm just going to turn that report into a HTML.

**26:46** · You might not like MD files, which is fine. But here I've got the six highest impact listings.

**26:54** · Perfect. The major general directories obviously Google, Apple, Yellow Pages, White Pages, Hotfrog Australia, a very Australian local business directory.

**27:04** · I've got some that are more industry specific. That's why I like this skill. It's going to find some industry specific ones which are really good for your local SEO. And some local and regional ones which I probably wouldn't have found without this skill.

**27:18** · Like Barunga Business Council. Like that's very specific to this business because it's in that location. We got some more as well. So, if you have one or two or three businesses even, it's fairly simple to then generate a local citation for this business, right? You go on to the link of the business. You go to add a business and you make sure that the NAP is consistent, the name, address, and phone number.

**27:42** · What happens though if you start generating a lot of clients and you can't seem to keep up with needing to create all the local citations, there is a solution for this that I prefer to be honest. And that is BrightLocal. Particularly if you're in one of the selected countries that they do this service for, they'll do the local citations for you. They've got a massive list of citations that they'll do this for you. I think it ends up being about $3.20 per citation. I know it says $2 from citation here, but that's if you're like buying $2,000 worth.

**28:11** · But if you're paying without the bulk, it's $3.20, which I think is still really good bang for your buck. So, for $3.20, I get as much citations as I one citation per client. It's not a recurring cost. Once it's done, it's good unless I need to change the listing. Make sure that you are in one of the countries they offer this service in, but I highly recommend that you kind of do this service once you're getting more than three clients because your time at this point then becomes a lot more valuable than $3.20 per I don't know, half an hour maybe.

**28:44** · You get the idea here. So, start manually with that skill. It'll give you all the local citations that you need to upload this the website in. And then you can go and kind of hand it off to BrightLocal again. You might want to do this with Fiverr because, you know, you have some services in Fiverr that say, "Oh, you know, 500 local citations for 50 bucks."

**29:05** · Please don't. It's not that all the services in Fiverr are really bad.

**29:10** · It's that it's very easy to find a very bad one. Because with citations, it's more about the quality as as opposed to the quantity. Okay. So, you've done the audits, you've done the fixes by now. We move on to the layer number four, which is the automations. This is where the nitty-gritty of Claude code doing your work comes in and where we see the majority of Zenolia API key doing all of the work.

### PART 9 - Automations

**29:33** · There's a few automations that you really need to do in order to be able to, you know, give really good SEO work apart from the citations and making sure the website is firing on all four cylinders, now theoretically. And one of those automations is handling review responses. Now, this can be very tricky how you do that, but I'm going to give you just a very brief understanding of how we've been doing it for a long while and it seems to really work.

**29:56** · Now, whether you do this with Claude code or you have another application that has access to the reviews, then go for it, but this fundamental kind of still applies. So, for example, for the business that I reviewed, right? I know that I had to get a lot more reviews.

**30:13** · How I get the reviews, I'll explain that in a second, but what you really want to ensure that which whichever CMS or email builder the client that you're working with has, you can send an email to the customer after they receive the service.

**30:30** · The email needs to be very, very simple, just asking the user, "Hey, how was your service?" And within that, you're going to only provide the customer with two choices, a thumbs up and a thumbs down.

**30:42** · I just wanted to give you an example, this is how easy the email needs to be.

**30:46** · Where we say, "Hey, how was your experience with the team this week?" It honestly takes 10 seconds and, you know, we really appreciate your kind of response here. And you give the audience or your customer, sorry, two options. It was great or it was bad. Right? If they click it was good, it takes them directly to leave a review on Google Business Profile. If it was bad, you want to take them to a private kind of sequence to understand, "Hey, can we do this better?" Now, you need to be very careful about this. This is kind of review gating, technically. Google doesn't condone it, but everybody does it. That's the little dirty secret in the industry, particularly in good hospitality venues.

**31:17** · We used to do this all the time. But regardless, so for example, now that you understand what the email looks like, when we ask for any review, we clarify if it was a positive experience, if it's anything, you know, three to five stars or a thumbs-up, we send them directly to Google to leave a review. And if it's a negative one, we try to keep it. So then, what happens is what we're going to automate now is if the review left was a positive one, meaning three to five stars, Claude code is going to just draft up a warm response saying, "Hey, thank you for leaving a review.

**31:47** · Come back any time or we hope to see you again with the service." Right? So that's will be the response from Claude automatic. But if the negative review if the review is a negative one, sorry, because as much as we can try to make sure the negative review is not sent out, but it's going to kind of be given to us through a private workflow. If somebody's mad, they're going to leave a bad review. That's okay. But what happens is Claude does draft a careful reply to this, but it requires manual approval from the owner. And then, we send it.

**32:17** · All the response or the draft to the negative review is really is acknowledging the user saying, "Hey, thanks for leaving a review. We're sorry for what happened. And can you please reach out to the owner? Here is the email, here's phone number so we can rectify as quickly as possible." What you don't want to do with negative reviews online is argue and kind of try and justify what happened, that wins you nothing. But if you respond like this saying, "Hey, we're sorry for that.

**32:42** · Could you reach out? We really want to fix this." It's actually a really positive for you because it ensures that when people are reading the reviews, and they do read them, trust me, if you do have a negative review every now and then, which does happen, people reading that goes, "Hey, look, they stuffed up or something happened, but they actually wanted to fix that right away. Wow." And that adds more trust than somebody with a complete five-star review rating. So, how do we do this, right? The first requirement in here is for you to have connected Google Business Pro- profile through Zenvio, that API key, right? I showed you this earlier.

**33:13** · Without that connection, this can't really happen. Now, what we need to do is we need to trigger Cloud Code with a cron job or a schedule, however you prefer this, to review the Google Business Profile at least once a day.

**33:27** · Now, that depends on how many reviews the business is currently getting. Maybe they might get one a week, so you don't need to kind of schedule that cron job for every single day. Maybe once a week will do. You need to kind of figure that out. If you want to do it every day, for sure, go for it. Now, I've got this local SEO reviews skill here for you.

**33:46** · So, I'm going to drop this local SEO reviews in here. I'm going to say something very easily like, "Can you please take a look at that skill and the connection to the Google Business Profile account and handle the reviews, please?" Now, while that is going, what you and your client need to discuss is how you want to actually manage the positive reviews and the negative reviews. This example that I gave you is something that I think works best or has worked best for me and my client, but the client that you have might be a little bit more picky about, "No, you know what? I want to make sure that I approve everything before it goes out."

**34:19** · Which is fair enough. I think that really should be up to the client. Your job here is though to automate this as much as possible, whether the client gets an email from you, which you can automate with Cloud Code, saying, "Hey, these are the reviews. These are the answers that I propose. Can I put them in there or not? But because it's really ultimately the client's business, it's up to them how they want to answer those reviews. You can give them suggestions, but if they require again verification and they want to give you the final tick before it goes, you need to respect that.

**34:48** · Now, you can also do this with a Google Sheet, for example, that you share with the client and Claude Code can update those reviews into Google Sheet, for example, and you ask it to respond or to approve those reviews, for example. So, here I've got a review. The support coordinator team made every made navigating NDIS so much less overwhelming, yada yada. And here is the reply that Claude Code generated.

**35:10** · Thank you so much for the kind of words.

**35:11** · We know NDIS can be overwhelming. It means a lot to hear the support coordination side made easier. So, there's a couple of things here happening whilst they might not seem like it. One, we need to respond to every review, both positive and negative. But what you want to try and do is you want to guide the customer, ideally, into what keywords they want to use for answering the review. This helps with Google Ask Map mode. Whilst right now only in the United States, it's going to come to everyone. So, you want to get that ready. And those keywords do help. And in your response, you also want to do the same thing. You want to say, "Yeah, thanks.

**35:42** · We delightedly supplied this service." And you say the name of the service. And if you can, in the location, if it's a location-based business, and you get the idea. What happens now? Well, you can run this on a cron job or a schedule. Very simple to you to use. What you need to keep in mind, though, is that if you're doing this on a schedule, you can do this without needing your your device turned on. But if you're running this in a cron job, which I am, you need to make sure that these reviews are scraped or they gets the reviews and responds to these reviews when your computer is online.

**36:17** · That's the difference between those two, right? I would run this once a day. If it doesn't have any reviews, it won't do anything. If it does, it'll check that it's answered those reviews and then go from then on. The second thing is we need to automate for a good local SEO perspective is you want to make sure that your Google Business Profile is treated like a social media account. And by this I mean you need to upload posts to it as much as you can, and you need to upload images as much as you can. The more interactive that account, the better it's going to be.

### PART 10 - GMB Social Media Acc

**36:47** · So, if you didn't know, you can add a post into your Google Business Profile.

**36:50** · Let me show you quickly. So, if I were to go to a Google Business Profile that I've got access to, I can go to posts here and I can add some information in here right away. So, how do we keep it uploaded with consistent posts? Well, what we can do is we can repurpose the blog post that the client might have. In this case, if I look at their blog posts, they've done quite a few every now and then, and if you're writing them for the client as well, it's also an addition.

**37:15** · But ideally, what we're going to do here in theory is we're going to tell Claude, "Hey, I want you to have a look at the blog post, understand it, I want you to kind of rewrite this in less than 1,500 characters. That's the limit of a Google Business Post. I want you to use the same image that they've got as a feature image, and I want you to update that as a post in Google Business Profile." And again, you can run that as a schedule or a cron job. What you need to keep in mind though is the frequency of new blog posts published by the business owner or by you. You can provide that as an as an additional service.

**37:46** · I've done many videos on how to write good content even from a local SEO business perspective, but that's the only thing you need to keep in mind. So, let's say that you publish or they publish blog posts every Monday and every Wednesday, you want to run this cron job every Tuesday and every Thursday, right? Because it'll grab the content from the Google Business from the blog post, sorry, and post it to the Google Business Profile. Let's try it out. Again, in the skill packages, there is a local SEO Google Business Post that you want to give to Claude Code. You don't have to use this.

**38:16** · You can make your own, but since I've already generated here, I'm I'm to use that one, pop it in there and go, "Can you run that skill with this blog?"

**38:27** · I'm going to just make sure that I've got the right blog post here.

**38:32** · Copy that and give it to uh Claude and let's see what happens. So, at the moment, if I look at the Google Business Profile in question, the last post was last month, right? So, they've only got here Yeah, so the latest one was in last month. That says 4 hours ago, but that hasn't been updated, sorry. And they doesn't even have an image. Now, it's updated here. Last month was last post.

**38:54** · Okay, after a little while, it's told me that it's created everything from the source blog. Perfect. So, now I can just say, "Yes, publish it." Uh publish it.

**39:03** · I'm going to go back here to the Google Business Profile. I'm going to refresh this, hopefully live, so I can show you that this thing works. I'm just going to wait You've proved it. Publishing now.

**39:11** · So, it looks like the post has been published. Let's take a look here.

**39:15** · I'm going to refresh this and see you.

**39:18** · There it is.

**39:19** · So, it's repurposed the blog post here and it's done a couple of things here.

**39:23** · So, if I click the call to action button, which in this case it's the learn more, it'll take me to the original blog post. So, fantastic. We are doing the reviews, we're now doing the posts, we're doing a lot of things automated for our Google Business Profile. So, with this keeping our profile active, we're doing the first thing, the website to a Google Business Post. The next thing that you can do is also repurpose the Instagram photos to Google Business Profile. Now, this will depend a lot on the client, on the industry that you're in.

### PART 11 - Repurposing IG photos to GMB

**39:53** · Maybe the client doesn't have a really active Instagram, not a good thing. You want to encourage that. But let's say they had an active Pinterest instead of a Google Business Sorry, instead of a Instagram profile.

**40:04** · That is absolutely fine. All you got to ensure that in the setup here, instead of connecting the Instagram account, you connect the Pinterest account. But you need to connect the social media account which they're most active in, where they've got some images and we're going to upload those to Google Business Profile with the same automation. So, if we take a look at this business's videos and photos within their Google Business Profile, there's not many, right? There's just two, really, or there's three only by them.

**40:31** · We want to upload a lot more images and videos if possible. I am very well aware that not all businesses are suited for this, but you want to find a way around this. And the reason for this is because there's a correlation between the, you know, the Google Business Accounts that have more than 100 images and videos, they get a lot more interactions.

**40:48** · Now, correlation doesn't equal causation, meaning just because you have 100 images or more doesn't mean you're going to instantly get more calls, but you want to do everything in your power possible where the data indicates to kind of give yourself the highest possibility to do really well. And this is one of those things, particularly now that you can automate it, it's really easy. So, let's test it out right away.

**41:11** · Unfortunately, this business doesn't have an Instagram account, so I can't grab their Instagram content and put it up here. So, I'm just going to grab my Instagram content and put it up here, but I'm still going to do it through the automation, right? So, I'm going to go back here and I should have a skill for this as well. And it's the same skill, so I'm just going to say, "Can you please now get my latest Instagram post from the Instagram account connected and then upload it as a photo into this Google Business Profile?" What you want to do throughout this whole thing is first test it.

**41:37** · So, we're going to test the run here, and once it works, then we can say, "Great, I want you to do this, you know, every Tuesday at 10:00 or every Wednesday at 10:00." And you leave that as a schedule or a cron job again.

**41:50** · Actually, you had to try Facebook. I don't even have my Instagram connected again here, but it's going to take my Instagram post and place it into the Google Business Profile. Just so you can test it out and so you can see it. So, again, I'm going to see here there is only three images, right? Go back here and see it go. And converting the images to JPEG and doing everything that it needs to do. Looks like it's done. Let's see here. I need to refresh this. There it is. There it is the photo that I grabbed from my Facebook account.

**42:19** · Not connected to this one, but you get the idea. I can choose any input as the content and it's ready to go. I'm just going to delete it cuz this isn't part of this business. Now again, you can change this to meet the requirements of the client. If they're more active on any other social media profile, you can use that as the content source of truth, let's call it, and put it into the business. Just remember that once the flow works, that is when you tell Claude, "Great, set this up as a schedule or a cron job every Monday, Tuesday, whenever you want, and whenever makes sense to do so for the client."

**42:53** · The next step in this whole thing is the reporting layer. Now again, I recommend that you chat about the reports that are really important to the client before kind of giving them every single data set in the world. The only data sets that the client needs are the ones that are important to them. So if it's just submissions and core clicks, and that's it, then show them that data. However, if they're the type of client that wants to know, "Well, how many more keywords am I ranking for?" and all that kind of data sets really matters to them, then you can give them that.

### PART 12 - Reporting

**43:22** · Hence why I kind of really like creating the report from Claude code. However, if you have no idea where to start, in our premium community, we offer a Google Looker Studio template that connects your search console and your Google Analytics, and all you got to do is connect it. You can see the platform there or how the report looks. There's a lot more things to that as well. Just if you need somewhere to start off with.

### CTA - IN VID

**43:46** · But, I'm going to give it this SEO report skill here that I've made here, perfect SEO report. I'm going to give that to Claude and say, "Can you please download that skill, install it, and can you run it and show me the report?" The beautiful thing about this is we've connected Google Search Console, Google Analytics, and Google My Business.

**44:03** · You can also connect here Bing Webmaster Tools and maybe I'll leave that for another tutorial, but with those three data sets you're really getting a really good understanding of what content is working really well, where the conversions or which traffic is bringing in the most conversions and then you can kind of create better strategies according to that. After a few minutes, here is the first report. Now, if you don't like the look of it or if you want some other data set that meets your client's requirement better, do that.

**44:32** · This is just a starting point and once you're happy with that report, you can say, "Hey, this is a template. Make sure you refresh it with the correct data every single week." Just quickly, I've got here great the search search impressions, the clicks to the site, the AI search visits, really good to have.

**44:48** · This is thanks to it filtering out through Bing and GPT traffic. So, now we're getting some, you know, AI search components. The closest wins, what we got to work on. We have the organic search, direct traffic, profile views on Google Business Profile once we start getting calls and website clicks. Really good data there. If you're getting a lot of reviews, then this data might be changed a little bit to what is your response rate, whatever that is, right?

**45:16** · So, I really don't think all the reports need to be exactly the same for each different client. Don't change them too much and make your life an absolute nightmare creating brand new reports for each different client. You can use this as a template and then ask them what they would like changed. This again gives you kind of really good service and separates you from the rest of people providing this report. In a very simplified manner, your work really on a weekly basis is you measure, you decide what you need to do, you act on those changes that Claude will probably tell you what to do, and then you measure again.

**45:47** · It's really that simple. The actual items that you need to do on a weekly basis or even on a monthly basis aren't that much as long as you've set everything up correctly like we just have done so. And I want to be clear here, the idea is not providing a bad service. The idea is being very smart about how you work. Well, done for getting this far. You've done a lot of work so far if you followed everything.

**46:12** · So, what I want to talk about now is the offer, how to find the niche, and how to get that client. I think the offer is really important. What I would recommend is have at least three options that the client can choose from. Let's say $1,000, $1,500, $2,000. I would even make this one a little bit more expensive, like $3,000, with the idea that not many people get that. You want to kind of push people through the middle offer. But, if somebody does want the deluxe pack, great. You got a big fish purely by having the expensive offer there.

### PART 13 - Offers

**46:42** · When it comes to SEO, most of the work, to be honest, the majority of the work comes in the setup in the first 3 months. You want to fix the website, and you want to find out what's going on. After that, it's about maintenance, checkups, and reporting.

**46:54** · And yeah, you do have to do work in terms of, okay, where are we taking this business here? But, for the most part, big part of the work comes in the first few months. So, I always recommend you need a setup fee, right? And a lot of people don't like that. But, let's say, for example, you have a client that just wants the foundation package for $1,000, right? They don't want to commit to a 6-month program. That's fine. They just need to pay for a setup fee, which is 3 months of the of the monthly package, $3,000. Then, they don't have to lock into 6 months.

**47:21** · The reason for this isn't because you're trying to be an of a of a salesman, but it's because SEO takes a while. The more you can commit people at least 6 months, the better you'll provide results, the more testimonials you have, the more marketing you have to get more clients.

**47:37** · You need to think about it as that. So, what I would recommend is say, "Look, you can commit to us for 6 months, and if you do, we'll waive the setup fee, 3 months of the $1,000 a month. Or, if you don't want to commit for 6 months, then you need to pay the setup fee." That way, you are kind of trying to push people to really commit to 6 months. You can provide them with a lot more conversions in that sense and everybody's really happy. They don't have to pay for the setup fee, but they do have to stick around for 6 months where you will give them more results.

**48:04** · Now that you know the packages and how to sell them, what I want to make sure that I really get across to you is you need to niche down. You cannot just offer SEO services. You cannot just offer local SEO services. I would get more niche than that and I would say, "Look, we specialize in ranking plumbers in Austin."

### PART 14: Niche down

**48:25** · That's how niche you need to start off with. You can expand as you go and go, "Look, we rank plumbers in Houston later down the line." But niching down does a couple of things. Particularly when it comes to SEO, the more niche you get, the easier it is for you to start ranking right away as a new business, but it also becomes a lot easier to repeat what you're doing, right? If you specialize, everything compounds. You have a repeatable deliverable each time because you know exactly how this industry works. You have instant authority and it's a much easier sell for you.

**48:54** · Once you pitch to the client and they say, "Have you done this before?" you can say, "Yeah, we've done this before. Not only have we done this before, that's the only thing we do. We help plumbers rank, for example." And this also allows you to price more expensive. Because if I'm a plumber, for example, and I find a general SEO ranking business, but if I find another one that says specifically helps businesses rank for plumbers in Austin and I'm a plumber in Austin, I'm probably going to going to go for the one the plumber in Austin because they know my industry a lot more.

**49:25** · It allows you to just charge more and be a lot more efficient. How do you pick that niche? That's a really difficult question to answer. I would start with picking a niche that you're loosely related to, something you kind of already know about. If not, maybe something that your parents know about.

**49:43** · There needs to be some sort of connection, particularly if you're going to really commit this to this a little bit of time. And finally, how do you get these clients? Well, it's a two-step approach. You need a list that looks like this, right? This I got through giving Claude code a few fundamentals.

### PART 15 - How to get clients

**49:58** · So, I said, "Look, we want to get some leads for for an SEO business that is doing local SEO for medical practices.

**50:07** · So, family doctors, even dentists, right?" And we knew in which area they wanted the leads for, which was somewhere in Melbourne. So, then we give Claude this prompt here, and again, I'll leave this um in the description of below, where it gives Claude code a few guidelines. Because if you've got data for SEO, and you can search online and do a bunch more things, you can tell Claude, "Look, I want you to look for businesses in this area that fall under this category."

**50:32** · So, in this instance, it was in Melbourne or in the northern suburbs of Melbourne and that are medical centers, but also either don't have a business or their rankings are really poor. Because all of these things are problems that you can solve with the automations that we tested with Claude code. If you need to build them a website, I've got a bunch of videos that show you how to build a localized SEO website really, really easily. So, these are the things you need to kind of decide.

**51:00** · Where in the world you want to specialize in, which niche, and you just fill out this thing out where all the placeholders are, and you'll get a list of a bunch of businesses that you can start reaching out to. Now, what I don't want you to do is just reach out to them with an email. Some people are really good at email marketing. I tend to think that it doesn't hasn't had the best output for me.

**51:22** · So, what I do, which might seem not so AI-friendly forward, is I record a Loom video telling them the issues they have, and I'd say them, "Hey, here's something that I've done for you. Have a look. If you're interested, let me know." What do I give them? The initial report that we made.

**51:41** · Remember the skill in the beginning that I told you that was a bit of a recon for local SEO to show me how the website is.

**51:48** · Well, you can do a recon with all the websites that will come up in this list.

**51:52** · You can record a Loom video just saying, "Hey, we're an SEO specialist in your niche. We realized that your website needs a little bit of work." Maybe they don't have a website, the recon will still do its thing. I just wanted you to have this. Make sure you get someone to fix it for you cuz you get more leads.

**52:08** · If you want to talk about it more, send us an email. Don't do the pitch the first time you contact the business.

**52:14** · Give them something useful. Tell them, "Hey, you don't have schema. You're not getting reviews. Here's something that can help." But, you want to give, give, give and not expect something back right away. The worst thing that people do that I find is they send an email and saying, "Hey, we've got this service.

**52:30** · We'd love to help you out." They might not be interested. But, if you genuinely record a Loom video and send it to all these people in this list, I can guarantee that you're going to have your first 10 customers in no time. The problem is that the minute that I start saying this, people will look at me and go, "Ugh, that is way too much work." Well, that's what's going to differentiate business owners that are actually going to make it and business owners that are just playing with AI and aren't really building a real business out of it. Yes, we can automate a lot of things when it comes to SEO.

**52:59** · But, when you do the hard work like send each potential client a Loom video, that is what's going to make you really do incredible in this business. If you watched to the end, thank you so much for sticking around. I hope you found that helpful. If you did find it helpful, make sure you subscribe and hit that like button. That would really help us out. And make sure you follow along because we're going to be releasing some really cool more tutorials in the future coming very, very soon. Thanks for watching. Cheers.