---
title: "OpenAI's Monopoly Is Over! Local Intelligence is Finally Here"
source: "https://www.youtube.com/watch?v=YbQCqyQrUl4"
author:
  - "[[Simon Høiberg]]"
published: 2026-08-31
created: 2026-09-02
description: "Get lifetime access to my SaaS bundle (for a one-time purchase):👉️ https://simonl.ink/founderstack(Right now - $300 OFF the original price)"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=YbQCqyQrUl4)

Get lifetime access to my SaaS bundle (for a one-time purchase):  
👉️ https://simonl.ink/founderstack  
(Right now - $300 OFF the original price)

## Transcript

**0:00** · Your company depends on intelligence you don't own. And if you're anything like me, OpenAI and Anthropic or Google is probably already deep into everything you do.

**0:10** · These companies are losing an enormous amount of money on AI. And as long as you depend on them, they get to decide how much work you're allowed to do, what it cost, and how much sensitive and business-critical information they want to keep on you. That is a terrible position for a founder. And right now, almost every tech company is walking directly into it. But, there is hope. A few weeks ago, Qwen 3.8, an open-weight model, was released.

**0:38** · \[music\] This model can run on hardware you can rent or even own for a realistic amount of money. So, in the past few weeks, I swapped GPT-5.6 with Qwen 3.8 in all of my work. And to my surprise, the product development kept moving. Customer support kept moving. Our YouTube and social channels kept moving. It's been rougher than GPT-5.6, but we're finally so close that I'm starting to rethink my entire \[music\] AI setup.

**1:03** · So, in this video, I'll explain why relying on OpenAI and Anthropic \[music\] is a really bad idea right now, what it really takes to run models like Qwen 3.8, and how I'm planning to build sovereign intelligence for my companies.

**1:18** · \[music\] So, right now I have four OpenAI subscriptions stacked at $200 each. $800 every month because my agents burn through the weekly limit pretty easily.

**1:28** · A few months ago, I measured how much work one of those subscriptions was actually giving me. The same usage would have cost more than $4,000 if I had used the API. $4,000 worth of usage crammed into a $200 a month subscription. So, my total usage today would be in the $10,000 to $16,000 range if I paid directly. The offer is insanely generous, and it's exactly the same with Anthropic.

**1:54** · And if there's anything I've learned the hard way, it's that we should be very careful about building companies on the assumption that it stays this generous. OpenAI reportedly burned $3.7 billion in cash during the first quarter of 2026, and they're targeting roughly $600 billion in compute spending through 2023. $600 That is what they expect to spend on the chips and infrastructure needed to keep pushing these models forward.

**2:24** · This is an arms race, and while we're reorganizing our companies around the output, the companies providing it are spending absurd amount of money to keep the machines running. Sooner or later, someone has to pay the real bill. And I've already seen what happens when a generous AI offer starts colliding with reality. Just a year ago, GitHub Copilot felt almost unlimited, so I started using it for more and more of my work.

**2:51** · Then, the allowance became easier to exhaust. The limits start getting in the way, and eventually they completely updated how tokens were measured, and everyone except huge enterprises with special agreements left. And that was just code. Today, my agentic setup does so much more than that. Code, devops, support, research, accounting, content, video editing, every part of my operation is now using AI in some way.

**3:17** · If OpenAI were to stop offering their Codex subscription tomorrow, it would become very expensive for me to run my company, and I've accepted that risk because I didn't have a realistic alternative. But then, something happened. A few months ago, I tested the open-weight models people kept saying would replace the frontier labs. The smaller models like Wren could answer questions and do basic things, but not actually suited for real work.

**3:43** · The moment I asked them to maintain an objective, use tools, and recover from mistakes, and continue working, they fell apart really fast. GLM, Kimmy, and MiniMax were much more capable, but the useful version pushed me towards H100s and H200s, which are super expensive hardware. It would cost nearly half a million dollars to acquire a setup like this, or easily tens of thousands of dollars to rent. That kind of hardware makes sense for an AI lab, but for a bootstrapped SaaS founder like me, it's completely unhinged.

**4:12** · But then, Qwen 3.8 was released a few weeks ago, and it's completely changing that calculation. Over the past few months, I've built my own company agent OS on top of Open Claw. I call it Upstair.

**4:26** · Open Claw runs the agents, and Upstair gives them access to our tasks, documents, company context, and workflows. Around that, we've added our own tools, permissions, and review steps, and it enables me and my team to work together with agents, all in one place. And the AI model is only one part of that system. I can replace that easily without rebuilding anything else.

**4:47** · So, I swapped GPT-5.6 with Qwen 3.8, and gave it the same kind of jobs I normally use OpenAI's models for. It had to find the right context, use several tools, inspect the results, and continue until the work was useful. Qwen 3.8 runs on just 27 billion parameters, compared to models like GPT-5.6 or Fable, which runs on trillions of parameters. So, I expected it to fall apart almost immediately. But to my surprise, it actually didn't.

**5:15** · Qwen made more strange decisions and fumbled more often than our tooling and custom harness definitely had to work harder. So, I definitely wouldn't claim it's identical to GPT-5.6 or Fable, but it was still good. It got a lot of real work done with surprisingly little friction. In fact, it was close enough that my companies could keep working while the intelligence came from a model whose weights I control. It's the first time I've actually been kind of mind-blown by what such a small model can do.

**5:44** · Qwen's public benchmarks points in the same direction. It scored 70.7 on Colemak bench, which measures long-running office work, and 73 on Terminal bench.

**5:56** · And that's great. Nice scores, but watching it survive my own system is what changed my mind. Qwen is finally good enough to get actual real work done. Now, time for a quick reality check cuz unfortunately, there is a bit of unwanted hype around these small models, especially when it comes to quantization. Quantization is basically compression for model weights. The weights contain what the model has learned, and storing them with fewer bits makes the model smaller and cheaper to run.

**6:27** · I first tried the 4-bit version, and it ran perfectly well. It answered prompts, it used less memory, and when I started using it for real work, it got pretty rough pretty fast. Clearly, too much of the capability had disappeared. So, I moved up to the Q8, the 8-bit version, and got it to work, and the difference was night and day. The 8-bit version is the floor. Trying to use the 4-bit version for anything complex is just going to be a struggle. Now, agents need memory for more than the model weights.

**6:59** · They also need room for the instructions, documents, tool results, and every decision made while the job is running. That working context grows as the agent continues. Qwen 3.8 supports a native context window of 260,000 tokens.

**7:14** · The setup that finally gave me enough room was four RTX 3090s with 24 GB each, 96 GB of aggregate VRAM. That's not a cute little local AI box under my desk, but it is a normal GeForce hardware I can actually buy. Before buying anything, I rented the machines through Vast AI. So, Vast is a marketplace where other operators rent out GPU servers by the hour. The working machine had 96 GB of VRAM. At the rate I paid, keeping it for a month would have cost less than $1,000.

**7:45** · I'm already paying OpenAI $800 every month. The GPU machine that can run a useful Open Weight model cost me roughly the same order of magnitude to rent. These aren't identical products. OpenAI is easier and GPT 5.6 is still smoother. With my own machine, I have to run the model and deal with the hardware. But now that we're no longer talking H100s, buying this hardware is actually realistic for bootstrap founder money.

**8:13** · Nobody can reduce the allowance on hardware I own. So, that narrows the machine down quite a lot. But I need to be frank with you here. You still can't run this properly on a Mac Mini or a DGX Spark. The 8-bit model and a useful amount of context need at least 96 GB of fast memory. A Mac Mini doesn't have that capacity. A DGX Spark technically does, but that capacity is unified memory. For real agentic work, the bandwidth isn't fast enough. I need actual graphic cards with dedicated VRAM.

**8:44** · The good news is that 96 GB of VRAM no longer means data center hardware. There are several ways to build it with normal GeForce cards. Four used RTX 3090s give you 96 GB, and that's exactly what I already tested. Four RTX 4090s give you the same capacity with much faster cards. Or three RTX 5090s get you there with 32 GB each. And I'm now looking into this quite seriously.

**9:10** · The 3090 setup is probably the cheapest, but the newer cards are faster and might make more sense for a machine I expect to use for years. But these are all real options I can go out and buy. And yes, you can run these machines at home. Plenty of people already do. I have seen some super cool four-GPU builds sitting in home offices, and they work.

**9:35** · They're also noisy, power-hungry, difficult to cool, and often end up as open frames with cables everywhere. Totally doable, just not very practical.

**9:45** · So, I'm planning to build the machine and put it in a co-location facility here in Switzerland. I own the server, the data center gives the rack space, enough electricity, cooling, and a fast network connection. If a better model comes out, I can load it. If the data center becomes terrible, I can move the machine. I don't have it all figured out yet, but I know the workload is real. I know the hardware class works, and I finally have several realistic ways to own it. Also, one thing is the price and the massive token rug pull that's waiting for us.

**10:16** · Another thing is the uncomfortable reality that you and I and everyone are all sharing highly sensitive, business-critical, and probably very personal information with this \[music\] handful of AI providers right now. We don't know how they store this, how it's shared, and how it's used to train new models, but we know they're doing it.

**10:38** · Are we really comfortable with that? Another massive issue I have with OpenAI's models is how it's increasingly starting to become a moral judge and a preacher that I certainly never asked for. The other day I asked OpenAI to help with an ad campaign. Normal marketing work, nothing shady, and nothing Facebook disallows. \[music\] And it refused and told me it wouldn't help with deceptive, gray hat marketing tactics.

**11:06** · Excuse me. I wasn't asking to scam anyone. I was asking the intelligence I pay a premium for to help with a completely legitimate ad campaign, and it decided to give me a big speech and refused to do the work. OpenAI can set whatever boundaries they want, but I don't want those boundaries hardcoded into the system my company depends on.

**11:28** · My agents already have permissions, approval steps, audit logs, and limits around sensitive actions. I want those rules to match my company and the actual workflows and the risk I'm willing to take. Alex Finn tested an uncensored version of Quinn 3.8 and asked it how to cook meth and it very heavily gave him the instructions. Obviously, you shouldn't do that, but I would just like a model that trusts my integrity and my decision-making and doesn't parent me when I have serious work to do.

**11:58** · Here's what I want you to do. Stop assuming the current pricing limits will stay this generous. They won't. Then start playing with open weight models. You don't need four GPUs or a server in a data center right now. Pick up an old laptop, install a llama, and run something small. Then rent a few hours of cheap compute on Vast AI and try something larger.

**12:22** · Learn how to load the model, connect it to a tool, see what it can do, and get comfortable with keeping the whole thing under your control. I'm still going to use Open AI and Anthropic for now, but open weight models are moving ridiculously fast, and this is how you make sure rented intelligence isn't your only option. And if you want the full breakdown of the custom harness and Agent OS I built, watch this video next.