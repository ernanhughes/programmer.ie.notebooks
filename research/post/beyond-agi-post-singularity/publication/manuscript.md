+++
title = "Beyond AGI: What Makes Intelligence General?"
date = '2026-12-02T10:00:00Z'
draft = true
description = "We know how to amplify intelligence. We are beginning to apply it to its own improvement. But what would make it general? Effective intelligence, recursive improvement, a singularity without AGI, and what happens to the AI race when there is no finish line."
tags = ["AI", "AGI", "Singularity", "Game Theory", "AI Governance", "Research"]
categories = ["Research"]
author = "Ernan Hughes"
thumbnail = '/img/post-singularity/F01.png'
+++

*Effective intelligence, recursive improvement and the search for digital intelligence.*

## Part I — The intelligence we are actually building

### 1. What happened to physical strength?

For most of history, physical strength decided a great deal about a person's working life: what work they could do, what they were paid and how others regarded them. Then came the machines. A slight person at the controls of an excavator can move more earth in an afternoon than a team of strong labourers can move in a week.

The excavator did not make its operator stronger. Nor did it make strength meaningless. What it changed was the *relationship* between a person's strength and what that person could accomplish. On a modern building site, knowing how strong someone is tells you very little about how much earth they will move.

I have argued in [*The Thinking Machine*](/books/the-thinking-machine/) that intelligence is next. A calculator does not understand mathematics as a mathematician does, yet it changed the value of manual calculation. A language model does not need to reproduce human cognition to produce work that is intellectually useful. Once a person can think *through* a machine, their unaided intelligence stops being a reliable guide to what they can achieve.

That raises a question I have not been able to put down. Suppose we have a system that performs some intellectual task about as well as a competent person. Suppose it works a thousand times faster, and suppose we run a thousand copies of it at once. Have we made intelligence a million times greater?

My answer is no, or at least not in the sense the question implies. We may have multiplied the raw amount of activity a millionfold, although, as Section 3 shows, not necessarily the useful output, and that may still matter enormously. But it is not obviously the same thing as intelligence, and it is certainly not the same thing as *general* intelligence. A thousand fast calculators are not a mathematician. A thousand copies of a model that shares a blind spot share the blind spot.

This article is about the gap between those two things. We have learned how to amplify what intelligence can accomplish. We are beginning to learn how intelligence can contribute to its own improvement. What we have not established is the mechanism by which increasingly *effective* intelligence becomes increasingly *general* intelligence. I think that missing mechanism is one of the most important open questions in the field. I also think we may not need to answer it to live through a transformation large enough to deserve the name singularity.

The first two parts of the article are about that gap. The third asks what it means for the competition between countries and companies, starting from RAND's model of the race to AGI <a id="cite-1"></a>[[1]](#ref-1): if there is no single moment at which someone "arrives", what is everyone racing for? The fourth describes how I intend to investigate the missing mechanism.

### 2. Effective intelligence and general intelligence

By *intelligence* I mean a capacity to acquire, interpret and apply information in order to understand situations, solve problems and achieve objectives. That is deliberately broad. It is not the same as the amount of computation taking place: a system can perform an astronomical number of operations without doing anything intelligent. Nor is it the same as consciousness. Nothing in this article depends on whether machines have an inner life.

Inside that broad definition there are two quite different things, and most arguments about AGI blur them.

**Effective intelligence** is the capacity of a system to produce useful intellectual outcomes under particular conditions. The important word is *system*. When I use a model to investigate a problem, the thing producing the result is not just the model. It is the model, the person directing it, the code it can run, the tests that check its work, the notes and repositories it can read, and the sequence of steps through which an answer is proposed, checked and corrected (Figure 1).

![A model as one component of a system](/img/post-singularity/F22.svg)

*Figure 1. Effective intelligence belongs to the whole arrangement. Improving any component, such as better tests, better memory or an independent reviewer, can raise what the system achieves without changing the model. Conceptual.*

That is why it cannot be reduced to one number. Consider five different questions about the same system:

- How capable is the underlying model?
- How capable is the complete system the model sits inside?
- How much intellectual activity can the system carry out per hour?
- How good is the work that comes out?
- How wide a range of unfamiliar problems can it solve?

These can move independently. A better test harness raises the capability of the system without changing the model at all. Running more copies raises the amount of activity without raising the quality of any single piece of work. And none of the first four tells you much about the fifth.

**General intelligence** is about the fifth question. I mean the capacity to acquire, adapt and transfer useful capabilities across unfamiliar problems and environments. It is not the number of things a system can already do. It is what happens when what it can already do is not enough. A more general system would learn the rules of an unfamiliar game from fewer examples, adjust when those rules changed halfway through, discover a useful way of representing a problem rather than being handed one, carry what it learned into a structurally different domain, and notice when its methods had stopped working. A rough way to compare two systems is to ask how much experience each needs to reach a given level of competence on a family of tasks neither has seen, given what each was told in advance.

Like effectiveness, generality can belong to a whole system rather than only to a model. A model with the right memory and the right way of testing its own ideas might learn unfamiliar things better than the same model on its own. That is not a weakness in the distinction. It is exactly what I want to investigate, and it is why the experiments I describe in Part IV hold the model fixed and change everything around it.

The idea that intelligence is about acquiring competence rather than possessing it has a respectable pedigree. François Chollet argues that intelligence should be measured as skill-acquisition efficiency: how efficiently a system turns prior knowledge and experience into new skills, taking into account how much it was given in advance <a id="cite-2"></a>[[2]](#ref-2). His Abstraction and Reasoning Corpus was built to test this, with puzzles intended to be novel and to require only priors that people share. Shane Legg and Marcus Hutter define universal intelligence as an agent's expected ability to achieve goals across all computable environments, weighting simpler environments more heavily <a id="cite-3"></a>[[3]](#ref-3). Neither solves the measurement problem. Nobody can guarantee that a system trained on much of the internet has never seen something similar to an ARC puzzle, and Legg and Hutter's measure cannot be computed. I use these ideas as lenses, not instruments.

It is also important to say what I am *not* claiming. Current language models already generalise, sometimes impressively. Generality is a matter of degree, and they have some of it. My claim is narrower. Making a system more effective does not necessarily make it more general in the same proportion. And nothing we currently know establishes the step the usual story assumes: that if effectiveness keeps rising, generality will eventually cross some threshold called AGI.

There is a deeper doubt underneath this that I should declare. I am not convinced that computation, as we currently build it, instantiates the same kind of intelligence a person has, rather than producing a remarkably good simulacrum of it. "A machine is intelligent" can mean that it reproduces intelligent behaviour, that it achieves equivalent outcomes, that it has equivalent internal mechanisms, that it understands, or that it has some experience of understanding. I do not know how to settle that, and this article does not try. Its argument works either way. If machines only ever produce outcomes, those outcomes are already transforming intellectual work. If they can become genuinely intelligent, we still need to understand what would make them general.

### 3. Can intelligence be multiplied?

Return to the thought experiment: a system as capable as a person at some task, a thousand times faster, running a thousand copies. A rough accounting relationship helps to see what multiplies and what does not:

$$U = u \times s \times m \times \theta .$$

Here \(U\) is useful intellectual output per unit of time, in whatever unit suits the task (verified results per hour, say). \(u\) is the useful output per hour of one baseline instance, \(s\) is how much faster each instance works than the baseline, \(m\) is the number of instances working in parallel, and \(\theta\), between zero and one, is the fraction of that potential output that survives coordination, duplication, error and checking. It is a way of organising the discussion. Real systems do not factor this neatly, and the terms interact. Because \(\theta\) cannot fall below zero, \(U\) measures *gross* useful output: the good work that comes out. It says nothing about the cost of the bad work that comes out with it.

With \(s = 1{,}000\) and \(m = 1{,}000\), raw activity rises a millionfold. Everything interesting is hidden in \(\theta\).

Some of the reasons \(\theta\) falls are familiar to anyone who has managed a large team. Parallel workers duplicate each other. They need to communicate, and communication takes time. Some work is sequential: step four cannot begin until step three is known to be right. Gene Amdahl pointed out in 1967 that the serial part of a computation limits the benefit of adding processors <a id="cite-4"></a>[[4]](#ref-4). If a fraction of a task must be done in sequence, even infinitely many parallel workers cannot speed it up by more than one divided by that fraction. If one percent of the work is serial, the ceiling is a hundredfold.

Other reasons are specific to machine intelligence. Errors can be correlated, so that a thousand instances make the same mistake rather than a thousand different ones. Every output needs to be checked, and checking can become the bottleneck. And wrong output is not merely useless. It can be harmful, because someone has to discover that it is wrong. So it helps to keep three quantities apart: *raw activity* (\(s \times m\) times the baseline), *gross useful output* (\(U\)), and *net value*, which is gross useful output minus the cost of finding, checking and undoing what was wrong. Raw activity can rise a millionfold while net value rises much less, or even falls below zero.

Even so, small fractions of very large numbers are large. If only one percent of a millionfold increase in activity survived as useful output, that would still be a ten-thousandfold increase. That is arithmetic on a hypothetical, and it says nothing about whether any real system achieves it. But it shows why effective intelligence could transform intellectual work even if most of the theoretical multiplication is lost (Figure 2).

![Raw activity, gross useful output and net value](/img/post-singularity/F20.svg)

*Figure 2. The hypothetical arithmetic of this section. A millionfold increase in activity, of which 1% survives as useful output, is still a ten-thousandfold increase in gross output. Net value is smaller by however much the wrong output costs to find and undo, and can be negative. Not a measurement.*

It also shows the limit of the argument. A ten-thousandfold increase in useful output on the problems a system can already handle is not a ten-thousandfold increase in its ability to handle problems outside that range.

### 4. When quantity becomes quality

There is one way in which more activity can produce better work rather than just more of it: when the activity is organised as search. If a single attempt succeeds with probability \(p\), and attempts are independent, the probability that at least one of \(n\) attempts succeeds is

$$\Pr(\text{at least one success}) = 1 - (1-p)^n .$$

A five percent chance per attempt becomes a forty percent chance with ten attempts and better than ninety-nine percent with a hundred. This is not just theory. When Brown and colleagues sampled many candidate solutions to software engineering problems from an open model, the share of problems for which at least one candidate was correct rose from 15.9% with one sample to 56% with 250, above the best single-attempt result of the time from stronger models <a id="cite-5"></a>[[5]](#ref-5).

The formula depends on three assumptions that fail in instructive ways. Figure 3 shows the first two.

![Repeated attempts under independence, correlation and limited reach](/img/post-singularity/F19.svg)

*Figure 3. A teaching example computed from the formulas, not an experiment. Every curve starts from the same 5% chance per attempt. Independent attempts (blue) approach certainty. When some problems are harder for this system than others, so that attempts on the same problem tend to succeed or fail together (orange), coverage grows far more slowly. When some problems lie outside what the system can express at all (green), no number of attempts gets past the ceiling.*

The first assumption is independence. Attempts generated by the same model share the same training, the same habits and the same misunderstandings. Using different models may not help as much as we would hope: in a study of more than 350 language models, Kim and colleagues found that models agree on the same wrong answer far more often than chance would predict, and that more accurate models have more correlated errors <a id="cite-6"></a>[[6]](#ref-6).

The second assumption is reach. If the right answer lies outside anything the generator can produce, a billion samples will not find it. Repeated sampling from a fixed generator amplifies what a system can already express. It does not extend what it can express. Adaptive search is different. A system that changes how it generates candidates between attempts, composes small programs into larger ones, uses tools or learns from its failures can reach answers that no single sample could. That is where search starts to shade into learning, and it is exactly the kind of mechanism this article is interested in.

The third assumption, and the one I find most important, is recognition. The formula counts a problem as solved if any attempt was correct, but something has to tell which one. Where there is an automatic check, such as a test suite or a proof checker, finding and recognising come together. Where there is not, they come apart. In the same study of repeated sampling, on mathematics problems with no automatic checker, the usual ways of picking an answer from many samples, majority voting and learned reward models, stopped improving after a few hundred samples, even as the chance that a correct answer was somewhere in the pile kept rising [[5]](#ref-5). Finding a correct candidate and knowing you have found it are different capabilities.

What turns quantity into quality, then, is not the quantity. It is the mechanism that generates candidates, evaluates them, keeps what works and searches differently next time. That is an algorithm, and algorithms can be improved.

### 5. Better models, better algorithms, better systems

My experience building software with AI has convinced me of two things that pull in opposite directions.

The first is that capability matters. A weak model can be considerably worse than no model at all. In [*Machine Coding*](/books/machine-coding/) I described watching weaker models produce inferior software when they were asked to make architectural decisions without enough context or supervision, with tests that looked thorough while proving little. In research the problem is subtler. A plausible but wrong explanation can send an investigation in the wrong direction for days. The cost is not the cost of the inference. It is the time spent checking, undoing and recovering, and sometimes a promising idea abandoned because a confident answer said it would not work. For any particular task there seems to be a minimum level of capability below which automation adds work rather than removing it. I do not know where that threshold sits, and I doubt there is a single one; it depends on the task and on how cheaply errors can be caught. But it is the reason a stronger model can make possible a whole way of working that was not worth attempting before.

The second is that capability is not everything. Much of the improvement I have seen in AI-assisted software development did not come from the model alone. It came from the system around it: planning before implementation, running the tests, letting the model try, check and correct, having a separate reviewer start from the original intention rather than the implementer's summary. A modest model in an environment that lets it check its own work can beat a stronger model that cannot; the repeated-sampling results in Section 4 are one measured example [[5]](#ref-5).

So it helps to separate three kinds of progress. *Model improvement* raises the capability of the underlying model. *Algorithmic improvement* changes how capability is produced or used: architectures, training methods, inference, search, memory and verification. *System improvement* changes how available capabilities are organised and applied to real work. The categories overlap, since a model's architecture and training procedure are themselves algorithms. The distinction I care about is between raising the capability of the underlying model and improving the mechanisms through which whatever capability exists gets turned into results.

My expectation is that stronger models will keep improving ordinary intellectual work, but that the next large discontinuity is more likely to come from an algorithmic or system breakthrough than from ever larger data centres. Two examples show why I take the possibility seriously.

DeepSeek-V3 is a Mixture-of-Experts language model with 671 billion parameters, 37 billion of them active for any one token <a id="cite-7"></a>[[7]](#ref-7). Its technical report puts the cost of the training runs it describes at 2.788 million H800 GPU-hours, about $5.6 million at an assumed rental price of $2 an hour, and notes that this covers only the official training run, not the earlier research and ablation experiments. It is not the cost of developing the model. What it does show is that combining efficiency techniques, several of them already known, changed what could be achieved for a given amount of compute.

AlphaEvolve is a different kind of example. Google DeepMind placed language models inside an evolutionary search loop with automatic evaluators that run and score each candidate program <a id="cite-8"></a>[[8]](#ref-8). The company reports that a scheduling heuristic found this way has recovered, on average, 0.7% of Google's worldwide computing resources, and that the system found a way to multiply 4×4 complex-valued matrices using 48 scalar multiplications. These are the developers' own reports about an internal system, and I have not seen them independently reproduced. What interests me is the mechanism. The models were not retrained. Existing models were put inside a loop that generated, tested and kept improvements, and the loop found things the models alone did not.

Neither example shows that algorithms will dominate compute scaling, and the best evidence I know points the other way over the past decade. Ho and colleagues estimate that the compute needed to reach a given level of language-model performance halved roughly every eight months between 2012 and 2023, but that larger training runs still contributed more to progress than better algorithms did <a id="cite-9"></a>[[9]](#ref-9). Large laboratories make algorithmic discoveries too, and more resources may make discoveries more likely. My point is narrower. An advantage built from compute, capital, proprietary models, data, engineering knowledge and distribution can be changed by an idea that does not require reproducing any of them. Part III returns to what that means for the race.

## Part II — The missing mechanism

### 6. Two different paths of technological development

Put the pieces together and two trajectories appear.

On the first, systems become more effective. Models get stronger, systems run faster and in parallel, tools, memory and verification improve, feedback loops tighten, and some of the improvement is applied to the process of improvement itself. This can produce extraordinary outcomes. I think it already is.

On the second, systems become more general. They get better at acquiring capabilities they did not have: discovering useful representations, learning unfamiliar rules, building abstractions they can reuse, transferring what they learned, recognising when their assumptions are wrong and changing how they learn.

![Effectiveness and generality as separate trajectories](/img/post-singularity/F18.svg)

*Figure 4. A conceptual sketch, not a measurement. Effectiveness and generality are drawn on separate scales because there is no common unit for them. The question mark is the point: what mechanism, if any, would bend the second curve?*

The clearest cases of the first without the second are older than language models. Chess programs became vastly more effective over several decades without becoming any better at anything except chess. Language models are far more general than that, but the example shows that the two curves can separate completely.

The two are not independent. In many measured settings larger and better-trained models generalise better than smaller ones, although that is an observed tendency rather than a law, and search and tools can extend what a system can do on unfamiliar problems. But nothing establishes that improvement on the first path *necessarily* produces proportionate improvement on the second. The usual story assumes that if we keep making systems more capable, generality will arrive along the way. Perhaps it will. I would like to know why it should.

So the question I want to investigate is this: what mechanism would turn increasingly effective intelligence into increasingly general intelligence?

### 7. What does recursive improvement actually improve?

Recursive self-improvement is usually discussed as if there were only one kind. I think there are at least two, with different targets (Figure 5).

![Two recursive improvement loops](/img/post-singularity/F21.svg)

*Figure 5. Two different things recursion can improve. On the left, the system gets better at work of a kind it already does. On the right, it gets better at learning things it could not previously do.*

The first loop improves performance. Today it usually runs with people inside it, and only sometimes without them. A system carries out a task, the result is evaluated, the process is adjusted, and the next task goes better. Much of what is happening in AI-assisted software engineering has this shape. Code is generated and tested, failures feed back into the instructions and the harness, kernels and training code get faster, evaluation gets more automated, and each improvement makes the next one a little cheaper to find. In one recent preprint, the authors report that a research agent working for eight days found seven successive improvements to its own code, and that the resulting agent matched or beat a strong human-engineered agent on four held-out benchmarks <a id="cite-10"></a>[[10]](#ref-10).

The second loop improves learning. A system meets an environment it does not understand, discovers relationships in it, forms abstractions, tests whether they transfer, and changes how it learns so that the next unfamiliar environment is easier. This loop is much harder to find in current practice. The nearest example I know is DreamCoder, discussed in Section 11, which turns the programs it writes into a library of reusable concepts that make later, different problems easier to solve. But its domains and starting concepts are chosen for it, and it is a research system rather than something that operates at scale.

Neither loop guarantees cumulative progress. Improvements have to be kept, they have to actually cause the gains they are credited with, and their cost has to be counted. Constant proportional improvement per cycle compounds exponentially. Growth faster than exponential would need the rate of successful cycles, or the gain from each, to keep rising. Diminishing returns, the difficulty of evaluation and physical limits can stop either.

The important point is that a strong first loop could transform the world without the second loop operating at all. It is also the loop that matters most for competition. When the first loop runs inside one organisation, and its products stay inside that organisation, it becomes what Part III calls exclusive compounding: an advantage that feeds the next advantage.

### 8. Why would an intelligent machine want to improve itself?

The popular account of the singularity has a sequence built into it: machines become intelligent, then generally intelligent, then they improve themselves, then they become superintelligent, and then the world changes beyond recognition. Each arrow in that chain hides an assumption.

Why would a generally capable system try to improve itself? What objective would it be pursuing, and where would that objective come from? Would it have access to its own training process, its weights or the hardware it runs on? Could it tell whether a proposed change was an improvement? Would greater intelligence bring independent motivation or autonomy with it? Intelligence, generality, agency, autonomy, the ability to choose goals, intrinsic motivation, the capacity to modify oneself and consciousness are separate properties. We build some of them deliberately. None is obviously entailed by the rest.

The strongest argument on the other side deserves its full weight. Steve Omohundro argued that almost any sufficiently capable system pursuing almost any goal will find it useful to preserve itself, acquire resources and improve its own capabilities, because those help with nearly every goal <a id="cite-11"></a>[[11]](#ref-11). If a capable system is given a persistent objective and the means to act on it, self-improvement may follow as a means to an end whether or not anyone intended it. I take that seriously. But notice what it requires: a persistent objective supplied from somewhere, and access to the mechanisms of improvement. Intelligence alone supplies neither.

That suggests a distinction between a superintelligent *being* and a superintelligent *instrument*. A being, in the sense I mean here, would have its own persistent objectives and pursue them. That is an illustration, not a theory of what makes something a being. An instrument could be extraordinarily capable while remaining something through which other objectives, ours or an organisation's, are pursued. *The Thinking Machine* is mostly about the second: intelligence as a resource that people think and act through. We do not have to build a being to transform civilisation, and the risks of a powerful instrument, including who controls it, are real whether or not a being ever appears.

### 9. Human cognition is evidence, not specification

In [*Digital Life*](/books/digital-life/) I started from a question that applies here too. If digital life is possible, why should we assume it must look like biological life?

For centuries people watched birds and tried to understand flight. Feathers, hollow bones and flapping wings were worth studying; studying them was how the problem became tractable. But aircraft did not require us to build an artificial bird. The important discoveries were underneath the anatomy: lift, drag, thrust, stability and control. Birds were evidence that flight was possible. They were not the engineering specification.

I think the same is true of intelligence. Human cognition shows that general intelligence is possible. It does not follow that a general computational intelligence has to be organised like a human mind.

Human thinking was shaped by constraints a computer does not share: one body, a limited lifespan, a small working memory, particular senses, slow communication with other people, biological needs and a long history of selection in small social groups. Much of what we treat as the structure of thought may be the structure of thought *under those constraints*. A computational system lives somewhere else. Its state can be spread across many machines, checkpointed and restored, branched into copies and merged again. Its components can be replaced. Its scarcities are computation, memory, bandwidth, time and information, and what limits it is often not physical distance but whether one process can influence another, and how quickly. Computation is not free of physics, but its functional organisation need not resemble an organism. The representations that are useful in that environment may not be the ones we would choose for it.

*Digital Life* gave me a concrete example of why that matters. One of the systems it examines is a cellular automaton called the Outlier rule, first described by Bo Yang <a id="cite-12"></a>[[12]](#ref-12), which Hintze and Bohm have shown, by reconstructing complete causal lineages, to contain self-replicating processes <a id="cite-13"></a>[[13]](#ref-13). Because the causal ancestry of those processes can be traced exactly, it is possible to ask what is actually reproducing, and the answer was surprising: the reproducing process did not always form one connected body. Sometimes replication ran through several separated pieces that later merged or branched again. A detector that looked only for compact, connected objects, which is what a biologist's eye would look for, would have missed it ([Now There Are Two](/books/digital-life/04-now-there-are-two/)). That was not a demonstration of intelligence. It was a lesson about instruments: a detector built around our expectations can miss real phenomena that do not fit them. A test of intelligence built only from problems people find natural could do the same. That cuts both ways, of course. Unfamiliar behaviour is not automatically intelligent. The evidence has to be designed rather than assumed.

There is a related trap I think of as cargo-cult intelligence. Human cognition is full of useful ideas: memory, attention, planning, perception, world models, prediction, motivation. It is natural to build components with those names. But giving a module a name does not establish that the system has the property. *Names are not evidence*, and resemblance is not mechanism. That is not an argument against biologically inspired research, which remains one of the best sources of hypotheses we have. It is an argument against treating a resemblance as proof that the property is present, and against assuming that reproducing human components is necessary for general intelligence in a computer.

### 10. JEPA and the search for generality

The most developed proposal for a different route to general intelligence comes from Yann LeCun. It deserves careful treatment, because it is serious, and because I am sceptical of it as a complete answer.

In *A Path Towards Autonomous Machine Intelligence*, LeCun argues that current systems learn far less efficiently than animals and people, and proposes an architecture built around a *world model*: a learned model of how the world evolves, which an agent uses to predict the consequences of its actions and plan <a id="cite-14"></a>[[14]](#ref-14). Around it sit modules for perception, memory, proposing actions, scoring outcomes and configuring the rest for the task at hand. The central learning idea is the Joint Embedding Predictive Architecture, or JEPA.

A JEPA does not try to predict every detail of what comes next. It encodes both the context and the target into abstract representations and learns to predict the representation of the target from that of the context. That matters because much of the world is unpredictable in detail and irrelevant to any task. Predicting every pixel of the next video frame wastes effort on leaves moving in the wind. Predicting in representation space lets the system learn what is predictable and ignore what is not.

The idea has produced real results. I-JEPA learns image representations by predicting the representations of hidden parts of an image from a visible part <a id="cite-15"></a>[[15]](#ref-15), and V-JEPA does the same for video <a id="cite-16"></a>[[16]](#ref-16). V-JEPA 2 scales the approach to more than a million hours of internet video and then adds an action-conditioned model trained on 62 hours of robot data <a id="cite-17"></a>[[17]](#ref-17). Its authors report deploying it on robot arms in two different laboratories, where it picked up and placed objects by planning towards goal images, without collecting data from those robots in those environments. That is a genuine demonstration that a model learned largely from observation can support planning somewhere it was not trained.

So what does JEPA leave open?

A great deal is still supplied by its designers. In LeCun's architecture part of the objective comes from a cost module that he describes as hard-wired. In V-JEPA 2's robot experiments the task is specified by a goal image and the available actions are those of a particular robot arm. What to predict, which parts of the input count as context and which as target, and at what level of abstraction, are design decisions. What the system learns is a representation of the kind of world its designers chose to show it. Whether it can discover for itself what representations a structurally unfamiliar environment requires is, as far as I can tell, not yet shown. Nor is it established that better prediction produces more general learning, as opposed to better performance within the family of environments the predictor was trained on.

That is the heart of my scepticism. JEPA takes inspiration from how animals and infants seem to learn about the physical world, and the inspiration may well be productive. My doubt is not that the research is wrong. It is whether an animal-like route to world models is a route to general intelligence in a computer, or whether it mainly makes systems more effective within the kinds of environment we already know how to describe. It may also turn out to be a valuable component inside some other architecture whose generality comes from elsewhere.

It raises a question I find more interesting than the architecture: what world should a digital intelligence model? JEPA research concentrates on the physical world people and animals inhabit, which makes sense for robots. But a computational intelligence also lives among programs, data, dependencies between pieces of information, the costs of computation and its own learning processes. Perhaps the most useful world model for such a system is one it discovers from the relationships that matter where it actually lives, rather than one we give it because it is the world we know.

### 11. Mechanisms that might make learning general

If generality needs a mechanism, where might it come from? Several research traditions have tried to build one. None has solved the problem, but each isolates a different piece of it, and what each still needs from outside is as revealing as what it achieves.

*Meta-learning* changes the objective. Most machine learning optimises performance on a task; model-agnostic meta-learning instead trains a model's starting point so that a few steps of learning on a new task from the same family produce good performance <a id="cite-18"></a>[[18]](#ref-18). The objective is adaptation itself. The limitation is that the family of tasks is chosen in advance, and apparent adaptation can be memorisation of that family.

*Library learning* keeps what it discovers. DreamCoder solves programming problems in several domains and, between bouts of problem-solving, extracts reusable components from its own solutions into a growing library, then learns to search using that library <a id="cite-19"></a>[[19]](#ref-19). Concepts discovered early make later problems cheaper. Experience becomes reusable structure rather than stored examples. Its starting primitives and domains, however, are supplied.

*Open-ended learning* lets the problems change. POET generates new environments and agents together, keeps environments that are neither too easy nor too hard, and transfers agents between them, so that a solution to one challenge becomes a stepping stone to another that could not have been solved directly <a id="cite-20"></a>[[20]](#ref-20). Novelty search showed that looking only for new behaviour, with no objective at all, can sometimes reach goals that objective-driven search cannot, because the objective leads into dead ends <a id="cite-21"></a>[[21]](#ref-21). But the space of environments and the measure of novelty are still designed by people.

*Causal learning* looks for what stays the same. Invariant risk minimisation searches for predictors that work equally well across several training environments, on the reasoning that what is stable across environments is more likely to be causal <a id="cite-22"></a>[[22]](#ref-22), and Schölkopf and colleagues argue that machine learning needs causal representations to generalise beyond the conditions it was trained in <a id="cite-23"></a>[[23]](#ref-23). That gives a principled reason to expect transfer. The difficulty is that causal structure is hard to learn from passive data, and experiments cost something.

*Continual learning* tries not to forget. Elastic weight consolidation, for example, slows learning on the parameters that mattered most for earlier tasks <a id="cite-24"></a>[[24]](#ref-24). Any system that learns over a lifetime needs something like this. But retaining information is not the same as retaining what makes future learning better.

*Universal agents* describe the ideal. Hutter's AIXI is optimal in a precise formal sense, relative to its assumptions: a particular class of computable environments, a particular universal prior over them and a reward signal it is given. It cannot be computed <a id="cite-25"></a>[[25]](#ref-25). Schmidhuber's Gödel machine would rewrite any part of itself once it had proved the rewrite an improvement, but its optimality is relative to its own axioms, and the proofs may be impossibly slow to find <a id="cite-26"></a>[[26]](#ref-26). They are statements of an ideal, not architectures awaiting faster computers.

| Approach | What it improves | What is still supplied from outside | Evidence of transfer | Main limitation |
|---|---|---|---|---|
| Skill-acquisition benchmarks (ARC) | How generality is measured | Priors and task format | Tasks designed to be novel | Prior exposure is hard to control |
| Meta-learning | Speed of adaptation | Task family and loss | Few-shot learning within a family | Can memorise the family |
| Library learning (DreamCoder) | Reusable abstractions | Primitives and domains | Later problems solved faster | Small, chosen domains |
| Open-ended learning (POET, novelty search) | Diversity of problems and solutions | Environment space, novelty measure | Stepping-stone transfer | Novelty is still designed |
| Causal and invariant learning | Relationships that survive change | Environments, interventions | Robustness under shift | Causal structure is hard to identify |
| Continual learning | Retention | Architecture, rehearsal | Less forgetting | Retention is not better learning |
| Universal agents (AIXI, Gödel machine) | A formal ideal | Unlimited computation, priors, utility | Theoretical only | Incomputable or impractical |

Two broader arguments frame all this. The no-free-lunch theorems show that, averaged over every possible problem, no optimisation algorithm beats any other <a id="cite-27"></a>[[27]](#ref-27). That is sometimes read as proving general intelligence impossible. It does not. The real world is not a uniform average over every possible problem; it has structure, and a learner that exploits common structure can do well on the problems that actually occur. What the theorems do show is that generality has to come from somewhere, from assumptions about which problems matter. And Lake and colleagues argued that machines which learn and think like people will need causal models, intuitive theories of physics and psychology, compositional structure and the ability to learn how to learn <a id="cite-28"></a>[[28]](#ref-28). I agree with much of that list, while holding open the possibility that a computational intelligence needs its own versions of these capacities rather than ours.

Put side by side, these approaches look like pieces of one machine that nobody has assembled: an objective that rewards adaptation, a way to keep and reuse abstractions, a curriculum that grows with the learner, relationships that survive change, memory that does not erase the past, and some account of where the necessary assumptions come from. In every case a substantial part of what makes the system work is still chosen by its designers. The question I want to pursue is how much of that a system could discover for itself.

## Part III — The consequences of intelligence without AGI

What happens to technological competition if effective intelligence keeps improving without any distinct arrival of AGI? That is the question this part asks. Its short answer is that the absence of AGI does not mean the absence of danger. A race can become dangerous without anyone building a general intelligence, if exclusive advantages compound quickly enough.

### 12. A singularity without general intelligence

In [The Singularity Is Here](/post/singularity/) I argued that the singularity has already begun. The word carries at least three meanings, and the rest of this article depends on keeping them apart.

**A productive transformation.** The scale and organisation of intellectual work change because people work through machines. The productive unit becomes a person surrounded by models, tools, tests and accumulated context. This is the practical sense in which I said the singularity is here, and I still think that is right.

**Recursive technological improvement.** AI contributes to improving the algorithms, software and infrastructure from which AI is built. Bounded versions of this are already happening; how strong and how sustained the effect is are empirical questions.

**Sustained superexponential growth.** This is the stronger, mathematical sense. Let \(K\) be an index of productive research capability, growing according to

$$\frac{dK}{dt} = \kappa K^{1+\phi} .$$

With \(\phi < 0\) growth is slower than exponential, with \(\phi = 0\) it is ordinary exponential growth, and with \(\phi > 0\) the growth rate itself rises with capability, so that the equation reaches infinity in finite time. Infinity is not a prediction about the real world; long before then some constraint the equation ignores must bind. But \(\phi > 0\) over a meaningful period is what would distinguish a singularity in this sense from rapid progress (Figure 6). Whether that is happening now is a hypothesis.

![Growth regimes](/img/post-singularity/F03.svg)

*Figure 6. The same equation with \(\phi = -0.3\), \(0\) and \(0.3\) (\(K_0 = 1\), \(\kappa = 0.05\) a month). Only \(\phi > 0\) reaches infinity in finite time, here at 66.7 months. Mathematical trajectories, not forecasts (E07).*

General intelligence is not any of these, and is not obviously a necessary step towards any of them.

![Four worlds defined by AGI and the singularity](/img/post-singularity/F01.svg)

*Figure 7. AGI and explosive growth are logically independent, which gives four possible worlds: neither, AGI without explosive growth, explosive growth without AGI, and both. The usual story assumes the last. The highlighted cell is my wager; the argument of this part needs only the bottom row, a world without a distinct arrival of AGI.*

Economists have taken this possibility seriously for some time. Aghion, Jones and Jones showed that growth singularities can arise without automating everything, while warning that growth may be limited by whatever is essential and hard to improve <a id="cite-29"></a>[[29]](#ref-29). Davidson, Halperin, Houlden and Korinek show that automating AI research produces explosive growth when technological and economic feedback loops together outweigh diminishing returns; in their calibration, fully automating software research together with modest (5%) automation in other sectors is enough <a id="cite-30"></a>[[30]](#ref-30). Jones and Tonetti, calibrating to the history of US automation, find that growth can accelerate sharply but that tasks still done by people, the "weak links", tame it <a id="cite-31"></a>[[31]](#ref-31). Drexler argued some years ago that broad, general capability could be delivered by many coordinated specialised services rather than by one general agent <a id="cite-32"></a>[[32]](#ref-32), and Vinge's original essay on the singularity already considered routes that did not require building a single superhuman machine, including the amplification of human intelligence through computers <a id="cite-33"></a>[[33]](#ref-33).

To see how the first recursive loop of Section 7 could produce explosive growth without any general agent, I built a deliberately simple innovation network (Figure 8). Six domains (algorithms, software, research productivity, evaluation, hardware and deployment) each have a stock of knowledge \(K_i\) that grows according to

$$\dot K_i = b_i I_i \prod_j K_j^{\beta_{ij}} - \mu_i K_i ,$$

where \(I_i\) is research effort, \(b_i\) its productivity, \(\mu_i\) a depreciation rate, and \(\beta_{ij}\) says how strongly knowledge in domain \(j\) helps domain \(i\). In the symmetric case (identical domains with identical starting stocks) without depreciation this reduces exactly to the single-index equation above, with \(1 + \phi = \sum_j \beta_j\), so it blows up in finite time exactly when the feedback strengths sum to more than one.

![A distributed innovation network](/img/post-singularity/F02.svg)

*Figure 8. Feedback runs between technological domains rather than through one agent. Line width shows the strength of each cross-domain effect. The network is drawn at its default exponents, where its spectral radius is 0.69, below the threshold of one discussed below; scaling every exponent up by about one and a half pushes it above (E07).*

The network in Figure 8 is drawn below that threshold; what matters is its structure, and how much feedback its loops would need. For asymmetric networks, a natural candidate for the quantity that plays the role of "the feedback strengths sum to more than one" is the spectral radius of the matrix of exponents \(\beta_{ij}\). Roughly, it describes how strongly proportional gains reinforce one another around the network's loops in this model. It is a structural property of the exponents, not a general measure of how the nonlinear system responds to small disturbances, and I know of no proof that it decides blow-up in general. Davidson and colleagues derive an analytical condition for their own model; I have not checked whether it reduces to this rule in mine, so I offer what follows only as an illustration. I simulated 400 random six-domain networks and checked whether their knowledge stocks crossed very large thresholds, a numerical stand-in for blow-up. In 395 of them, that happened exactly when the spectral radius exceeded one (a result not yet reproduced on other machines; see Reproducibility). The five exceptions all had a spectral radius within 0.01 of one, where a finite simulation cannot tell very fast growth from genuine blow-up. The symmetric case is an analytical result; the 395 of 400 is a numerical regularity for this model, based on threshold crossing in finite simulations; neither is a proof of divergence for heterogeneous networks. What it illustrates is that no domain needs to be general, or even explosive on its own, for the network to be explosive. Every domain in Figure 8 has diminishing returns when considered alone.

The same mathematics shows how fragile the strong claim is (Figure 9). Starting from identical conditions, saturation, rising research difficulty or a cap on how strongly capability feeds back each remove the blow-up entirely. Depreciation and experimental delays, at the strengths I modelled, only postpone it.

![Resource-constrained innovation trajectories](/img/post-singularity/F13.svg)

*Figure 9. The same superexponential core (\(\phi = 0.3\), formal divergence at 66.7 months) under different constraints. The cap is a cap on compute and energy; it removes finite-time blow-up while still allowing fast growth. Depreciation and delay postpone divergence to about 134 and 145 months; saturation, rising difficulty and capped feedback remove it (E10).*

Which constraint binds first is an empirical question, and the evidence is mixed. METR finds the length of tasks AI systems can complete doubling roughly every 3.6 months, and every 1.65 months on tasks whose results can be checked automatically, yet its broader capability index shows no obvious acceleration across public frontier models <a id="cite-34"></a>[[34]](#ref-34). Fast and steady is not the same as accelerating, although the faster trend on verifiable tasks is what my wager below would lead one to expect. Althoff and colleagues conclude that current feedback loops are strengthening but not yet self-sustaining <a id="cite-35"></a>[[35]](#ref-35). So I treat the strong singularity as a scenario.

It is still the scenario I would bet on. Aggregate indices average over everything, and a feedback loop can be strong in one corner of the innovation network long before it shows in the total. The corner where it is most plausible now is the loop between code generation, automated evaluation and the optimisation of the software and kernels that train and serve models. A positive feedback exponent there would be invisible in GDP and only faintly visible in a capability index, much as, on some economic historians' accounts, the early industrial revolution barely showed in national growth figures for decades. That is my wager. Nothing that follows depends on winning it. What follows depends only on the first two senses: a world transformed by increasingly effective intelligence, in which part of the improvement feeds back into further improvement.

There is one more question that links this part to the rest of the article. In Davidson's calibration, fully automating software research is a central part of what produces explosive growth. Would that itself require general intelligence? I do not think it obviously does. Much of AI research is the first recursive loop: writing, testing and tuning code against measurable objectives, which is exactly what effective intelligence is good at. But the parts that involve noticing that a whole approach is wrong, or inventing a new kind of approach, may need more generality than current systems have. If so, generality is not an academic question for the race. It may decide whether there is a threshold at all.

The models in the rest of this part are deliberately simple. Their parameters are illustrative, chosen to make mechanisms visible, and their conclusions are statements about which quantities matter rather than predictions about what any government or company will do. I will not repeat that at every step.

### 13. The race without a finish line

Much strategic thinking about AI assumes a race with a finish line: someone reaches AGI first and collects a prize the loser does not. RAND's *A Prisoner's Dilemma in the Race to Artificial General Intelligence* is the most precise version [[1]](#ref-1), and its conclusions follow cleanly from its assumptions.

A terminal race needs a threshold that confers a decisive and durable advantage. AGI is the usual candidate, imagined as a line beyond which the leader's advantage becomes self-sustaining. If generality is a matter of degree, that picture loses its most familiar form, but a quantity that varies by degree can still have a decisive threshold. The real question is whether any known level of capability confers an advantage that is both decisive and durable, and so far I do not see one. As the end of Section 12 suggested, fully autonomous AI research is the strongest candidate, and if it requires real generality, then progress on the second curve of Figure 4 is exactly what would bring the terminal race back. Section 18 describes how we could tell. Until then, the default question changes. Being first to a capability is one thing. Keeping it to yourself is another, and in AI that rarely lasts long, because techniques are published, models are distilled, open-weight systems appear and people change jobs. Compounding an exclusive capability, using the first recursive loop to build the next advantage before anyone catches up, is a third. And an advantage can be undercut by someone who finds a different way to the same place. Without a finish line, the strategic question changes from "who gets there first?" to "how long does a lead stay exclusive, and does it grow or shrink while it lasts?"

RAND's model is short. Two countries each choose Baseline or Accelerated development. \(A\) is the value of arriving first and \(B\) the value of arriving second. \(x\) is the probability that a cautious country still arrives first against a rival that accelerates. \(c\) is a cost of catastrophic or systemic risk, paid by **both** countries whenever **either** accelerates. A country's expected payoff is \(R\) if both choose Baseline, \(T\) if it accelerates alone, \(S\) if only its rival accelerates, and \(P\) if both accelerate:

| | Rival: Baseline | Rival: Accelerated |
|---|---|---|
| **Baseline** | \(R\) | \(S\) |
| **Accelerated** | \(T\) | \(P\) |

$$\begin{aligned} R &= \tfrac12(A+B), \\ T &= (1-x)A + xB - c, \\ S &= xA + (1-x)B - c, \\ P &= \tfrac12(A+B) - c . \end{aligned}$$

RAND's central condition is that the game is a prisoner's dilemma when

$$(0.5 - x)(A - B) > c .$$

In words: the expected gain from racing, which is the gap between first and second place multiplied by how much acceleration improves your chance of winning it, exceeds the shared risk cost. When that holds, each country does better by accelerating whatever the other does, although both would be better off if neither did.

A prisoner's dilemma needs a full ordering of payoffs, \(T > R > P > S\), and it is worth seeing why RAND's single condition delivers it. Three identities hold exactly:

$$\begin{aligned} T - R &= (0.5-x)(A-B) - c, \\ R - P &= c, \\ P - S &= (0.5-x)(A-B) . \end{aligned}$$

Write \(D = (0.5-x)(A-B)\) for the expected gain from racing, and take \(c > 0\). Because the risk cost is shared, the identities give the whole classification (Figure 10). If \(D > c\), the game is a strict prisoner's dilemma. If \(0 < D < c\), so that racing helps but by less than the risk it creates, it is a stag hunt: mutual restraint and mutual acceleration are both stable, and restraint is better for both. If \(D < 0\), restraint strictly dominates. The two boundaries are special: at \(D = c\) the temptation payoff equals the reward for mutual restraint (\(T = R\)), and at \(D = 0\) a country whose rival has accelerated gains nothing by accelerating too (\(P = S\)). In each case exactly one pair of payoffs is tied, so the game sits on the edge between two types rather than belonging strictly to either.

![Classification of RAND's game](/img/post-singularity/F24.svg)

*Figure 10. RAND's game is classified by one quantity, \(D = (0.5-x)(A-B)\), compared with the shared risk cost \(c\). Derived directly from the payoff identities.*

The shortcut is specific to RAND's structure: if mutual acceleration carried more risk than unilateral acceleration, the same inequality could describe a game of chicken.

Everything strategic in the model rests on two quantities, the shared cost \(c\) and the prize gap \(A - B\). The rest of this part is about what happens to the prize gap when there is no finish line.

### 14. Diffusion, compounding and technological moats

Without a terminal milestone, being first delivers an *exclusive advantage* that others gradually acquire. Think of it as a flow of value \(v(t)\) per month, and keep RAND's other quantities, reinterpreted: \(x\) is now the chance that a cautious country still captures a new advantage first when its rival accelerates, and \(c\) remains a one-off risk cost incurred by accelerating. It erodes through diffusion at rate \(\lambda\), and it may be reinforced for its holder by exclusive compounding at rate \(\gamma\), which is the first recursive loop operating inside one organisation:

$$\frac{dv}{dt} = (\gamma - \lambda)\,v, \qquad v(t) = v_0\,e^{(\gamma-\lambda)t} .$$

With a monthly discount rate \(r\), the present value of the whole stream is

$$F = \int_0^\infty v_0\,e^{-(\lambda + r - \gamma)t}\,dt = \frac{v_0}{\lambda + r - \gamma},$$

provided that \(\gamma < \lambda + r\). Putting \(F\) in place of RAND's prize gap gives a diffusion-adjusted version of RAND's condition. Acceleration pays when

$$(0.5 - x)\,\frac{v_0}{\lambda + r - \gamma} > c .$$

This one line carries most of the argument. Faster diffusion directly reduces the incentive to accelerate. Exclusive compounding increases it. If compounding approaches \(\lambda + r\), the value of a lead becomes unbounded. That does not mean infinite real-world value; it means this simple model has left the range where it makes sense, and a finite horizon or saturation has to be modelled instead.

This is, I think, the most important link between the two halves of the article. **A race does not need AGI to become dangerous.** It needs exclusive advantages that compound faster than they diffuse. The first recursive loop of Section 7, running inside one organisation and kept to itself, is enough. Figure 11 shows how sharply the value of a lead rises as compounding approaches diffusion plus discounting. Near that boundary, small changes in how fast advantages leak or compound make very large differences to the incentive to race.

![Discounted value of leadership](/img/post-singularity/F06.svg)

*Figure 11. The discounted value of a lead, relative to its initial monthly value, across diffusion half-lives and compounding rates, with a 1% monthly discount rate. Beyond the black curve the model's value is unbounded, which marks where the simple model stops being meaningful rather than infinite real value (E03).*

A worked example makes the magnitudes concrete. Take an initial advantage worth 100 units a month, a six-month diffusion half-life (\(\lambda = \ln 2 / 6 \approx 0.116\) a month), a 1% monthly discount rate and a three-year horizon.

| Monthly compounding \(\gamma\) | Advantage after 12 months | After 36 months | Value over 36 months (discounted) | Value with no horizon (discounted) |
|---|---|---|---|---|
| 0 | 25.0 | 1.6 | 788 | 797 |
| 3% | 35.8 | 4.6 | 1,013 | 1,047 |
| 14% | 134.1 | 241.4 | 4,725 | unbounded |

With diffusion alone the advantage halves every six months. Modest compounding stretches that to about eight months. At 14% a month compounding beats diffusion and the lead *grows*, doubling roughly every 28 months; and because \(\gamma\) now exceeds \(\lambda + r\), the value with no horizon is unbounded (Figure 12).

![Pure diffusion versus recursive compounding](/img/post-singularity/F05.svg)

*Figure 12. An exclusive advantage of 100 units a month with a six-month diffusion half-life, under diffusion alone, modest compounding, compounding that exactly matches diffusion, and compounding that outruns it (E04).*

Mapping the diffusion-adjusted condition across diffusion half-lives and compounding rates divides the space in two (Figure 13). Below the boundary the game is a stag hunt and restraint is an equilibrium; above it, unilateral acceleration pays. The boundary is simply the inequality above, drawn for particular values of \(x\), \(c\) and \(v_0\), none of which anyone can observe, so its position is illustrative. What the figure makes visible is the direction: slow diffusion and strong exclusive compounding are what turn a coordination problem into a prisoner's dilemma.

![Acceleration-incentive phase diagram](/img/post-singularity/F07.svg)

*Figure 13. Where unilateral acceleration pays, by diffusion half-life and compounding rate, for \(x = 0.2\), \(c = 300\) and \(v_0 = 100\) a month. The black line is the boundary (E04).*

This is where the moats from Section 5 come back. Compute, capital, data, distribution and engineering knowledge all slow diffusion or speed exclusive compounding. An algorithmic discovery can do the opposite: let a competitor reach a capability without reproducing the leader's infrastructure. In this model that would be a sudden jump in diffusion rather than a smooth rate. Modelling such discoveries as sudden shocks to \(\lambda\) and \(\gamma\) would be a natural next step.

### 15. Cooperation and the danger of distrust

It is tempting to read "the race has no finish line" as bad news. Standard game theory often says the opposite. A prisoner's dilemma repeated a known, finite number of times unravels: there is no reason to cooperate in the last round, so none in the one before, and so on back to the start. A prisoner's dilemma with no known end can sustain cooperation, because each player can make future cooperation depend on present restraint <a id="cite-36"></a>[[36]](#ref-36). RAND's report already analyses this kind of cooperation when each round has some chance of AGI not arriving.

Later RAND work by Philip Root reaches a more pessimistic conclusion <a id="cite-37"></a>[[37]](#ref-37). In his model a finite sequence of rounds lets advantage accumulate and raises the chance of acquiring a decisive "wonder weapon", and repeated play intensifies competition rather than taming it. I think his model and mine describe different worlds rather than contradicting each other. His has a finite horizon and advantage that accumulates; mine has no known horizon and advantage that diffuses. Which world we are in is an empirical question.

The underlying ideas are old: imitation eroding a leader's profits is central to step-by-step innovation models in growth economics <a id="cite-38"></a>[[38]](#ref-38), and limited punishment under imperfect monitoring goes back to Green and Porter's analysis of cartels <a id="cite-39"></a>[[39]](#ref-39). What follows applies them to RAND's structure.

Suppose decisions are made in three-month rounds, and in each round some new exclusive advantage appears whoever gets it. Under the simplest punishment strategy, "grim trigger" (restrain until anyone accelerates, then accelerate for ever), restraint is self-enforcing when the per-round discount factor \(\delta\), which combines patience with the probability that the interaction continues, exceeds a threshold:

$$\delta \ \ge\ \delta^* = 1 - \frac{c\,(\lambda + r - \gamma)}{(0.5 - x)\,v_0} ,$$

which applies when racing pays in a single round (so that there is something to deter) and \(\gamma < \lambda + r\). Here \(v_0\) is the initial monthly value of the advantage created in one round and \(c\) is the risk cost of accelerating in that round. (The ratio is dimensionless: a cost, divided by a monthly flow, multiplied by monthly rates.) The threshold falls as diffusion rises and rises as exclusive compounding rises, at the same rate. If diffusion is fast enough, restraint needs no enforcing at all; it is already each country's best choice. If compounding approaches \(\lambda + r\), the threshold approaches one and no realistic patience sustains restraint.

![The grim-trigger threshold](/img/post-singularity/F09.svg)

*Figure 14. The threshold \(\delta^*\) across diffusion half-lives and compounding rates, for three-month rounds with \(x = 0.2\); each round creates an advantage initially worth 120 units a month, and accelerating in a round costs 75 units. The orange line marks where the threshold equals the available discount factor of 0.941; below it, restraint is self-enforcing (E05).*

The numbers differ from Figure 13 because here a new advantage is created in every round, so it is expressed per round rather than as a single prize. For the example in Figure 14, I took a 1% monthly discount rate and a 97% chance that the interaction continues into each new round, which gives an available discount factor of 0.941. Figure 15 shows three slices through Figure 14. With a six-month half-life the threshold is 0.74 with no compounding, 0.80 with 3% monthly compounding and 0.86 with 6%. With a twelve-month half-life it rises to 0.86, 0.92 and 0.98; with a three-month half-life it falls to 0.50, 0.56 and 0.62. The pattern is the point: **in continuous competition, the bar for restraint rises with how long an advantage effectively persists, relative to the risk cost of pursuing it.**

![The grim-trigger threshold at three compounding rates](/img/post-singularity/F08.svg)

*Figure 15. The same threshold as Figure 14, plotted against diffusion half-life for no compounding, 3% and 6% a month. Where a curve rises above the dashed line, restraint can no longer be enforced (E05).*

The behavioural evidence is suggestive. Fernández Domingos and Han ran a laboratory experiment with an uncertain time horizon, a close experimental analogue to a race with no known end. Their pre-registered hypothesis about risk levels was not supported, but exploratory analysis found that unsafe choices tracked competitive position: being ahead reduced unsafe play and falling behind increased it <a id="cite-40"></a>[[40]](#ref-40). If that finding holds, leads that do not compound, and gaps that diffuse away, should take the edge off exactly that pressure.

The threshold above assumes that defection is always seen and never imagined. Relax that, and noise becomes a threat in its own right. In the same base case (six-month half-life, 3% compounding), a 5% chance of a false alarm in each round raises the threshold from 0.80 to 0.84 even if every real defection is detected. At a 10% false-alarm rate, no degree of patience sustains restraint unless detection exceeds roughly 50%. That is one parameterisation, but the mechanism is general: under grim trigger, every false alarm is treated as a betrayal.

Grim trigger is also brittle in a way the threshold hides. In my simulations with a 3% false-alarm rate, cooperation under grim trigger lasted on average only 17% of a 200-round interaction, because a single false accusation ends it for ever. A more forgiving strategy, which punishes for exactly as long as needed to deter defection (nine rounds here), kept cooperation going 79% of the time. Simulated matches of random length on a standard prisoner's dilemma, where each move has a 5% chance of being flipped by mistake, pointed the same way: when a strategy played against itself, 56% of moves were cooperative under grim trigger, 75% under tit-for-tat and about 90% under more forgiving strategies such as generous tit-for-tat.

Verification research is moving in a useful direction. Baker and colleagues describe six largely independent layers of verification for agreements on large-scale AI development, though many of the technologies involved have yet to be built or tested under pressure <a id="cite-41"></a>[[41]](#ref-41), and an Oxford analysis concludes that many agreements could be verified without speculative technology <a id="cite-42"></a>[[42]](#ref-42). The models add a design requirement: verification needs to be robust to false alarms, and responses to suspected defection need to be proportionate and time-limited rather than permanent.

### 16. Growth, concentration and who bears the costs

Let \(L_i\) be the capability of participant \(i\). Discussions of AI leadership routinely treat three quantities as one:

- **aggregate capability**, \(Q = \sum_i L_i\): how capable the whole ecosystem is becoming;
- **absolute differences**, \(L_i - L_j\): how far apart participants are;
- **relative concentration**, \(\mathcal H = \sum_i p_i^2\) with \(p_i = L_i/Q\): how unevenly the chosen measure of capability is distributed among participants.

The last is a statistic of the capability measure, borrowed from the Herfindahl–Hirschman index used for market concentration. It is not ownership, economic control or geopolitical power, although it may bear on all three.

They move independently (Figure 16). If everyone improves at the same proportional rate, absolute gaps grow while concentration does not change. If everyone declines at different rates, concentration can rise while the ecosystem shrinks. If one participant absorbs knowledge from others without leaking any, concentration rises even when everyone grows at the same rate.

![Aggregate growth versus relative concentration](/img/post-singularity/F10.svg)

*Figure 16. Three counterexamples: equal proportional growth, decline with rising concentration, and one-way diffusion. In the left panel aggregate capability and the absolute gap coincide, so one line hides the other (E08).*

Concentration changes according to an exact identity:

$$\dot{\mathcal H} = \frac{2}{Q}\sum_i (p_i - \mathcal H)\,\dot L_i .$$

A participant's improvement raises concentration only if its share is above the concentration index itself.

Now take two participants growing at constant rates \(g_1 > g_2\), each absorbing capability from the other at a rate \(d\) in proportion to the gap between them (a different quantity from the decay rate \(\lambda\) of an advantage's value in Section 14), so that \(\dot L_1 = g_1 L_1 + d(L_2 - L_1)\) and \(\dot L_2 = g_2 L_2 + d(L_1 - L_2)\). The faster grower's share \(p\) then obeys

$$\dot p = (g_1 - g_2)\,p(1-p) + d(1 - 2p),$$

and settles at

$$p^* = \frac{(\Delta - 2d) + \sqrt{\Delta^2 + 4d^2}}{2\Delta},$$

where \(\Delta = g_1 - g_2\). For any positive diffusion, the leader's share settles strictly below one (Figure 17). With \(g_1 = 0.06\), \(g_2 = 0.03\) and \(d = 0.02\) a month, it settles at two-thirds. That is still substantial concentration. Diffusion does not prevent it; it stops it from becoming total. Meanwhile, as long as the ecosystem is growing, the absolute gap keeps widening, because a fixed share of a growing total is a growing amount. (If capabilities were declining, the absolute gap would shrink with them.) Whether any of this is reassuring depends on whether power follows absolute or relative capability, which the model cannot decide.

![Two-participant leadership dynamics](/img/post-singularity/F11.svg)

*Figure 17. Left: the faster grower's share over time for growth rates of 6% and 3% a month and several absorption rates \(d\); with no diffusion the share goes to one, with \(d = 2\%\) it settles at two-thirds. Right: the equilibrium share as \(d\) increases (E08).*

It is worth being precise here, because the point is easy to get wrong. Unequal fixed growth rates can produce persistent unequal shares even when diffusion is symmetric. What they cannot produce is tipping, where an evenly balanced situation becomes unstable and a small lead turns into a large one. That needs compounding that depends on leadership itself: the first recursive loop running faster for whoever is ahead. If the leader's growth advantage grows with its lead, so that \(g_1 - g_2 = 2\gamma_L(2p - 1)\) for some leadership-dependent compounding rate \(\gamma_L\), the share equation becomes \(\dot p = (2p-1)\,[2\gamma_L p(1-p) - d]\), and an even split becomes unstable exactly when \(\gamma_L > 2d\). Below that threshold competition stays balanced; above it, small leads grow into durable concentration, with the leader's share settling at \(\tfrac12\bigl(1 + \sqrt{1 - 2d/\gamma_L}\bigr)\), still below one.

The race is also not only between countries. Governments, AI companies, employers, investors, infrastructure owners and citizens each capture different benefits from acceleration and bear different shares of its costs. In a model where each actor chooses how much to accelerate, captures some private benefit, imposes some harm on others and shares a probability of catastrophe that rises with total acceleration (Figure 18), the actors who capture benefits while bearing little of the harm accelerate well beyond what is socially optimal, and citizens, who bear most of the catastrophe risk and capture little, would not accelerate at all. Making every actor bear its own harms in full cuts acceleration by about 40% and the probability of catastrophe from 32% to 21%, but welfare stays below the social optimum, where catastrophe probability is about 4%. In this model, making each actor pay for its own harms does not solve a problem whose worst risk is shared by everyone.

![Multi-level benefits and externalities](/img/post-singularity/F15.svg)

*Figure 18. Privately and socially optimal acceleration by actor, and welfare as actors internalise more of the harms they cause (E09).*

Which policies could make restraint self-enforcing when monitoring is imperfect? Starting from a case where restraint fails (6% monthly compounding, 60% detection, 8% false alarms, and a 95% chance that the interaction continues into each round, so that restraint would need a discount factor of 0.998 against an available 0.922), the levers that worked were the ones that attack the two quantities this part keeps returning to. Better verification restored restraint, and so did faster diffusion; together they lowered the requirement to 0.64. Liability worked too, but only if penalties outlived the agreement; if they lapsed when cooperation collapsed, they barely helped. Meeting more often did not help on its own, because each shorter round carried the same chance of a false alarm. Compute caps and benefit sharing moved in the right direction but not far enough alone. And policies that speed diffusion also spread dangerous capabilities, a risk the model does not price.

### 17. What changes for people, organisations and countries

Go back to the excavator. Once machines did the lifting, physical strength stopped deciding who could build. It did not disappear, but its economic significance changed. If the argument of Part I is right, something similar is happening to intellectual work, and it does not depend on anyone building AGI.

A country does not need to produce the most capable model to benefit from AI. If advantages diffuse in months, the gains from adopting, integrating and governing the technology well may outweigh the gains from owning the frontier model. An organisation does not need frontier infrastructure to build valuable applications; much of the value is created in the system around a model. And an individual does not need exceptional unaided intelligence to accomplish exceptional intellectual work, in the same way that an excavator operator does not need exceptional strength.

What starts to matter more is access, adoption, integration, judgement and the speed at which institutions adapt. Judgement does not go away. Someone still has to decide whether an argument is sound and whether an experiment tests what it claims to test. In *The Thinking Machine* I discussed the objection that intelligence may simply move from doing the work to judging it. Even if it does, the qualities that make someone good at judging work done through a machine are not necessarily the ones our current measures of intelligence select for.

There is a strong counterargument, and it deserves its due. Automation has repeatedly created new tasks as well as replacing old ones, and it has complemented human skills at least as often as it has substituted for them. David Autor's account of why there are still so many jobs, after two centuries of automation, rests on exactly this <a id="cite-43"></a>[[43]](#ref-43). Human intelligence will not become irrelevant. What may change is its value as a scarce economic resource, and how that changes will depend on what new work emerges and who has access to the machines.

If producing capability becomes increasingly automated, the binding constraint may move from technology to institutions. I modelled this as a gap between how fast technology transforms a sector and how fast its institutions become prepared for it, where institutions catch up at some rate when they fall behind and AI can add to their capacity (Figure 19).

![Societal adaptation](/img/post-singularity/F16.svg)

*Figure 19. The gap between technological transformation and institutional preparedness under exponential transformation, for slow, faster, AI-assisted and resource-limited AI-assisted institutions. The gap is a conceptual index, not a measurement (E12).*

Under exponential transformation, making institutions four times as responsive more than halved the gap after ten years. AI assistance to institutions helped, but much less when it was resource-limited. The shape of the technology path mattered most of all: the same slow institutions faced a far larger gap under exponential than under linear transformation. The indices are not measured, so the absolute numbers mean nothing; the comparisons between scenarios are what the model offers. Autor's evidence that automation also creates tasks and complements labour is the reason preparedness can rise at all.

### 18. How could we tell which world we are in?

A framework that cannot be wrong is not worth much. The most direct test is between the terminal race and continuous competition.

I ran four versions of the competition with identical base parameters over 200 random seeds (Figure 20): a terminal race in which crossing a capability threshold confers a decisive advantage; continuous competition with diffusion; a recursive ecosystem in which the leader compounds; and the same ecosystem with shared physical bottlenecks and institutional adaptation.

![Terminal versus continuous competition](/img/post-singularity/F04.svg)

*Figure 20. In a terminal race the incentive to accelerate grows as the threshold approaches and the gap between leader and follower locks in after it. Under continuous competition both stay bounded. 200 random seeds with shared parameters (E14).*

![Summary comparison of the four frameworks](/img/post-singularity/F17.svg)

*Figure 21. Final relative gap, final concentration and peak gap between technology and institutions for the four versions: B1 terminal race, B2 continuous competition, B3 recursive ecosystem, B4 recursive ecosystem with bottlenecks and adaptation. Means over 200 seeds (E14).*

They leave different signatures. In the terminal race the incentive to accelerate climbs as the threshold approaches, and the relative gap between leader and follower (the difference in their capabilities divided by the total) widens sharply after it is crossed, ending at 0.66. Under continuous competition it stays near 0.03. The recursive ecosystem does not tip at its base parameters, because leadership-dependent compounding is below twice the diffusion rate; push compounding past that point and the gap rises to 0.33. With shared bottlenecks and institutional adaptation it stays at 0.04 (Figure 21). These signatures are largely built into the assumptions: the terminal race locks in because diffusion is switched off at the threshold. So the simulations are not evidence about the world. What they do is make explicit what each view predicts, and that identifies what to look for. **Under a terminal race, the gap between the frontier and everyone else should widen sharply and persistently near some capability threshold. Under continuous competition, it should stay bounded and fluctuate.** Many other predictions, such as "faster diffusion reduces the incentive to accelerate", hold under both views and cannot tell them apart.

What do the data show so far? Using Epoch AI's capability-index file, which at the time I downloaded it covered model versions released up to September 2025 (Epoch's later published analysis uses newer data that was not in the file), I measured how far the best open-weight model trailed the best closed model: 135 model versions, 63 of them open-weight. Between January 2024 and September 2025 the open frontier trailed the closed frontier by a median of 5.7 months, with a 10–90% range of 2 to 14 months (Figure 22). The figure depends on method: the median was 10.3 months in 2024 and 4.9 months in 2025, and 7.5 months if only models with unrestricted licences count as open. Epoch's own estimate from the same data is about three months, mostly because it averages differently, and its later estimate on newer data is about four months <a id="cite-44"></a>[[44]](#ref-44) <a id="cite-45"></a>[[45]](#ref-45).

![Open versus closed frontier gap](/img/post-singularity/F14.svg)

*Figure 22. Open and closed frontiers on the Epoch Capabilities Index, and the time by which the open frontier trails (E13). Data: Epoch AI, models to September 2025. The lag rises at the end of the window partly because the file contains no open-weight release after July 2025.*

The lag is bounded and fluctuating, which is what continuous competition predicts. But that is weak evidence, because a terminal race predicts the same thing before any threshold is reached. More importantly, **a lag of a few months in capability is not a diffusion half-life of a few months**. A constant lag and an exponential decay imply different values for a lead, and matching a benchmark score is not the same as matching cost, distribution or the economic value of exclusivity. I have not used the lag as \(\lambda\). Estimating diffusion properly needs data on how long exclusive revenue or strategic advantage actually lasts, and public data cannot separate genuine compounding from larger budgets, more researchers or changes in how benchmarks are run.

My framework would be weakened by any of these:

1. a single broadly capable system with indispensable capabilities that coordinated specialised systems cannot reproduce at comparable cost;
2. a frontier gap that widens sharply and persistently near some capability level, rather than staying bounded;
3. leads that stay durable for years regardless of diffusion, meaning exclusive compounding persistently outruns it.

My wager about the strong singularity would be weakened if AI-assisted research gains turn out to be one-off improvements rather than cumulative feedback, or if apparent acceleration disappears once measured against spending, the quality of validation and human effort. METR's results currently cut both ways: no obvious acceleration overall, but a faster trend on verifiable tasks.

There is serious opposing work I have not refuted. Hal Brands argues that fears of catastrophic instability are overblown and that it matters a great deal which country leads <a id="cite-46"></a>[[46]](#ref-46); if relative position confers durable geopolitical leverage, my framework understates the stakes of leading. Others expect a discontinuous takeoff, in which some capability such as autonomous AI research produces a step change in compounding; Paul Christiano's essay on takeoff speeds sets out the distinction clearly, while arguing for the continuous view <a id="cite-47"></a>[[47]](#ref-47). In that world the terminal race returns at exactly the moment it matters most.

The wider literature reads the AI race as a prisoner's dilemma, a trust dilemma, a stag hunt or a game of chicken, depending on its assumptions <a id="cite-48"></a>[[48]](#ref-48) <a id="cite-49"></a>[[49]](#ref-49) <a id="cite-50"></a>[[50]](#ref-50) <a id="cite-51"></a>[[51]](#ref-51) <a id="cite-52"></a>[[52]](#ref-52) <a id="cite-53"></a>[[53]](#ref-53), and proposes responses from verification to compute controls to reducing expectations of an enduring first-mover advantage <a id="cite-54"></a>[[54]](#ref-54) <a id="cite-55"></a>[[55]](#ref-55); Hanson's models of growth under machine intelligence anticipated the continuous framing <a id="cite-56"></a>[[56]](#ref-56). Diffusion and compounding offer one way of saying where each reading applies: the stag hunt where diffusion is fast or compounding weak, the prisoner's dilemma where the reverse holds.

Pulled together, under their assumptions the models of this part say:

- **diffusion reduces the value of an exclusive advantage**, and with it the incentive to race;
- **exclusive compounding increases it**, and when it approaches diffusion plus discounting, the old race returns without needing AGI;
- **indefinitely repeated interaction can make restraint self-enforcing**, and the bar rises with how long an advantage persists;
- **imperfect monitoring can undermine that cooperation**, and false alarms are especially damaging;
- **proportionate, time-limited punishment outperformed permanent punishment** in the settings I simulated;
- **rising aggregate capability does not necessarily mean rising concentration**; persistent unequal shares can arise simply from unequal growth rates, while the tipping of an evenly balanced race into concentration needs compounding that depends on leadership itself.

The most important of these quantities, how long advantages stay exclusive and whether they compound, are not currently measured by anyone.

## Part IV — Towards digital intelligence

### 19. General relative to what?

Part III suggested how much may follow from increasingly effective intelligence, whether or not anything general ever emerges. Part II argued that we do not know what mechanism would make intelligence general. Before asking how to investigate that, there is a question about the word itself.

We call human intelligence general, and within the range of environments people live in, it is. But it has limits that are easy to overlook because we never meet the environments that would expose them. We cannot intuitively perceive spaces of many dimensions. We cannot directly experience the dependencies between millions of concurrent processes, or inspect the complete state of a large distributed system in our heads. Our intelligence developed in bodies, among physical objects and other people, and it is general relative to that.

A digital intelligence would develop somewhere else. It might acquire capabilities that people find hard to recognise or evaluate, and it might lack some that people regard as fundamental. If so, it would be a mistake to measure its generality only by whether it matches people at every human activity, and an equal mistake to assume that, because it is computational, it must be general everywhere.

This suggests a possibility I want to treat as a research question, not a definition: that generality may be a property of the relationship between a learner and a class of environments, rather than an absolute property of the learner (Figure 23). The idea is not new in spirit. Chollet measures intelligence relative to a scope of tasks and the priors a system starts with. Legg and Hutter's measure is relative to a class of computable environments and a way of weighting them. And the no-free-lunch theorems, which are stated for optimisation, say that averaged uniformly over every conceivable problem no method beats any other. Legg and Hutter avoid that conclusion only by weighting simpler environments more heavily, which is itself a choice about which environments matter. Either way, "general everywhere, with no assumptions" is not a coherent target. What remains is a more useful question: how efficiently does a system acquire and transfer capabilities across classes of environment that are increasingly unfamiliar to it, and which classes matter for the kind of thing it is?

![Generality relative to classes of environment](/img/post-singularity/F25.svg)

*Figure 23. A sketch of the question, not a result. Human cognition developed for one class of environments, a computational intelligence would inhabit another, and they overlap. Across all conceivable environments, no learner is better than another on average.*

That is a more modest target than "universal intelligence", and I think a more productive one, because it can be tested.

### 20. An experimental microscope for intelligence

The obvious way to study general intelligence would be to build the largest system possible and test it on everything. I think that is the wrong place to start. In a very large system it is hard to see what is happening. Replaying it exactly, intervening on one mechanism while holding everything else fixed, and accounting for every unit of computation it used are all possible in principle, and interpretability research does some of this, but they are slow and expensive. You can measure what it does, but you struggle to say why.

*Digital Life* worked the other way. It used small computational worlds as microscopes: environments simple enough to inspect completely, replay deterministically and intervene on precisely. The phenomena that survived that scrutiny were narrower than the labels people wanted to give them, but they were real.

For intelligence, the equivalent would be families of small environments whose structure can be controlled: cellular automata, graph worlds, worlds made of programs, systems with hidden state, environments whose rules change partway through, environments where computation itself is the scarce resource. Some should deliberately not be built from familiar physical objects, so that a system cannot succeed merely by applying human intuitions about the physical world.

The first question is simple to state. **Can a system whose underlying model is fixed acquire mechanisms that measurably improve how well it learns environments it has never seen?** Not how well it performs on environments it has already seen, but how quickly and reliably it learns new ones from families it was never shown.

The comparison follows from that (Figure 24). The same fixed model would be run with nothing retained between environments, and then with additions: persistent memory, the ability to discover and reuse abstractions, the ability to run its own experiments, and finally the ability to keep changes to its own learning process. Those arms would share one total budget of computation, attempts and observations, so that whatever an addition costs has to be paid for out of the same budget. Alongside them, a separate scaling control would be given more computation and nothing else, to measure what extra compute alone buys; it is deliberately not budget-matched. And each mechanism would have a matched control with the same memory and tool access but with retention or reuse disabled. If a system improves, the question is which addition caused the improvement, and whether it survives those comparisons.

![A proposed fixed-model experiment](/img/post-singularity/F26.svg)

*Figure 24. A proposed design, not a result: the model is held fixed and what surrounds it is varied, with equal-budget comparisons, a separate scaling control and matched controls. None of these experiments has been run.*

### 21. Detecting generality rather than declaring it

The most important principle I took from *Digital Life* is that properties have to be detected, not declared. Implementing a module called "world model", "memory" or "self-improvement" does not entitle a system to the property the name suggests. Each claim needs a control that would have produced the same result if the claim were false.

| Proposed property | What would count as evidence |
|---|---|
| Learning | Experience measurably changes later performance |
| Transfer | Knowledge acquired in one environment helps in a structurally different one |
| Abstraction | A discovered representation stays useful across different environments |
| Causal understanding | Predictions about interventions beat a correlation-only control |
| Improvement of learning | Retained changes make later acquisition of unfamiliar skills faster or more reliable |
| Discovery | Useful relationships appear that were not individually supplied |

This means accepting that the strong interpretation may fail while something narrower survives. *Digital Life* did not build an organism. But it did identify a few narrower computational properties, candidates for the aerodynamics rather than the bird, that survived the controls I could construct. I expect the same here. A system might show genuine transfer without showing anything I would call general intelligence, and that would still be worth knowing.

There are, then, two research directions. One is making intelligence increasingly effective, and it is well funded, fast-moving and already transforming intellectual work. The other is making intelligence increasingly capable of acquiring and transferring unfamiliar capabilities, and it is much less understood. The second is the investigation I intend to write up next, as *Digital Intelligence: From First Principles*: not a finished book or programme, but an experimental search. Its relationship to *Digital Life* is one of method rather than conclusions: treat human cognition as evidence rather than specification, define in advance what would count as evidence, build matched controls, intervene on the proposed mechanism, reject the interpretations that fail and keep what survives. None of these experiments has been run yet. I would rather find one small mechanism that genuinely improves how a system learns unfamiliar things than build a large system that does everything and explains nothing.

### 22. Conclusion

Strength stopped deciding who could build once machines could lift. Something similar is happening to intelligence. We have learned to build systems that produce intellectually valuable work, and to amplify that work through speed, scale, stronger models, better algorithms and better systems. That alone may be enough to transform civilisation, and in the productive sense I described in *The Singularity Is Here*, I think it already is.

Removing the finish line from the AI race does not remove the dilemma. It changes what the dilemma is about: whether exclusive advantages compound faster than they diffuse, whether defection can be seen as well as whether it pays, whether verification survives false alarms, whether power follows absolute or relative capability, and whether institutions can move as fast as advantages erode. None of that requires AGI to exist.

But amplifying intelligence is not the same as making it general. Making systems more effective has not been shown to make them proportionately more general, and human cognition, which proves that general intelligence is possible, may not tell us how to build it in a computer. Perhaps the next step is not to build a machine that resembles a human mind, but to discover what intelligence can become within computation itself.

We have learned how to amplify intelligence. We are beginning to learn how intelligence can contribute to its own improvement. But what would it take to make intelligence genuinely general?

## Reproducibility {#reproducibility}

Figures whose captions describe them as conceptual, teaching or proposed are illustrations, not results; Figure 3 is computed directly from its formulas. The figures that name an experiment in their caption, and the other numerical results in Part III, come from fourteen computational experiments (E01–E14). Only Figure 22 uses real data, from Epoch AI's published capability-index file. Threshold crossing in the network simulations is numerical evidence consistent with blow-up, not proof of it.

The code, data, parameters and tests will be published as a single companion notebook, `notebooks/post/beyond-agi-post-singularity.ipynb`, in the [programmer.ie.notebooks](https://github.com/ernanhughes/programmer.ie.notebooks) repository, once it runs cleanly from start to finish on a fresh machine. It does not yet: the innovation-network simulation behind Figure 8 and the 395-of-400 result in Section 12 does not yet finish on other machines, and I am investigating why. A link will be added here when it has.

## References

<a id="ref-1"></a>
**[1]** Lisa Abraham, Joshua Kavner and Alvin Moon, [A Prisoner's Dilemma in the Race to Artificial General Intelligence](https://doi.org/10.7249/RRA4245-1), RAND Corporation, RR-A4245-1, December 2025. [↩](#cite-1)

<a id="ref-2"></a>
**[2]** François Chollet, [On the Measure of Intelligence](https://arxiv.org/abs/1911.01547), arXiv:1911.01547, 2019. [↩](#cite-2)

<a id="ref-3"></a>
**[3]** Shane Legg and Marcus Hutter, [Universal Intelligence: A Definition of Machine Intelligence](https://doi.org/10.1007/s11023-007-9079-x), *Minds and Machines* 17(4), 391–444, 2007. [↩](#cite-3)

<a id="ref-4"></a>
**[4]** Gene M. Amdahl, [Validity of the Single Processor Approach to Achieving Large Scale Computing Capabilities](https://doi.org/10.1145/1465482.1465560), *Proceedings of the AFIPS Spring Joint Computer Conference*, 483–485, 1967. [↩](#cite-4)

<a id="ref-5"></a>
**[5]** Bradley Brown, Jordan Juravsky, Ryan Ehrlich, Ronald Clark, Quoc V. Le, Christopher Ré and Azalia Mirhoseini, [Large Language Monkeys: Scaling Inference Compute with Repeated Sampling](https://arxiv.org/abs/2407.21787), arXiv:2407.21787, 2024. [↩](#cite-5)

<a id="ref-6"></a>
**[6]** Elliot Myunghoon Kim, Avi Garg, Kenny Peng and Nikhil Garg, [Correlated Errors in Large Language Models](https://proceedings.mlr.press/v267/kim25e.html), *Proceedings of the 42nd International Conference on Machine Learning*, PMLR 267, 30038–30066, 2025. [↩](#cite-6)

<a id="ref-7"></a>
**[7]** DeepSeek-AI, [DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437), arXiv:2412.19437, December 2024. [↩](#cite-7)

<a id="ref-8"></a>
**[8]** Alexander Novikov et al., [AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131), arXiv:2506.13131, 2025 (white paper; announced by Google DeepMind on 14 May 2025). [↩](#cite-8)

<a id="ref-9"></a>
**[9]** Anson Ho, Tamay Besiroglu, Ege Erdil, David Owen, Robi Rahman, Zifan Carl Guo, David Atkinson, Neil Thompson and Jaime Sevilla, [Algorithmic progress in language models](https://doi.org/10.52202/079017-1856), *Advances in Neural Information Processing Systems 37* (NeurIPS 2024). [↩](#cite-9)

<a id="ref-10"></a>
**[10]** Dhruv Srikanth, Bingchen Zhao, Dixing Xu, Yuxiang Wu and Zhengyao Jiang, [Recursive self-improvement of AI research agents](https://arxiv.org/abs/2609.26457), arXiv:2609.26457, September 2026 (preprint). [↩](#cite-10)

<a id="ref-11"></a>
**[11]** Stephen M. Omohundro, [The Basic AI Drives](https://selfawaresystems.com/2007/11/30/paper-on-the-basic-ai-drives/), in P. Wang, B. Goertzel and S. Franklin (eds), *Artificial General Intelligence 2008: Proceedings of the First AGI Conference*, IOS Press, 483–492, 2008. [↩](#cite-11)

<a id="ref-12"></a>
**[12]** Bo Yang, [Self-Replicating Hierarchical Structures Emerge in a Binary Cellular Automaton](https://arxiv.org/abs/2305.19504), arXiv:2305.19504, May 2023; journal version published in *Artificial Life* 31(1), 2025. [↩](#cite-12)

<a id="ref-13"></a>
**[13]** Arend Hintze and Clifford Bohm, [Rethinking Self-Replication: Detecting Distributed Selfhood in the Outlier Cellular Automaton](https://arxiv.org/abs/2508.08047), arXiv:2508.08047, August 2025. [↩](#cite-13)

<a id="ref-14"></a>
**[14]** Yann LeCun, [A Path Towards Autonomous Machine Intelligence](https://openreview.net/forum?id=BZ5a1r-kVsf), version 0.9.2, 27 June 2022. [↩](#cite-14)

<a id="ref-15"></a>
**[15]** Mahmoud Assran et al., [Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture](https://arxiv.org/abs/2301.08243), *CVPR 2023* (I-JEPA). [↩](#cite-15)

<a id="ref-16"></a>
**[16]** Adrien Bardes et al., [Revisiting Feature Prediction for Learning Visual Representations from Video](https://arxiv.org/abs/2404.08471), arXiv:2404.08471, 2024 (V-JEPA). [↩](#cite-16)

<a id="ref-17"></a>
**[17]** Mahmoud Assran et al., [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985), arXiv:2506.09985, June 2025. [↩](#cite-17)

<a id="ref-18"></a>
**[18]** Chelsea Finn, Pieter Abbeel and Sergey Levine, [Model-Agnostic Meta-Learning for Fast Adaptation of Deep Networks](https://arxiv.org/abs/1703.03400), *ICML 2017*. [↩](#cite-18)

<a id="ref-19"></a>
**[19]** Kevin Ellis et al., [DreamCoder: Bootstrapping Inductive Program Synthesis with Wake-Sleep Library Learning](https://doi.org/10.1145/3453483.3454080), *PLDI 2021*. [↩](#cite-19)

<a id="ref-20"></a>
**[20]** Rui Wang, Joel Lehman, Jeff Clune and Kenneth O. Stanley, [Paired Open-Ended Trailblazer (POET): Endlessly Generating Increasingly Complex and Diverse Learning Environments and Their Solutions](https://arxiv.org/abs/1901.01753), arXiv:1901.01753, 2019. [↩](#cite-20)

<a id="ref-21"></a>
**[21]** Joel Lehman and Kenneth O. Stanley, [Abandoning Objectives: Evolution Through the Search for Novelty Alone](https://doi.org/10.1162/EVCO_a_00025), *Evolutionary Computation* 19(2), 189–223, 2011. [↩](#cite-21)

<a id="ref-22"></a>
**[22]** Martin Arjovsky, Léon Bottou, Ishaan Gulrajani and David Lopez-Paz, [Invariant Risk Minimization](https://arxiv.org/abs/1907.02893), arXiv:1907.02893, 2019. [↩](#cite-22)

<a id="ref-23"></a>
**[23]** Bernhard Schölkopf, Francesco Locatello, Stefan Bauer, Nan Rosemary Ke, Nal Kalchbrenner, Anirudh Goyal and Yoshua Bengio, [Toward Causal Representation Learning](https://doi.org/10.1109/JPROC.2021.3058954), *Proceedings of the IEEE* 109(5), 612–634, 2021. [↩](#cite-23)

<a id="ref-24"></a>
**[24]** James Kirkpatrick et al., [Overcoming catastrophic forgetting in neural networks](https://doi.org/10.1073/pnas.1611835114), *Proceedings of the National Academy of Sciences* 114(13), 3521–3526, 2017. [↩](#cite-24)

<a id="ref-25"></a>
**[25]** Marcus Hutter, [*Universal Artificial Intelligence: Sequential Decisions Based on Algorithmic Probability*](https://doi.org/10.1007/b138233), Springer, 2005. [↩](#cite-25)

<a id="ref-26"></a>
**[26]** Jürgen Schmidhuber, [Gödel Machines: Fully Self-Referential Optimal Universal Self-Improvers](https://arxiv.org/abs/cs/0309048), in B. Goertzel and C. Pennachin (eds), *Artificial General Intelligence*, Springer, 2007 (first circulated 2003). [↩](#cite-26)

<a id="ref-27"></a>
**[27]** David H. Wolpert and William G. Macready, [No Free Lunch Theorems for Optimization](https://doi.org/10.1109/4235.585893), *IEEE Transactions on Evolutionary Computation* 1(1), 67–82, 1997. [↩](#cite-27)

<a id="ref-28"></a>
**[28]** Brenden M. Lake, Tomer D. Ullman, Joshua B. Tenenbaum and Samuel J. Gershman, [Building machines that learn and think like people](https://doi.org/10.1017/S0140525X16001837), *Behavioral and Brain Sciences* 40, e253, 2017. [↩](#cite-28)

<a id="ref-29"></a>
**[29]** Philippe Aghion, Benjamin F. Jones and Charles I. Jones, [Artificial Intelligence and Economic Growth](https://www.nber.org/papers/w23928), NBER Working Paper 23928, 2017; published in *The Economics of Artificial Intelligence: An Agenda*, 2019. [↩](#cite-29)

<a id="ref-30"></a>
**[30]** Tom Davidson, Basil Halperin, Thomas Houlden and Anton Korinek, [When Does Automating AI Research Produce Explosive Growth? Feedback Loops in Innovation Networks](https://doi.org/10.3386/w35155), NBER Working Paper 35155, 2026. [↩](#cite-30)

<a id="ref-31"></a>
**[31]** Charles I. Jones and Christopher Tonetti, [Past Automation and Future AI: How Weak Links Tame the Growth Explosion](https://doi.org/10.3386/w36050), NBER Working Paper 36050, November 2026. [↩](#cite-31)

<a id="ref-32"></a>
**[32]** K. Eric Drexler, [Reframing Superintelligence: Comprehensive AI Services as General Intelligence](https://ora.ox.ac.uk/objects/uuid:9c05427a-6390-4b42-9c55-ee45f73a26ad), Future of Humanity Institute, University of Oxford, technical report, 2019. [↩](#cite-32)

<a id="ref-33"></a>
**[33]** Vernor Vinge, [The Coming Technological Singularity: How to Survive in the Post-Human Era](https://ntrs.nasa.gov/citations/19940022856), *Vision-21* symposium, NASA Lewis Research Center, 1993. [↩](#cite-33)

<a id="ref-34"></a>
**[34]** Megan Kinniment et al., [AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure](https://metr.org/blog/2026-11-20-q4-2026-capability-update/), METR, 20 November 2026. [↩](#cite-34)

<a id="ref-35"></a>
**[35]** Lukas Althoff, Basil Halperin, Brian Jabarian, Andrew Koh, Arjun Ramani, Philip Trammell, Parker Whitfill and Cheryl Wu, [The Economics of Recursive Self-Improvement](https://digitaleconomy.stanford.edu/publication/the-economics-of-recursive-self-improvement/), working paper, July 2026. [↩](#cite-35)

<a id="ref-36"></a>
**[36]** Drew Fudenberg and Eric Maskin, The Folk Theorem in Repeated Games with Discounting or with Incomplete Information, [*Econometrica* 54(3), 533–554](https://www.jstor.org/stable/1911307), 1986. [↩](#cite-36)

<a id="ref-37"></a>
**[37]** Philip Root, [Equilibrium Strategies on the Path to Artificial General Intelligence](https://www.rand.org/pubs/perspectives/PEA4788-1.html), RAND Corporation, PE-A4788-1, June 2026. [↩](#cite-37)

<a id="ref-38"></a>
**[38]** Philippe Aghion, Christopher Harris, Peter Howitt and John Vickers, Competition, Imitation and Growth with Step-by-Step Innovation, [*Review of Economic Studies* 68(3), 467–492](https://econpapers.repec.org/RePEc:oup:restud:v:68:y:2001:i:3:p:467-492.), 2001. [↩](#cite-38)

<a id="ref-39"></a>
**[39]** Edward J. Green and Robert H. Porter, Noncooperative Collusion under Imperfect Price Information, [*Econometrica* 52(1), 87–100](https://www.jstor.org/stable/1911462), 1984. [↩](#cite-39)

<a id="ref-40"></a>
**[40]** Elias Fernández Domingos and The Anh Han, [Falling Behind Drives Unsafe Development in an Idealised AI Race Experiment](https://arxiv.org/abs/2607.26034), arXiv:2607.26034, July 2026 (preprint). [↩](#cite-40)

<a id="ref-41"></a>
**[41]** Mauricio Baker, Gabriel Kulp, Oliver Marks, Miles Brundage and Lennart Heim, [Verifying International Agreements on AI: Six Layers of Verification for Rules on Large-Scale AI Development and Deployment](https://arxiv.org/abs/2507.15916), arXiv:2507.15916, 2025. [↩](#cite-41)

<a id="ref-42"></a>
**[42]** Ben Harack, Robert F. Trager et al., [Verification for International AI Governance](https://www.oxfordmartin.ox.ac.uk/publications/verification-for-international-ai-governance), Oxford Martin AI Governance Initiative, July 2025. [↩](#cite-42)

<a id="ref-43"></a>
**[43]** David H. Autor, [Why Are There Still So Many Jobs? The History and Future of Workplace Automation](https://doi.org/10.1257/jep.29.3.3), *Journal of Economic Perspectives* 29(3), 3–30, 2015. [↩](#cite-43)

<a id="ref-44"></a>
**[44]** Luke Emberson, [Open-weight models lag state-of-the-art by around 3 months on average](https://epoch.ai/data-insights/open-weights-vs-closed-weights-models), Epoch AI, October 2025. [↩](#cite-44)

<a id="ref-45"></a>
**[45]** Jack Edwards and Luke Emberson, [Open models lag state-of-the-art closed models by 4 months](https://epoch.ai/data-insights/open-closed-eci-gap), Epoch AI, May 2026. [↩](#cite-45)

<a id="ref-46"></a>
**[46]** Hal Brands, [Don't Sweat the AGI Race: Why Concerns About Catastrophic Instability Are Overblown](https://www.rand.org/pubs/perspectives/PEA4188-1.html), RAND Corporation, PE-A4188-1, September 2025. [↩](#cite-46)

<a id="ref-47"></a>
**[47]** Paul Christiano, [Takeoff speeds](https://sideways-view.com/2018/02/24/takeoff-speeds/), *The Sideways View*, 24 February 2018. [↩](#cite-47)

<a id="ref-48"></a>
**[48]** Stuart Armstrong, Nick Bostrom and Carl Shulman, [Racing to the precipice: a model of artificial intelligence development](https://doi.org/10.1007/s00146-015-0590-y), *AI & Society* 31(2), 201–206, 2016. [↩](#cite-48)

<a id="ref-49"></a>
**[49]** Stephen Cave and Seán S. Ó hÉigeartaigh, [An AI Race for Strategic Advantage: Rhetoric and Risks](https://doi.org/10.1145/3278721.3278780), *Proceedings of AIES 2018*, 36–40. [↩](#cite-49)

<a id="ref-50"></a>
**[50]** The Anh Han, Luís Moniz Pereira, Francisco C. Santos and Tom Lenaerts, [To regulate or not: a social dynamics analysis of the race for AI supremacy](https://arxiv.org/abs/1907.12393), arXiv:1907.12393, 2019. [↩](#cite-50)

<a id="ref-51"></a>
**[51]** Corin Katzke and Gideon Futerman, [The Manhattan Trap: Why a Race to Artificial Superintelligence is Self-Defeating](https://arxiv.org/abs/2501.14749), arXiv:2501.14749, January 2025 (preprint). [↩](#cite-51)

<a id="ref-52"></a>
**[52]** Craig Martin and Michael J. Kelly, [A Game-Theory Basis for U.S.-China Cooperation on AI Governance (Part I)](https://www.justsecurity.org/164387/game-theory-basis-us-china-cooperation-ai/), *Just Security*, 17 November 2026. [↩](#cite-52)

<a id="ref-53"></a>
**[53]** Bruno Biais, Augustin Landier and Xavier Vives, [The Simple Game Theory of AI Races](https://blog.iese.edu/xvives/files/2026/11/AI-races.pdf), November 2026. [↩](#cite-53)

<a id="ref-54"></a>
**[54]** Ananthi Al Ramiah, Raymond Koopmanschap, Josh Thorsteinson, Sadruddin Khan, Jim Zhou, Shafira Noh, Joep Meindertsma and Farhan Shafiq, [Toward a Global Regime for Compute Governance: Building the Pause Button](https://arxiv.org/abs/2506.20530), arXiv:2506.20530, 2025. [↩](#cite-54)

<a id="ref-55"></a>
**[55]** David R. Frelinger and Karl P. Mueller, [The AGI Rideout Strategy for Reducing Strategic Risk and Promoting Stability in the Transition to Artificial General Intelligence](https://www.rand.org/pubs/perspectives/PEA4347-1.html), RAND Corporation, PE-A4347-1, April 2026. [↩](#cite-55)

<a id="ref-56"></a>
**[56]** Robin Hanson, [Economic Growth Given Machine Intelligence](https://mason.gmu.edu/~rhanson/aigrow.pdf), working paper, undated. [↩](#cite-56)
