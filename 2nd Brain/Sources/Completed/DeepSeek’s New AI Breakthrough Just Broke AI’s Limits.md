---
title: "DeepSeek’s New AI Breakthrough Just Broke AI’s Limits"
source: "https://www.youtube.com/watch?v=V7GBRPf7Zy8"
author:
  - "[[AI Revolution]]"
published: 2026-07-04
created: 2026-07-04
description: "DeepSeek just upgraded V4 with DSpark, and this is not about making the model smarter. It is about making AI faster, cheaper, harder to overload, and easier to serve at massive scale. This may be one"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=V7GBRPf7Zy8)

DeepSeek just upgraded V4 with DSpark, and this is not about making the model smarter. It is about making AI faster, cheaper, harder to overload, and easier to serve at massive scale. This may be one of the most important AI breakthroughs people underestimate.  
  
📩 Brand Deals & Partnerships: collabs@nouralabs.com  
✉ General Inquiries: airevolutionofficial@gmail.com  
  
📌 What You’ll See:  
DeepSeek V4 gets the new DSpark upgrade  
SOURCE: https://eu.36kr.com/en/p/3871135542416645  
DSpark uses speculative decoding to speed up AI replies  
SOURCE: https://github.com/deepseek-ai/DeepSpec/blob/main/DSpark\_paper.pdf  
V4 Flash and V4 Pro get major live traffic speed gains  
SOURCE: https://cryptobriefing.com/deepseek-dspark-faster-inference/  
DeepSpec is open-sourced with DSpark support  
SOURCE: https://github.com/deepseek-ai/DeepSpec  
DeepSeek-V4-Pro-DSpark is available on Hugging Face  
SOURCE: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-DSpark  
  
🚨 Why It Matters  
This is bigger than one DeepSeek update. The AI race is moving from simply building smarter models to making powerful models fast, cheap, stable, and scalable enough for real users and real agents to use all day.  
  
#ai #deepseek #dspark  
  
Timestamps:  
00:00 - Intro  
00:40 - The Speed Claim  
01:37 - How It Works  
05:01 - The Innovation  
11:05 - The Real-World Results

## Transcript

### Intro

**0:01** · \[music\] Deepseek just upgraded V4 and this is the kind of AI breakthrough most people will underestimate at first because it doesn't make the model more intelligent. It makes the whole system faster, cheaper, and much harder to overload. And that's huge because a smarter model is useless if it's too slow, too expensive, or too hard to serve. DSpark is deepseek attacking the part of AI that actually decides whether these systems can scale in the real world. All right, so they updated V4 with something called DSpark.

**0:30** · And the point is to make the model respond faster, make it cheaper to serve, and make the same hardware handle more users. And that's where the AI race is \[music\] moving now. Deepseek says DSpark can increase per user response speeds by up to 85%. On V4 Flash, the gain is 60 to 85%. On V4 Pro, it's 57 to 78%. And this wasn't only a lab test. Deepseek says DSpark has already been deployed under live user traffic.

### The Speed Claim

**1:00** · So the headline here is that DeepSseek may have found a better way to make powerful models feel faster and cost less to run. Modern language models still generate text in a slook way at the system level. They produce one token, then another token, then another token. Every token depends on the previous ones. So long answers create visible waiting time. And when millions of users hit the model at once, the hardware gets squeezed. Deep Seek calls this one of the primary bottlenecks in production AI serving.

**1:32** · Low GPU utilization, high user perceived waiting time, and bad latency. The trick DSpark builds on is called speculative decoding. And the easiest way to understand it is this. Instead of making the big model write the answer one tiny piece at a time, you bring in a smaller helper model to quickly draft the next few pieces. Then the big model checks that draft. If the draft is good, the system keeps those tokens and moves forward faster. If part of the draft is wrong, the big model rejects that part and fixes the answer from there.

### How It Works

**2:02** · So the smaller model isn't replacing the main model. It's more like a fast assistant that says, I think the next few tokens are probably this. And the big model says, yes, keep going. Or no, stop here.

**2:16** · That's why this can speed things up without changing what V4 is actually supposed to say. The final answer still belongs to the big model. DSpark is just trying to get there with fewer slow steps. But the older versions of this idea had a problem. Some helper models draft one token at a time. That makes the draft cleaner because each token knows what came before it. But then the helper model is also slow, so you lose some of the speed advantage. Other helper models draft many tokens at the same time. That's much faster.

**2:45** · But it creates a different problem. the later tokens are guessed before the system fully knows what the earlier guest tokens became. So the beginning of the draft can be strong but the ending starts getting weaker. That problem is called suffix decay. But in normal language it just means the end of the draft starts falling apart. Deepseek gives a simple example in the paper. If the answer could continue as of course or no problem, a fully parallel draft model might mix the two and produce something like of problem or no course.

**3:17** · It's not that V4 would say that. It's that the helper model is guessing several positions at once, so it can accidentally combine two different possible paths. DSpark is Deepseek's attempt to fix that. It still lets the helper model draft quickly, but after that fast draft, DSpark adds a small correction layer that helps the later tokens line up with the earlier ones.

**3:40** · Deepse calls this semi-auto reggressive generation, but the simple version is this. DS-spark keeps the fast part fast, then adds just enough sequence awareness so the draft doesn't become a bunch of disconnected guesses. So instead of choosing between speed and coherence, DS-spark tries to get both. The paper describes two ways to do this. One is called a marov head and one is called an RNN head. The marov head is the simpler one.

**4:07** · It mostly looks at the previous token and asks based on that token, what next token makes sense? that keeps it cheap and easy to deploy. The RNN head can remember more of the draft, but \[music\] the improvement was small and it's more complicated to run in production. So, DeepSeek uses the simpler Markoff head as the default.

**4:26** · Then comes the second part of D-Spark, and this is probably the most important part for real world AI because drafting more tokens isn't always better. If the helper model guesses five or six tokens, but the big model only accepts the first two, then the system wasted time checking the rest. And when the platform is under heavy traffic, that waste matters. Every useless token being checked by the big model takes up capacity that could have served another user. So, DSpark doesn't only ask how many tokens can we draft.

**4:55** · It asks which tokens are actually worth checking right now. That's confidence scheduled verification. DSpark gives each \[music\] drafted token a confidence score.

### The Innovation

**5:07** · Basically, it estimates how likely that token is to survive the big model's check. Then the system decides how much of the draft is worth sending to the big model. \[music\] When traffic is light, DSpark can afford to check more tokens.

**5:20** · If the GPU has spare room, checking a few extra guesses isn't a big deal. But when traffic is heavy, DSpark becomes more selective. It cuts off the weaker end of the draft before those tokens waste capacity. This is the part that makes DSpark feel less like a normal model trick and more like serving infrastructure. It isn't only trying to generate faster in a clean benchmark.

**5:42** · It's watching how busy \[music\] the system is, how much room the hardware has, and how much checking is actually worth doing. Deepseekuler uses throughput profiles for the engine. In simple terms, the system already has a map of how the hardware behaves under different loads. So, DSpark can decide when it should spend more compute checking longer drafts and when it should be stricter and keep the batch smaller. And in production, \[music\] it does this without making the GPU sit around waiting. Theuler runs in a way that fits into the serving pipeline.

**6:10** · So, the hardware keeps moving while DSpark decides which draft tokens \[music\] are worth checking. That sounds technical, but the takeaway is simple. DSpark wasn't built only to look good in a research demo. It was built for real online AI traffic and that's why the results are interesting. In offline benchmarks, DeepSeek tested DSpark across math code and daily chat. \[music\] The target models included Quen 3 at 4 billion, 8 billion, and 14 billion parameters plus Google DeepMind's Gemma 412 \[music\] billion.

**6:43** · The baselines were Eagle 3 and Dlash. Across Quinn 3, 4 billion, 8 billion, and 14 \[music\] billion, DSpark improved the average accepted draft length over Eagle 3 by 30.9%, 26.7% and 30%. Against Dlash, the gains were 16.3%, 18.4%, \[music\] and 18.3%. That accepted draftlength phrase sounds dry, but \[music\] it's actually the key metric here. It means DS-spark's guesses were more often approved by the main model.

**7:17** · \[music\] And when more guesses get approved, the big model can move forward faster instead of doing another slow token by token step. \[music\] The pattern stayed similar on larger Quen models.

**7:27** · And it also carried over to Gemma. So this wasn't only a deepseek specific trick that works on one model family.

**7:34** · The domain differences are important, too. Math and code naturally work better for this kind of method because the \[music\] next tokens are usually more predictable. If the model is writing code, there are fewer valid directions the answer can take. But open-ended chat is messier because there are many possible ways a sentence can continue.

**7:53** · That's exactly why DSpark's adaptive checking matters. Code can often support a longer draft. Chat may need the system to be more careful. DSpark doesn't treat every request like the same problem.

**8:03** · Deepseek also looked at why parallel drafters can sometimes beat step-by-step drafters, which sounds weird at first.

**8:10** · Normally, you would expect the careful step-by-step method to be more accurate, but in speculative decoding, the first drafted token is extremely important. If the first token gets rejected, the whole draft block dies right there. Parallel drafters can be stronger on that first token because they can use deeper helper models without paying the same step-by-step cost. In the Quen 34 billion analysis, DFlash started higher than Eagle 3 at the first token, like 0.88 versus 0.81 on math and 0.72 versus 0.53 on chat.

**8:45** · But later, Dlash started to decay because its later guesses were less connected. Eagle 3 stayed more stable deeper in the sequence, but started weaker. DS-spark combines both advantages. It starts strong like a parallel drafter, but it has enough sequence awareness to stop the end of the draft from falling apart too quickly. Deepseek also tested different draft lengths across 4, 8, 12, and 16.

**9:13** · DSpark beat Dlash at every length, and the gap became bigger as the drafts got longer. Around proposal length seven, DSpark improved accepted length over Dlash by 16% on math, 15% on code, and 18% on chat. Around proposal length 15, those gains expanded to 30% on math, 26% on code, and 22% on chat. That matters because longer drafts are where weaker parallel systems usually start breaking down.

**9:43** · DSpark handles them better because the guesses are more connected, not just longer. And the latency overhead was tiny. At batch size 128 across context lengths from 512 to 4,96 tokens, scaling the draft length from 4 to 16 added only about 0.2 to 1.3% full round latency over Dlash. So Deepseek is basically saying we can draft more, get more of the draft accepted, and add almost no extra delay.

**10:13** · Then Deepseek tested the confidence part separately. \[music\] When DSpark became more selective about which tokens to check, acceptance rates jumped. Chat went from 45.7% to 95.7%.

**10:27** · Math went from 76.9 to 92.5.

**10:31** · Code went from 67.6 to 92. In simple \[music\] terms, DSpark got much better at avoiding bad guesses before they wasted time. But a fixed confidence cutoff is still not enough. A token that's worth checking when the system is quiet might not be worth checking when the system is packed \[music\] with users. So, DeepSeek calibrated the confidence scores using sequential temperature scaling, reducing expected calibration error to around 1%.

**10:58** · Basically, the system needed those confidence numbers to be accurate enough to make real scheduling decisions. Now, the live traffic results are where this becomes more than benchmark talk.

### The Real-World Results

**11:09** · Deepseek compared DSpark 5 with maximum draft length 5 against MTP1 the older production baseline. MTP1 was basically a single token production setup because older multi-token drafting could hurt throughput under heavy traffic. DSpark replaced that 2 weeks after the DeepSeek V4 preview release for V4 flash at an 80 tokens per second per user target.

**11:33** · DSpark improved aggregate throughput by 51%. At the stricter 120 tokens per second target, the baseline was near its limit, while DSpark showed a nominal 661% higher aggregate throughput.

**11:47** · Deepseek treats that more as evidence that DSpark reaches a performance tier the old baseline couldn't really support. For V4 Pro, the same pattern appeared. At 35 tokens per second per user, DSpark improved aggregate throughput by 52%. At 50 tokens per second, it showed a nominal 406% advantage because MTP1 again collapsed into a low concurrency regime. At match system capacity, DSpark made per user generation 57 to 78% faster on Pro and 60 to 85% faster on flash.

**12:20** · This is why the lower cost, lower chip strain angle matters. If a single GPU previously handled 100 user queries, \[music\] an 85% efficiency gain could mean something closer to 185 queries. As a simplified

**12:38** · example, that doesn't mean every deployment doubles capacity, but it shows why inference optimization is becoming such a big deal, especially in China, where access to the most advanced chips is restricted by US export controls. Deepseek isn't the only Chinese company talking about this. 10 cent said inference efficiency has become a bottleneck for large-scale AI deployment on weaker hardware and it has been working on attention mechanisms, asynchronous \[music\] compute communication, and memory caching.

**13:08** · Xiaomi's AI team also said its MIMO V2.5 Pro ultra speed model can generate more than 1,000 tokens per second, one of the fastest speeds being claimed in the industry. So the bigger story is that Chinese AI labs aren't only competing on model intelligence anymore. They're competing on how cheaply, quickly, and efficiently they can serve models at scale. Deepseek also open- source the research. DSpark is part of a bigger \[music\] open- source stack called DeepSpec released on GitHub and HuggingFace with work done together with PKing University.

**13:40** · DeepSpec includes \[music\] tools for data preparation, training, evaluation, and built-in support for DSpark, \[music\] Dlash, and Eagle 3. The supported target model families currently include Quen 3 and Gemma with evaluation across data sets like GSM 8K, Math 500, AIM 25, Human Evil, MBPP, Live Code Bench, MTBench, Alpaca, and Arena Hard V2. But it's not a tiny plug-and-play toy.

**14:09** · Even the default Quen 34 billion setup can require around 38 terabytes of target cache and the default setup is built around a single node 8GPU environment.

**14:22** · So yes, it's open- source, but it's still serious infrastructure work. This isn't Deep Seek saying here is a new brain. It's Deepseek saying here is a better nervous system for serving the brain. The model isn't suddenly more capable. It doesn't change the intelligence of V4 in the normal benchmark sense. But it can make V4 feel \[music\] faster, serve more users, waste less verification compute, and push the throughput versus latency frontier into a better place. And in this phase of AI, that's a major breakthrough.

**14:53** · Because the next bottleneck isn't only who has the biggest model. It's who can make advanced models cheap, fast, and stable enough for real people and real agents to use all day. That's where DSpark lands. Not louder, not flashier, just faster, cheaper, and much harder to ignore.