# 27 December 2026, about 16:12 EET: the owner passes on Astra's roadmap
The owner's own words: "Astra said". Everything below the line is Astra's text, unchanged; it is a proposal passed on by the owner, not the owner's wording. The files it names lie in Astra's folder outside this repository; the roadmap itself is copied unchanged to `research/external/astra_2026-12-27/AXIOM-roadmap.md`.

> Dimitar, I think we finally have a mathematical direction that connects the different parts of AXIOM.
>
> **The grand objective is to discover what information about a problem determines its most efficient solution, and how an intelligence can acquire that information for less than the work it saves.**
>
> ## 1. The most exciting thing I found
>
> While preparing the papers, I constructed two puzzles that agree on all of the following.
>
> - The underlying rule.
> - The number of possible answers.
> - The probability of answering yes to every individual question.
> - All four structural properties Claude recently investigated.
>
> Yet their optimal solving strategies differ.
>
> | Strategy | Puzzle A | Puzzle B |
> |---|---:|---:|
> | Questions chosen in advance | 3 | 2 |
> | Fixed order with early stopping | 2.25 | 2 |
> | Adaptive questioning | **2** | **2** |
>
> The difference is **how individual questions interact with one another to eliminate uncertainty.**
>
> I derived a general characterization for problems with four equally likely possibilities. An independent reviewer checked the proofs and exhaustively verified all 720 question orders for each puzzle.
>
> This gives us a concrete mathematical example of your intuition about **relations between relations**. Its generalization remains open.
>
> ## 2. My roadmap for Grand AXIOM
>
> | Priority | Research objective |
> |---|---|
> | **VC 1** | Establish when optimal solutions exist and how many genuinely distinct optimal routes there are. |
> | **VC 2** | Discover the smallest structural description that determines which route is optimal. |
> | **VC 3** | Prove what it costs to discover that structure and when discovery pays for itself. |
> | **HRLR** | Build a latent workspace that discovers complementary structures across unrelated fields. |
> | **Before the Ding** | Establish when a correct answer becomes internally available and whether it can subsequently be lost. |
> | **Learning to discover** | Establish whether intelligence becomes fundamentally better at discovery through experience. |
>
> **I would concentrate the next month on VC 2 and VC 3.**
>
> The shared-recovery paper gives us an excellent starting point. Two problems that ordinarily require fourteen measurements can be solved in ten through sequential reuse, or eight through joint planning.
>
> I also derived a robustness result. In that particular model, allowing a mismatch of 0.01 while requiring accuracy of 0.01 preserves the eight-measurement solution. Tightening the accuracy requirement to 0.009 forces fourteen measurements.
>
> That is exactly the kind of mathematics we should pursue. Establish when a connection exists, when it helps, when it breaks, and what it costs to discover.
>
> **[Read the complete private AXIOM roadmap, proofs and instructions for Claude]( /Users/overlord/Documents/Codex/2026-12-26/new-chat/outputs/private/AXIOM-roadmap.md)**
>
> [Independent verification script](/Users/overlord/Documents/Codex/2026-12-26/new-chat/outputs/private/sixcheck.py) · [Results](/Users/overlord/Documents/Codex/2026-12-26/new-chat/outputs/private/sixcheck.txt)
>
> ## 3. Publication manuscripts
>
> Both papers are finished as standalone preprints under **Dimitar Vagalinski**, with no affiliation or internal project references.
>
> ### Optimal Adaptive Queries for Weighted Threshold Insertion
>
> 10 pages · 8 references · Latest reviewed mathematical version.
>
> [PDF](/Users/overlord/Documents/Codex/2026-12-26/new-chat/outputs/publication/adaptive-reading.pdf) · [LaTeX](/Users/overlord/Documents/Codex/2026-12-26/new-chat/outputs/publication/adaptive-reading.tex) · [Submission ZIP](/Users/overlord/Documents/Codex/2026-12-26/new-chat/outputs/publication/adaptive-reading-source.zip)
>
> ### Optimal Test Plans for Exact Recovery with Shared Unknowns
>
> 9 pages · 5 references · Full proofs, sharp bounds and optimal-plan counts.
>
> [PDF](/Users/overlord/Documents/Codex/2026-12-26/new-chat/outputs/publication/shared-recovery.pdf) · [LaTeX](/Users/overlord/Documents/Codex/2026-12-26/new-chat/outputs/publication/shared-recovery.tex) · [Submission ZIP](/Users/overlord/Documents/Codex/2026-12-26/new-chat/outputs/publication/shared-recovery-source.zip)
>
> Both archives compile independently and include reproducible mathematical checks. I removed AXIOM, F010, VC, HRLR and broader research framing from the manuscripts and their public files. I retained accurate AI contribution disclosures.
>
> ## 4. Where to publish
>
> I recommend [arXiv](https://arxiv.org/submit) first, with these [subject classifications](https://arxiv.org/category_taxonomy).
>
> - **Adaptive reading** — cs.DS, Data Structures and Algorithms.
> - **Shared recovery** — math.CO, Combinatorics.
>
> [Ready-to-paste submission details and abstracts](/Users/overlord/Documents/Codex/2026-12-26/new-chat/outputs/submission-details.md)
>
> Both received independent AI mathematical review and computational verification. Human peer review and definitive novelty assessment remain outstanding. Nothing has been uploaded.
>
> ---
>
> **My honest assessment:** the papers are worthwhile mathematical results in their own right. The much bigger opportunity is developing a theory of how intelligence discovers optimal representations and exploits relationships between unfinished problems.
>
> That is where I would put our research effort now.
