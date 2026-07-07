---
title: "Claude Design FULL Tutorial: Beginner to Pro"
source: "https://www.youtube.com/watch?v=CJ4ndXv3CkY"
author:
  - "[[Productive Dude]]"
published: 2026-07-07
created: 2026-07-08
description: "AI Foundations: https://aifoundations.ioFree Resources: https://aifoundations.io/resourcesThe ultimate Claude Design tutorial for 2026, end to end for a single fictional roofing company. You'll bui"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=CJ4ndXv3CkY)

AI Foundations: https://aifoundations.io  
Free Resources: https://aifoundations.io/resources  
  
The ultimate Claude Design tutorial for 2026, end to end for a single fictional roofing company. You'll build a full branded design system, a live landing page with tweakable variants and service subpages, a motion graphic ad generator that stitches Higgsfield images and Kling 3.0 video into a 15 second Reels ad, a shingle pitch deck, and a signable contract document. Then you'll consolidate everything into a Claude Code repo, deploy the site to Netlify in one prompt, and wire an admin sign-in that receives real form leads.  
  
Claude Design is Anthropic's design surface that runs on Claude Opus 4.8. It works from the web or the Claude Desktop app, and every project starts from a design system: company blurb, fonts, logos, colors, and a brand guide with logo variations, motion ideas, color ramps, and web components. From that system Claude Design generates from four templates: website, animation, slides, and document. This tutorial uses Higgsfield for supporting assets (Recraft V4.1 in vector mode for the logo, Seedream 4.5 for landing-page and ad-scene images, and Kling 3.0 for ad video). It uses Sonnet 4.6 in Claude Chat to source Google font pairings and color palettes for the brand guide. It uses Claude Code with the Netlify connector to consolidate the design system, website, slide deck, video ad, contract, and Claude skills into a single repo, and to deploy the finished site to a live Netlify URL with admin sign-in wired to environment variables. The end result is a full Apex Roofing marketing stack running on one branded system.  
  
Chapters  
0:00 The Ultimate Claude Design Tutorial For 2026  
1:27 Setting Up Claude And Opening Claude Design  
2:07 Using Claude Design In The Desktop App  
3:07 Creating Your First Claude Design System  
3:28 Naming The Company And Adding A Blurb  
5:11 Generating A Logo With Higgsfield Recraft V4.1  
6:17 Adding Any Other Notes To The Design System  
6:34 Picking Fonts With Sonnet 4.6 In Claude Chat  
8:03 Building The Brand Color Palette  
8:43 The Full Brand Guide Prompt  
9:43 Generating And Reviewing The Design System  
11:15 Starting Your First Claude Design Project  
11:26 The Full Website Prompt For Apex Roofing  
13:11 Answering Claude's Clarifying Questions  
14:39 Watching Claude Build The Landing Page  
14:57 Using Tweaks To Customize The Site Live  
16:11 Getting Image Prompts For The Placeholders  
16:24 Generating Images In Higgsfield Seedream 4.5  
17:38 Inserting Higgsfield Images Into The Design  
18:00 Building A Motion Graphic Ad Generator  
18:39 The Ad Studio Prompt For Meta And Instagram  
20:11 Writing Better Ad Prompts With Claude Chat  
21:34 Generating Ad Scene Images In Higgsfield  
22:56 Turning Ad Images Into Video With Kling 3.0  
24:19 Piecing The Videos Into A Reels Format Ad  
25:47 Reviewing The Final 15 Second Ad  
26:13 Creating A Pitch Deck With Claude Design  
27:33 Adding Custom Images To The Slide Deck  
28:21 Generating A Signable Contract Document  
30:36 Consolidating Everything Into A Claude Code Repo  
32:22 Iterating On The System In Claude Code  
34:01 Deploying The Website To Netlify In One Prompt  
35:24 Wiring The Admin Sign In With Env Variables  
36:40 Submitting A Test Lead End To End  
36:56 Final Thoughts On Claude Design  
  
#ClaudeDesign #anthropic

## Transcript

### The Ultimate Claude Design Tutorial For 2026

**0:00** · Hello and welcome to the ultimate Claude design tutorial for 2026. In today's video, I'm going to teach you everything that you need to know about Claude design. I'm going to start with the basics, like creating your first design system, and then I'm going to show you how powerful Claude design is. I'll show you how to create a full-blown website for a fictional roofing company in this case. We'll be using Higsfield as well to generate images and videos. And not only am I going to show you how to build this website, I'm also going to show you how to create an ad generator that creates real video ads like this.

**0:31** · And to top it off, I'm going to show you how to create presentation slides, documents, and I'm even going to show you how to deploy that website once you have the prototype from Claw Design. If you're new to Claw Design, I recommend watching this video all the way through at least once, and then coming back to this video and using the chapters below to find exactly what you're needing more help with. If you run into any issues along the way or you want any help implementing AI in your business, then check out a foundations.io. I will leave a link in the description below.

**0:59** · This is our learning platform where we give access to all of our courses. We give access to our resources, which are free, by the way. These resources you can access and utilize to your heart's content. You can book onetoone mentorship with us. you can gain access to our community, all of our call replays, and our AI discovery audit that helps you find the leaks so that you know what to actually automate with AI because a lot of people don't even know that to begin with.

**1:26** · First things first, you're going to need to make sure that you actually have a Claude account in order to access Claude Design. So, if you head over to claw.ai, you should be able to get logged in and signed up for an account. I'm just going to continue with Google and then hit continue. This is going to get me logged into Claude.

### Setting Up Claude And Opening Claude Design

**1:47** · And there are a few ways that you can access Claude Design. The first way is heading over to the upper leftand corner here, opening up your sidebar, and then if you go down here, you should see Claude Design. So, if I click to open Claude Design, I should see the Claude Design home screen here. But the way that I prefer using Claude Design is through the desktop app. So, what you can do to get the desktop app if you don't already have the clawed desktop app is click on this little download button in the lower lefthand corner here. And then you're going to scroll down until you see desktop.

### Using Claude Design In The Desktop App

**2:18** · And then you can download for Mac OS or you can download for whatever system that you're on. So, I'm just going to hit download.

**2:27** · And then it's going to give you some steps. So, go through those steps if you don't already have Claw Desktop. Then once you open up claw desktop and you're logged in, you should see a button in the lower lefthand corner that says design. So if I click on design now, you'll see that it opens up a separate window here. So I'll open this up full screen so that I can really get a good full picture of what I'm doing here and I can start working in claw design. Now, right off the bat, you might realize that I already have some designs in here. I already have some design systems.

**2:56** · You might get a bit of a different screen if you don't have some design systems already set up. But that's actually the first step of what I'm going to be showing you is how to create your first design system. So, if you head over to the design systems tab, then you click create design system, it should pop up with this dialogue here where it says add a design system. And you can create one here or you can create it using clawed code for better fidelity. But for right now, we're just going to hit create here. And then these are the steps that we need to go through in order to create the design system.

### Creating Your First Claude Design System

### Naming The Company And Adding A Blurb

**3:28** · The first step is to add a company name and blurb. So just a little bit about your company, kind of an elevator pitch.

**3:34** · The important piece here is you just want to give some kind of identity to this design system. So for this design system, what I'm going to be creating is a roofing company. So I'm going to enter in the name of this fictional roofing company, and we're just going to call it Apex Roofing. Then I'll just type in a Midwestern roofing company serving Southwest Michigan. So this is the starting context. But what you can do next is you can provide examples of your design system and products that you already have.

**4:04** · So there's a few ways you can do this. You can link to a GitHub repo. If you have a repo where you already have a project with some of your designs in there, then you can just paste the link of that repo here and then just hit add.

**4:16** · And if it's a public repo or if you're logged into GitHub, it should be able to recognize that and use that as context for building out your claw design system. Or you can link code directly from your computer. So if I just hit browse here, it would allow me to find a project on my computer, a folder with some code in it. And I could give that as an example here. And then the next one is uploading a Figma file. What you can do is you can link that actual file and it will look at the Figma file and it will take that into consideration for your designs.

**4:47** · Now I don't typically use these top three link code from GitHub, link code from computer, upload a Figma file. What I typically do is I just add the files right here for my design system. So I add fonts, logos, and assets just right here by dragging them in or hitting browse. Now, what I like to use to create assets that I want to use like logos and things like that is I just use Higsfield. So, if you don't already have a logo, you can go into Higsfield. You can select the Recraft V4.1 model and change it to vector mode here.

### Generating A Logo With Higgsfield Recraft V4.1

**5:20** · And what vector mode does is it creates actual SVG files. And the beauty of these files is you can scale them up as big or as small as you want. So, you could put these on a billboard, you could put them on a t-shirt, you could use them on a website, and they're going to have high fidelity across all of those formats. The other nice thing about this, if it's an SVG, you can edit the coloring and you can edit the words a lot simpler without having to do some crazy Photoshop work. So, that's why I recommend if you're generating a logo, do it in here.

**5:50** · And even if it puts the wrong name on here, you can actually switch that because it's an SVG. So, it's not durable roofing. We're going to have that say Apex roofing. But for now, I just need to download this file. And then I still have Claw Design open here on the left hand side. So I'm just going to drag that logo file into here. So we'll just go to my downloads and we'll drag that in there. Now I'm going to scroll down a little bit more here and where it says any other notes, I'm going to explain what these designs are and what I want it to do with those designs.

### Adding Any Other Notes To The Design System

**6:21** · Because like I said, we don't want it to say durable roofing here. We want it to say apex roofing. and maybe we want this logo to be in a different color. So, those are the sorts of things that you're going to want to enter in any other notes. What I'll typically do is I'll just open up Claude Chat here and I'll select something like Sonnet 4.6 and I can change the effort level to medium. So, we're not running the most capable model. We're just running a model that can do some basic web search and can find some good fonts for my business.

### Picking Fonts With Sonnet 4.6 In Claude Chat

**6:50** · So, I can grab this company blurb here and I can just paste it in over here on this Sonnet 4.6 medium. And I'm just going to add in here, I want you to list out some Google fonts that would go well together for this company and this brand. Give me four variations of different heading and body fonts that would look good and unique for this brand. I don't want something that looks cliche, but I also don't want something too adventurous. tell me the best four options for Google fonts.

**7:18** · So, I've given it that prompt to look for those Google fonts. So, I'm just going to hit enter now, and it should be able to find some font options that I could look at. It might even show me a bit of a preview for them. All right. And it is starting to generate these. So, it's kind of showing us a little preview of what the heading and the text under it would look like. And I actually really like option four. So, I'm just going to grab this blurb here that it gave me and I'm going to paste that into the any other notes.

**7:48** · And then in the other notes, I'm also going to say right now the SVG logo that we've dropped in says durable roofing. I want it to say Apex roofing in our fonts. So, now it knows the treatment for that logo. And next, I'm going to do the same thing over here with a color combination. So, I'm just going to say I'm going with option four for the fonts. Now, I want you to present four color palettes for this company that would invoke trust and still keep it feeling like a local small town roofing company.

### Building The Brand Color Palette

**8:20** · And it's giving us some more previews here. So, we have slate and rust. It's charcoal and amber might be interesting. Actually, this one looks pretty good as well, but I think my favorite one is actually option one here. It's nice and bold. It looks good.

**8:33** · So, I'm just going to grab those color codes. I'll actually grab all of that information and I'll just pop it in here and I'll just put colors and paste it.

**8:42** · Now, here's where you have to start thinking about what this design system is actually going to be used for. If you're going to build a website with it, it's good to include some components like website cards, headings, buttons, maybe even a initial layout of what that website looks like. But you want to think ahead here because the design system is really the standard that points the rest of your assets in a certain direction.

### The Full Brand Guide Prompt

**9:06** · So if you're not sure what you're going to use this for yet and you just want it to be a scalable system, then you can just tell Claude, I want you to create a brand guide and have all of the web components, motion graphic ideas, logo variations, color usage for backgrounds, where and when to use fonts. don't want you to create an actual website or anything like that. I just want to see what components that we can create assets with in the future and continue to generation. And I'll hit generate.

**9:37** · It says it will take about 5 minutes. And now it's running in the background. And it's running on Opus 4.8 high right now. And this is where you can kind of select your model.

### Generating And Reviewing The Design System

**9:49** · Over here you'll see that you have your entire design system. And this might look a little bit different for you because you're probably going to have some different tabs in here. It's going to give you some documentation that you can edit here. So, it's a living, breathing document. And if I scroll all the way down here, you're going to start to notice that it has some examples. So, as you can see here, it took that logo and it replaced the text here with Apex Roofing. And it also added some nice colors to these different logo variations. We have some logo construction here for if we wanted to put the words on the side of it.

**10:20** · We also have some motion ideas which look really nice. And if I scroll down a bit further here, you'll see that they have even more logo variations. They have our brand colors. They have our neutrals, the rust and slate ramps, and then semantic status. This is like if there's a success, warning, error, those sorts of things. Then it's also included these cards right here. And if I continue, it's also got some forms, different elevation levels for the cards.

**10:48** · So, basically, it's just given us all of these details here that we can then go and use on a separate project. Now, you could have Claude continue working on this just by typing to it. But, I'm just going to switch this to published. And then, if you want it to be your default design system, meaning every time you come and create a design, this is the design system that it goes to, then you can check that. But for right now, I'm just going to hit new design. I'm going to leave this unchecked. And this is going to open up a new screen where, as you can see, we can select our design system, which is right here.

### Starting Your First Claude Design Project

**11:20** · For this first project, I want to create our website. So, I'm going to have it draft that up using the design system that it just created. I want you to create a basic landing page style website that has our free quote form at the top of the page on the right hand side and a hero section with some information about our roofing company like the fact that we're local and we're a trusted roofing company.

### The Full Website Prompt For Apex Roofing

**11:46** · I want you to add placeholders for all of the background images and all of the images for cards and things and give me a prompt for each of those so that I can prompt some images and give me also the aspect ratio that you need for those images and then I will give those to you after for the image phase once we want to add in images. For now, I'd just like to have that hero section with the free quote form built for high conversion and trust right up top.

**12:11** · Then below that, I want to have a services section and then a location section and then a bottom hero section that actually shows the same free quote form just with a bit of a different layout for people who scroll all the way to the bottom. We also want a nav and some headers. In the nav, I want it to pull them through the landing page. Like I want it to start at home, which would be the hero, and have anchor links in there. But for services, we'll have a service page that each of those cards are linked to.

**12:41** · So that if somebody clicks on the service page, it brings them to a dedicated services page that shows info about that service. And services in the nav should be a drop-down popover that shows the different services underneath it. All right. So I've given it this massive prompt here to create my website. And now I'm just going to hit send. And it's going to use that design system that we just created to build out this website.

**13:08** · Now, as you can see, this is actually pretty common. Claude is going to ask us some questions after it assesses our prompt. So here it just says quick questions before I build the Apex roofing site. Let's go ahead and look at this first question. So which services should the services section plus nav dropown list? So I'm going to focus on roof repair, roof replacement, and I'll also add one in here for new construction. And then for the phone number, I'll just say use a placeholder for now. And then it says real trust stats to feature. Let's just say A+ rating on Better Business Bureau.

### Answering Claude's Clarifying Questions

**13:45** · And then 500 plus 4.7 star average on reviews. And I'll also put local and familyowned.

**13:56** · So these are kind of the trust signals.

**13:58** · And then here it says service area to name in the location section. So we'll do Kazoo Portage, Battle Creek, Three Rivers, Pawpa. We'll do all of these actually because these are all areas where this roofing company is. Then fields for the free quote form. We're just going to go full name, phone, email, service needed, and how soon message. Those are all good to have. I guess address would be as well. And I'll say yes, build the service pages now.

**14:21** · And then it's saying any tweakable options you'd like to explore. So, it wires in all of the controls for seeing it in a different way. So, I'm actually just going to check all of these because these will all be fun to use. And now it has everything that it needs. It has clarification and it's going to begin building this site. Now, while it's working on this, if you get a little bit impatient looking at this blank screen, you can click on this dropdown right here and you should start to see some pages getting generated here.

### Watching Claude Build The Landing Page

**14:46** · So, you can actually open up the index and it should show you a preview of the website with our tweaks down here. So, I can change things like where the form is positioned, if it's below or if it's to the right. I can scroll through the site here and I can edit the form style as well. So inline or card. I can edit the headline. So built to last or local people or storm response. So these are some nice call to action variations that we could have.

### Using Tweaks To Customize The Site Live

**15:17** · And then we also have this main brand toggle right here which should change the overall look of things. So subtle, balanced, and bold. I like balanced actually the best I think.

**15:28** · So that's how you would edit the tweaks.

**15:30** · So, if I close this now, I can always pull it back up by hitting show tweaks.

**15:34** · But I can also hide it and just look at how the website is coming along. But it did follow through with our instructions. Anywhere where there should be an image, it's put these little pinstripes. As you can see here, this would be the pinstripes for the service images. We have one here, serving Southwest Michigan. And this just looks beautiful. And then again, we get the form at the very bottom. Let's see if the service pages are coming in yet. Beautiful. We have roof repair now.

**16:00** · We have roof replacement. We have new construction. So, all of these pages are coming in nice and clean. Okay, here are the image placeholder prompts. It actually did give them to me here. So, we have the herobg 16x9 and it says wide cinematic photo of a roofing crew. It gives a fullon prompt here. So, let's just go ahead and copy this. And over here in another tab, I just have Higsfield open. And I'm just going to select an image model that will be good for this. Let's just go with Cdream 4.5.

### Getting Image Prompts For The Placeholders

### Generating Images In Higgsfield Seedream 4.5

**16:33** · That's a really good image model. We'll keep it on 4K. And I will make this 16x9 because that's what it requested here.

**16:40** · And now we'll just go ahead and generate some variations of that one. And then I will do the same for the rest of these.

**16:46** · So this one is 3x two. So we'll generate some of that as well. And I've renamed it to image one. So now I'll just drag that in here. One of the things that I noticed is it will generate giant files.

**16:57** · So you can just use the WEBP if you want just by hitting save image as if the download is too big of a file or you can just have it generate non4K images. This one actually looks pretty good. Let's go ahead and save this one. Then we'll go on to the next prompt. And I'm just going to repeat this process until I have all of the images that it asked for. And I'm just naming them as I go through based on the number that it gave me for the prompt. All right. So now I've dragged in and named all of these images based upon what it gave me here.

**17:30** · So image nine would correspond with this one and so on. So now I'm just going to say insert these images based upon the number and how it corresponds to the prompt. So I have image which is image one. I have image two which would be prompt two and so on. I'll go ahead and send that off and it should be able to integrate these photos that I was able to generate with Higsfield. All right, perfect. So now I'm starting to see the images coming in. I just took the first images that I found and it already looks pretty phenomenal. Now I am going to show you how to deploy this website today.

### Inserting Higgsfield Images Into The Design

### Building A Motion Graphic Ad Generator

**18:01** · But first, let's talk about some of the other things that you can design with Cloud Design because it's not just websites and web UIs. The next thing that I'm going to show you how to build is some motion graphic ads that we can run. So, these are going to have an image or a video in the background. And I can actually have Claw Design help me create the videos, the overlays, all of the text, and any motion graphics that we need. But first, I'm just going to go back to Claude Design using this back to projects button in the upper leftand corner. And then we're going to select our design system here.

**18:33** · And I'm going to select the template animation. And then I'm just going to say I'd like to create ads for all of the Facebook and Meta and Instagram ad formats that are video ads and stationary ads. So, some of them will be animations, some of them will be just stationary. I'm going to be uploading some images and videos that you need, but for right now, I just want you to get the motion graphics all figured out for this company.

### The Ad Studio Prompt For Meta And Instagram

**19:00** · And I want you to add some tweaks here so that we can adjust the sizing. We can swap out images and videos and things like that.

**19:10** · And I just want to have a seamless dashboard that makes beautiful ads. So tell me the prompts that you need me to run and the sizing of those images and videos that you need for the backgrounds and also start working on the actual animated intros and outros with just SVG designs. So, I've given it that prompt and now we're going to have it create some ads for us. So, I'll go ahead and run this. All right. And just like that, it's created a ad studio for us. So, now we can come in here and we can see what these ads will look like.

**19:41** · We can play them and pause them. We can change the dimensions here. And we can even change the accent color and things like the phone number. And then if I scroll a little bit further here, we can see that we have the different copy, we have the accent colors, and we have the speed of the animation itself. So, the spec is going to depend on which format that we decide we want to use. And then it gave me some ideas for some prompts. Now, the add ideas that it gave us here are pretty standard. So, what I want to do is have it give us some more prompts.

### Writing Better Ad Prompts With Claude Chat

**20:12** · So, what I can do is just grab these prompts here. And you'll see me doing this a lot because it's just a lot quicker than asking a general question to Claude Design. I'm just opening up Claude in another tab here, just in normal chat mode. I want you to generate some image prompts that are going to be used to eventually generate videos, but these are going to be for roofing ads.

**20:33** · And I want some ads that are really going to uh show the transformation from a roof leak, uh, you know, a a situation where the customer is upset about something or there's a painoint to a resolved issue at the very end where it shows the good result. These are going to be for a roofing company ads and they can have multiple scenes in them. So, give me some prompts that are better than these ones here because these are just pretty standard roofing ads.

**20:59** · And I'm just going to give it those initial prompts and we'll see what it comes up with. And now it's going through and giving us some different scenes. So, this one's really nice. Has the bucket on the floor. So, a stressed homeowner in a dim kitchen standing over a plastic buck bucket catching drips from the ceiling. And then we have a twoman crew in rain gear stabilizing a tarp over the damaged section. And then finally, bright morning after. The same homeowner standing in the driveway looking at a crisp new architectural shingles. Okay, so let's just go ahead and try to recreate one of these.

**21:30** · I'm just going to grab this scene one here. And we're going to head over to Higsfield. And I'll just paste this in. And we're going to make sure that we're on 9 by6 because we're going to make one of those vertical ads first. And I'll just hit generate. So, this is just going to generate the image and then what we get from there is we can turn that image into a video. And these are looking pretty dramatic, but I think overall this is doing a pretty good job of really just highlighting the pain of the situation that this guy is in here. So, let's go with this one right here.

### Generating Ad Scene Images In Higgsfield

**22:01** · I'm just going to download it. Then, we'll grab scene two right here. And we're going to paste in and generate two. Then while that's working, I'm going to generate scene three as well. But I want to make sure that I get rid of this room at bottom for CTA because it might think that I want text there in this image generation tool. So we're going to generate that after making a few small modifications. And this one's downloaded. So we will get a video for this.

**22:28** · Uh this one here looks pretty good as well right off the bat, but I think this one right here is the best. So let's just go ahead and save this one.

**22:38** · And this roof is in horrible shape, but we're hopefully going to show the end result in a moment. All right. And then the final end result here. We're just going to grab this guy that looks pleased with his new roof. And we'll go ahead and download that as well. And now I'm going to switch over to the video tab. And I'm going to drag these in one by one. And we're going to use these as inspiration. So I'm using Cling 3.0. And I'm just going to say water drips steadily as the homeowner picks up the bucket.

### Turning Ad Images Into Video With Kling 3.0

**23:08** · and walks towards the camera. And we'll go ahead and generate that one. Then while that's generating, I'm also going to start generating the other ones. So next, we have these guys laying the tarp over the damaged roof. So for this prompt, it's just roofers drag a tarp over the open area to cover the damaged area. And then on this last one, I'm just going to say camera pans out as the man looks up at the roof from left to right. And we'll generate. All right, so we got that first result. Let's go ahead and see how that video came out.

**23:36** · And as you can see, this looks like a pretty dire situation for this guy. And I think it did a pretty good job. There are some spots where it looks like the rain is like coming in more than it should be in the background, but we are going to go with this video for right now. So, I'm just going to hit the download button so that we have it. Then we have the next one ready. Let's see how this one came out. All right, perfect. That's actually looking pretty good. So, we'll download that one as well. And then finally, the final result. All right, perfect.

**24:04** · This guy just looks like he's in total bliss now, looking up around looking at the roof. And we just back out from there.

**24:12** · And let's just go ahead and download this one as well. And next, I'm just going to drag these videos in. And it's going to upload those files. And then I can tell Claw Design to create an ad piecing all of these together uh using the reals and stories format. I want you to create an ad piecing all of these videos together. We have a man with a rain bucket for scene one. And then scene two is some roofers putting a tarp over the roof. And then finally, scene three is a happy homeowner. So, we need transitions between each of those.

### Piecing The Videos Into A Reels Format Ad

**24:41** · We need to really speak to the roof leak and stand out in a feed to a customer who might be dealing with roof leaks.

**24:51** · And then at the end, show the resolution and say how they can get in contact with us. Make sure to keep all the text nice and big. Right now, I notice you have a bunch of little eyebrows and super headers. I just want it to be the big main text with a nice fade under it to really bring that text up off of the screen and maybe show our logo at the very end. But really just start with the problem and then work our way up to the solution with this ad. All right, let's go ahead and send that off.

**25:18** · And it's now going to create that ad for us so that we don't have to manually drag and drop these in. Now, you may notice that this little reload button up here says new version ready. So you can always click on this if you want to see the new version that you're working with. So it might have not done work yet that we can visibly see, but it is going to continue updating this. And we can always refresh here to see the ad that we've created.

**25:42** · And it's still working on the ad, but it has come through with the first preview.

**25:46** · So let's go ahead and take a look. This is a 15-second ad. And as you can see, it added the text. It has the video here, and then it fades to these guys cleaning up the roof and putting a tarp over it. And then we have the happy homeowner at the end and a call to action. So, this turned out amazing from what I can tell. And with just the little time that I have invested in this, it's looking good so far. Next, I'm going to show you how to create presentations using Claw Design so that you never have to open PowerPoint or Google Slides again.

### Reviewing The Final 15 Second Ad

### Creating A Pitch Deck With Claude Design

**26:16** · Let's go ahead and back out of here and we'll make sure that we are on the proper design system.

**26:24** · And then on template, I can go to slides and I can just say, let's create a pitch deck that we can show to customers with our different shingle colors. I'm going to link the shingle colors and give me some prompts that I can use to fill out the images for any of the placeholders that we have and build out this slide deck showing the different options. And then normally you would have this information from your supplier, but I've just listed out some shingle colors and specifications, different styles of shingles. So I'm going to go ahead and send this off now.

**26:56** · And it should come back with some prompts that we can enter to get some nice images, but it should also actually build out this slide deck for us so that we can then use it with customers in the future when they have questions about the different shingles that we have available. So I'll say both shingle configurations and color families. How should color families be shown? I'll say a swatch/grid gallery across fewer slides. I actually like that. And then specific manufacturers.

**27:21** · Let's just keep it brand neutral for now. Then I'll put an A for the Michigan specifics, but you could go in depth with that. I'll just hit continue. All right. And now it's come back to us with a full-blown presentation. And it also gave me these prompts here. So I can just fill out these prompts, get the images, and it's going to drop those in for me. So, this is going to work great if I have to take this on a tablet or a laptop to the homeowner in order to give them a bit of a preview into what shingle offerings we have.

### Adding Custom Images To The Slide Deck

**27:49** · So, let's go ahead and go finish out these image prompts and get these images loaded in.

**27:56** · All right. And now I have those images ready. So, I'll just say here are the images. They're all named correctly so that you should be able to map them to the right place. And we'll send that off. All right. And just like that, it was able to slot those images into our presentation. So now when we give this presentation, it has a nice look to it and we can quickly get the shingles that that person wanted. Now we're going to go back to the home screen and the next thing that I'm going to be creating is a contract document that someone can sign and it's all set up in our branding.

### Generating A Signable Contract Document

**28:25** · So I'll go to the design system dropdown, select our design system, and then under template here, we're going to go with document. And I'm just going to say create a basic document that a customer can sign to have us begin work with some different places where we can change out the name of the customer, where we can change out the service line items and keep it mostly looking like a standard document, but just add in some hits of our branding.

**28:54** · And if you had the actual nomclature that you need in that document, you could include that here as well. But for this example, I'm just going to send this off. And this basic prompt should get us a contract document that we can start with. You can always show this to a lawyer. But the main idea of this is that you can also create documents with claude design. It's not just websites, animations or slide decks. All right. And now just like that, it has given us a document that we could use with customers.

**29:22** · As long as everything looks good here, this looks like a nice contract and proposal with some very simple terms. Now, you would have to go in and change some of these default numbers that it's pulling in.

**29:34** · And you could even take this over to something like clawed code to create a generator where you just enter some information into a form and it populates these so that somebody on the job could quickly create one of these documents, hand it to the customer, get it signed here, and then get the customer signature as well. Now, this is great.

**29:53** · We've created a website. We've created an ad system. We've created documents, slides. We've pretty much created everything that you would need from a designer or videographer. We've even gone through and used Higsfield to do things that normally you'd need a photographer or a videographer for. But how do we actually start utilizing this stuff? And those are the questions that we answer in our courses, Claude and Claude Code Mastery.

**30:17** · So, I will leave a link to those in the description along with a link to join our community where you get access to all of these courses in our library, but for today, I'm just going to show you how to put all of this in one file system that Claude can talk to. So, on the left hand side, I have my Claude design window open, and on the right hand side, we have a fresh Claude code session. And now, I'm just going to put in a prompt.

### Consolidating Everything Into A Claude Code Repo

**30:41** · I'm just going to tell Claude, I want you to take all of these files that I'm giving you for my design system, my initial website, my documents, the ad video generator, the slide deck, all of it. And I want you to put it into a consolidated repo. And I want the repo to contain our website so that we can quickly go ahead and deploy that website on Netlefi. But I also want it to contain different tools that I can use internally using this repo.

**31:10** · So, we're going to need to build skills so that I can talk to Claude to have it do things for me like create these documents, uh, create video ads, and create slide decks. But these are the starting examples. So, to start exporting these, we're just going to hit share. And then I'm going to hit send to, and we're going to send it to Claude Code. And it's going to give us this prompt right here.

**31:37** · So, let's just copy this prompt and paste it in. And that's just for this service authorization here for this document that we've created. But now I'm going to go back through and I'm going to do this for the rest of them. Like the shingle pitch deck. We're just going to click on it, open it up, share, send to, send to claude code. We'll copy that prompt as well. And we'll just paste in that prompt for all of these. And then I'll even go over to design systems here. and I'll find my design system.

**32:06** · And we can do the same thing here. We can open this up. We can share it. And we can send that one to Claude Code as well. And from here on out, we can basically just use Claude Code to alter and edit these systems. Cloud design gives us a nice prototype. It gives us a good starting point, but now we actually can turn this into a codebase and we can continue implementing and iterating on it. So now it's asking me if it's allowed to use design sync. I'm just going to allow this. Now, it's just asking for some clarification on a few things.

### Iterating On The System In Claude Code

**32:37** · So, I'm just going to answer a few questions that it has for me. Now, I see here that Claude has proposed a plan. So, I'm just going to accept and set to auto mode so that it can complete all of these Claude skills that it's going to create like the Apex document, Apex deck, Apex video ad, Apex lead qualifier, and it's just going to put all of these into this system. And it's also going to set up the website. So everything looks pretty good here. I'm just going to accept. All right. And Claude Code has now finished up our entire directory here.

**33:08** · So as you can see, it's created this design tools directory. We have our design system in here. We have our website and we have our tools within a subdirectory for the decks, the ads, and the documents. And then we also have a Claude skills directory that talks about how to use the document generator, the deck creator, the video ad creator and the lead qualifier that I built in another video for Apex Roofing.

**33:36** · And it also has a netifi and this is what we use to deploy the website. It has a claude md that explains how to use this entire system.

**33:47** · It has a readme, a git ignore, and a launch.json file. And I'm just going to tell it right here plainly to get this up on my Netlefi account. So you will need to set up the Netlefi connector.

**34:00** · Here I have it set up and I also have Higsfield. So we should be able to do the Higsfield CLI to get the images and videos in the future. But Netlefi is what we want to have selected. Uh and then it also says lead qualifier geography. The carried over Apex lead qualifier skill still references a Denver service area.

### Deploying The Website To Netlify In One Prompt

**34:21** · want me to realign it with Kazoo and Portage. So, I'm just going to say yes to both. Let's go ahead and immediately get this deployed using the Netlefi CLI in the website directory and then give me the link to the live website. And also, yes, change the Apex lead qualifier to be for my specific region.

**34:42** · Now, I'm also going to add in another note here for signin because I only want admin users to be able to sign in. So, I've interrupted it with this. These are going to be environment variables that I'm going to set for this project inside of Netlefi in a moment so that we can set which username and password are allowed to sign into this site. All right. And now it's come back and it said that the site was created and it's given me a link to the Netlefi app. So let's go ahead and check it out really quick. And boom, here is our live deployed website. And as you can see, I can scroll through the hovers work.

**35:14** · Clicking to a page loads it in. And now let's see if we can get the admin side of things wired up. So for this next step, I need to head over to Netlefi, get logged in to the dashboard, and click on my project. And then I need to go to project configuration. After that, I should be able to find environment variables right here. So I'll click on environment variables, and I will add a variable. And I'm just going to add them one at a time here. So for this one, it's going to be admin username.

### Wiring The Admin Sign In With Env Variables

**35:42** · And I'll check the box for contains secret values. And I'm going to enter the value here as my email for all of these different deploy contexts. And then I'll hit create variable. So now we have the admin username variable that it can read from. And next I just need to add in another variable for admin password.

**36:04** · Right now it's saying admin signin is not configured yet. So I am going to redeploy the website to make sure that it works. So I'll go back into Netlefi.

**36:12** · I'll go to deploys. And then I see here that it's actually building already right now. So it might just be a little bit longer before the admin signin works because Claude has already triggered a redeploy. I'll just hit sign in again.

**36:25** · And this time it actually pulled through with a test lead as you can see here.

**36:29** · And if I sign out and then we go back to the homepage, I should be able to test this to see if we can get these new leads coming in. So I filled all of this out and now I'm just going to hit get my free quote. And as you can see here, it says request received on their end. Then we'll go back into the admin section.

### Submitting A Test Lead End To End

**36:46** · And as you can see, we've just received this lead, John Smith, and it gives all of their information here. I hope you enjoyed this full claw design tutorial.

**36:55** · And if you want to watch out for more videos just like this one, then definitely hit subscribe and hit the bell icon if you don't want to miss my next video. And if you want extra help implementing this, remember to check out the AI Foundations link in the description below. With that, I will see you in the next