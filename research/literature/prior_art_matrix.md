# Prior-art matrix v0.1 (2026-12-14)

**Verification rule.** "VERIFIED" means a primary page (arXiv abstract page or the project's GitHub page) was
fetched on 2026-12-14 and the title, authors and date below were read from it. "UNVERIFIED" means the
publisher page refused automated access (HTTP 403, login wall or redirect stub); the entry is kept from general
knowledge and **must not be cited** until checked. Summaries are our own one-line paraphrases of abstracts only;
claims inside the papers' bodies have not been checked.

## A. Verified entries

| # | Work | Primary source (fetched) | Date (v1) | Established (per abstract) | Overlap with AXIOM | Open for AXIOM |
|---|---|---|---|---|---|---|
| 1 | Large Concept Models (LCM team, Barrault, Duquenne et al., 23 authors) | arxiv.org/abs/2412.08821; code github.com/facebookresearch/large_concept_model (MIT) | 2024-12-11 | Autoregressive prediction of next *sentence embedding* (SONAR space); MSE, diffusion and quantised variants at 1.6B, one scaled to 7B | H3 "next-concept prediction" already exists at the sentence level | Concepts are sentence embeddings, not relational structures; no structure-mapping or transformation prediction |
| 2 | Coconut: Training LLMs to Reason in a Continuous Latent Space (Hao, Sukhbaatar, Su et al., 7 authors) | arxiv.org/abs/2412.06769 (COLM 2025; v4 2026-08-23) | 2024-12-09 | Feed last hidden state back as next input; continuous thoughts can encode several next steps (BFS-like); gains on planning-heavy logical tasks | H3 "reasoning without language" exists | No explicit relational workspace or cross-domain mapping |
| 3 | Recurrent-depth latent reasoning (Geiping, McLeish, Jain et al., 9 authors) | arxiv.org/abs/2502.05171 | 2025-02-07 | Iterate a recurrent block at test time; 3.5B model on 800B tokens; compute equivalent up to ~50B params on reasoning benchmarks | H3 "adaptive computation in latent space" | Baseline for H3 (recurrent latent reasoning) |
| 4 | CLRS Algorithmic Reasoning Benchmark (Veličković, Puigdomènech Badia, Budden et al., 8) | arxiv.org/abs/2205.15659 (ICML 2022); github.com/google-deepmind/clrs (Apache-2.0) | 2022-05-31 | Benchmark of classical algorithms (sorting, search, DP, graph, string, geometry) for neural execution | AXIOM universe overlaps on graph algorithms | CLRS tests *executing* a named algorithm; AXIOM tests *recognising* which structure an unfamiliar encoding hides |
| 5 | Neural Algorithmic Reasoning (Veličković, Blundell) | arxiv.org/abs/2105.02761 (Patterns, opinion) | 2021-05-06 | Argues for networks that execute algorithms to get algorithm-like generalisation | Motivates H3 solver modules | — |
| 6 | Lottery Ticket Hypothesis (Frankle, Carbin) | arxiv.org/abs/1803.03635 (ICLR 2019) | 2018-03-09 | Sparse subnetworks (<10–20% size) reset to original init train to comparable accuracy (MNIST, CIFAR-10) | H2 "fewer, right connections" | Tickets found for one task; transfer-utility pruning is H2's question |
| 7 | RigL: Rigging the Lottery (Evci, Gale, Menick, Castro, Elsen) | arxiv.org/abs/1911.11134 (ICML 2020) | 2019-11-25 | Fixed-budget sparse training with magnitude drop + gradient regrow | H2 baseline B3 | RigL regrows by immediate gradient; H2 proposes future/transfer utility |
| 8 | I-JEPA (Assran, Duval, Misra et al., 8) | arxiv.org/abs/2301.08243 (ICCV 2023) | 2023-01-19 | Predict target-block representations from context block, no augmentations | H3 latent prediction objective | Collapse risk for latent targets is known territory |
| 9 | Information Bottleneck (Tishby, Pereira, Bialek) | arxiv.org/abs/physics/0004057 | 2000-04-24 | Compress X while keeping information about Y; generalises rate-distortion; iterative algorithm | §4.5 information-theoretic view | — |
| 10 | Universal AI / AIXI (Hutter) | arxiv.org/abs/cs/0004001 | 2000-04-03 | Decision theory + Solomonoff induction → AIXI (uncomputable) and AIXI-tl (bounded) | Strong forms of H1/U | Practical bounded versions on structured D |
| 11 | Fastest and Shortest Algorithm for All Well-Defined Problems (Hutter) | arxiv.org/abs/cs/0206022 (IJFCS 13(3):431–443, 2002) | 2002-06-14 | Algorithm M within factor 5 of the fastest provably-correct program plus lower-order terms | **Directly overlaps H1-S**: an asymptotic optimality theorem exists (REVISED 2026-12-14: restricted to programs provably correct in a formal system, factor 5 plus constants; not unrestricted or practical optimality) | Practical constants on structured D |
| 12 | Graph Isomorphism in Quasipolynomial Time (Babai) | arxiv.org/abs/1512.03547 | 2015-12-11 | GI, string isomorphism, coset intersection in quasipolynomial time | Cost of recognising structural equivalence | Charged as C_recognise |
| 13 | DreamCoder (Ellis, Wong, Nye et al., 9) | arxiv.org/abs/2006.08381 | 2020-06-15 | Wake-sleep: grow a library of symbolic abstractions + neural search guidance | **Strong overlap with H2 "reusable abstractions" and AXIOM-008** | Combination with relational latent workspace; cost accounting of discovery |
| 14 | Slot Attention (Locatello, Weissenborn, Unterthiner et al., 8) | arxiv.org/abs/2006.15055 (NeurIPS 2020) | 2020-06-26 | Exchangeable slots bind to objects via competitive attention | H3 Module 2 candidate (object-centric concept slots) | — |
| 15 | Levin, Universal Sequential Search Problems | mathnet.ru issue listing: Problemy Peredachi Informatsii 9(3):115–116, 1973 | 1973 | Bibliographic record verified; **content not verified from source** | Levin search = H1 ancestor | — |

## B. Unverified entries (publisher pages blocked; do not cite until checked)

| Work | Why listed | Attempted |
|---|---|---|
| Wolpert & Macready, No Free Lunch Theorems for Optimization, IEEE TEC 1997 | Audit item 3 | doi.org/10.1109/4235.585893 → empty IEEE page |
| Aspvall, Plass & Tarjan, linear-time 2-SAT via SCC, IPL 1979 | E001 positive-control route | doi.org/10.1016/0020-0190(79)90002-4 → redirect stub |
| Gentner, Structure-Mapping, Cognitive Science 1983 | H2/H3 analogy theory | Wiley 403 |
| Mocanu et al., SET, Nature Communications 2018 | H2 baseline B3 | login wall |
| Rice, The Algorithm Selection Problem, 1976 | H1 baseline "algorithm selection" | redirect stub |
| Smolensky, Tensor product variable binding, AI 1990 | H3 Module 3 | redirect stub |
| Kanerva, Hyperdimensional Computing, Cogn. Comput. 2009 | H3 Module 3 | login wall |
| Blum, Machine-independent theory of complexity, JACM 1967 | Audit item 5 | ACM 403 |
| Papadimitriou & Tsitsiklis, Complexity of MDPs, MOR 1987 | Audit item 10 | INFORMS 403 |
| LeCun, A Path Towards Autonomous Machine Intelligence, 2022 | JEPA program | OpenReview bot challenge |
| Urquhart, Hard examples for resolution, JACM 34(1):209–219, 1987 | E001b rationale (Tseitin on expanders: exponential resolution) | ACM DL 403. Bibliographic record and result seen only in search listings and secondary notes (KTH proof-complexity scribe notes, McGill COMP 598 lecture 5, ECCC 2021 survey) — SECONDARY ONLY |
| Ben-Sasson & Wigderson, Short proofs are narrow, JACM 2001 | width method; Tseitin lower bound | ACM DL 403; secondary listings only |
| Tseitin 1968/1970 | origin of Tseitin formulas | not located |
| "DPLL/CDCL runs are resolution refutations" | why the E001b control should bind any resolution-based solver | no primary page fetched yet |

## C. Not yet searched (required before any novelty claim)

Manifold alignment; neural architecture search; meta-learning (MAML etc.); continual learning & plasticity loss;
mechanistic interpretability causal methods (activation patching, causal abstraction); graph transformers;
learned algorithm selection for SAT (e.g. portfolio solvers); neural SAT solvers; analogy-making systems after
Gentner; hierarchical latent prediction beyond I-JEPA; category-theoretic compositional ML; 2025–2026 work on
"concept" / "latent" reasoning models since Coconut.

**Prior art for E001b (partly verified):** XOR recovery from CNF plus Gaussian elimination is already built into
CryptoMiniSat. Its Python README (github.com/msoos/cryptominisat, fetched 2026-12-14) lists the options "Recover XORs
from the clauses" and "Gauss matrices", with a maximum XOR size of 12. The underlying SAT 2009 paper (Soos, Nohl,
Castelluccia) was not readable (Springer login). So E001b's translation is **known engineering**, used as a
positive control, not a contribution.

**Also recorded:** arXiv:1906.10667 was queried by mistake as a sparse-training paper; it is Goyal et al.,
"Reinforcement Learning with Competitive Ensembles of Information-Constrained Primitives" (2019). Not used.


**Added 2026-12-14 (prior-art check for observation O2, and for E003):**
- **SAT instance features (SATzilla).** Nudelman et al. 2004 (ubc.ca/labs/lci/papers/docs2004/SATzilla04.pdf) and
  Xu et al. (arXiv:1111.2249; cs.ubc.ca/~hoos/Publ/XuEtAl12b.pdf) include "balance" features:
  - the ratio of positive to negative literals per clause;
  - the ratio of positive to negative occurrences per variable (mean, variation coefficient, min, max, entropy).

  Status: found by web search; **secondary summaries only, the PDFs were not read.** Consequence: E002's `pol_imb` is
  a member of a known feature family. That a learned selector picks it up is not new. What O2 asks is narrower: it
  is the exact link to complete XOR groups (a necessary condition) and its failure on balanced decoys.
- **Proof generation for Gauss–Jordan in CDCL.** Soos and Bryant, arXiv:2304.04292 ("Proof Generation for CDCL
  Solvers Using Gauss–Jordan Elimination"), adds BDD-based proofs to CryptoMiniSat's Gauss–Jordan elimination. The
  search summary also says Gauss–Jordan elimination has been compiled into CryptoMiniSat by default since 5.8, and
  that it switches off automatically when it performs poorly; this matches the `--autodisablegauss` option of the
  installed 5.18.1. Status: listing found; the paper was not read. Relevant to E003 because CMS UNSAT answers with
  Gauss come without a proof unless this is enabled; E003 uses CMS X2 (no XOR) for ground truth.


**Added 2026-12-14 (prior-art pass for H3-E1 and H2-E1; search listings and abstracts only, no full papers read):**

| neighbour | what it is | relevance to HRLR / H3-E1 |
|---|---|---|
| Slot Attention (Locatello et al., NeurIPS 2020, arXiv:2006.15055) | iterative competitive attention that binds input features to a set of slots | HRLR's workspace slots are of this kind: not new |
| Relation Networks (Santoro et al., NIPS 2017, arXiv:1706.01427) | a shared MLP over all object pairs, summed (order-invariant relational module) | HRLR's relation module is of this kind: not new |
| Tensor Product Representations (Smolensky 1990; secondary sources only) | role–filler binding by outer products | the "factorised relational workspace" lineage |
| I-JEPA (Assran et al., CVPR 2023, arXiv:2301.08243) | predicts target *representations* from context, in embedding space | HRLR's transformation-prediction loss is a JEPA-style latent prediction: not new |
| Coconut (Hao et al. 2024) | continuous latent reasoning steps in LMs | not re-found in this pass; listed from section C of the matrix |
| S5 group composition: Chughtai et al. 2023 (arXiv:2302.03025); Stander et al. 2023 (arXiv:2312.06581); arXiv:2410.07476 | small networks *grok* S5 composition, generalising only after long training; mechanisms disputed | **design consequence:** any S5-based generalisation comparison must sweep the training budget. An architecture might "win" only by grokking earlier |

**Owner's prior work (RepoBrain, 2026-12-14):** no relational-workspace implementation. The only match is
npl-observatory's PyTorch telemetry hooks, possibly reusable for H3-M instrumentation, though its layout is
specific to that project. `~/rsi-harness` concerns AXIOM-008, not this.

**Novelty position:** HRLR's components (slots, relation modules, latent transition prediction) are each
established. H3-E1 tests whether their *combination*, at matched budgets, gives the generalisation H3-R predicts. No
novelty is claimed for the architecture.

## D. Novelty position (v0.1)

No novelty is claimed. On current evidence: next-concept prediction (LCM), continuous latent reasoning (Coconut,
recurrent depth), dynamic sparse topology (RigL), abstraction-library growth (DreamCoder) and a universal-optimality
theorem (Hutter 2002) all exist. The **candidate** gap, to be checked against section C: a controlled benchmark
where structure recognition across randomised encodings is separated from algorithm execution, with full cost
accounting of translation and discovery — and models evaluated on it with causal tests.
