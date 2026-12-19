# X9 prior art: higher-order abstractions, library breadth, forgetting (2026-12-19)

A web-fetch agent read parts of each paper. "Summary" marks what it saw only as a page summary. Nothing here was read in full.

|work|what it already does|consequence for X9|
|---|---|---|
|[DreamCoder](https://arxiv.org/abs/2006.08381)|Builds higher-order functions (map, fold, zip) from 1959 Lisp primitives plus recursion. The library reduces search depth and the neural model reduces breadth. Costs: "around a day" on 20–100 CPUs, not charged against the reported search times.|**Program-valued arguments, nested abstractions and "library plus guidance" are not new.**|
|[Stitch](https://arxiv.org/abs/2211.16605)|Top-down abstraction search; later abstractions build on earlier ones. Its utility is corpus compression, not search cost. One section extends it to learning higher-order functions. Its stated limit on this is summary only.|It is the standard extractor to compare with. Compression is not the same objective as cheaper future discovery.|
|[babble](https://arxiv.org/abs/2212.04596)|E-graph anti-unification modulo an equational theory.|Merging equivalent fragments before abstraction is known.|
|[Metagol-ho / HEXMIL-ho](https://arxiv.org/abs/1907.10953) (Cropper, Morel & Muggleton)|Higher-order background knowledge whose predicate arguments are themselves invented.|"A relationship whose arguments are learned relationships" is known.|
|[Forgetgol](https://arxiv.org/abs/1911.06643) (Cropper, AAAI 2020)|Too much background knowledge worsens learning over a long task sequence (Lego, up to 20,000 tasks). Forgetting restores it.|**The closest longitudinal prior art. "Accumulated knowledge can make later discovery dearer" is established**, as is a remedy.|
|[Palmarini et al.](https://arxiv.org/abs/2306.07856)|States the trade directly: chunking cuts depth at the cost of breadth. Chooses chunks using the recognition model.|The mechanism behind X8's library failure is known.|
|[AbstractBeam](https://arxiv.org/abs/2405.17514)|Library learning in bottom-up search. Reports a domain where the library version is slower (3.62 s against 1.37 s on average).|A published negative of the same kind.|
|[Minton's utility problem](https://link.springer.com/content/pdf/10.1007/BF00114164.pdf) (listing only)|Learned control rules and macros can cost more to check than they save. Keep only those with positive measured utility.|The oldest form of the same law.|
|[Maximal specification inference](https://www.cs.utexas.edu/~isil/popl16-long.pdf), [data-driven library specifications](https://www.cs.purdue.edu/homes/bendy/SpecInfer) (listings only)|Learn preconditions of components with counterexample loops.|Learning preconditions is known for program components.|

**What is left open, as far as these partial readings show (novelty NOT established).**
1. Fully charged cumulative accounting: learning, search, verification, false accepts and maintenance, against a no-memory learner and against specialists.
2. Choosing what to keep by its *measured effect on future discovery cost*, with a guarantee that memory never costs more than a constant factor over no memory.
3. Removing only the links between fragments, at equal content.
4. Whether the abstraction step itself gets cheaper with experience.

X9 may claim none of higher-order holes, nesting, forgetting, guided search or precondition learning as its own idea.
