# Families D, E, F: problems built alike across fields (search by reading only, 25 December 2026)
Rule (SOURCES.md, section 1): a kind counts if it has >= 8 machine-checkable problems, from >= 2 non-reserved fields, likeness recorded by someone else, and the record marks how the problem is BUILT (not tool, method, theorem, topic). T1 wants 120 kinds, T3 200 kinds in 8 fields; 20+ kinds is worth a closer look.
Not opened: any data file or viewer. Every number below has an address; "mine" marks my own arithmetic.

## Candidates (extended as the search goes)
**Result: none of the sources found passes all four points. For none of them is there a documented kind with >= 8 checkable problems from 2 non-reserved fields.** (Not found is not the same as not there.)
Order: nearest to useful first. "Kinds" means what the source records.

### 1. TheoremQA (E). Some points. https://arxiv.org/abs/2305.12524
- "we collected a total of 800 questions over 354 theorems" (section 3, Dataset Statistics; read with pdftotext).
- Theorems by field: Math 199, Physics 52, Finance 55, CS&EE 48 (sum 354, mine). Questions: Math 442, CS&EE 146, physics 131, Finance 81 (sum 800).
- **Theorems used by questions of two or more fields: not stated.** The theorem counts per field add exactly to 354, so each theorem is filed once. The paper does not say how a question got its field, so these counts say nothing either way about cross-field use.
- Questions per theorem: distribution not stated; average 2.26 (mine). Theorems with >= 8 questions: at most 100 (800/8, mine), before any field condition. So 120 kinds is impossible.
- Kinds that pass: not known. Upper bound 100 by numbers. Its label also fails point 4 (a theorem is a tool).
- Who: theorem list proposed by GPT-4, refined by experts; nine experts then found the questions. Answers are numbers, lists, booleans, options.
- Fields: by nature (questions from web and books, some modified or written by the experts).
- Reserved: subfields are only in a figure image (Figure 4), not read. Section 4 mentions geometry questions with diagrams.
- Licence: repository page shows an MIT licence link (https://github.com/TIGER-AI-Lab/TheoremQA). Size: not stated. To count cross-field theorems one needs the data file, so the owner's yes; whether it has a field per question I did not check.

### 2. Sci-rho (E). Some points. https://arxiv.org/html/2606.08034v2
- "42,420 problem instances generated from 606 templates, 7 languages, and 10 variants".
- Subjects (templates): Mathematics 199, Physics 195, Chemistry 137, Computer Science 52, Biology 23.
- The paper puts each template in one topic only, so 606 kinds with 10 checkable instances each, and **0 kinds in 2 fields**. Fails point 2.
- Variants differ in numbers and pictures, not in science. Languages are not fields. A template is a real build (program plus computed answer), recorded by its makers.
- Who: eight people including authors rewrote exam and benchmark problems as code. Visual problems; drawn shapes vary, so part is geometry (reserved), share not stated.
- Licence and release of the data: not stated (CC BY 4.0 is the paper's label).

### 3. ESTELA-Physics isomorphic banks (D). Some points. https://arxiv.org/html/2602.05114v1
- "Each problem bank contains 10-48 isomorphic items, totaling 666 questions." Table 1: 26 banks, 12 topics.
- All 26 banks have >= 8; machine-checkable answers for the numerical and multiple-choice ones (count of those not taken). One field: introductory mechanics. **Fails point 2; kinds that pass: 0.**
- Likeness is by design: generative AI makes the variants; faculty review each bank. Costumes of one field.
- Parts touch motion over time. Release and licence of the banks: not stated on the page.
- Smaller relative: one bank of 44 isomorphic energy-conservation problems (https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2025.1632132/full).

### 4. FormulaReasoning (E). Some points. https://arxiv.org/html/2402.12692v3
- Table 1: 5,420 questions, 272 formulas (824 variants). About 20 questions per formula on average (mine); distribution not stated. Later versions report other question totals (search excerpt only).
- One field: physics, from Chinese junior high school exams (section 3 of the paper). **Fails points 2 and 4** (formula = tool). Kinds that pass: 0.
- Licence: Apache 2.0 for code, per search excerpt only. Size: not stated.

### 5. Rottman and Gentner, causal sorting (F/D). Some points. https://escholarship.org/content/qt1g32x55v/qt1g32x55v.pdf
- "We created descriptions in a 5 (causal type) x 5 (domain) design."
- The label marks the causal build (e.g. negative feedback) across domains (e.g. economics). The nearest thing to HRLR's idea in shape.
- 25 descriptions, 5 per kind (mine), and they are sorted, not solved: no checkable answer. **Fails point 1.** Kinds that pass: 0.
- Fields: real phenomena, so by nature; descriptions written by the authors to the design. Who records: authors. Full domain list not printed in the 2006 paper (economics, mechanical and electrical engineering are named). Items printed: no. Licence: not stated.

### 6. Logical Isomer Sets (D). Some points at most. https://arxiv.org/html/2606.05025
- A set is described as "problems sharing identical logical structure across distinct semantic domains" (mathematics, medicine, law, science).
- Four per set, one per domain, so **fails point 1**. Kinds that pass: 0. Number of sets, release, licence: not found in the page text (searched).
- A language model (GPT-4.5) writes all four: dressed-up templates. Domain "mathematics" includes geometry.
- Same shape as IsoSci (already in LITERATURE section 5).

### 7. Engle and Chi, cross-science card sort (F). Some points (2 and 3). https://escholarship.org/content/qt0rw099pt/qt0rw099pt.pdf
- "Participants sorted 24 science problems, 8 drawn from each discipline's 1st year course."
- Biology, chemistry, physics, by nature. Only 2 kinds (emergent or not), 12 each (mine), an ontological category and not a build; no checkable answers. Fails points 1 and 4. Problems not printed in the paper.

### 8. ReTRE transfer rewrites (D). Some points. https://aclanthology.org/2026.acl-long.2048.pdf
- Source problems from MATH500 and GPQA. The paper reports "only 306 transfer variants for MATH500" and four variants for each of 103 GPQA problems.
- The kind is the source problem: original, near and far domain rewrite, plus two changes of presentation (same field). At most 5 problems per kind, only 3 across domains (mine). **Fails point 1.** Kinds that pass: 0.
- Domain rewrites are made by language-model agents, far ones often as made-up scenarios: dressed-up templates. Answers checkable. Release and licence: no address found in the paper text.

## Concept inventories and item models
- Statistics: an isomorphic version of one literacy test, new contexts only (https://arxiv.org/pdf/2205.05608). One item pairs with one, so 2 per build (mine).
- Maths and physics: a calculus and vectors test with 34 items, 17 per setting (search excerpt; the paper did not load as a PDF), so 2 per build at most if paired.
- Item models across subjects: searches found no count of models used in several sciences.
- Engineering thermal or transport inventories: the search found nothing with one build in different sciences.

## Family F and D in general
Transfer and sorting studies seen have few kinds. Spanish study: one source and four target algebra problems (https://ojs.ehu.eus/index.php/psicodidactica/article/download/5533/5970/23776). A sleep study reuses 6 source-target pairs (https://eprints.whiterose.ac.uk/id/eprint/156444/8/Sleep%20promotes%20analogical%20transfer%20in%20problem%20solving.pdf, search excerpt only). Structural-transfer probe: 4 shapes x 4 domains (https://perardua.dev/research/structural-transfer), problems per cell not stated. Statistics sorting (Quilici and Mayer): kinds are t-test, correlation, chi-square, so method labels, cover stories only (search excerpts only).

## Searches run
isomorphic problem banks (physics, maths, chemistry); isomorphic transfer across disciplines (finance, biology, economics); math-to-science transfer items; structurally similar word problems benchmarks; schema-based instruction across sciences; same mathematical model exercises across sciences; statistics cover-story sorting; card sorting deep structure; causal-system sorting; analogical problem solving materials and stimulus inventories; concept inventories (statistics, engineering); math-to-chemistry and biology transfer items; automatic item generation; transfer studies with many structures; cross-domain analogy benchmarks for language models; theorem-, formula-, law-labelled benchmarks; equation-template data sets; FormulaReasoning; question libraries (WeBWorK, PrairieLearn, OATutor).

## Not found, not done
- No source with a count of theorems or formulas used across fields.
- No study of people solving problems with 20 or more structures in several fields.
- No teaching bank with one build set in different sciences at >= 8 per build.
- WeBWorK and PrairieLearn: only sizes seen in search excerpts; their tags were not inspected (expected topic labels, not checked). Concept inventories got three searches only; their item lists were not opened. The maths-physics calculus test paper was not read. ScienceDirect-type paid journals and books (e.g. modelling texts that group exercises by equation) were not opened.
- Numbers marked "search excerpt", and facts taken only through the fetch tool's summary (Frontiers, Engle and Chi licence, probe page), were not checked against page text. No fresh agent has reviewed this file.
