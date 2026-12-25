# Sources search: families A (word optimisation), B (equation models), C (reductions, algorithm problems)
25 December 2026. Pages, papers, READMEs only. No data download, data viewer, sample rows or account. Rule: SOURCES.md section 1.
Not reviewed by a fresh agent. Paper text was read through a fetch tool that summarises; where marked (text) I read the PDF text myself.

## Result
**Nothing I could read documents a pass of all four points**, not even for one kind (8+ solvable problems from 2+ recorded non-reserved fields).
**One source is unresolved and could change that sentence:** the OptiBench of Wang et al. (entry 2). Its page is closed to programs.
- Sources with many kinds and many stories per kind get their stories from a language model (costumes), and do not record the field per problem.
- Sources with natural fields do not record the field next to the kind, or have no kind label, or no answers.
- No source with stated 8+ per kind comes near 120 kinds. (MIPLIB 2017 has many model groups, but each is one model with other data.)
- "Not found" is not "not there". This was one pass of web searches.

## Candidates, best first

### 1. NLCO (A). Some points. Costumes.
https://arxiv.org/abs/2602.02188 ; PDF https://aclanthology.org/2026.findings-acl.1529.pdf (text) ; https://github.com/jing12e/nlco
- Size (text): "NLCO covers 43 tasks, 3 difficulty tiers, and 6450 instances". So 150 per task, 50 per tier.
- Kinds: 43 classic problems (graph 11, packing 9, counting 18, COMP 5; paper Table 3). The label is the problem's formal definition: it marks build. Point 4 yes.
- Answers: solver reference, "(near-)optimal" in the paper. Checkable for feasibility; optimality not proved for all.
- Fields: a language model writes the story scenarios, told to differ in domain. README record fields (id, task, tier, prompt, format, instance, solution, objective) list **no field or domain**. Point 2 is not documented.
- Reserved: none named. Cannot tell: 6 scheduling tasks (time?), routing and packing tasks (geometry?).
- Kinds that pass on paper: 0 (no field recorded). If story domains were marked by someone, at most 43, all costumes.
- Licence: MIT badge in README, no separate licence text seen. Size: not stated.

### 2. OptiBench, Wang et al. (A). UNRESOLVED. All numbers from a search summary only.
https://openreview.net/forum?id=KD9F5Ap878 (browser check; left). No arXiv copy or repository found in two searches.
- Summary: 816 word problems, 16 problem classes, over 80 practical domains, LP and MILP, with reference models.
- Not known: whether the classes mark build or only LP/MILP type; whether class and domain are recorded per problem; who wrote the stories.
- If class and domain are both recorded and classes mark build, several of the 16 could pass. Ceiling 16 kinds, so never enough for T1 or T3.
- Not the ReSocratic "OptiBench" (605 problems). Bench4Opt (below) also has 16 named classes; a link between the two was not seen.
- Worth a person opening this one page.

### 3. OptMATH seed classes (A). Some points. Costumes.
https://arxiv.org/html/2502.11102 ; https://github.com/optsuite/OptMATH
- "over 50 seed problem classes" (paper); README says 53 generators, 10+ applications, 200K+ training instances. Benchmark count not stated.
- Kinds: the seed class is a generator of one mathematical structure: build. But nine main categories are topic-like.
- Fields: scenario assigned at random to the language model. Domain per instance: not stated. Classes x domains table: not found.
- No per-class or per-domain counts in the part after position 100000 either; the last 28,000 characters not read.
- Kinds that pass on paper: not known; ceiling 53. Above the "20 kinds, look closer" line, but as costumes.
- Licence Apache-2.0. Size: not stated.
- Same design: OptSkills / Nano-CO (https://arxiv.org/html/2605.29829v1): 245 instances, 49 types, five themes per template. 245/8 = at most 30 kinds.

### 4. MIPLIB-NL (A). Some points. Fields natural, stories written afterwards.
https://arxiv.org/html/2602.10450v1
- 223 instances (Table 3 counts sum to it), reconstructed one to one from MIPLIB 2017 instances; natural-language text by experts, optional language-model polish.
- Kinds: Table 2 gives 9 major / 54 sub-types. Table 6 lists instance names per class (fetch tool's count, not checked by me): only one class, Assignment (13), has 8 or more; Knapsack, Bin Packing, Graph Colouring, Clique Packing and Random Graph Cover have 5. The lists add to about 100, so they may not cover all 223. Ceiling for 8+: 27. Several classes are topic names (Domain-Specific, Financial), so point 4 only partly.
- Fields (Table 3, 16 scenarios): Transportation 58, Software 45, Others 24, Manufacturing 23, Customer Service 21, Energy 12, Financial 9, Public Utilities 8, Environment 6, Health 6, Construction 5, Education 4, Retail 1, Entertainment 1, Agriculture 0, Legal 0 (sum 223). Experts pick a scenario where the source is unclear: part of the fields are costumes.
- Kind x scenario table: not found. Kinds that pass: at most 1 seen (Assignment), its fields not tabulated.
- Licence, size, repository: not found.

### 5. Ahuja, Magnanti, Orlin, Network Flows (A). Some points. Fields by nature.
https://mitmgmtfaculty.mit.edu/jorlin/network-flows (book not opened)
- The page says the book has "over 150 applications of network flows"; also 800+ exercises and solutions to the odd ones.
- Kinds: a handful of flow model classes (shortest path, max flow, min cost flow, assignment, ...; from a search summary, not checked). Ceiling about 150/8 = 18, probably far fewer classes. Likeness recorded by the authors, and it is build.
- Against: a copyrighted book, not machine-readable; applications are not all problems with an answer; matrix/LP border with "linear algebra" cannot be told.
- Kinds that pass: not known. Worth knowing as the natural-field case; too few kinds for T1 or T3.

### 6. MIPLIB 2017 itself (A/C). Fails point 2 as recorded.
https://www.or.rwth-aachen.de/files/research/publications/Gleixner2021_Article_MIPLIB2017.pdf (text); https://miplib.zib.de/tag_collection.html
- "same model or a very similar formulation but with different data" defines a model group.
- Table 3 (selection pool of 5666, not the final 1065): groups of 11-360: 26 (MiniZinc) + 44 (NEOS) + 24 + 23 = 117. The NEOS groups are k-means clusters of features, not recorded shared models; without them 73. The 6-10 bin does not show 8+.
- A model group is one model with other data, so I infer one field per group (the paper does not say so). 17 constraint types mark the build of single constraints, not of the problem. Tag page has no application column.
- Instances are matrices, not words. Optimum known only for some. Licence default CC BY-SA 4.0.

### 7. MathModDB (B). Fails point 1.
https://arxiv.org/pdf/2606.27933 (text); https://github.com/MaRDI4NFDI/MathModDB
- "covering over 200 models from diverse application domains". Table 2: 227 models, 50 disciplines, 107 research problems, 173 computational tasks, 708 formulas.
- Tasks are descriptions, not problems with answers. No "same build across fields" relation was seen in the paper. Licence: CC BY 4.0 (search summary only).

### 8. CPRet (C). Fails points 2 and 4.
https://arxiv.org/html/2505.12925v2
- "around 700 pairs of duplicate problems"; groups above two exist, sizes not stated. Test corpus 10.9k problems.
- Levels: "exact" and "near" match mean one solution passes both (build); "method match" marks method.
- One field (computing); differing stories are not recorded fields. Paper CC BY-NC-SA 4.0; source texts stay with their sites.

## Also looked at, failing quickly
- SBMLKinetics over BioModels https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10262532/ (closed to programs; search summary only): 10 rate-law types for single reactions, over 95% classified. One field, no answers.
- AlgoSimBench https://www.ijcai.org/proceedings/2026/645 : 402 questions, 903 problems, 231 labels; "similar" = same algorithm labels: method. Computing only.
- problem-reductions https://arxiv.org/pdf/2604.11535 (text): 190 problem types, 265 rules. A reduction links two problems; it is not a kind. Computing only.
- reductions.network https://arxiv.org/pdf/2511.04308 (text): problems and reduction proofs; no instances described, counts not stated.
- GAMS Model Library https://gams.com/latest/gamslib_ml/libhtml/ : numbers run to 437 with gaps (about 432 models, my count), 23 subjects, 15 types. Type = LP/MIP/NLP: tool, not build.
- OptiBench https://arxiv.org/html/2407.09887v4 : 605 problems, no problem class and no domain recorded.
- IndustryOR https://arxiv.org/html/2405.17743v2 : 100 problems; "question types" are LP/IP/MIP/NLP. Industries given as 8 and as 13.
- OptiVerse https://arxiv.org/html/2604.21510 : 1,000 problems, six optimisation domains (mathematical type), includes games.
- Text2Zinc https://arxiv.org/html/2503.10642 : 110 problems, 11 domains, no problem class per instance (at most 13 kinds of 8).
- Bench4Opt https://arxiv.org/html/2510.27610 : 16 named classes; 209 or 394 problems (paper gives both); per-class counts and domains not stated. Partly MIPLIB, partly language-model made.
- CodeNet https://arxiv.org/pdf/2105.12655 : identical problems clustered (search summary); computing only.

## Searched (words, not all)
Natural-language optimisation benchmarks by problem type and sector; story-contextualised combinatorial optimisation; seed classes and generated sectors; textbook and solver model libraries; MIPLIB model groups; classic problem applications books; BioModels motifs and rate laws; duplicate/isomorphic ODE models; equations shared across disciplines; MathModDB; system dynamics generic structures; lumped-parameter analogies; one pass for epidemic, ecology and economics model libraries (only single papers came back); reduction compendia; duplicate and similar contest problems; isomorphic algorithm problems.

## Not found / not stated / not done
- No kind x field count table in any source.
- No collection of equation models from several sciences grouped by identical equations up to renaming.
- System dynamics "generic structures": ideas found, no counted library of solvable problems.
- Closed to programs and left: core.ac.uk (403), PMC and OpenReview (browser checks). BMC/Springer gave 503.
- Not opened: CSPLib, Modelica libraries, epidemic and ecology model hubs, Williams' textbook, AlgBench, the appendices of NLCO beyond the parts above, OptMATH's last pages.
