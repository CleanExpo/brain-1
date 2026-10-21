---
title: "You Should Be Using Jev’s Browser Agent, Here’s Why"
source: "https://www.youtube.com/watch?v=zac3kEUwIlg"
author:
  - "[[Simon Scrapes]]"
published: 2026-10-09
created: 2026-10-21
description: "🚀Join the Agentic Academy: https://skool.com/scrapesGrab the Jev Browser doc here: https://skool.com/scrapesai👀 Get Customers from ChatGPT: https://dub.sh/rankspot-ytDon't miss the next build - h"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=zac3kEUwIlg)

🚀Join the Agentic Academy: https://skool.com/scrapes  
Grab the Jev Browser doc here: https://skool.com/scrapesai  
👀 Get Customers from ChatGPT: https://dub.sh/rankspot-yt  
Don't miss the next build - https://www.youtube.com/@simonscrapes?sub\_confirmation=1  
  
Traditional browser agents are slow, often taking 10-20 minutes for a simple task. In this video, I'll show you how to use Jev's Browser Agent to make decisions in a fraction of a second. We'll cover how it works by combining Jev's fast classification with Claude's reasoning, and I'll walk you through building your own with a single prompt.  
  
00:00 - The Problem With Browser Agents  
02:06 - The Trick To Making It Fast  
07:28 - Building Your Own Agent  
09:08 - Where This Approach Fails  
11:47 - Recap  
  
#jevbrowser #claudecodetutorial #jev

## Transcript

### The Problem With Browser Agents

**0:00** · Browser agents have always been terrible. A 2-minute job for you as a person often takes 10 to 20 minutes using them, which means you may as well do the task yourself. But with Jev, when you set it up correctly, it's totally different. Every click can be decided in about a third of a second. And there's a multitude of brilliant examples showing it in action on a browser, people driving search with their voice, people navigating the web and posting from Twitter. And it was so good that even browser.com, which is infrastructure for agents to browse the web, rebuilt their agent on it and did a successful Google flight search in just 7 seconds.

**0:30** · So this video will show you how they work and how to build your own in less than 15 minutes. So firstly then, how do they actually work? Well, Jev is a judgment model built by the founder who helped build the methods behind chatbt at OpenAI. So you're going to give it some text as the input which they call the state and you're also going to give it a question or a list of questions and it gives back an answer from options that you've defined plus how sure it is about the answer.

**0:55** · So it can't chat and it can't write a word as the output but it gives you the probabilities that your answer is the right answer to those questions as well as a confidence and that is why it's about 4 cents per million tokens in and the output is completely free and it can basically answer in a fraction of a second. It can take thousands of decisions in just seconds. So three kinds of question are possible to send to Jev. We've got yes or no questions which they call a null.

**1:19** · We've got pick one from a list that you give it which is a choice or we've got a score which is a scale that you describe in different words. And the way to choose between those three is to basically ask what you actually need to do with the answer. So yes or no decisions are whether you need to take an action or not after it. A choice is when you want to route it based on the answer. Say you want to route that query to a specific team or use a score when you want to sort that data by the score or by the outputs there. And by the way, it doesn't replace Claude. Type safe say that it's terrible at reasoning and anything that needs writing because it doesn't output any text, right?

**1:50** · So Jev makes thousands of small calls, also known as a classifier, and Claude thinks, writes, and validates the responses from Jev. So we can basically use them together really well. And we use Jev for those thousands of questions that we need answered really quickly and cheaply. So given all that information, I personally found it really difficult to understand at first how that works with a browser that has to read a dynamic UI, a different web page every time and how Jev could play any part of that. How is this navigating a browser?

### The Trick To Making It Fast

**2:18** · But here's the trick that makes a browser agent fast by using Jev. So yes, you are passing in dynamic data and asking questions about what it's seeing on the page. So we're going to combine a few different tools. The first of which is Playright or you will also see later that you can use Jev ultraast which is an open source framework built behind browser.com and Playright or Jev ultraast is just a tool for driving chrome from code and it's going to write down everything you could interact with on that page. So they're then going to get numbered and passed into Jev. So number one might be a link to pricing.

**2:46** · Number two is a button to start a free trial. Number three is a text input box for entering your email address for example. And we might have up to a hundred items that are passed in as the inputs into Jev. And the fact it's taking it in as data is the exact reason this is way faster than the other methods. There's no screenshots, no pixels to load and no thinking. It just decides against the question set what to answer based on the inputs or the different numbers on the page. So it might recognize on this page that this is a cookie banner and actually we should click accept to proceed to the next step. So the way this manifests itself is Jev is going to get asked two choice questions in a single call.

**3:17** · So on a given web page we've got firstly what to do. So what is the action type? Is it to click, type, select, scroll down, scroll up, wait? Is it done or is it blocked? So again, think of that as your action set of all the things that you can do on a given web page. And then secondly, the question is going to be which numbered element to do that to or maybe there's actually not the correct element. So we give it an out or a none at all option. So the webpage data is fed into Jev with those two questions against it.

**3:47** · And the goal you typed in or spoke is assessed against those questions. Now there might be more granular questions that ask about the data but that's effectively the essence of it which is why it can run so quickly. Both of the answers to those questions will come back with a confidence and if both are above the confidence level that we've set let's say it's 0.7 then playright or Jev ultraast is actually going to accept that and take the action. For example, it's going to do the click on the page wait for a fraction of a second for the page to actually settle and reload and then it's going to read all that data into that again and Jev is going to get the new list of elements with the same set of questions passed back in.

**4:19** · And this is a really important distinction to make that it knows to do that action and doesn't take any AI after that because we define executable scripts using the type safe skill as part of the input plan. So it's just going to run against those scripts. It's pure code, no AI. It's very deterministic. So the sequence then would be plan with Claude, collect data from the page using playright or Jev ultraast or something else. We're going to send all the questions to Jev against an input state.

**4:46** · And for example, in this case, our input state is each page of the browser with the numbered elements. We're then going to receive the answers from Jev into our executable scripts or our code. And then we're going to use those scripts to actually process the answers. We might do some verification with Claude, but that is effectively the full process to go from a given goal to an output using Jeff really, really quickly. And then it's going to continue to loop around on each input stage. So once we've clicked the back button, we then read in the new elements, which is effectively the new input state for the question set.

**5:12** · And where Claude comes in is if either the confidence level comes back below our acceptance level, below that 0.7, or Jev says it's blocked, then basically it's going to stop. Claude is then able to add an element of reasoning into it, assess against our goal, what has actually happened so far, and then either send back to Jev with a new set of questions or actually get Claude or another LLM to help. And then if the action type is something like typing text in, typing your email address in, then Jev's picked the box, but it can't actually write what goes in it. So the text is either going to come from the goal if it's in there.

**5:40** · Otherwise, Claude is actually going to intervene and write that text that they need to enter into that box. And you've probably noticed that in this whole loop, that's the only part where writing is actually required.

**5:51** · Hence why it can work so quickly through the other decisions. And crucially, when Jev says it's done, the runner together, Claude code, and Jev is not going to believe it. So we're going to hand it back to Claude at that point. And even the browser use team themselves say in their own readme that done or the definition of done needs that independent verification check which we use claude for. Now I actually went ahead and built out my own little tool here using jev as well as claude with a UI so we could see exactly what was happening here.

**6:16** · So this goes to any SAS flow and basically goes to the website, uses Jev to achieve the goal on the website using Jev ultraast in the background and is able to screenshot and document all different SAS onboarding flows or pricing pages or blog pages, anything you want. Basically grab any different flow from a given website. And you don't strictly need this dynamic page where you can watch it happen, but what we're going to do is choose the number of flows that we want it to assess. Give it a goal.

**6:39** · Pricing pages with annual toggles for SAS tools. is going to go and do some research and then let us decide exactly what we want to go and screenshot so that we can then use that as inspiration for our own app for example. So you can see with the pricing pages with annual toggles for SAS tools we've got all these different SAS tools that's identified here. You can add your own or you can start the five flows. It's going to open independent browsers again using Jev ultraast in the background here. We're going to see it start to navigate through those different flows to find the pricing pages in the different tools. And you can see how quickly it's actually navigating through those pages and that's because it's using Jev ultraast in the background.

**7:09** · Now for browseruse.com specifically, they actually documented that on the Google flights run, the number of browser calls using this method dropped from 1,092 to 101. So basically 10% of the previous amount by using this combined method, cheap and fast LLM plus jev for the actual deterministic decisions on a web page. Now, how do you actually build something like this yourself? Well, we can just get claw code to do it with the right skill and prompt and it's going to literally take you about 5 minutes. So two things you'll need first. The first is a type- safe key in yourv file.

### Building Your Own Agent

**7:39** · And the second links heavily to that type safe skill or the jev skill effectively.

**7:46** · And the skill matters here because it's what tells Claude how to word the questions that get passed to Jev and batch them in one call to optimize for what Jev expects to make the calls happen really quickly. And then for the actual prompt or plan, you can grab this down below in the description for free.

**8:00** · And this will help you build out exactly what you saw today, the grab any flow from the web UX that you saw, as well as the flow that combines Claude and Jeff together to achieve that goal. And you can see this has got a full breakdown of the plan after I'd entered a prompt to tell it what exactly I wanted to achieve. And I based this demo on what I saw from Omar on Twitter doing exactly this. He didn't give away the code, but decided to actually try and build this myself. And it literally took about 20 minutes using claw code, which was quite incredible.

**8:24** · You can see the full plan contains screenshots of the video so that it can replicate almost identically exactly what was shown on Twitter as well as the different build phases that allow claw code to go and build it but also make sure that it's actually sending the API request to the Jev model. Now in this example we've used the Jev ultraast library to run that web search instead of playright which has saved us the setup time to achieve the same result. So you can do this with playright or you can actually keep the prompt with jev ultraast and just go and use that tool there. Now, from this plan running on Opus 5.5, you'll have a working browser agent from one prompt.

**8:55** · And all of this was built as part of the feedback inside our school community where we combine builds like this with Jev and with Claude and post the results so you get to play around with them and use them. So, you get the prompts, the bits that broke, the bits that were more difficult, and the links in the description below if you want to check that out. Right now, let's quickly touch on where it's not so good. Because on the surface, this looks like a perfect demo of everything working incredibly smoothly. But even when you're using Jev Ultraast as the browser layer here, you're going to get stuck in a few of these traps when you're using these browser agents. So, I want to precurs this by saying that it's certainly not magic.

### Where This Approach Fails

**9:25** · It looks like it works perfectly all the time. But I hit all of these issues whilst I was testing them. And all of them required extra questions to be added to the Jev request. It required thinking. It required iterations on this design. So, you might have to do the same, too. And all of those things, I guess, make this flow a little bit more deterministic than you'd like it to be.

**9:42** · You'd expect it to just receive a goal, understand how to tackle a cookie banner, but actually in reality, a lot of the time it fails on those kind of steps, and you got to teach it how to not do that. So, the first thing is actually those cookie banners. Is that consent popup? But we can fix this just by telling it actually accept cookies if asked. This should just be a yes, no. Is this a cookie banner? Is this a manage preferences banner? Yes or no? If it is, then the script should actually enforce the approve or accept on that. The second thing is like iframes and file uploads on a page. So if you're using something like playright, it's not going to be able to see inside those embedded frames.

**10:13** · So a payment form or an embedded signup form is basically going to be invisible to the inputs of Jev. Same for things like upload buttons. And even browser use which has the infrastructure for this list these as out of scope for these agents for now. Then the next one is a false positive. For example, here I've asked this to visit 10 blog pages on four AI search visibility specialist sites to basically retrieve the last 10 blog posts that they've done and screenshot those.

**10:38** · This was just an example to test for my other business, Rankspot.ai, which helps you effectively get recommended on Chat GPT by taking automated actions on your behalf. I wanted to understand and assess the competitor landscape. But you can see here we've got the false positive. It says it's done. It took 77 seconds and 10 pages were complete. So, it's got 10 different pages listed here, and some of them are blog pages. In fact, this one, it looks like none of them have been achieved as actual blog pages.

**11:04** · You can see it continues to click through and view different pages until it finally finds something like an actual blog page. But you can see that when we get to the end of the flow in that whole set of screenshots there, we probably had one or two blog pages that were actually documented. So, this is like a false done where Jeff said it was done on a page that was actually an error, for example. So, this is where Claude's final check should come in. you should actually send those back into Claude and understand if the output or the goal has actually been achieved against the question set and the inputs. And then the final one is memory. So basically, it's only going to see the last five actions it took.

**11:35** · So when we've got here 39 different tasks, then it actually may get a little bit lost in what it's trying to do on its way to a given goal.

**11:42** · It needs the goals to be kept short and basically chained. So it's one goal per page or per form. Now, all those limitations being said, this is still incredibly useful and a massive step forward from what browser agents were like before. If you've ever used them inside something like Claude, you'll know how painful it was to achieve a simple task. This is a massive step in the right direction. Thanks for watching.