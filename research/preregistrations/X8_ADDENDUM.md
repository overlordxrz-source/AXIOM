# X8 addendum (2026-12-19), before any DSL primitive or held-out generator is written

Owner's three additions, verbatim:
1. "Include specialist algorithms and conventional structure-recognition systems as baselines, not just generic
   solvers. Smith's rule is established mathematics; rediscovering it alone doesn't validate HRLR."
2. "Compare an interconnected relational library against an equally large library of independent reusable rules.
   This isolates whether the relationships themselves provide additional intelligence."
3. "Prevent held-out problem information from influencing the design of the building blocks. We need genuine
   generalization, not accidentally engineered success."

## 1. Added baselines
- **S-train, specialist portfolio from training knowledge.** Every textbook rule known for the 7 training families,
  hand-coded. Recognition by try-and-verify on validation instances (the strongest cheap recogniser found in X1).
  It is what a practitioner who knew the training problems would deploy on a new problem.
- **S-full, textbook ceiling.** S-train plus the textbook rules for the held-out families (Johnson, Moore–Hodgson,
  the ratio greedy, the room sweep). This is the ceiling; HRLR is not expected to beat it. It prices how much
  established mathematics already covers.
- **R-feat, conventional structure recognition (algorithm selection).** A nearest-neighbour selector over cheap
  instance features (SATzilla-style; from memory, unchecked) picks one rule from S-train per family and verifies it.
- **Scoring consequence.** Rediscovering a training rule earns nothing. HRLR's claims are judged only on held-out
  families, against S-train and R-feat (which may also fail there) and against HiGHS. Matching S-full on a
  recombination family is reported as "rediscovered a textbook rule from parts, at cost X", not as new mathematics.

## 2. Relational against flat library (equal size)
- **L-rel.** Library entries are typed fragments (keys, orders, filters, repairs) together with **relations**
  recorded from use. Two kinds of relation:
  - *composes-with*: which fragments occurred together in a verified program, and in which slot;
  - *derived-from*: a fragment obtained from another by one edit.

  Search proposes compositions by following relations first.
- **L-flat.** The same number of entries with the same total node count, stored as independent whole rules. A rule
  is applied whole, or with one edit; no fragment composition and no relation-guided ordering.
- **L-rand.** As L-rel, but the relations are randomly rewired (same degree sequence). This tests whether the
  *specific* relations matter, beyond merely having composable fragments.
- **Contrasts.** L-rel against L-flat isolates fragments plus relations. L-rel against L-rand isolates the
  relations themselves.

## 3. Blind design of the building blocks
- **The DSL is designed by an independent agent that sees only the 7 training family specifications**, copied into
  a scratch folder. It is told not to open X8_DESIGN.md, this addendum, results/X8 or any held-out material, and to
  list every file it read.
- Its output is frozen by SHA-256 and committed **before** I write any held-out generator.
- **Limits.** The agent runs in the same repository, so the instruction cannot be enforced technically; its declared
  file list is the record. I, the author, know the held-out list. I will not edit the frozen DSL after seeing
  held-out results. Any later DSL change creates a new version, and every held-out result is reported for the frozen
  version.
- **Disguised-copy check** (from the design) runs after the freeze and before scoring.

## Not changed
The arms in X8_DESIGN.md (HiGHS, canonical cache, nearest-neighbour transfer, accumulating library, random library,
told) stay. The arms above are added.

**Deferred (stage 2).** Discovering a cheap *lower-bound* program alongside each rule, so that large instances get a
per-instance optimality certificate. Stage 1 scores exactness by validation against proven HiGHS optima at small n,
and at large n by "never worse than the HiGHS incumbent".
