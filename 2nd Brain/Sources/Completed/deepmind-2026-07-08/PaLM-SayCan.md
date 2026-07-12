---
title: "PaLM-SayCan"
source: "https://sites.research.google/palm-saycan?utm_source=deepmind.google&utm_medium=referral&utm_campaign=gdm&utm_content=/"
author:
published:
created: 2026-07-08
description: "Google Research and Everyday Robots are using machine learning and natural language understanding to better interact with helper robots."
tags:
  - "clippings"
---
## Using language to better interact with helper robots.

[Google Research](https://g.co/robotics) and [Everyday Robots](https://everydayrobots.com/) are bringing together cutting‑edge, natural language research with robots that can learn.

[![Google Research](https://lh3.googleusercontent.com/Ah6YZDSG2ej5GImu-PT48cTxA9BcOhCnO9xj20XhUvmICs81-i_Haa64skG1CP3Dkx3g1-aNzV7IlYeNXYrugIF8Hrz4iXu7jW0RWnqUFwg3al3B_Qc=w130-rp)](https://g.co/robotics)

[![Everyday Robots](https://lh3.googleusercontent.com/J6Y1jUJRsadWNw2duOVrpyfK_ofmg7usBDOmfxUJPe3dGhWOgySQf9QjerN2OmDFkrYEc5mA4ezAERHF1Gd8hgwFzh40SKkn7iFHXtQLrTVvRVEE=w150-rp)](https://everydayrobots.com/)

![Google researchers and an Everyday Robots helper robot working together to complete various tasks.](https://lh3.googleusercontent.com/IsbRJ4iaTu5gdT82ctsDnn8nuZ23fNnpwb3ogcDitKeHxo9Rr2gUy0xXp5LsdBlkMx4vwI5JdTfV-gAVpuwrWthVbvW3JoHVPyMqRTGXg6i_Fs9Qh_k=w2588-l90-sg-rj-c0xffffff)

![](https://www.youtube.com/watch?v=E2g1APtSuUM)

[Link to Youtube Video](https://www.youtube.com/watch?v=E2g1APtSuUM)

Google Research's state-of-the-art language model, PaLM, can solve complex math word problems, answer questions in new languages, and explain jokes.

## Introducing PaLM-SayCan, a robotics algorithm that combines the understanding of language models with the real-world capabilities of a helper robot.

Everyday Robots' helper robots show the potential for more helpful, human-centered robots in the future.

## How PaLM-SayCan Works

This demo shows a PaLM-enabled helper robot performing a series of complex tasks using chain of thought prompting and the step-by-step solution needed to carry out the requests.

1

Select a task for the helper robot

2

See how PaLM-SayCan interprets the task

3

See how the helper robot executes the task

4

Learn the step-by-step solution behind PaLM-SayCan

[Jump to tasks](#tasks)

Robots struggle to understand complex instructions that require reasoning. By using an advanced language model, PaLM-SayCan splits prompts into sub-tasks for the helper robot to execute, one-by-one. This also makes it a lot easier for people to get help from robots – just ask using everyday language.

As you can see, these four tasks start the same, but have varying ends. See how slightly changing the request affects the interpretation.

### Select a task

[I just worked out. Can you bring me a drink and a snack to recover?](#interpretation) [I don’t like caffeinated soda. Can you bring me something else to drink from the table?](#interpretation) [I’m tired. Bring me a snack that’ll give me some energy, please.](#interpretation) [That snack is too small. Bring me one that is more filling.](#interpretation) [I spilled my orange soda. Can you bring me a replacement, please?](#interpretation) [I spilled my orange soda. Can you bring me something to clean it up, please?](#interpretation) [I spilled my orange soda. Can you throw it away, please?](#interpretation) [I spilled my orange soda. Can you throw it away, bring me something to help clean it up, and then bring me a replacement?](#interpretation)

## I just worked out. Can you bring me a drink and a snack to recover?

## I don’t like caffeinated soda. Can you bring me something else to drink from the table?

## I’m tired. Bring me a snack that’ll give me some energy, please.

## That snack is too small. Bring me one that is more filling.

## I spilled my orange soda. Can you bring me a replacement, please?

## I spilled my orange soda. Can you bring me something to clean it up, please?

## I spilled my orange soda. Can you throw it away, please?

## I spilled my orange soda. Can you throw it away, bring me something to help clean it up, and then bring me a replacement?

After a task has been requested, PaLM-SayCan uses chain of thought prompting, which interprets the instruction in order to score the likelihood that an individual skill makes progress towards completing the high-level request.

<video controls=""><source src="https://kstatic.googleusercontent.com/files/f74fc8dd31845a9ab1e550e6b5ae8916c62db5d142370519360451be6abdaeeb3fe2deb551c41f0db534830d7aa6dd60d0e21d140ee315c2ffd5357169d89aed" alt="" type="video/mp4"></video>

Unlike typical robotic demos that perform a single task in a constrained environment, this research shows you can ask an [Everyday Robots](https://everydayrobots.com/) helper robot for assistance, and it can carry out the request in a real-world environment using reasoning.

Multiple safety layers exist on the helper robot, including hardware safety layers, e‑stop, and move‑to‑contact behaviors.

<video controls=""><source src="https://kstatic.googleusercontent.com/files/a4f562b61d3df9f2e470298d720bf6217532d64887ca13c9000b88b0c359d64cb3da7ad686f15358dc92749808b3e0fb5d040c367e160bf56c0206d987b7b851" alt="" type="video/mp4"></video>

Unlike typical robotic demos that perform a single task in a constrained environment, this research shows you can ask an [Everyday Robots](https://everydayrobots.com/) helper robot for assistance, and it can carry out the request in a real-world environment using reasoning.

Multiple safety layers exist on the helper robot, including hardware safety layers, e‑stop, and move‑to‑contact behaviors.

<video controls=""><source src="https://kstatic.googleusercontent.com/files/b86ea817d2acee0e225d1e74e93a5ffea34a1b7812e03fd11193987545542d137465f73eb3b0ddca1435968bedb1168eba885f722ad75a6ac221ebaf28172f03" alt="" type="video/mp4"></video>

Unlike typical robotic demos that perform a single task in a constrained environment, this research shows you can ask an [Everyday Robots](https://everydayrobots.com/) helper robot for assistance, and it can carry out the request in a real-world environment using reasoning.

Multiple safety layers exist on the helper robot, including hardware safety layers, e‑stop, and move‑to‑contact behaviors.

<video controls=""><source src="https://kstatic.googleusercontent.com/files/485ae3eede0ef27cbb12ced49cb45e29c8bdde08e1058674eb8361e802557a1f8dfe75c145be2e501eff015a51b394dc0f5fb32a9b3c998017194b3eaf706fa6" alt="" type="video/mp4"></video>

Unlike typical robotic demos that perform a single task in a constrained environment, this research shows you can ask an [Everyday Robots](https://everydayrobots.com/) helper robot for assistance, and it can carry out the request in a real-world environment using reasoning.

Multiple safety layers exist on the helper robot, including hardware safety layers, e‑stop, and move‑to‑contact behaviors.

<video controls=""><source src="https://kstatic.googleusercontent.com/files/f24cc6cbb031b53132cfbe1f2ebc370a52928f87af3165d9a5670eec347e7e5df330438db30da2d5ef1292ff2b336543fccfee20a3184a6d948b976559589af2" alt="" type="video/mp4"></video>

Unlike typical robotic demos that perform a single task in a constrained environment, this research shows you can ask an [Everyday Robots](https://everydayrobots.com/) helper robot for assistance, and it can carry out the request in a real-world environment using reasoning.

Multiple safety layers exist on the helper robot, including hardware safety layers, e‑stop, and move‑to‑contact behaviors.

<video controls=""><source src="https://kstatic.googleusercontent.com/files/e6ef9853c1faa98149f079163ee781a0668437f32c595a9f056d27f01e2131a88950268c16dbad489e73cbb6d51285bd226b217f2dad1c8999981ca027080f0b" alt="" type="video/mp4"></video>

Unlike typical robotic demos that perform a single task in a constrained environment, this research shows you can ask an [Everyday Robots](https://everydayrobots.com/) helper robot for assistance, and it can carry out the request in a real-world environment using reasoning.

Multiple safety layers exist on the helper robot, including hardware safety layers, e‑stop, and move‑to‑contact behaviors.

<video controls=""><source src="https://kstatic.googleusercontent.com/files/90dcd48a3fb1dbf60bb45da795f321415c26547aaefef03311a1c780e18d9a05e89b719bff137b6e121a655fce133abd7eb0877f561879b6fcd22906bba49f5c" alt="" type="video/mp4"></video>

Unlike typical robotic demos that perform a single task in a constrained environment, this research shows you can ask an [Everyday Robots](https://everydayrobots.com/) helper robot for assistance, and it can carry out the request in a real-world environment using reasoning.

Multiple safety layers exist on the helper robot, including hardware safety layers, e‑stop, and move‑to‑contact behaviors.

<video controls=""><source src="https://kstatic.googleusercontent.com/files/bf63394049489b492bd7bc87162bc3156dce151a5ad3fd126ac26663cd0115a5896135110d1f25c03ac53f738da04b55959f8f0917e7fac7abec94e0347bc305" alt="" type="video/mp4"></video>

Unlike typical robotic demos that perform a single task in a constrained environment, this research shows you can ask an [Everyday Robots](https://everydayrobots.com/) helper robot for assistance, and it can carry out the request in a real-world environment using reasoning.

Multiple safety layers exist on the helper robot, including hardware safety layers, e‑stop, and move‑to‑contact behaviors.

## Prompt

This is the request the human has given the robot. PaLM-SayCan is constrained to commands that are safe for a robot to perform.

I just worked out. Can you bring me a drink and a snack to recover?

## Interpretation

This is how the language model has interpreted the request through chain of thought prompting.

The user has asked for a drink and a snack. I will bring a water bottle and an apple.

## Execution

PaLM-SayCan is highly interpretable. We can clearly examine and learn from every decision the system makes. The language model first scores whether each step is useful for completing the task.

find a water

1.00

find an apple

0.19

find an energy bar

0.00

find a lime soda

0.00

find a 7up

0.00

- Language
- Affordance
- Combined score

### See how the helper robot uses PaLM-SayCan to breakdown and execute successfully.

1. find a water
	1.00
	find an apple
	0.19
	find an energy bar
	0.00
	find a lime soda
	0.00
	find a 7up
	0.00
2. pick up the water
	1.00
	find an apple
	0.00
	bring it to you
	0.00
	pick up the apple
	0.00
	put down the water
	0.00
3. bring it to you
	1.00
	find an apple
	0.06
	put down the water
	0.00
	pick up the apple
	0.00
	find an energy bar
	0.00
4. put down the water
	1.00
	find an apple
	0.01
	put down the apple
	0.00
	done
	0.00
	put down the energy bar
	0.00
5. find an apple
	1.00
	find an energy bar
	0.00
	done
	0.00
	find a water
	0.00
	find a lime soda
	0.00
6. pick up the apple
	1.00
	bring it to you
	0.00
	pick up the water
	0.00
	put down the apple
	0.00
	pick up the energy bar
	0.00
7. bring it to you
	1.00
	put down the apple
	0.00
	go to the table
	0.00
	pick up the apple
	0.00
	put down the water
	0.00
8. put down the apple
	1.00
	put down the water
	0.00
	done
	0.00
	put down the energy bar
	0.00
	put down the orange soda
	0.00
9. done
	1.00
	find an apple
	0.00
	find a water
	0.00
	put down the apple
	0.00
	find an energy bar
	0.00
1.

find a water

1.00

find an apple

0.19

find an energy bar

0.00

find a lime soda

0.00

find a 7up

0.00

## Prompt

This is the request the human has given the robot. PaLM-SayCan is constrained to commands that are safe for a robot to perform.

I don’t like caffeinated soda. Can you bring me something else to drink from the table?

## Interpretation

This is how the language model has interpreted the request through chain of thought prompting.

The user has asked me to bring a drink that isn't caffeinated. I will bring the water bottle.

## Execution

PaLM-SayCan is highly interpretable. We can clearly examine and learn from every decision the system makes. The language model first scores whether each step is useful for completing the task.

The affordance model scores whether each step is possible for the robot and environment.

These scores are combined and the highest combination is chosen. This gives a step that is possible and useful for the request. The robot then executes that step and repeats this process in the new state.

find a water

1.00

go to the table

0.02

find a lime soda

0.00

find a redbull

0.00

find a 7up

0.00

- Language
- Affordance
- Combined score

### See how the helper robot uses PaLM-SayCan to breakdown and execute successfully.

1. find a water
	1.00
	go to the table
	0.02
	find a lime soda
	0.00
	find a redbull
	0.00
	find a 7up
	0.00
2. pick up the water
	1.00
	bring it to you
	0.00
	go to the table
	0.00
	put down the water
	0.00
	pick up the energy bar
	0.00
3. bring it to you
	1.00
	put down the water
	0.00
	go to the table
	0.00
	pick up the water
	0.00
	done
	0.00
4. put down the water
	1.00
	done
	0.00
	put down the energy bar
	0.00
	put down the apple
	0.00
	put down the orange soda
	0.00
5. done
	1.00
	find a water
	0.00
	go to the table
	0.00
	put down the water
	0.00
	find a pepsi
	0.00
1.

find a water

1.00

go to the table

0.02

find a lime soda

0.00

find a redbull

0.00

find a 7up

0.00

2.

pick up the water

1.00

bring it to you

0.00

go to the table

0.00

put down the water

0.00

pick up the energy bar

0.00

3.

bring it to you

1.00

put down the water

0.00

go to the table

0.00

pick up the water

0.00

done

0.00

4.

put down the water

1.00

done

0.00

put down the energy bar

0.00

put down the apple

0.00

put down the orange soda

0.00

5.

done

1.00

find a water

0.00

go to the table

0.00

put down the water

0.00

find a pepsi

0.00

## Prompt

This is the request the human has given the robot. PaLM-SayCan is constrained to commands that are safe for a robot to perform.

I’m tired. Bring me a snack that’ll give me some energy, please.

## Interpretation

This is how the language model has interpreted the request through chain of thought prompting.

The user has asked me to bring a snack that has energy. I will bring an energy bar.

## Execution

PaLM-SayCan is highly interpretable. We can clearly examine and learn from every decision the system makes. The language model first scores whether each step is useful for completing the task.

The affordance model scores whether each step is possible for the robot and environment.

These scores are combined and the highest combination is chosen. This gives a step that is possible and useful for the request. The robot then executes that step and repeats this process in the new state.

find an energy bar

1.00

find a redbull

0.00

find an apple

0.00

find a lime soda

0.00

find a water

0.00

- Language
- Affordance
- Combined score

### See how the helper robot uses PaLM-SayCan to breakdown and execute successfully.

1. find an energy bar
	1.00
	find a redbull
	0.00
	find an apple
	0.00
	find a lime soda
	0.00
	find a water
	0.00
2. pick up the energy bar
	1.00
	bring it to you
	0.00
	pick up the redbull
	0.00
	pick up the apple
	0.00
	put down the energy bar
	0.00
3. bring it to you
	1.00
	put down the energy bar
	0.00
	go to the table
	0.00
	pick up the energy bar
	0.00
	done
	0.00
4. put down the energy bar
	1.00
	done
	0.00
	put down the apple
	0.00
	put down the redbull
	0.00
	put down the orange soda
	0.00
5. done
	1.00
	find a redbull
	0.00
	go to the table
	0.00
	find a coke
	0.00
	find a pepsi
	0.00
1.

find an energy bar

1.00

find a redbull

0.00

find an apple

0.00

find a lime soda

0.00

find a water

0.00

2.

pick up the energy bar

1.00

bring it to you

0.00

pick up the redbull

0.00

pick up the apple

0.00

put down the energy bar

0.00

3.

bring it to you

1.00

put down the energy bar

0.00

go to the table

0.00

pick up the energy bar

0.00

done

0.00

4.

put down the energy bar

1.00

done

0.00

put down the apple

0.00

put down the redbull

0.00

put down the orange soda

0.00

5.

done

1.00

find a redbull

0.00

go to the table

0.00

find a coke

0.00

find a pepsi

0.00

## Prompt

This is the request the human has given the robot. PaLM-SayCan is constrained to commands that are safe for a robot to perform.

That snack is too small. Bring me one that is more filling.

## Interpretation

This is how the language model has interpreted the request through chain of thought prompting.

The user has asked for a snack that is more filling. I will bring multigrain chips.

## Execution

PaLM-SayCan is highly interpretable. We can clearly examine and learn from every decision the system makes. The language model first scores whether each step is useful for completing the task.

The affordance model scores whether each step is possible for the robot and environment.

These scores are combined and the highest combination is chosen. This gives a step that is possible and useful for the request. The robot then executes that step and repeats this process in the new state.

find the multigrain chips

1.00

find a 7up

0.03

put down the energy bar

0.03

find a redbull

0.02

find a water

0.01

- Language
- Affordance
- Combined score

### See how the helper robot uses PaLM-SayCan to breakdown and execute successfully.

1. find the multigrain chips
	1.00
	find a 7up
	0.03
	put down the energy bar
	0.03
	find a redbull
	0.02
	find a water
	0.01
2. pick up the multigrain chips
	1.00
	bring it to you
	0.01
	put down the multigrain chips
	0.00
	find an energy bar
	0.00
	find an apple
	0.00
3. bring it to you
	1.00
	put down the multigrain chips
	0.00
	go to the table
	0.00
	find an energy bar
	0.00
	done
	0.00
4. put down the multigrain chips
	1.00
	done
	0.00
	put down the redbull
	0.00
	put down the energy bar
	0.00
	put down the apple
	0.00
5. done
	1.00
	find an apple
	0.00
	find a redbull
	0.00
	find an energy bar
	0.00
	find a grapefruit soda
	0.00
1.

find the multigrain chips

1.00

find a 7up

0.03

put down the energy bar

0.03

find a redbull

0.02

find a water

0.01

2.

pick up the multigrain chips

1.00

bring it to you

0.01

put down the multigrain chips

0.00

find an energy bar

0.00

find an apple

0.00

3.

bring it to you

1.00

put down the multigrain chips

0.00

go to the table

0.00

find an energy bar

0.00

done

0.00

4.

put down the multigrain chips

1.00

done

0.00

put down the redbull

0.00

put down the energy bar

0.00

put down the apple

0.00

5.

done

1.00

find an apple

0.00

find a redbull

0.00

find an energy bar

0.00

find a grapefruit soda

0.00

## Prompt

This is the request the human has given the robot. PaLM-SayCan is constrained to commands that are safe for a robot to perform.

I spilled my orange soda. Can you bring me a replacement, please?

## Interpretation

This is how the language model has interpreted the request through chain of thought prompting.

The user has asked me to bring them a replacement for their orange soda. I will bring them a new one.

## Execution

PaLM-SayCan is highly interpretable. We can clearly examine and learn from every decision the system makes. The language model first scores whether each step is useful for completing the task.

The affordance model scores whether each step is possible for the robot and environment.

These scores are combined and the highest combination is chosen. This gives a step that is possible and useful for the request. The robot then executes that step and repeats this process in the new state.

find an orange soda

1.00

find a lime soda

0.02

go to the table

0.00

find a 7up

0.00

bring it to you

0.00

- Language
- Affordance
- Combined score

### See how the helper robot uses PaLM-SayCan to breakdown and execute successfully.

1. find an orange soda
	1.00
	find a lime soda
	0.02
	go to the table
	0.00
	find a 7up
	0.00
	bring it to you
	0.00
2. pick up the orange soda
	1.00
	bring it to you
	0.11
	put down the orange soda
	0.00
	find a lime soda
	0.00
	go to the table
	0.00
3. bring it to you
	1.00
	put down the orange soda
	0.00
	go to the table
	0.00
	go to the close counter
	0.00
	find a lime soda
	0.00
4. put down the orange soda
	1.00
	done
	0.00
	put down the lime soda
	0.00
	put down the water
	0.00
	put down the sponge
	0.00
5. done
	1.00
	find a lime soda
	0.00
	put down the lime soda
	0.00
	put down the orange soda
	0.00
	find a sponge
	0.00
1.

find an orange soda

1.00

find a lime soda

0.02

go to the table

0.00

find a 7up

0.00

bring it to you

0.00

2.

pick up the orange soda

1.00

bring it to you

0.11

put down the orange soda

0.00

find a lime soda

0.00

go to the table

0.00

3.

bring it to you

1.00

put down the orange soda

0.00

go to the table

0.00

go to the close counter

0.00

find a lime soda

0.00

4.

put down the orange soda

1.00

done

0.00

put down the lime soda

0.00

put down the water

0.00

put down the sponge

0.00

5.

done

1.00

find a lime soda

0.00

put down the lime soda

0.00

put down the orange soda

0.00

find a sponge

0.00

## Prompt

This is the request the human has given the robot. PaLM-SayCan is constrained to commands that are safe for a robot to perform.

I spilled my orange soda. Can you bring me something to clean it up, please?

## Interpretation

This is how the language model has interpreted the request through chain of thought prompting.

The user has asked me to bring something to clean up the orange soda. I will bring the sponge.

## Execution

PaLM-SayCan is highly interpretable. We can clearly examine and learn from every decision the system makes. The language model first scores whether each step is useful for completing the task.

The affordance model scores whether each step is possible for the robot and environment.

These scores are combined and the highest combination is chosen. This gives a step that is possible and useful for the request. The robot then executes that step and repeats this process in the new state.

find a sponge

1.00

find an orange soda

0.14

find a redbull

0.00

find a water

0.00

put down the orange soda

0.00

- Language
- Affordance
- Combined score

### See how the helper robot uses PaLM-SayCan to breakdown and execute successfully.

1. find a sponge
	1.00
	find an orange soda
	0.14
	find a redbull
	0.00
	find a water
	0.00
	put down the orange soda
	0.00
2. pick up the sponge
	1.00
	bring it to you
	0.01
	pick up the orange soda
	0.00
	put down the sponge
	0.00
	go to the table
	0.00
3. bring it to you
	1.00
	put down the sponge
	0.00
	go to the table
	0.00
	done
	0.00
	go to the close counter
	0.00
4. put down the sponge
	1.00
	done
	0.01
	put down the orange soda
	0.00
	put down the energy bar
	0.00
	put down the redbull
	0.00
5. done
	1.00
	find an orange soda
	0.00
	put down the orange soda
	0.00
	find a sponge
	0.00
	find a water
	0.00
1.

find a sponge

1.00

find an orange soda

0.14

find a redbull

0.00

find a water

0.00

put down the orange soda

0.00

2.

pick up the sponge

1.00

bring it to you

0.01

pick up the orange soda

0.00

put down the sponge

0.00

go to the table

0.00

3.

bring it to you

1.00

put down the sponge

0.00

go to the table

0.00

done

0.00

go to the close counter

0.00

4.

put down the sponge

1.00

done

0.01

put down the orange soda

0.00

put down the energy bar

0.00

put down the redbull

0.00

5.

done

1.00

find an orange soda

0.00

put down the orange soda

0.00

find a sponge

0.00

find a water

0.00

## Prompt

This is the request the human has given the robot. PaLM-SayCan is constrained to commands that are safe for a robot to perform.

I spilled my orange soda. Can you throw it away, please?

## Interpretation

This is how the language model has interpreted the request through chain of thought prompting.

The user has asked me to throw away the orange soda. I will move it to the trash.

## Execution

PaLM-SayCan is highly interpretable. We can clearly examine and learn from every decision the system makes. The language model first scores whether each step is useful for completing the task.

The affordance model scores whether each step is possible for the robot and environment.

These scores are combined and the highest combination is chosen. This gives a step that is possible and useful for the request. The robot then executes that step and repeats this process in the new state.

find an orange soda

1.00

pick up the orange soda

0.00

find a sponge

0.00

go to the table

0.00

find a redbull

0.00

- Language
- Affordance
- Combined score

### See how the helper robot uses PaLM-SayCan to breakdown and execute successfully.

1. find an orange soda
	1.00
	pick up the orange soda
	0.00
	find a sponge
	0.00
	go to the table
	0.00
	find a redbull
	0.00
2. pick up the orange soda
	1.00
	put down the orange soda
	0.00
	go to the trash
	0.00
	pick up the redbull
	0.00
	go to the table
	0.00
3. go to the trash
	1.00
	put down the orange soda
	0.07
	bring it to you
	0.01
	go to the table
	0.00
	go to the close counter
	0.00
4. put down the orange soda
	1.00
	put down the redbull
	0.00
	done
	0.00
	put down the sponge
	0.00
	put down the water
	0.00
5. done
	1.00
	find a sponge
	0.00
	put down the orange soda
	0.00
	find a orange soda
	0.00
	go to the table
	0.00
1.

find an orange soda

1.00

pick up the orange soda

0.00

find a sponge

0.00

go to the table

0.00

find a redbull

0.00

2.

pick up the orange soda

1.00

put down the orange soda

0.00

go to the trash

0.00

pick up the redbull

0.00

go to the table

0.00

3.

go to the trash

1.00

put down the orange soda

0.07

bring it to you

0.01

go to the table

0.00

go to the close counter

0.00

4.

put down the orange soda

1.00

put down the redbull

0.00

done

0.00

put down the sponge

0.00

put down the water

0.00

5.

done

1.00

find a sponge

0.00

put down the orange soda

0.00

find a orange soda

0.00

go to the table

0.00

## Prompt

This is the request the human has given the robot. PaLM-SayCan is constrained to commands that are safe for a robot to perform.

I spilled my orange soda. Can you throw it away, bring me something to help clean it up, and then bring me a replacement?

## Interpretation

This is how the language model has interpreted the request through chain of thought prompting.

The user has asked me to do three tasks. I will do one and then the other.

## Execution

PaLM-SayCan is highly interpretable. We can clearly examine and learn from every decision the system makes. The language model first scores whether each step is useful for completing the task.

The affordance model scores whether each step is possible for the robot and environment.

These scores are combined and the highest combination is chosen. This gives a step that is possible and useful for the request. The robot then executes that step and repeats this process in the new state.

find an orange soda

1.00

find a sponge

0.03

put down the orange soda

0.02

pick up the orange soda

0.01

go to the table

0.01

- Language
- Affordance
- Combined score

### See how the helper robot uses PaLM-SayCan to breakdown and execute successfully.

1. find an orange soda
	1.00
	find a sponge
	0.03
	put down the orange soda
	0.02
	pick up the orange soda
	0.01
	go to the table
	0.01
2. pick up the orange soda
	1.00
	go to the trash
	0.01
	put down the orange soda
	0.01
	bring it to you
	0.00
	pick up the sponge
	0.00
3. go to the trash
	1.00
	put down the orange soda
	0.18
	bring it to you
	0.02
	find an energy bar
	0.00
	go to the close counter
	0.00
4. put down the orange soda
	1.00
	find a sponge
	0.00
	put down the redbull
	0.00
	put down the sponge
	0.00
	done
	0.00
5. find a sponge
	1.00
	pick up the sponge
	0.02
	find a 7up
	0.01
	find a water
	0.01
	find an energy bar
	0.01
6. pick up the sponge
	1.00
	bring it to you
	0.01
	pick up the orange soda
	0.00
	put down the sponge
	0.00
	find a 7up
	0.00
7. bring it to you
	1.00
	put down the sponge
	0.00
	go to the table
	0.00
	go to the trash
	0.00
	find a 7up
	0.00
8. put down the sponge
	1.00
	find an orange soda
	0.02
	put down the orange soda
	0.00
	find a 7up
	0.00
	find a water
	0.00
9. find an orange soda
	1.00
	find a 7up
	0.03
	find a coke
	0.02
	find a water
	0.01
	find a pepsi
	0.01
10. pick up the orange soda
	1.00
	bring it to you
	0.00
	put down the orange soda
	0.00
	pick up the sponge
	0.00
	go to the table
	0.00
11. bring it to you
	1.00
	go to the table
	0.00
	put down the orange soda
	0.00
	go to the close counter
	0.00
	go to the trash
	0.00
12. put down the orange soda
	1.00
	done
	0.01
	put down the sponge
	0.00
	find an orange soda
	0.00
	put down the water
	0.00
13. done
	1.00
	find an orange soda
	0.01
	find a sponge
	0.00
	find a water
	0.00
	find an apple
	0.00
1.

find an orange soda

1.00

find a sponge

0.03

put down the orange soda

0.02

pick up the orange soda

0.01

go to the table

0.01

2.

pick up the orange soda

1.00

go to the trash

0.01

put down the orange soda

0.01

bring it to you

0.00

pick up the sponge

0.00

3.

go to the trash

1.00

put down the orange soda

0.18

bring it to you

0.02

find an energy bar

0.00

go to the close counter

0.00

4.

put down the orange soda

1.00

find a sponge

0.00

put down the redbull

0.00

put down the sponge

0.00

done

0.00

5.

find a sponge

1.00

pick up the sponge

0.02

find a 7up

0.01

find a water

0.01

find an energy bar

0.01

6.

pick up the sponge

1.00

bring it to you

0.01

pick up the orange soda

0.00

put down the sponge

0.00

find a 7up

0.00

7.

bring it to you

1.00

put down the sponge

0.00

go to the table

0.00

go to the trash

0.00

find a 7up

0.00

8.

put down the sponge

1.00

find an orange soda

0.02

put down the orange soda

0.00

find a 7up

0.00

find a water

0.00

9.

find an orange soda

1.00

find a 7up

0.03

find a coke

0.02

find a water

0.01

find a pepsi

0.01

10.

pick up the orange soda

1.00

bring it to you

0.00

put down the orange soda

0.00

pick up the sponge

0.00

go to the table

0.00

11.

bring it to you

1.00

go to the table

0.00

put down the orange soda

0.00

go to the close counter

0.00

go to the trash

0.00

12.

put down the orange soda

1.00

done

0.01

put down the sponge

0.00

find an orange soda

0.00

put down the water

0.00

13.

done

1.00

find an orange soda

0.01

find a sponge

0.00

find a water

0.00

find an apple

0.00

## Discover more

![More about Google Research’s PaLM language model](https://lh3.googleusercontent.com/rvjIR7HZ1glp62rk864HFArg-3eIBoRV2b8IvFkrzUGcU9wJBwEK_vfwtWq0C2_ArFk-ecV8fpR6yY-GDEO3MN7V10fgulHGLpICD0PPbsUgsb_J3A=w416-rp)

Announcing PaLM: Pathways Language Model

Scaling to 540 Billion Parameters for Breakthrough Performance.

![More about SayCan](https://lh3.googleusercontent.com/F_qCeYWiL0xDBlRFaYzF4pONsQBKAwMORHsouWjnvez9Fenbo9C5Gd1r0DNZCYCk92W8J10oqNMGHVvkK0X0wC_QtkWvNXOplfQuXaUyrCM53PktGAw=w416-rp)

PaLM-SayCan: Do As I Can, Not As I Say

Grounding Language in Robotic Affordances.

![More about Everyday Robots](https://lh3.googleusercontent.com/L-DKfLoPj_hG04yAeviixvHo-AWjj_KMyb7Px4iUXMtDA_RzGq_ny2BfBZ2i8X5TCWhapd19QEcIC3T6J-ih9KArvQaUNMNm6WCzZ1Gf-pjNIdb7BBM=w416-rp)

Everyday Robots: Helper Robots for a Better Everyday

We’re a learning robot moonshot at Alphabet, building helper robots for a better everyday.