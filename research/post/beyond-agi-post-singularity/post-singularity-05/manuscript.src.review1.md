+++
title = "Beyond AGI: Technological Competition in a Post-Singularity World"
date = '2026-12-02T10:00:00Z'
draft = true
description = "We know how to amplify intelligence. We are beginning to apply it to its own improvement. But what would make it general? Effective intelligence, recursive improvement, a singularity without AGI, and what happens to the AI race when there is no finish line."
tags = ["AI", "AGI", "Singularity", "Game Theory", "AI Governance", "Research"]
categories = ["Research"]
author = "Ernan Hughes"
thumbnail = '/img/post-singularity/F01.png'
+++

*Effective intelligence, recursive improvement and the search for digital intelligence*

## Part I — The intelligence we are actually building

### 1. What happened to physical strength?

For most of history, physical strength decided a great deal about a person's working life: what work they could do, what they were paid and how others regarded them. Then came the machines. A slight person at the controls of an excavator can move more earth in an afternoon than a team of strong labourers can move in a week.

The excavator did not make its operator stronger. Nor did it make strength meaningless. What it changed was the *relationship* between a person's strength and what that person could accomplish. On a modern building site, knowing how strong someone is tells you very little about how much earth they will move.

I have argued in [*The Thinking Machine*](/books/the-thinking-machine/) that intelligence is next. A calculator does not understand mathematics as a mathematician does, yet it changed the value of manual calculation. A language model does not need to reproduce human cognition to produce work that is intellectually useful. Once a person can think *through* a machine, their unaided intelligence stops being a reliable guide to what they can achieve.

That raises a question I have not been able to put down. Suppose we have a system that performs some intellectual task about as well as a competent person. Suppose it works a thousand times faster, and suppose we run a thousand copies of it at once. Have we made intelligence a million times greater?

My answer is no, or at least not in the sense the question implies. We will have made something a million times greater, and it may matter enormously. But it is not obviously the same thing as intelligence, and it is certainly not the same thing as *general* intelligence. A thousand fast calculators are not a mathematician. A thousand copies of a model that shares a blind spot share the blind spot.

This article is about the gap between those two things. We have learned how to amplify what intelligence can accomplish. We are beginning to learn how intelligence can contribute to its own improvement. What we have not established is the mechanism by which increasingly *effective* intelligence becomes increasingly *general* intelligence. I think that missing mechanism is the most interesting open question in the field, and I think we may not need to answer it to experience something very like a technological singularity.

The article has four parts. The first separates effective intelligence from general intelligence and looks at how the first can be multiplied. The second asks what recursive improvement actually improves, and why human cognition may be the wrong blueprint for general intelligence in a computer. The third follows the consequences of a world that is being transformed by AI without a clear arrival of AGI, starting from RAND's model of the race to AGI [@abraham2025rand] and asking what happens to that race when there is no finish line. The fourth describes how I intend to investigate the missing mechanism experimentally.

### 2. Effective intelligence and general intelligence

A practical definition helps. By *intelligence* I mean a capacity to acquire, interpret and apply information in order to understand situations, solve problems and achieve objectives. That is deliberately broad. It is not the same as the amount of computation taking place: a system can perform an astronomical number of operations without doing anything intelligent. Nor is it the same as consciousness. A system can solve problems without any inner experience, and nothing in this article depends on settling whether machines have one.

Inside that broad definition there are two quite different things, and most arguments about AGI blur them.

**Effective intelligence** is the capacity of a system to produce useful intellectual outcomes under particular conditions. The important word is *system*. When I use a model to investigate a problem, the thing producing the result is not just the model. It is the model, the person directing it, the code it can run, the tests that check its work, the notes and repositories it can read, and the sequence of steps through which an answer is proposed, checked and corrected. Effective intelligence belongs to that whole arrangement.

That is why it cannot be reduced to one number. Consider five different questions about the same system:

- How capable is the underlying model?
- How capable is the complete system the model sits inside?
- How much intellectual activity can the system carry out per hour?
- How good is the work that comes out?
- How wide a range of unfamiliar problems can it solve?

These can move independently. A better test harness raises the capability of the system without changing the model at all. Running more copies raises the amount of activity without raising the quality of any single piece of work. A faster model can produce more mediocre work. And none of the first four tells you much about the fifth.

**General intelligence** is about the fifth question. I mean the capacity to acquire, adapt and transfer useful capabilities across unfamiliar problems and environments. It is not the number of things a system can already do. It is what happens when what it can already do is not enough: when the rules change, when the relevant representation has to be discovered rather than supplied, when knowledge learned in one place has to be used somewhere structurally different, when the system has to notice that its methods have stopped working and find new ones.

The distinction between competence already acquired and the capacity to acquire new competence has a respectable pedigree. François Chollet argues that intelligence should be measured as skill-acquisition efficiency: how efficiently a system turns its prior knowledge and experience into new skill across a range of tasks, taking into account how much it was given in advance [@chollet2019measure]. His Abstraction and Reasoning Corpus was built to test this, with puzzles intended to be novel and to require only a small set of priors that people share. Shane Legg and Marcus Hutter define universal intelligence as an agent's expected ability to achieve goals across all computable environments, weighting simpler environments more heavily [@legg2007universal]. Both point at generality rather than accumulated skill.

Neither solves the measurement problem. ARC tasks are designed to be unfamiliar, but nobody can guarantee that a system trained on a large fraction of the internet has never seen anything similar, and the difficulty of controlling prior exposure grows as training sets grow. Legg and Hutter's measure is exact but cannot be computed. I use these ideas as lenses, not as instruments.

It is also important to say what I am *not* claiming. Current language models already generalise, sometimes impressively. They solve problems that were not in their training data and transfer patterns across domains. The claim is narrower: making a system more effective does not necessarily make it more general in the same proportion, and nothing we currently know establishes that piling up effectiveness must eventually produce a distinct transition to general intelligence.

There is a deeper doubt underneath this that I should declare. I am not convinced that computation, as we currently build it, instantiates the same kind of intelligence that a person has, rather than producing a remarkably good simulacrum of it. Several different things can be meant by "a machine is intelligent": that it reproduces intelligent behaviour, that it achieves equivalent outcomes, that it has equivalent internal mechanisms, that it understands, or that it has some experience of understanding. I do not know how to settle that question, and this article does not try. Its argument works whichever way a reader leans. If machines only ever produce outcomes, those outcomes are already transforming intellectual work. If they can become genuinely intelligent, we still need to understand what would make them general.

### 3. Can intelligence be multiplied?

Return to the thought experiment: a system as capable as a person at some task, a thousand times faster, running a thousand copies. A rough accounting relationship helps to see what does and does not multiply:

$$A = C \times S \times N \times \eta .$$

Here \(A\) is useful intellectual output per unit of time, measured in whatever unit suits the task (verified results per hour, say). \(C\) is the useful output of one baseline unit of work, \(S\) is how much faster each instance works than the baseline, \(N\) is the number of instances working in parallel, and \(\eta\), a number between zero and one, is the fraction of that raw activity that survives coordination, duplication, error and verification as useful output. This is a way of organising the discussion, not a law of nature. Real systems do not factor this neatly, and the terms interact.

With \(S = 1{,}000\) and \(N = 1{,}000\), raw activity rises a millionfold. Everything interesting is hidden in \(\eta\).

Some of the reasons \(\eta\) falls are familiar to anyone who has managed a large team. Parallel workers duplicate each other. They need to communicate, and communication takes time. Some tasks are sequential: step four cannot begin until step three is known to be right. Gene Amdahl pointed out in 1967 that the serial part of a computation limits the benefit of adding processors [@amdahl1967validity]. If a fraction \(s\) of a task must be done in sequence, then even infinitely many parallel workers cannot make it more than \(1/s\) times faster. If one percent of the work is serial, the ceiling is a hundredfold.

Other reasons are specific to machine intelligence. Errors can be correlated, so that a thousand instances make the same mistake rather than a thousand different ones. Every output needs to be checked, and checking can become the bottleneck. And wrong output is not merely useless. It can be actively harmful, because someone has to discover that it is wrong.

Even so, small fractions of very large numbers are large. If only one percent of a millionfold increase in activity survived as useful output, that would still be a ten-thousandfold increase. That is arithmetic on a hypothetical, not a forecast, and it says nothing about whether any real system achieves it. But it shows why effective intelligence could transform intellectual work even if most of the theoretical multiplication is lost. It also shows the limit of the argument. A ten-thousandfold increase in useful output within the range of problems a system can already handle is not a ten-thousandfold increase in its ability to handle problems outside that range.

### 4. When quantity becomes quality

There is one way in which more activity can genuinely produce better work rather than just more of it: when the activity is organised as search. If a single attempt succeeds with probability \(p\), and attempts are independent, then the probability that at least one of \(n\) attempts succeeds is

$$P(\text{success}) = 1 - (1-p)^n .$$

A five percent chance per attempt becomes a forty percent chance with ten attempts and better than ninety-nine percent with a hundred. This is not hypothetical. When Brown and colleagues sampled many candidate solutions to software engineering problems from an open model, the share of problems for which at least one candidate was correct rose from 15.9% with one sample to 56% with 250, above the best single-attempt result of the time from stronger models [@brown2024monkeys].

The formula depends on assumptions that fail in instructive ways, and Figure 1 shows three of them.

![Repeated attempts under independence, correlation and limited reach](/img/post-singularity/F19.svg)

*Figure 1. A teaching example, not an experiment. Every curve starts from the same 5% chance per attempt. Independent attempts (blue) approach certainty. When some problems are simply harder for this system than others, so that attempts on the same problem succeed or fail together (orange), coverage grows far more slowly. When some problems lie outside what the system can express at all (green), no number of attempts gets past that ceiling.*

The first assumption is independence. Attempts generated by the same model share the same training, the same habits and the same misunderstandings. Different models may not help as much as we would hope: in a study of more than 350 language models, Kim and colleagues found that models agree on the same wrong answer far more often than chance would predict, and that more accurate models have more correlated errors [@kim2025correlated]. Correlation changes the shape of the curve, not just its level.

The second assumption is reach. If the right answer lies outside anything the generator can produce, a billion samples will not find it. Search amplifies what a system can already express; it does not extend what it can express.

The third assumption, and the one I find most important, is recognition. The formula counts a problem as solved if any attempt was correct. But someone, or something, has to tell which one. Where there is an automatic check, such as a test suite or a proof checker, finding and recognising come together. Where there is not, they come apart. In the same study of repeated sampling, the usual methods for picking an answer from many samples, majority voting and learned reward models, stopped improving after a few hundred samples even as the chance that a correct answer was somewhere in the pile kept rising [@brown2024monkeys]. Finding a correct candidate and knowing that you have found it are different capabilities.

What turns quantity into quality, then, is not the quantity. It is the mechanism that generates candidates, evaluates them, keeps what works and searches differently next time. That is an algorithm, and algorithms can be improved.

### 5. Better models, better algorithms, better systems

My experience building software with AI has convinced me of two things that pull in opposite directions.

The first is that capability matters. A weak model can be considerably worse than no model at all. In [*Machine Coding*](/books/machine-coding/) I described watching weaker models produce inferior software when they were asked to make architectural decisions without enough context or supervision, with tests that looked thorough while proving little. In research the problem is subtler. A plausible but wrong explanation can send an investigation in the wrong direction for days. The cost is not the cost of the inference. It is the time spent checking, undoing and recovering, and sometimes the promising idea abandoned because a confident answer said it would not work. For any particular task there seems to be a minimum level of capability below which automation adds work rather than removing it. I do not have a measurement of where that threshold sits, and I doubt there is a single one; it depends on the task and on how cheaply errors can be caught. But it is the reason a stronger model can make an entire way of working possible that was not worth attempting before.

The second is that capability is not everything. Much of the improvement I have seen in AI-assisted software development did not come from the model alone. It came from the system around it: planning before implementation, running the tests, letting the model try, check and correct, having a separate reviewer start from the original intention rather than the implementer's summary. A modest model in an environment that lets it check its own work can beat a stronger model that cannot.

So it helps to separate three kinds of progress. *Model improvement* raises the capability of the underlying model: better representations, better reasoning, more reliable output. *Algorithmic improvement* changes how capability is produced or used: architectures, training methods, inference procedures, search, memory and verification. *System improvement* changes how available capabilities are organised and applied to real work.

These categories overlap. A model's architecture and training procedure are algorithms, and a training breakthrough is both an algorithmic and a model improvement. The distinction I care about is between raising the capability of the underlying model and improving the mechanisms through which whatever capability exists gets turned into results. Both matter. The second is easier to overlook.

My expectation, and it is an expectation rather than a finding, is that stronger models will keep improving ordinary intellectual work, but that the next large discontinuity is more likely to come from an algorithmic or system breakthrough than from building ever larger data centres. Two examples show why I take the possibility seriously.

DeepSeek-V3 is a Mixture-of-Experts language model with 671 billion parameters, of which 37 billion are active for any one token, trained on 14.8 trillion tokens [@deepseek2024v3]. Its technical report puts the cost of the training runs it reports (pre-training, context extension and post-training) at 2.788 million H800 GPU-hours, about $5.6 million at an assumed rental price of $2 per GPU-hour. The report itself notes that this covers only the official training run and excludes earlier research and ablation experiments on architectures, algorithms and data. It does not say what the whole programme cost, and nobody should read the figure as the cost of developing the model. What the example does show is that combining efficiency techniques, several of them already known (a sparse mixture of experts, a compressed attention mechanism, low-precision training, predicting several tokens at once), changed what could be achieved for a given amount of compute.

AlphaEvolve is a different kind of example. Google DeepMind combined language models with an evolutionary search loop and automatic evaluators that run and score each candidate program [@novikov2025alphaevolve]. The company reports that a scheduling heuristic it found has recovered, on average, 0.7% of Google's worldwide computing resources, and that it found a way to multiply 4×4 complex-valued matrices using 48 scalar multiplications. These are the developers' own reports about an internal system; I have not seen them independently reproduced. The interesting point is the mechanism. The models were not retrained. Existing models were placed inside a loop that generated, tested and retained improvements, and the loop found things the models alone did not.

Neither example shows that algorithms will dominate compute scaling, and the best evidence I know points the other way over the past decade. Ho and colleagues estimate that the compute needed to reach a given level of language-model performance halved roughly every eight months between 2012 and 2023, but that larger training runs still contributed more to progress than better algorithms did [@ho2024algorithmic]. Efficiency gains are also partly spent on building bigger models. Large laboratories make algorithmic discoveries too, and more resources may make discoveries more likely, so I do not assume breakthroughs favour small organisations. My point is narrower. A competitive advantage built from compute, capital, proprietary models, data, engineering knowledge, distribution and relationships can be changed by an idea that does not require reproducing any of them. Part III returns to what that means for the race.

## Part II — The missing mechanism

### 6. Two different paths of technological development

Put the pieces together and two different trajectories appear.

On the first, systems become more effective. Models get stronger, systems run faster and in parallel, tools, memory and verification improve, feedback loops tighten, and some of the improvement is applied to the process of improvement itself. This can produce extraordinary outcomes. I think it is already producing them.

On the second, systems become more general. They get better at acquiring capabilities they did not have: discovering useful representations, learning unfamiliar rules, building abstractions they can reuse, transferring what they learned, recognising when their assumptions are wrong and changing how they learn.

![Effectiveness and generality as separate trajectories](/img/post-singularity/F18.svg)

*Figure 2. A conceptual sketch. Effectiveness and generality are drawn on separate scales because there is no common unit for them, and neither curve is measured. The question mark is the point of the article: what mechanism, if any, would bend the second curve?*

The two are not independent. Larger and better-trained models generalise better than smaller ones, and search and tools can extend what a system can do on unfamiliar problems. But there is no established relationship that makes improvement on the first path *necessarily* produce improvement on the second, and certainly none that guarantees that enough of the first eventually produces a sharp transition to the second. The usual story assumes that if we keep making systems more capable, generality will arrive along the way. Perhaps it will. I would like to know why it should.

So the question I want to investigate is this: what mechanism would turn increasingly effective intelligence into increasingly general intelligence?

### 7. What does recursive improvement actually improve?

Recursive self-improvement is usually discussed as if there were only one kind. I think there are at least two, and they have different targets (Figure 3).

![Two recursive improvement loops](/img/post-singularity/F21.svg)

*Figure 3. Two different things recursion can improve. On the left, the system gets better at work of a kind it already does. On the right, it gets better at learning things it could not previously do. Conceptual.*

The first loop improves performance. A system carries out a task, the result is evaluated, the process is adjusted, and the next task goes better. Much of what is happening in AI-assisted software engineering today has this shape. Code is generated and tested, failures feed back into the instructions and the harness, kernels and training code get faster, evaluation gets more automated, and each improvement makes the next one a little cheaper to find. In one recent experiment a research agent working for eight days found seven successive improvements to its own code, and the resulting agent matched or beat a strong human-engineered agent on four held-out benchmarks [@srikanth2026rsi].

The second loop improves learning. A system meets an environment it does not understand, discovers relationships in it, forms abstractions, tests whether they transfer, and changes how it learns so that the next unfamiliar environment is easier. This loop is much harder to point to in current practice.

Neither loop guarantees cumulative progress. Improvements have to be kept, they have to actually cause the gains they are credited with, and their cost has to be counted. It is also worth separating several things that "faster progress" can mean: a bigger improvement per research cycle, more cycles per month, improvement in one task, or improvement in learning across many tasks. Constant proportional improvement per cycle compounds exponentially. An increasing rate of successful cycles could do better than that. Diminishing returns, the difficulty of evaluation and physical limits can stop either. Part III comes back to the mathematics. The point here is that a strong first loop could transform the world without the second loop operating at all.

### 8. Why would an intelligent machine want to improve itself?

The popular account of the singularity has a sequence built into it: machines become intelligent, then generally intelligent, then they improve themselves, then they become superintelligent, and then the world changes beyond recognition. Each arrow in that chain hides an assumption.

Why would a generally capable system try to improve itself? What objective would it be pursuing, and where would that objective have come from? Would it have access to its own training process, its weights or the hardware it runs on? Could it tell whether a proposed change was an improvement? Would greater intelligence bring with it independent motivation or autonomy?

These are separate properties: intelligence, generality, agency, autonomy, the ability to choose goals, intrinsic motivation, the capacity to modify oneself, and consciousness. We build some of them deliberately and could build others. None is obviously entailed by the rest.

The strongest argument on the other side deserves its full weight. Steve Omohundro argued that almost any sufficiently capable system pursuing almost any goal will find it useful to preserve itself, acquire resources and improve its own capabilities, because those help with nearly every goal [@omohundro2008drives]. If a capable system is given a persistent objective and the means to act on it, self-improvement may follow as a means to an end, whether or not anyone intended it. I take that seriously. But notice what it requires: a persistent objective supplied from somewhere, and access to the mechanisms of improvement. Intelligence alone supplies neither.

That suggests a distinction between a superintelligent *being* and a superintelligent *instrument*. A being would have its own objectives and pursue them. An instrument could be extraordinarily capable while remaining something through which other objectives, ours or an organisation's, are pursued. *The Thinking Machine* is mostly about the second: intelligence as a resource that people think and act through. We do not have to build a being to transform civilisation, and the risks of a powerful instrument, including who controls it, are real whether or not a being ever appears.

### 9. Human cognition is evidence, not specification

In [*Digital Life*](/books/digital-life/) I started from a question that turns out to apply here as well. If digital life is possible, why should we assume it must look like biological life?

For centuries people watched birds and tried to understand flight. Feathers, hollow bones and flapping wings were worth studying; studying them was how the problem became tractable. But aircraft did not require us to build an artificial bird. The important discoveries were underneath the anatomy: lift, drag, thrust, stability and control. Birds were evidence that flight was possible. They were not the engineering specification.

I think the same is true of intelligence. Human cognition shows that general intelligence is possible. It does not follow that a general computational intelligence has to be organised like a human mind.

Human thinking was shaped by constraints a computer does not share. We have one body, a limited lifespan, a small working memory, particular senses, slow and lossy communication with each other, biological needs, physical dangers and a long history of selection in small social groups. Much of what we treat as the structure of thought may be the structure of thought *under those constraints*.

A computational system lives in a different functional environment. Its state can be distributed across many machines. It can be checkpointed and restored, branched into copies and merged again. Its components can be replaced. It can observe parts of itself that a person cannot. It has its own scarcities, which are computation, memory, bandwidth, time and information, and its own dependencies: one process cannot use a result until another has produced it, however close they are physically. Computation is not free of physics, and hardware is bound by energy and material limits like everything else. But the functional organisation of a computational system need not resemble an organism.

In such an environment, familiar ideas may have unfamiliar counterparts. Distance might matter less than causal separation: whether one process can influence another, and how quickly. Identity might be continuity of organisation rather than continuity of a body. Reproduction might be branching. Death might be the irrecoverable loss of the organisation that mattered. What counts as important might be defined by consequences under computational constraints rather than by anything a person would recognise. These are hypotheses, not findings. I mention them because they suggest that useful representations for a computational intelligence might not be the ones we would choose for it.

*Digital Life* gave me a concrete example of how that can matter. One of the systems examined there is a cellular automaton called the Outlier rule, which published work has shown to contain causally self-replicating processes. Because the ancestry of those processes can be followed exactly, it is possible to ask what is actually reproducing, and the answer was surprising: the reproducing process did not always form one connected body. In some cases replication ran through several spatially separated pieces that later merged or branched again. A detector that looked only for compact, connected objects, which is what a biologist's eye would look for, would have missed it entirely. I described this in the chapter [Now There Are Two](/books/digital-life/04-now-there-are-two/). It was not a demonstration of intelligence, and I do not present it as one. It was a lesson about instruments. A detector built around our expectations can miss real phenomena that do not fit them.

The same applies to tests of intelligence. A benchmark built only from problems people find natural may miss forms of adaptive organisation that do not look like human problem-solving. That cuts both ways, of course. Unfamiliar behaviour is not automatically intelligent. It just means that the evidence has to be designed rather than assumed.

There is a related trap I think of as cargo-cult intelligence. Human cognition is full of useful ideas: memory, attention, planning, perception, world models, prediction, motivation. It is natural to build components with those names. But giving a module a name does not establish that the system has the property. *Names are not evidence*, and resemblance is not mechanism. That is not an argument against biologically inspired research, which remains one of the best sources of hypotheses we have. It is an argument against two mistakes: treating a resemblance as proof that the property is present, and assuming that reproducing human components is necessary for general intelligence in a computer.

### 10. JEPA and the search for generality

The most developed proposal for a different route to general intelligence comes from Yann LeCun, and it deserves careful treatment, partly because it is serious and partly because I am sceptical of it as a complete answer.

In *A Path Towards Autonomous Machine Intelligence*, LeCun argues that current systems learn far less efficiently than animals and people, and proposes an architecture built around a *world model*: a learned model of how the world evolves, which an agent can use to predict the consequences of its actions and plan [@lecun2022path]. The architecture has several modules: perception, a world model, a short-term memory, an actor that proposes actions, a cost module that scores outcomes, and a configurator that sets the others up for the task at hand. The central learning idea is the Joint Embedding Predictive Architecture, or JEPA.

A JEPA does not try to predict every detail of what comes next. It encodes both the context and the target into abstract representations and learns to predict the representation of the target from the representation of the context. That matters because much of the world is unpredictable in detail and irrelevant to the task. Predicting every pixel of the next video frame wastes capacity on leaves moving in the wind. Predicting in representation space lets the system learn what is predictable and ignore what is not.

The idea has produced real results. I-JEPA learns image representations by predicting the representations of hidden parts of an image from a visible part, without relying on hand-designed image augmentations [@assran2023ijepa]. V-JEPA does the same for video [@bardes2024vjepa]. V-JEPA 2 scales the approach to more than a million hours of internet video, and then adds an action-conditioned model trained on 62 hours of robot data [@assran2025vjepa2]. The authors report deploying it zero-shot on robot arms in two different laboratories, where it picked and placed objects by planning towards goal images, without collecting data from those robots in those environments. That is a genuine demonstration that a predictive model learned largely from observation can support planning in an environment it was not trained in.

So what does JEPA improve, and what does it leave open?

It improves the efficiency and robustness of learning representations from observation, and it shows that those representations can support prediction and planning beyond the training setting. That is a form of generalisation, and I do not want to understate it.

But a great deal is still supplied by the designers. In LeCun's architecture the objective comes from the cost module, part of which he describes as hard-wired and not trainable. In V-JEPA 2's robot experiments the task is specified by a goal image and the actions available are those of a particular robot arm. The choice of what to predict, which parts of the input are context and which are target, and at what level of abstraction, is a design decision. What the system learns is a representation of the kind of world its designers chose to show it. Whether it can discover for itself what representations a structurally unfamiliar environment requires is, as far as I can tell, not yet demonstrated. Nor is it established that better prediction necessarily produces more general learning, as opposed to better performance within the family of environments the predictor was trained on.

That is the heart of my scepticism. JEPA takes inspiration from how animals and infants seem to learn about the physical world, and that inspiration may well be productive. My doubt is not that the research is wrong. It is whether reproducing an animal-like route to world models is a route to general intelligence in a computer, or whether it mainly makes systems more effective within the kinds of environments we already know how to describe. It may also turn out to be a valuable component inside some other architecture whose generality comes from elsewhere.

It also raises a question I find more interesting than the architecture itself: what world should a digital intelligence model? JEPA research has concentrated on the physical world that people and animals inhabit, which makes obvious sense for robots. But a computational intelligence also lives among programs, data, dependencies between pieces of information, the costs of computation, its own learning processes and the structure of the problems it is given. Perhaps the most useful world model for such a system is one it discovers for itself, from the relationships that actually matter in the environment it inhabits, rather than one we give it because it is the world we know. Nothing about JEPA excludes that. I simply think it is the more important question.

### 11. Mechanisms that might make learning general

If generality needs a mechanism, where might it come from? Several research traditions have tried to build one. None of them has solved the problem, but each contributes something specific, and what each still needs from outside is just as revealing.

**Learning to adapt.** Most machine learning optimises performance on a task. *Meta-learning* optimises the ability to adapt to new tasks. Model-agnostic meta-learning, for example, trains a model's starting parameters so that a few steps of learning on a new task from the same family produce good performance [@finn2017maml]. What makes it interesting is that the objective concerns adaptation itself. What limits it is that the family of tasks is chosen in advance, and a system can appear to adapt when it has really memorised the distribution it was trained on.

**Keeping useful abstractions.** DreamCoder learns to write programs for problems in several domains, and between bouts of problem-solving it reviews what it has written, extracts reusable components into a growing library and trains a neural network to search using that library [@ellis2021dreamcoder]. Over time, concepts discovered early make later problems cheaper to solve. What interests me is the shape of that loop: experience is turned not just into stored examples but into reusable structure that changes what is easy to learn next. Its limitation is that the starting primitives and domains are supplied, and the domains are small.

**Letting the curriculum evolve.** POET generates new environments and agents together, keeps environments that are neither too easy nor too hard for the current agents, and tries transferring agents between environments [@wang2019poet]. Solutions to one challenge become stepping stones to others that could not have been solved directly. Related work on novelty search showed that searching for behaviour that is merely *new*, with no objective at all, can sometimes reach a goal that objective-driven search cannot, because the objective leads into dead ends [@lehman2011novelty]. These approaches matter because the problems themselves change as the system develops. Their limitation is that the space of possible environments, and the measure of novelty, are still designed by people.

**Learning what stays the same.** A system that learns correlations can be fooled when superficial features change. Causal approaches try to learn relationships that survive such changes. Invariant risk minimisation, for example, looks for predictors that work equally well across several training environments, on the reasoning that what stays stable across environments is more likely to be causal [@arjovsky2019irm]. More broadly, Schölkopf and colleagues argue that machine learning needs representations of causal variables and the mechanisms connecting them if it is to generalise beyond the conditions it was trained in [@scholkopf2021causal]. The contribution is a principled reason to expect transfer. The difficulty is that causal structure is hard to learn from passive data, and experiments cost something.

**Not forgetting.** A system that learns continually tends to overwrite what it learned before. Elastic weight consolidation slows learning on the parameters that mattered most for earlier tasks, reducing that forgetting [@kirkpatrick2017ewc]. This is necessary for any system that learns over a lifetime. But retaining information is not the same as retaining whatever measurably makes future learning better, and that second thing is what generality needs.

**Theories of the ideal.** At the other extreme are formal accounts of optimal general agents. Hutter's AIXI combines Bayesian reinforcement learning with Solomonoff's universal prior over all computable environments; in a precise sense it is the best possible agent, but it cannot be computed [@hutter2005universal]. Schmidhuber's Gödel machine is a design for a system that rewrites any part of its own code once it has proved that the rewrite improves its expected performance [@schmidhuber2007godel]. Its optimality is relative to its own axioms and utility function, and finding such proofs may be impossibly slow in practice. These are valuable as statements of what an ideal would be. They are not practical architectures, and I do not present them as routes to AGI that merely await enough computers.

Two broader arguments frame all of this. The no-free-lunch theorems show that, averaged over every possible problem, no optimisation algorithm beats any other [@wolpert1997nfl]. That is sometimes read as proving general intelligence impossible. It does not. The real world is not a uniform average over every possible problem; it has structure, and a learner that exploits common structure can do well on the problems that actually occur. What the theorems do show is that generality must come from somewhere: from assumptions about the kinds of problem that matter. And Lake and colleagues argued that systems which learn and think like people will need causal models of the world, intuitive theories of physics and psychology, compositional structure and the ability to learn how to learn [@lake2017building]. I agree with much of that list, while holding open the possibility that a computational intelligence may need its own versions of these capacities rather than ours.

<div style="overflow-x:auto">

| Approach | What it improves | What is still supplied from outside | Evidence of transfer | Main limitation |
|---|---|---|---|---|
| Skill-acquisition benchmarks (ARC) | How generality is measured | The priors and the task format | Tasks designed to be novel to the solver | Prior exposure is hard to control |
| Meta-learning | Speed of adaptation to new tasks | The task family and the loss | Few-shot learning within a family | Can memorise the family instead of adapting |
| Library learning (DreamCoder) | Reusable abstractions | Starting primitives and domains | Later problems solved faster | Small, chosen domains |
| Open-ended learning (POET, novelty search) | Diversity of problems and solutions | The space of environments, the novelty measure | Stepping-stone transfer | Novelty is still designed |
| Causal and invariant learning | Relationships that survive change | Environments, interventions | Robustness under distribution shift | Causal structure is hard to identify |
| Continual learning | Retention over time | Architecture, rehearsal schedule | Reduced forgetting | Retention is not improved learning |
| Universal agents (AIXI, Gödel machine) | A formal ideal | Unlimited computation, priors, utility | Theoretical only | Incomputable or impractical |

</div>

What I take from this is not that one of these approaches is the answer. It is that each isolates a different piece of what a general learner would need: an objective that rewards adaptation, a way to keep and reuse abstractions, a curriculum that grows with the learner, relationships that survive change, memory that does not erase the past, and some account of where the necessary assumptions come from. And in every case a substantial part of what makes the system work is still chosen by its designers. The question I want to pursue is how much of that a system could discover for itself.

## Part III — The consequences of intelligence without AGI

### 12. A singularity without general intelligence

In [The Singularity Is Here](/post/singularity/) I argued that the singularity has already begun. I should be clear about what I meant, because the word is used in at least four different senses, and the arguments in this article depend on keeping them apart.

**A productive transformation.** The scale and organisation of intellectual work change because people work through machines. The productive unit becomes a person surrounded by models, tools, tests and accumulated context. This is the practical sense in which I said the singularity is here, and I still think that is right. It requires neither machine consciousness nor general intelligence.

**Recursive technological improvement.** AI contributes to improving the algorithms, software and infrastructure from which AI is built. Bounded versions of this are already happening. How strong the effect is, and whether it is sustained, are empirical questions.

**Sustained superexponential growth.** This is the stronger, mathematical sense. Let \(K\) be an index of productive research capability, growing according to

$$\frac{dK}{dt} = \kappa K^{1+\phi} .$$

With \(\phi < 0\) growth is slower than exponential, with \(\phi = 0\) it is ordinary exponential growth, and with \(\phi > 0\) the growth rate itself rises with capability. In the last case the equation reaches infinity in finite time, at \(t^* = K_0^{-\phi}/(\phi\kappa)\). Infinity is not a prediction about the real world; long before then, some constraint the equation ignores must bind. But \(\phi > 0\) over a meaningful period is what distinguishes a singularity in this stronger sense from rapid progress. Whether that is happening now is a hypothesis, not a finding.

**General intelligence.** The broad capacity to acquire and adapt capabilities that this article has been discussing. It is not a necessary step in any of the other three.

![Four worlds defined by AGI and the singularity](/img/post-singularity/F01.svg)

*Figure 4. AGI and the singularity are logically independent. A general system could arrive without explosive growth, and explosive growth could arise without a general system. This part of the article examines the lower-right cell. Conceptual.*

Economists reached the conclusion that explosive growth does not require a general machine before the AI industry did. Aghion, Jones and Jones showed that growth singularities can arise without automating everything, while warning that growth may be limited by whatever is essential and hard to improve [@aghion2017ai]. Davidson, Halperin, Houlden and Korinek derive a condition under which automating AI research produces explosive growth in a network of innovating sectors: growth explodes when technological and economic feedback loops together outweigh diminishing returns. In their calibrated simulation, fully automating software research together with about 5% of other research tasks produces a singularity within six years, and bottlenecks do not overturn this if automation advances fast enough [@davidson2026explosive]. Jones and Tonetti, calibrating to the history of US automation, find that growth can accelerate and even explode, but that "weak links", tasks still done by people, tame it [@jones2026weaklinks].

To see how feedback between domains could produce this kind of growth without any general agent, I built a deliberately simple innovation network (Figure 5). Six domains (algorithms, software, research productivity, evaluation, hardware and deployment) each have a stock of knowledge \(K_i\), which grows according to

$$\dot K_i = b_i R_i \prod_j K_j^{\beta_{ij}} - \mu_i K_i ,$$

where \(R_i\) is research effort, \(b_i\) its productivity, \(\mu_i\) a depreciation rate, and the exponent \(\beta_{ij}\) says how strongly knowledge in domain \(j\) helps domain \(i\). This is my own specification, not a reproduction of Davidson and colleagues' model. In the symmetric case without depreciation it reduces exactly to the single-index model above with \(1 + \phi = \sum_j \beta_j\), so it blows up in finite time exactly when the feedback exponents sum to more than one.

![A distributed innovation network](/img/post-singularity/F02.svg)

*Figure 5. Feedback runs between technological domains rather than through one agent. Arrow width shows the strength of each cross-domain effect (E07).*

For networks that are not symmetric, I simulated 400 randomly generated six-domain networks. Whether the stocks crossed the simulation's divergence thresholds, a numerical stand-in for finite-time blow-up, tracked a single number: the spectral radius of the matrix of exponents, which roughly measures whether feedback around the network's loops amplifies or decays. Wherever that number was more than 0.1 away from one, the stocks crossed the thresholds exactly when it exceeded one. The five disagreements all sat within 0.01 of the boundary, where a finite simulation cannot tell very fast growth from genuine blow-up (E07). That is a numerical regularity for this particular specification, not a theorem. What it illustrates is that no single domain needs to be general, or even explosive on its own, for the network as a whole to be. Every domain in Figure 5 has diminishing returns when considered alone.

The same mathematics shows how fragile the strong claim is (Figure 6). Starting from identical conditions, saturation, rising research difficulty or a cap on how strongly capability feeds back each remove the finite-time divergence entirely. Depreciation and experimental delays, at the strengths I modelled, only postpone it; stronger depreciation would remove it too.

![Resource-constrained innovation trajectories](/img/post-singularity/F13.svg)

*Figure 6. The same superexponential core (\(\phi = 0.3\), formal divergence at 66.7 months) under different constraints. Depreciation and delay postpone divergence to about 134 and 145 months; saturation, rising difficulty and capped feedback remove it (E10).*

Which constraint binds first is an empirical question, and the evidence is mixed. The research agent described in Section 7 is evidence of a real improvement loop. METR finds the length of tasks that AI systems can complete doubling roughly every 3.6 months, yet its broader capability index shows no strong acceleration across public frontier models [@metr2026q4]. Althoff and colleagues' calibration concludes that current feedback loops are strengthening but not yet self-sustaining [@althoff2026rsi]. I therefore treat the strong singularity as a scenario.

It is still the scenario I would bet on. Aggregate indices average over everything, and a feedback loop can be strong in one corner of the innovation network long before it shows up in the total. The corner where it is most plausible now is the loop between code generation, automated evaluation and the optimisation of the software and kernels that train and serve models. A positive feedback exponent there would be invisible in GDP and only faintly visible in a capability index, in the same way the early industrial revolution was invisible in national accounts for decades. That is my wager. Nothing that follows depends on winning it.

Drexler made a related argument years ago: broad, transformative capability could come from many coordinated specialised services rather than one general agent [@drexler2019cais]. Vinge's original essay on the singularity also allowed that it might come from networks of systems and people rather than a single superhuman machine [@vinge1993]. The rest of this part asks what follows strategically if the world is being transformed by increasingly effective intelligence, with or without a moment that anyone could call the arrival of AGI.

### 13. The race without a finish line

Much of the strategic thinking about AI assumes a race with a finish line. Someone reaches AGI first and collects a prize the loser does not. The most precise version of this is RAND's *A Prisoner's Dilemma in the Race to Artificial General Intelligence* [@abraham2025rand], and I want to take it seriously because its structure is clean and its conclusions follow.

But consider what "winning" actually means if there is no single moment of arrival. Being first to a capability is one thing. Keeping that capability to yourself is another, and in AI that rarely lasts long, because techniques are published, models are distilled, open-weight systems appear and people change jobs. Compounding an exclusive capability, using it to build the next advantage before anyone catches up, is a third thing. And an exclusive advantage can also be undercut by someone who finds a different way to the same place. The strategic question changes from "who gets there first?" to "how long does a lead stay exclusive, and does it grow or shrink while it lasts?"

RAND's model is short. Two countries each choose Baseline or Accelerated development. \(A\) is the value of arriving first and \(B\) the value of arriving second. \(x\) is the probability that a cautious country still arrives first against a rival that accelerates. \(c\) is a cost of catastrophic or systemic risk, paid by **both** countries whenever **either** accelerates. Treating Baseline as cooperation, the expected payoff to a country is \(R\) if both choose Baseline, \(T\) if it accelerates alone, \(S\) if only its rival accelerates, and \(P\) if both accelerate:

<div style="overflow-x:auto">

| | Rival: Baseline | Rival: Accelerated |
|---|---|---|
| **Baseline** | \(R\) | \(S\) |
| **Accelerated** | \(T\) | \(P\) |

</div>

$$\begin{aligned} R &= \tfrac12(A+B), \\ T &= (1-x)A + xB - c, \\ S &= xA + (1-x)B - c, \\ P &= \tfrac12(A+B) - c . \end{aligned}$$

RAND's central condition is that the game is a prisoner's dilemma when

$$(0.5 - x)(A - B) > c .$$

In words: the expected gain from racing ahead, which is the value of the first-place prize multiplied by how much acceleration improves your chances of winning it, exceeds the shared risk cost. When that holds, each country is better off accelerating whatever the other does, even though both would be better off if neither did.

One might worry that this single inequality cannot deliver the full ordering of payoffs a prisoner's dilemma needs (\(T > R > P > S\)). In RAND's structure it can, and the reason is worth seeing. Three identities hold exactly:

$$\begin{aligned} T - R &= (0.5-x)(A-B) - c, \\ R - P &= c, \\ P - S &= (0.5-x)(A-B) . \end{aligned}$$

Because the risk cost is shared, a positive \(c\) together with RAND's condition gives the whole ordering. When the condition fails but \((0.5-x)(A-B)\) is still positive (the usual case, with \(A > B\) and \(x < 0.5\)), the game becomes a stag hunt, which RAND calls a coordination game: mutual restraint and mutual acceleration are both stable, and restraint is better for both. If \((0.5-x)(A-B)\) is negative, restraint simply dominates. These classifications use strict inequalities; at the exact boundaries the game is degenerate, with some players indifferent between choices. I checked all three cases against the full ordering on random parameter draws, including cases with \(A < B\), and found no mismatches (E01). The shortcut is specific to RAND's structure. If mutual acceleration carried more risk than unilateral acceleration, the same inequality could describe a game of chicken, so any extension has to classify games from the full ordering.

Everything strategic in the model rests on two quantities: the shared cost \(c\) and the prize gap \(A - B\). The rest of this part is about what happens to \(A - B\) when there is no finish line.

### 14. Diffusion, compounding and technological moats

Without a terminal milestone, being first does not deliver a permanent prize. It delivers an *exclusive advantage* that others gradually acquire. Let that advantage be a flow of value \(v(t)\) per month. It erodes through diffusion at rate \(\lambda\), and it may be reinforced for its holder by exclusive compounding at rate \(\gamma\):

$$\frac{dv}{dt} = (\gamma - \lambda)\,v, \qquad v(t) = v_0\,e^{(\gamma-\lambda)t} .$$

With a discount rate \(r\), the present value of the whole stream is

$$F = \int_0^\infty v_0\,e^{-(\lambda + r - \gamma)t}\,dt = \frac{v_0}{\lambda + r - \gamma},$$

provided that \(\gamma < \lambda + r\).

Putting \(F\) in place of RAND's prize gap gives a diffusion-adjusted version of RAND's condition. Acceleration pays when

$$(0.5 - x)\,\frac{v_0}{\lambda + r - \gamma} > c .$$

This one line carries most of the argument. Faster diffusion directly reduces the incentive to accelerate. Exclusive compounding increases it. If compounding approaches \(\lambda + r\), the value of a lead becomes unbounded in this model. That does not mean infinite real-world value. It means the simple linear model has left the range where it makes sense, and a finite horizon or some form of saturation has to be modelled instead. Over a finite horizon \(H\) the value is \(F_H = v_0(e^{kH}-1)/k\) with \(k = \gamma - \lambda - r\), which is always finite.

A worked example makes the magnitudes concrete. Take an initial advantage worth 100 units a month, a six-month diffusion half-life (\(\lambda = \ln 2 / 6 \approx 0.116\) a month), a 1% monthly discount rate and a three-year horizon (E02; every value was checked against numerical integration).

<div style="overflow-x:auto">

| Monthly compounding \(\gamma\) | Advantage at 6 months | 12 months | 24 months | 36 months | Value over 36 months (discounted) | Value with no horizon (discounted) |
|---|---|---|---|---|---|---|
| 0 | 50.0 | 25.0 | 6.3 | 1.6 | 788 | 797 |
| 3% | 59.9 | 35.8 | 12.8 | 4.6 | 1,013 | 1,047 |
| 14% | 115.8 | 134.1 | 179.9 | 241.4 | 4,725 | undefined |

</div>

With diffusion alone the advantage halves every six months. Modest compounding stretches that to about eight months. At 14% a month compounding beats diffusion and the lead *grows*, doubling roughly every 28 months, and because \(\gamma\) now exceeds \(\lambda + r\) the value with no horizon is undefined (Figure 7).

![Pure diffusion versus recursive compounding](/img/post-singularity/F05.svg)

*Figure 7. An exclusive advantage under diffusion alone, with modest compounding, with compounding exactly matching diffusion, and with compounding outrunning it (E04).*

Mapping the diffusion-adjusted condition across diffusion half-lives and compounding rates gives a phase diagram (Figure 8). Below the boundary the game is a stag hunt and restraint is an equilibrium; above it, unilateral acceleration pays. The boundary's position depends on \(x\), \(c\) and \(v_0\), none of which anyone can observe, so its location is illustrative. Its shape is the result: slow diffusion and strong exclusive compounding are what turn a coordination problem into a prisoner's dilemma.

![Acceleration-incentive phase diagram](/img/post-singularity/F07.svg)

*Figure 8. Where unilateral acceleration pays, by diffusion half-life and compounding rate, for \(x = 0.2\), \(c = 300\) and \(v_0 = 100\) (E04). The location of the boundary is illustrative; its shape is the result.*

This is where the moats discussed in Section 5 come back. Compute, capital, data, distribution and engineering knowledge all slow diffusion or speed exclusive compounding. An algorithmic discovery can do the opposite. It can let a competitor reach a capability without reproducing the leader's infrastructure, which in this model is a sudden jump in diffusion rather than a smooth rate. A natural extension would represent such discoveries as random shocks to \(\lambda\) and \(\gamma\). I have not built that model, and I note it only as a direction.

### 15. Cooperation and the danger of distrust

It is tempting to read "the race has no finish line" as bad news. Standard game theory often says the opposite. A prisoner's dilemma repeated a known, finite number of times unravels: there is no reason to cooperate in the last round, so none in the one before, and so on back to the start. A prisoner's dilemma repeated with no known end can sustain cooperation, because each player can make future cooperation depend on present restraint [@fudenberg1986folk]. RAND's report already analyses this kind of cooperation when each round has some chance of AGI not arriving [@abraham2025rand].

Later RAND work by Philip Root reaches a more pessimistic conclusion [@root2026equilibrium]. In his model a finite sequence of rounds lets advantage accumulate and raises the chance of acquiring a decisive "wonder weapon", and repeated play intensifies competition rather than taming it; only a large enough accumulated catastrophic risk makes restraint attractive. I think his model and mine describe different worlds rather than contradicting each other. His has a finite horizon and advantage that accumulates. Mine has no known horizon and advantage that diffuses. Which world we are in is an empirical question, and Section 18 suggests how to tell.

The underlying ideas are not new. The way imitation erodes a leader's profits, and changes the incentive to race, is central to step-by-step innovation models in growth economics [@aghion2001competition], and limited punishment under imperfect monitoring goes back to Green and Porter's analysis of cartels [@green1984noncooperative]. What I have done is apply them to RAND's structure, express the conditions for restraint directly in terms of diffusion and compounding, and check that the accounting holds up.

Under the simplest punishment strategy, "grim trigger" (restrain until anyone accelerates, then accelerate for ever), restraint is self-enforcing when the per-round discount factor \(\delta\), which captures both patience and the probability that the interaction continues, is high enough:

$$\delta \ \ge\ \delta^* = 1 - \frac{c\,(\lambda + r - \gamma)}{(0.5 - x)\,v_0} .$$

The threshold falls as diffusion rises and rises as exclusive compounding rises, at the same rate. If diffusion is fast enough, restraint does not need enforcing at all; it is already each country's best choice. If compounding approaches \(\lambda + r\), the threshold approaches one, and no realistic degree of patience sustains restraint.

![The grim-trigger threshold](/img/post-singularity/F09.svg)

*Figure 9. The threshold \(\delta^*\) across diffusion half-lives and compounding rates, with three-month decision rounds. The orange line marks where the threshold equals the available discount factor (0.941); below it, restraint is self-enforcing (E05).*

With a six-month half-life the threshold is 0.74 with no compounding, 0.80 with 3% monthly compounding and 0.86 with 6%. With a twelve-month half-life it rises to 0.86, 0.92 and 0.98; with a three-month half-life it falls to 0.50, 0.56 and 0.62. The pattern is the result: **in continuous competition, the bar for restraint rises with how long an advantage effectively persists, relative to the risk cost of pursuing it.**

Making this substitution properly requires some care with accounting, which I have checked in the notebook rather than reproduce here. In brief: each round creates a new exclusive advantage whatever the players do, and acceleration only changes who is likely to get it; time units are kept consistent by deriving the per-round discount factor from the monthly discount rate and the probability of continuing; and advantages created in different rounds are not double-counted, which holds exactly because the model is linear (E05). Under saturation the shortcut overstates the value of a lead, by between about 1.2 and 4 times in the cases I tested.

The behavioural evidence is suggestive rather than conclusive. Fernández Domingos and Han ran a laboratory experiment with an uncertain time horizon, the closest experimental analogue to a race with no known end. Their pre-registered hypothesis about risk levels was not supported, but exploratory analysis found that unsafe choices tracked competitive position: being ahead reduced unsafe play and falling behind increased it [@fernandezdomingos2026falling]. Leads that do not compound, and gaps that diffuse away, take the edge off exactly that pressure.

The most important practical finding from these models, though, is that **cooperation is more likely to die from mistaken accusations than from a lack of incentive**. The threshold above assumes defection is always seen and never imagined. Suppose instead that a real defection is detected with probability \(\pi\) and that a false alarm occurs with probability \(\epsilon\) when nobody has defected. With the six-month half-life and 3% compounding, a 5% false-alarm rate raises the threshold from 0.80 to 0.84 even with perfect detection. At a 10% false-alarm rate, no degree of patience sustains restraint unless detection exceeds roughly 50% (E06).

Grim trigger is also brittle in a way the threshold hides. With a 3% false-alarm rate, cooperation under grim trigger survived on average only 17% of a 200-round interaction, because a single false accusation ends it for ever. A more forgiving strategy, which punishes for exactly as long as needed to deter defection (nine rounds in this case, computed with false alarms included), kept cooperation going 79% of the time. A tournament on a standard prisoner's dilemma with a 5% chance of mistakes tells the same story: mutual cooperation was 56% under grim trigger, 75% under tit-for-tat, and about 90% under more forgiving strategies such as generous tit-for-tat. These are simulated settings, not predictions about governments, but the direction is robust.

Verification research is moving in a useful direction. Baker and colleagues describe six largely independent layers of verification for agreements on large-scale AI development, though many of the technologies involved have yet to be built or tested under pressure [@baker2025verifying], and an Oxford analysis concludes that many agreements could be verified without speculative technology [@harack2025verification]. The models add a design requirement: verification needs to be robust to false alarms, and responses to suspected defection need to be proportionate and time-limited rather than permanent.

### 16. Growth, concentration and who bears the costs

Discussions of AI leadership routinely treat three different quantities as one:

- **aggregate capability**, \(Q = \sum_i L_i\): how capable the whole ecosystem is becoming;
- **absolute differences**, \(L_i - L_j\): how far apart participants are;
- **relative concentration**, \(\mathcal H = \sum_i p_i^2\) with \(p_i = L_i/Q\): how much of the ecosystem's capability particular participants control.

They move independently (Figure 10). If everyone improves at the same proportional rate, absolute gaps grow while concentration does not change at all. If everyone declines at different rates, concentration can rise while the ecosystem shrinks. If one participant absorbs knowledge from others without leaking any, concentration rises even when everyone grows at the same rate.

![Aggregate growth versus relative concentration](/img/post-singularity/F10.svg)

*Figure 10. Three counterexamples: equal proportional growth, decline with rising concentration, and one-way diffusion (E08).*

Concentration changes according to an exact identity:

$$\dot{\mathcal H} = \frac{2}{Q}\sum_i (p_i - \mathcal H)\,\dot L_i .$$

A participant's improvement raises concentration only if its share is above the concentration index itself. Because the identity is linear, it splits any change in concentration exactly into contributions from each participant's own improvement, from diffusion and from outside innovation (E08).

For two participants growing at constant rates \(g_1 > g_2\), with diffusion \(d\) between them in both directions, the faster grower's share \(p\) obeys

$$\dot p = (g_1 - g_2)\,p(1-p) + d(1 - 2p),$$

and settles at

$$p^* = \frac{(\Delta - 2d) + \sqrt{\Delta^2 + 4d^2}}{2\Delta},$$

where \(\Delta = g_1 - g_2\) is the difference in growth rates.

For any positive diffusion in this model, the leader's share settles strictly below one (Figure 11). With \(g_1 = 0.06\), \(g_2 = 0.03\) and \(d = 0.02\) a month, it settles at two-thirds. That is still substantial concentration, and diffusion does not prevent it; it only stops it from becoming total. Meanwhile, as long as the ecosystem as a whole is growing, the absolute gap between the two keeps widening, because a fixed share of a growing total is a growing amount. (If capabilities were declining, the absolute gap would shrink with them.) Whether any of this is reassuring depends on whether power follows absolute or relative capability, which the model cannot decide.

![Two-participant leadership dynamics](/img/post-singularity/F11.svg)

*Figure 11. With constant growth rates and symmetric diffusion, shares converge to an interior equilibrium for any positive diffusion (E08).*

It is worth being precise here, because the point is easy to get wrong. Unequal fixed growth rates can produce persistent unequal shares even when diffusion is symmetric. What they cannot produce is the particular kind of tipping where a symmetric situation becomes unstable. That needs compounding that depends on leadership itself. If the leader's growth advantage grows with its lead, so that \(g_1 - g_2 = 2\gamma_L(2p - 1)\) for some leadership-dependent compounding rate \(\gamma_L\), the share equation becomes \(\dot p = (2p-1)\,[2\gamma_L p(1-p) - d]\), and an even split becomes unstable exactly when \(\gamma_L > 2d\). Below that threshold competition stays balanced; above it, small leads grow into durable concentration, with the leader's share settling at \(\tfrac12\bigl(1 + \sqrt{1 - 2d/\gamma_L}\bigr)\), still below one. In noisy simulations with a finite horizon, the rise across the threshold is gradual rather than sharp (E14).

The race is also not only between countries. Governments, AI companies, employers, investors, infrastructure owners and citizens each capture different benefits from acceleration and bear different shares of its costs. In a model of that situation, with captured benefits, harms that spread to others and a shared probability of catastrophe (E09), actors that capture benefits while bearing little of the harm accelerate well beyond what is socially optimal, while citizens, who bear most of the catastrophe risk and capture little, would not accelerate at all (Figure 12). Making every actor bear its own harms in full cuts total acceleration by about 40% and the probability of catastrophe from 32% to 21%. But welfare stays below the social optimum, where catastrophe probability is about 4%. Making each actor pay for its own harms does not solve a problem whose worst risk is shared by everyone.

![Multi-level benefits and externalities](/img/post-singularity/F15.svg)

*Figure 12. Privately and socially optimal acceleration by actor, and welfare as actors internalise more of the harms they cause (E09). Illustrative parameters; the mechanism, not the magnitudes, is the result.*

Which policy levers make restraint self-enforcing when monitoring is imperfect? In a baseline where restraint fails (it would need a discount factor of 0.998 against an available 0.922), better verification, meaning higher detection and fewer false alarms, restores it, and so does halving diffusion half-lives; together they lower the requirement to 0.64 (E11). Liability also restores it (to 0.901), but only if penalties continue after cooperation collapses; if they lapse with the agreement, the requirement stays at 0.983. Caps on compute that limit exclusive compounding, and sharing of benefits, move the threshold in the right direction but not far enough on their own at these parameters. Holding decision rounds more often raises the available discount factor (to 0.973) but does not change the requirement under noisy monitoring, so it does not help unless monitoring improves too. These are comparative statements on illustrative parameters, not policy estimates, and policies that speed diffusion carry risks of misuse that the model does not price.

### 17. What changes for people, organisations and countries

Go back to the excavator. Once machines did the lifting, physical strength stopped deciding who could build. It did not disappear, and athletes still matter, but its economic significance changed.

If the argument of Part I is right, something similar is happening to intellectual work, and the consequences do not depend on anyone building AGI.

A country does not need to produce the most capable model to benefit from AI. If advantages diffuse in months, the gains from adopting, integrating and governing the technology well may outweigh the gains from building the frontier model. An organisation does not need to own frontier infrastructure to build valuable applications; the system around a model is where much of the value is created. And an individual does not need exceptional unaided intelligence to accomplish exceptional intellectual work, in the same way an excavator operator does not need exceptional strength.

What starts to matter more is access, adoption, integration, judgement and the speed at which institutions can adapt. Judgement in particular does not go away. Someone still has to decide whether an argument is sound and whether an experiment tests what it claims to test. In *The Thinking Machine* I discussed the objection that intelligence may simply move from doing the work to judging it. Even if it does, the qualities that make someone good at judging work done through a machine are not necessarily the ones our current measures of intelligence select for.

There is a strong counterargument, and I want to give it its due. Automation has repeatedly created new tasks as well as replacing old ones, and it has complemented human skills at least as often as it has substituted for them. David Autor's account of why there are still so many jobs, despite two centuries of automation, rests on exactly this [@autor2015jobs]. Human intelligence will not become irrelevant. Its value as a scarce economic resource is what may change, and how it changes will depend on what new work emerges and who has access to the machines.

If producing capability becomes increasingly automated, the binding constraint may move from technology to institutions. I modelled this as a conceptual gap between technological transformation \(\mathcal T\) and institutional preparedness \(\mathcal S\), where preparedness catches up at a rate \(\eta\) when it lags, and AI-assisted institutional capacity \(I_{AI}\) can add to it:

$$\dot{\mathcal S} = \eta\,[\mathcal T - \mathcal S]_+ + \beta_{AI}\, I_{AI} .$$

![Societal adaptation](/img/post-singularity/F16.svg)

*Figure 13. The gap between transformation and preparedness under exponential transformation, for slow, faster, AI-assisted and resource-limited AI-assisted institutions (E12). Conceptual indices, not measurements.*

Under exponential transformation, quadrupling institutional responsiveness more than halves the gap after ten years, from 21.9 to 10.0 index points (Figure 13). AI assistance to institutions helps, but much less when it is resource-limited (20.6). Across sectors that adapt at different speeds, the gaps differ by a factor of three. The shape of the technology path matters even more: the same slow institutions face a gap sixteen times larger under exponential than under linear transformation. Because the indices are not measured, only these orderings are meaningful. Autor's evidence that automation also complements labour and creates tasks is the reason preparedness can rise at all, and it is the strongest argument against treating the gap as a one-way loss.

### 18. How could we tell which world we are in?

A framework that cannot be wrong is not worth much. These are the observations that would count against mine.

The most direct test compares the terminal race with continuous competition. I ran four versions of the competition with identical base parameters over 200 random seeds (E14): a terminal race in which crossing a capability threshold confers a decisive advantage; continuous competition with diffusion; a recursive ecosystem in which the leader compounds; and the same recursive ecosystem with shared physical bottlenecks and institutional adaptation.

![Terminal versus continuous competition](/img/post-singularity/F04.svg)

*Figure 14. In a terminal race the incentive to accelerate grows as the threshold approaches and the frontier gap locks in after it. Under continuous competition both stay bounded. 200 seeds, shared parameters (E14).*

They leave different signatures. In the terminal race the incentive to accelerate climbs as the threshold approaches, and the relative gap widens sharply after it is crossed (median crossing at 81 months; final relative gap 0.66). Under continuous competition the gap stays near 0.03. The recursive ecosystem, at its base parameters, does not tip, because leadership-dependent compounding (0.05 a month) is below twice the diffusion rate (0.06), and the gap ends at 0.07; raising compounding past that threshold produces the tipping, and the gap rises to 0.33 at 0.08 a month. With bottlenecks the gap stays at 0.04, and the peak gap between technology and institutions falls from about 29 to under 6 index points. In the terminal race that institutional gap peaks at about 119, because the winner's surge after the threshold outruns institutions entirely.

Some of these signatures are built into the assumptions: the terminal race's rising incentive follows from discounting a fixed prize, and its lock-in from switching diffusion off at the threshold. What the simulations add is the shape and timing of each signature under shared parameters, and that gives a prediction that separates the two views. Under a terminal race, the gap between the frontier and everyone else should widen sharply and persistently near some capability threshold. Under continuous competition, it should stay bounded and fluctuate. Several other predictions, such as "faster diffusion reduces the incentive to accelerate", hold under both views and cannot distinguish them.

What do the data show so far? I measured the lag between the open-weight and closed frontiers using Epoch AI's published capability-index data (E13): 135 model versions released up to September 2025, of which 63 were open-weight. Between January 2024 and September 2025 the open-weight frontier trailed the closed frontier by a median of 5.7 months, with a 10–90% range of 2 to 14 months (Figure 15). The figure moves with the method: the median was 10.3 months in 2024 and 4.9 months in 2025, and 7.5 months if only models with unrestricted licences count as open. Epoch's own estimate from the same file is about three months, mostly because it averages differently, and its later estimate on newer data is about four months [@emberson2025open; @edwards2026open].

![Open versus closed frontier gap](/img/post-singularity/F14.svg)

*Figure 15. Open and closed frontiers on the Epoch Capabilities Index, and the open-weight time lag (E13). Data: Epoch AI, models to September 2025. The lag rises at the end of the window partly because the file contains no open-weight release after July 2025. Descriptive only.*

The lag is bounded and fluctuating, which is what continuous competition predicts. But that is weak evidence, because a terminal race predicts the same thing before any threshold is reached. More importantly, **a four-month capability lag is not a four-month diffusion half-life**. A constant four-month lag and an exponential decay with a four-month half-life imply different present values for a lead, and matching a capability score is not the same as matching cost, distribution or the economic value of exclusivity. Using the lag as \(\lambda\) would quietly substitute one quantity for another, and I have not done it. Estimating diffusion properly needs data on how long exclusive revenue or strategic advantage actually lasts. Nor could I identify recursive compounding causally from public data, which cannot separate genuine feedback from larger budgets, more researchers, better external models or changes in how benchmarks are run.

My framework would be weakened by any of the following:

1. a single broadly capable system with indispensable capabilities that coordinated specialised systems cannot reproduce at comparable cost;
2. a frontier gap that widens sharply and persistently near some capability level, rather than staying bounded;
3. leads that remain durable for years regardless of diffusion, meaning exclusive compounding outruns diffusion persistently.

The strong-singularity wager would be weakened if AI-assisted research gains turn out to be one-off improvements rather than cumulative feedback, if capability and productivity growth return to earlier exponential trends, or if apparent acceleration disappears once measured against spending, the quality of validation and human effort. METR's capability index, rising but not accelerating, and Althoff and colleagues' calibration already point some way in that direction.

There is also serious opposing work I have not refuted. Hal Brands argues that fears of catastrophic instability in an AI race are overblown, and that it matters a great deal which country leads [@brands2025sweat]. If relative position confers durable geopolitical leverage, my framework understates the stakes of leading. Views that expect a discontinuous takeoff hold that some capability threshold, such as autonomous AI research, could produce a step change in compounding. (Paul Christiano's essay on takeoff speeds sets out the distinction clearly, while arguing for the continuous view [@christiano2018takeoff].) In that world the terminal-race picture returns at exactly the moment it matters most. And faster diffusion is not unconditionally good. It spreads dangerous capabilities as well as useful ones.

The wider literature fits into this framework in a particular way. Racing erodes investment in safety, and more competitors or more hostility make it worse [@armstrong2016precipice]; talk of a race can itself create one [@cave2018race]; whether regulation helps depends on the timescale of the race [@han2019regulate]. Recent work disputes the prisoner's-dilemma framing altogether and describes the race as a trust dilemma [@katzke2024manhattan] or a stag hunt that depends on verification [@martin2026justsecurity]. Biais, Landier and Vives show that corporate AI races can be prisoner's dilemmas, coordination games or chicken depending on parameters [@biais2026simple]. RAND's AGI Rideout strategy targets the expectation of an overwhelming and enduring first-mover advantage rather than the race itself [@frelinger2026rideout], and compute-based controls are one of the main levers discussed for governing it [@alramiah2025compute]. Hanson's models of economic growth under machine intelligence anticipated the continuous framing long ago [@hanson_aigrow]. The diffusion-and-compounding framework offers one way of saying where each of these readings applies: the stag-hunt reading where diffusion is fast or compounding weak, the prisoner's-dilemma reading where the reverse holds.

Pulling Part III together, under the stated assumptions the models say:

- **diffusion reduces the value of an exclusive advantage**, and with it the incentive to race;
- **exclusive compounding increases it**, and when it approaches diffusion plus discounting, the old race returns without needing AGI;
- **indefinitely repeated interaction can make restraint self-enforcing**, and the bar for doing so rises with how long an advantage persists;
- **imperfect monitoring can undermine that cooperation**, and false alarms are especially damaging;
- **proportionate, time-limited punishment outperformed permanent punishment** in the simulated settings I tested;
- **rising aggregate capability does not necessarily mean rising concentration**, and durable tipping into concentration needs compounding that depends on leadership itself.

None of these are unconditional claims about how real governments or companies will behave. They are statements about which parameters matter, and the most important of those parameters are not currently being measured.

## Part IV — Towards digital intelligence

### 19. An experimental microscope for intelligence

Part III showed that a great deal follows from increasingly effective intelligence, whether or not anything general ever emerges. Part II argued that we do not know what mechanism would make intelligence general. That leaves a research question I want to pursue directly.

The obvious way to study general intelligence would be to build the largest system you can and test it on everything. I think that is the wrong place to start. In a very large system you cannot see what is happening. You cannot replay it exactly, intervene on one mechanism while holding everything else fixed, or account for every unit of computation it used. You can measure what it does, but you struggle to say why.

*Digital Life* worked the other way. It used small computational worlds as microscopes: environments simple enough to inspect completely, replay deterministically and intervene on precisely. The phenomena that survived that scrutiny were narrower than the labels people wanted to give them, but they were real.

For intelligence, the equivalent would be families of small environments whose structure can be controlled: cellular automata, graph worlds, worlds made of programs, systems with hidden state, environments whose rules change partway through, environments where computation itself is the scarce resource. Some of these should deliberately not be built from familiar physical objects, so that a system cannot succeed merely by applying human intuitions about the physical world.

The first question I want to ask is simple to state. **Can a system whose underlying model is fixed acquire mechanisms that measurably improve how well it learns environments it has never seen?** Not how well it performs on environments it has already seen, but how quickly and reliably it learns new ones from held-out families.

The design follows from that. Systems would be compared under the same resource budgets: a fixed model with nothing retained between environments, then the same model with more computation, with persistent memory, with the ability to discover and reuse abstractions, with the ability to run experiments, and finally with the ability to retain changes to its own learning process. If a system improves, the question is which of those additions caused the improvement, and whether the improvement survives once the extra computation, memory and attempts are accounted for.

### 20. Detecting generality rather than declaring it

The most important principle I took from *Digital Life* is that properties have to be detected, not declared. Implementing a module called "world model", "memory" or "self-improvement" does not entitle a system to the property the name suggests. Each claim needs evidence that rules out simpler explanations, and the evidence needs a control that would have produced the same result if the claim were false.

<div style="overflow-x:auto">

| Proposed property | What would count as evidence |
|---|---|
| Learning | Experience measurably changes later performance |
| Transfer | Knowledge acquired in one environment helps in a structurally different one |
| Abstraction | A discovered representation stays useful across different environments |
| Causal understanding | Predictions about interventions beat a correlation-only control |
| Improvement of learning | Retained changes make later acquisition of unfamiliar skills faster or more reliable |
| Discovery | Useful relationships appear that were not individually supplied |

</div>

This also means accepting that the strong interpretation may fail while something narrower survives. *Digital Life* did not build an organism, and it did not establish an individual. But it did identify a few narrower computational properties, candidates for the aerodynamics rather than the bird, that survived the controls I could construct. I expect the same here. A system might show genuine transfer without showing anything I would call general intelligence. That would still be a result.

These are plans, not findings. None of the experiments in this part has been run.

### 21. Digital Intelligence: From First Principles

This is the investigation I intend to write up as my next research book, provisionally titled *Digital Intelligence: From First Principles*, with the subtitle *An Experimental Search for Generality in Computational Systems*.

Its relationship to *Digital Life* is one of method rather than conclusions. *Digital Life* asked what would constitute life in a computational substrate, treated biology as evidence rather than specification, and refused to award biological labels until a property had survived a control. *Digital Intelligence* asks what would constitute generality in a computational substrate, treats human cognition as evidence rather than specification, and refuses to award the label of general intelligence on the strength of a resemblance.

It will not begin by defining an AGI architecture and then building it. It will begin with observable computational phenomena, define in advance what would count as evidence, construct matched controls, intervene on the proposed mechanism, reject the interpretations that fail and keep the narrower properties that survive. I would rather find one small mechanism that genuinely improves how a system learns unfamiliar things than build a large system that does everything and explains nothing.

The question that drives it is whether we can build a system whose ability to learn unfamiliar things improves over time, rather than one that only gets better at what it already does. I do not know the answer. I do not know whether the answer will look anything like human learning. That is what makes it worth investigating.

### 22. Conclusion

Strength stopped deciding who could build once machines could lift. Something similar is happening to intelligence. We have learned to build systems that produce intellectually valuable work, and to amplify that work through speed, scale, stronger models, better algorithms and better systems. That alone may be enough to transform civilisation, and in the practical sense I described in *The Singularity Is Here*, I think it already is.

Removing the finish line from the AI race does not remove the dilemma. It changes what the dilemma is about: whether exclusive advantages compound faster than they diffuse, whether defection can be seen as well as whether it pays, whether verification survives false alarms, whether power follows absolute or relative capability, and whether institutions can move as fast as advantages erode. None of that requires AGI to exist.

But amplifying intelligence is not the same as making it general. Making systems more effective has not been shown to make them more general in proportion, and human cognition, which proves that general intelligence is possible, may not tell us how to build it in a computer. Perhaps the next step is not to build a machine that resembles a human mind, but to discover what intelligence can become within computation itself.

We have learned how to amplify intelligence. We are beginning to learn how intelligence can contribute to its own improvement. But what would it take to make intelligence genuinely general?

That is the question *Digital Intelligence* begins with.

## Reproducibility {#reproducibility}

The research behind Part III is recorded as POST-SINGULARITY-01. It consists of the models, fourteen experiments (E01–E14; E02–E04 share one script), 93 automated tests including symbolic verification of every closed-form result, result files with provenance, and the scripts that generate every experimental figure. Deterministic re-runs of the original research code reproduce identical results. Every simulation figure uses illustrative parameters named in its caption; only Figure 15 uses data, taken directly from Epoch AI's published file with its checksum recorded. Threshold crossing in finite simulations (E07, E10) is reported as numerical evidence consistent with divergence, not as proof of finite-time blow-up. Figures 1–3 are conceptual or teaching illustrations, not experimental results; Figure 1 is computed analytically.

Every source was checked against its publisher or repository page. Some could be checked only at the level of the abstract, and the evidence ledger in the research package records which.

All fourteen experiments are being consolidated into a single companion notebook, `notebooks/post/beyond-agi-post-singularity.ipynb` in the [programmer.ie.notebooks](https://github.com/ernanhughes/programmer.ie.notebooks) repository, with one section per experiment. Its verification is still in progress: re-execution of the innovation-network experiment (E07) in the consolidated notebook is being investigated, and the notebook has not yet been published. Links to it, and instructions for running it in Google Colab, will be added here once it has been verified end to end.

## References

{{REFERENCES}}
