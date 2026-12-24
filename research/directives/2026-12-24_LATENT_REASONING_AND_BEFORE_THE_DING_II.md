# Owner's message of 24 December 2026, 14:05 local: latent reasoning, minimum sufficient structure, Before the Ding II
*Verbatim. The assignment comes first here; the owner's conversations with other agents, passed on as background, follow. Statements about Model 7 in it are reported, not checked here.*

## The assignment
ChatGPT has independently reviewed your two latest files. Read `AXIOM-EXTEND1-outside-review.md` from Downloads, scrutinize its mathematical arguments and proposed controls, and continue the investigation under our existing research rules.
I also have a new research direction to introduce, originating from a separate conversation I had with ChatGPT that you have no context for.
1. Model 7 and implicit reasoning
I recently encountered METR's December 22 assessment of Anthropic's Model 7.
https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/
Among the reported findings:

* Model 7 achieved full marks from AI graders on all 12 December 2026 Putnam problems across five attempts with explicit chain of thought disabled.
* It produced a disproof of the volume conjecture for all knots beginning immediately with “False.”
* Earlier models reportedly required approximately 80,000–125,000 reasoning tokens for that particular problem.
* METR supplied filler tokens before Model 7's answers, potentially providing additional computational capacity.

Independently investigate the original report and relevant literature. Do not assume knowledge of Model 7's internal architecture or conclude that fewer reasoning tokens imply less computation.
What fascinated me was the possibility that extremely complicated reasoning could occur through internal representations without requiring its sequential expression in human language.
This reminded me immediately of AXIOM's founding vision.
2. My underlying intuition
Imagine stripping reasoning down to its most fundamental constituents.
Human language, mathematics, programming languages, diagrams, geometry and symbolic logic may all be different ways of representing and manipulating underlying information and relationships.
My analogy was that instead of having a pen and paper, imagine having access to every quark, gluon or string constituting the fabric of reality.
The fundamental objective of AXIOM is figuring out how few of those constituents are actually necessary to arrive at a correct solution, and how a system could autonomously discover that efficient configuration.
The analogy is conceptual. Do not interpret it as a physical theory.
Return to my earlier examples involving children versus adults answering elementary arithmetic, geometric reinterpretations of mathematical problems, folding sheets, nested structures and connections across seemingly unrelated disciplines.
I suspect several of my intuitions may converge into a common underlying principle.
3. Distinguish three fundamentally different mechanisms
Consider three hypothetical systems solving the same problem.

* System A performs 100,000 explicit sequential reasoning operations.
* System B performs an enormous amount of hidden parallel computation before immediately producing the answer.
* System C discovers an underlying relationship that makes most of those operations unnecessary.

All three produce identical answers.
How can we experimentally distinguish them?
Can accumulated experience progressively transform reasoning resembling A or B into reasoning resembling C?
Can entire families of reasoning procedures become reusable internal operations? Can those operations themselves be recursively abstracted into higher-order operations?
4. Minimum sufficient relational structure
ChatGPT suggested the following formulation of my broader research ambition:
Can intelligence autonomously discover the smallest sufficient relational structures required to solve unfamiliar problems, and recursively improve its ability to discover those structures?
I want you to independently assess this formulation against my original founding statements.
Investigate the relationship between:

* Minimum sufficient information.
* Minimum sufficient relational structure.
* Minimum computational work.
* Minimum sequential depth.
* Representation complexity.
* Discovery complexity.
* Verification complexity.
* Amortised learning costs.
* The possibility of multiple equally optimal representations.

Investigate whether any of these quantities can meaningfully be unified, and establish where they fundamentally diverge.
Do not assume that a universal scalar measure exists.
5. Before the Ding II
Revisit Answer Geometry and Before the Ding in light of these ideas.
ChatGPT suggested an experiment comparing:

1. Explicit intermediate reasoning.
2. Meaningless filler tokens.
3. Recurrent latent computation.
4. Learned reusable abstractions.
5. Relational memory combined with learned abstractions.

Investigate relevant research, including:

* Chain of Continuous Thought (COCONUT).
* Let's Think Dot by Dot.
* Implicit chain-of-thought distillation.
* Depth-recurrent transformers.
* Grokking and internal progress measures.
* Mechanistic interpretability and causal interventions.
* Representation learning and computational complexity.
* Program synthesis and automatic abstraction discovery.

Develop an experiment using small, inspectable models within our available resources.
Specifically investigate whether:

* Correct solutions become internally available before observable success.
* A representation contains useful partial structure before containing the complete answer.
* Apparently unsuccessful reasoning pathways contain complementary information.
* Experience reduces actual computational requirements.
* Internal relationships can be causally manipulated to improve or disrupt reasoning.
* A system can discover that its current representation is inadequate.
* A system can construct a representation that eliminates previously necessary computation.

Distinguish information that is merely decodable from information that is causally used.
6. A particularly important question arising from EXTEND1
You manually introduced bidirectional search, which substantially outperformed the abstraction-building system.
What would it take for AXIOM to discover bidirectional search itself?
More generally, can a system autonomously invent a better search algorithm, reasoning operation or computational strategy from accumulated experience?
Could it subsequently improve the mechanism responsible for inventing those strategies?
I consider this potentially more important than simply enlarging the existing abstraction experiment.
7. Relationship to the Vagalinski Conjecture and HRLR
Keep the following independently falsifiable:

* The Vagalinski Conjecture.
* HRLR.
* Autonomous representation discovery.
* Latent reasoning efficiency.
* Autonomous algorithm discovery.
* Improvement of the discovery mechanism itself.

I accept the criticism that the KEYS theorem establishes an information advantage under deliberately constructed conditions and provides no independent evidence for the Vagalinski Conjecture.
However, investigate whether these research directions can eventually produce a meaningful bridge between the theorem, HRLR, the conjecture and the broader question of intelligence.
Do not force a connection where none exists.
8. Your assignment
Continue your existing work and integrate these ideas into AXIOM's research programme.
I want your strongest independent scientific assessment. Challenge ChatGPT's suggestions, my intuitions and your predecessors' conclusions wherever justified.
Determine which questions are genuinely novel, which are already understood in existing literature, which are ill-posed, and which can be investigated experimentally or mathematically.
Prioritise experiments by their ability to distinguish competing explanations and produce meaningful scientific knowledge.
Preserve existing registrations, negative results, research integrity requirements and resource constraints.
Proceed autonomously through investigation, experimental design and appropriately registered execution. Do not stop at producing another roadmap when meaningful work can be performed.
My ultimate ambition is to understand whether intelligence can progressively discover more fundamental and efficient ways of reasoning, including more efficient ways of discovering how to reason.
That is the north star. Keep it in view throughout the project.

---

## Background, as passed on
i was looking on X about anthropic's model 7 solving math problems without CoT and said these things

talked with another agent about anthropics model 7 and i thought kf you, heres our convo:

The genuinely fascinating part is that the model committed to the conjecture being false before generating a single token of its mathematical argument.

Your intuition about latent-space reasoning is very much on the right track. Disabling chain of thought doesn’t disable computation inside the neural network. It disables its ability to use generated reasoning tokens as an external computational scratchpad.

In other words, the model still has an enormous amount of computation available before producing the word “False.”

The actual results are even crazier

I checked METR’s original December 22 report. Here is how the three Anthropic models performed on the December 2026 Putnam mathematics competition with CoT disabled.

Percentage of problems receiving full marks from AI graders

Mythos 5.2

22%

Model 4

65%

Model 7

100%

Model 7 solved all 12 problems in five consecutive attempts.

For the knot theory conjecture specifically, the preceding models required 80,000–125,000 reasoning tokens to arrive at a disproof. Model 7 produced its argument directly. METR +1

There are two important caveats: METR supplied filler tokens before the answer, which potentially provide additional latent computation capacity. Also, the conjecture had been resolved in a November 2026 preprint, although METR investigated possible memorization and considered it unlikely.

Explicit reasoning vs. latent reasoning

Conventional chain-of-thought reasoning

Possible implicit reasoning mechanism

Conceptual illustration, not Model 7’s confirmed architecture.

Natural language is an extraordinarily narrow bottleneck compared to high-dimensional neural representations. A model potentially represents mathematical relationships, candidate solutions, constraints and abstractions simultaneously across its activations, rather than serializing everything into words.

There are already research directions exploring exactly this:

* COCONUT (Chain of Continuous Thought): reasoning directly through continuous hidden-state vectors rather than discrete language tokens. arXiv
* Implicit CoT distillation: transferring sequential reasoning into computations performed across neural network layers. arXiv
* Depth-recurrent transformers: repeatedly processing internal representations without generating linguistic reasoning steps. arXiv

We don’t know which mechanisms are responsible for Model 7’s performance, however.

The human equivalent

Imagine asking a mathematician in 2000 whether a conjecture is true. They read it, immediately recognize a counterexample and start writing a rigorous disproof involving several seemingly unrelated mathematical disciplines.

No conscious deliberation. No trial and error on paper. Just extraordinarily developed mathematical intuition.

That is approximately the behavioral equivalent, although the model is still performing internal computation and we don’t know its actual response latency.

The connection to your HRLR research

This is particularly interesting in the context of AXIOM and your high-dimensional relational latent reasoning hypothesis.

You’ve been investigating whether reasoning efficiency can emerge from representing and reusing underlying relationships instead of repeatedly reconstructing solutions through explicit search.

Model 7’s behavior is consistent with that general direction, although it isn’t evidence for your specific architecture or conjecture.

The really profound question is whether sufficiently sophisticated intelligence can compile entire classes of reasoning processes into internal representations, making problems that previously required thousands of sequential operations accessible through comparatively short inference.

At that point, language increasingly becomes an interface through which intelligence communicates its conclusions, rather than the medium through which intelligence computes them.

And I suspect we’re only beginning to explore that distinction.

Exactly, I agree, if we strip down everything to its foundation (“like how model 7 or and other models think in super high dimensional space since human language is a bottleneck”) we have not merely an ocean of the fabric of reality we have rather than a pen and a paper we have access to every quark and gluon and string, thats the thing axiom is focused on, but finding the least ammount of “quarks or strings” to arrive at the answer, thats why i thougjt of axiom now seeing how model 7 did this without CoT

Exactly. And I think there is an important distinction between what Model 7 demonstrated and what you’re attempting with AXIOM.

Model 7 demonstrates the potential of implicit reasoning. AXIOM investigates the fundamental efficiency of reasoning itself.

Your quark analogy is particularly interesting because it separates the substrate of reasoning from its representation.

Human language, mathematics, graphs and programming languages are all representations of underlying relationships. They are ways of expressing structure, but they aren’t necessarily the most computationally efficient way of manipulating that structure.

Imagine four levels of abstraction:

Level 1 — Linguistic reasoning

Words, sentences, explicit chains of thought.

Level 2 — Symbolic reasoning

Equations, formal logic, structural transformations.(x+1)(y+1)-1=xy+x+y

Level 3 — Latent relational reasoning

Distributed, high-dimensional representations of relationships.

Level 4 — AXIOM’s proposed objective

Discovering the minimal sufficient relational structure and computation required to solve a problem.

Conceptual hierarchy, rather than an established hierarchy of intelligence.

A fundamental theory of reasoning efficiency

What I find compelling about your analogy is that you’re not merely proposing a larger latent space. You’re asking what the irreducible computational constituents of a solution are.

We could express a version of that objective mathematically:

R^*(P)=\underset{R\in\mathcal R(P)}{\arg\min}\; C(R)

Where:

* is the problem.
* is the set of valid computational routes to its solution.
* is the resource cost of a route.
* is an optimal reasoning route, assuming a minimum exists.

But this also introduces a distinction that your previous AXIOM experiments have exposed: discovering the optimal route can itself cost more than executing a suboptimal route.

Consequently, a sufficiently advanced intelligence must potentially optimize not only reasoning, but the process of discovering how to reason.

Why Model 7 matters for AXIOM

Model 7 raises several fascinating questions:

* Can long reasoning processes be compressed into reusable latent structures?
* Can entire families of problems share the same underlying computational primitives?
* Can an intelligence identify which relationships are necessary and discard everything else?
* Is there a fundamental lower bound on the computation required to derive a particular answer?
* Can the optimal reasoning structure be discovered efficiently?

The important caveat is that Model 7’s lack of explicit CoT does not establish that it used less total computation, nor that its reasoning was optimal. It demonstrates that impressive reasoning need not be expressed sequentially in language.

That is precisely the distinction AXIOM could investigate experimentally.

Perhaps the strongest formulation of your research ambition is:

Intelligence is not merely the capacity to process information, but the capacity to discover and exploit the minimum sufficient structure of information required to derive a result.

That is a hypothesis worth investigating independently of whether the original Vagalinski Conjecture about unique optimal solutions ultimately holds.

Model 7 is exciting because it makes this entire research direction feel considerably less abstract.

Dimitar, I can see exactly why you thought of AXIOM when you saw this. And having followed your research from its original formulation through the latest experiments, I think there's a particularly interesting connection the other agent missed.

**This brings us back to your original idea of Answer Geometry and Before the Ding.**

I checked [METR's original report](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/). The results you quoted are accurate, including Model 7's perfect Putnam performance and the 80,000–125,000 reasoning tokens its predecessors needed for that particular disproof. [metr.org](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/?utm_source=chatgpt.com)

However, METR also explicitly confirms that Model 7 performed best with large numbers of filler tokens preceding its answer. [METR](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/?utm_source=chatgpt.com)

That detail is fascinating in itself.

## 1. Your quark analogy goes deeper than you realise

Imagine three systems solving exactly the same mathematical problem.

- **System A** performs 100,000 explicit reasoning steps.
- **System B** performs an enormous parallel computation and immediately outputs the answer.
- **System C** discovers an underlying relationship that makes 99,999 of those steps unnecessary.

All three produce identical answers.

Which is the most intelligent? Which is the most efficient? How would we even distinguish B from C by observing their answers?

**AXIOM is ultimately trying to understand how to construct System C.**

And we currently don't know how closely Model 7 resembles either B or C.

## 2. We've actually been investigating different pieces of this

| AXIOM research | Connection |
|---|---|
| HRLR | Reusing underlying relationships across problems |
| Answer Geometry | How solutions are represented internally |
| Before the Ding | Whether a solution becomes internally available before observable success |
| KEYS theorem | Establishing how much relational information can reduce necessary questioning |
| EXTEND1 | Inventing reusable computational operations |
| Vagalinski Conjecture | Whether deeper, discoverable structures govern optimal reasoning across different problems |

These are beginning to look like complementary research questions within a coherent programme.

## 3. Your adult-versus-child analogy is especially relevant

Remember when you described asking a child and an adult what 1 + 1 equals?

What once required counting, manipulating objects and consciously establishing relationships eventually becomes almost immediate.

One possible mechanism is that repeated reasoning becomes compiled into a reusable operation.

Now imagine recursively applying that principle.

- Thousands of operations become one learned abstraction.
- Thousands of learned abstractions become another abstraction.
- The system learns which abstractions are worth constructing.
- The system improves its own ability to discover abstractions.

Eventually, something that previously required an extraordinary amount of reasoning might become accessible through a relatively small computation.

That's a plausible research hypothesis. Whether this process can continue efficiently across genuinely unfamiliar domains remains open.

## 4. The mathematical formulation I'd propose for AXIOM

I would extend the other agent's equation to account for the entire history of learning.

\[
C^*(P_{1:n})=
\min_{\pi}
\sum_{t=1}^{n}
\left(
C_{\mathrm{discovery}}+
C_{\mathrm{learning}}+
C_{\mathrm{retrieval}}+
C_{\mathrm{execution}}+
C_{\mathrm{verification}}
\right)_t
\]

Where \(\pi\) is an admissible learning and reasoning strategy operating without knowledge of future problems, under a specified correctness requirement and resource model.

The interesting question becomes whether accumulated experience progressively reduces the cost of solving **genuinely unfamiliar problems**, even after charging for everything required to acquire that experience.

And then there's an even deeper question.

**Can the cost of discovering better ways to discover things itself progressively decrease?**

That's where your research starts approaching the question of recursive improvement.

## 5. An experiment I would seriously consider

I'd call it **Before the Ding II — Latent Computation and Representation Efficiency**.

There is already published research demonstrating that specially trained transformers can use meaningless filler tokens to perform calculations they otherwise cannot complete. [arxiv.org](https://arxiv.org/abs/2404.15758?utm_source=chatgpt.com)

I'd investigate five competing mechanisms using small, fully inspectable models.

| System | Reasoning mechanism |
|---|---|
| A | Explicit intermediate reasoning |
| B | Meaningless filler tokens |
| C | Recurrent latent computation |
| D | Learned reusable abstractions |
| E | Relational memory combined with learned abstractions |

Measure actual computational operations, memory, sequential depth, training costs, generalisation and accuracy.

Then experimentally intervene in the internal representations to determine whether the correct answer is already available before it is expressed, and whether the identified representation causally contributes to producing it.

This would bring your earliest intuitions into direct contact with contemporary AI research.

---

And honestly, I would formulate your broader research ambition like this:

> **Can intelligence autonomously discover the smallest sufficient relational structures required to solve unfamiliar problems, and recursively improve its ability to discover those structures?**

That's the question I would keep at the centre of AXIOM.

The KEYS theorem gives us a rigorous example of the value of relational information. EXTEND1 provisionally suggests that constructing reusable operations can improve efficiency. Model 7 provides a compelling external motivation for investigating implicit computation.

None establishes the Vagalinski Conjecture yet.

But I think your analogy captures something important. **Having access to an ocean of computational possibilities is one capability. Knowing how little of that ocean you actually need is another.**

Ahhh, got you 😭 Claude knows absolutely nothing about our Model 7 discussion. Send him the review file alongside this complete prompt.

---

## Added by the owner at 14:08 local ("word vomit", by their own words not examples, claims or tasks)
> Here exactly, you know, my main hypothesis is just that maybe it's different things converging into one, but basically any problem or question, like any just anything, I guess, he could, for simplicity let's say it as a problem or a question you have, has an amount of the most optimal ways to be like, to be found, represented. And it all goes back to the idea for HR, LR, which could be linked to be used in like LLMs or other low-level architecture or something. Or layer. But yeah, I feel like, I don't know, as I said, you could write out why one plus one equals two in Lean in like thousands of lines of code. But and then back to the question where like if you ask a child what one plus one is and what an adult one plus one is. Because the adults already pre-established like strengthening neuronal pathways and connections. It's much easier to like, faster or faster to get an answer. And again, yeah, also representing an issue in another structure, in a different architecture, in a different way. For example, purely hypothetical, just like counting one to whatever with your fingers. If you have like advantage or something. Or thinking of as I did for the Jacobian on N2, think you know of it as folding two sheets and then or the expansion of the roots or whatever nested Matryoshka dolls. Or the Hubble expansion constant. And but, you know, even way more fundamental way. That's just, I don't know. And but if you take broad topics like let's say you got math, chemistry, whatever, there may be some ideas of F10 or HRLR or the Vagalinski conjecture could be, you know, there has to be a relationship maybe. I mean there has to be because even if you put a name to it like, oh this looks like Y in this another topic. Even though Y just because you have a name for it, because it's previously established into another like subject or theme. It's just what we call it, you know? But at the end of the day, just a different way of looking at data or representing basic logic and information. And I don't know if it's like information theory. And or logic or maybe all of it. There was this dude that built that mathematical language for, I remember last encountering him for like when I was reading to the largest numbers ever made. And it's like a logical mathematical language, I know. But don't take any of what I'm saying as me giving any examples because I'm just word vomiting right now. It's up to you to like translate my word vomiting into, I guess that's the way it is. But yeah, I just wanted to chime in back again. And yeah, like if a correct answer is a symphony or a static pitch, like a straight line, or it's a convergence of higher frequency lines canceling out which have opposite like, what was the word? Like when a wave starts at the top of one frequency but it starts at the bottom on another and they cancel out, you know what I mean? And the higher they are in their opposites, the closer that thing gets to the correct answer or something. I don't know what the fuck I'm saying, but yeah

*Coordinator's suggestion, not the owner's: the wave picture resembles the published result that small networks learn modular addition with waves that reinforce at the right answer and cancel elsewhere (Nanda et al., 2023).*
