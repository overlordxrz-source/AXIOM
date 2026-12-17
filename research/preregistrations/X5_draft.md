# X5 draft · Can one learned mechanism, composed with one learned transformation, serve tables whose laws were never trained? (NOT registered, nothing run)

**Why.** X4b's three laws are one structure in different presentations. A library holding one body per law is wasteful if a system can instead hold *one* mechanism (turns add) and *one* relation learned separately (undo a turn: u → −u), and compose them. This is the smallest test of composing relations. One-layer transformer, **not HRLR**; mechanism, relation and the list of places to apply it are supplied by us.

**Composition.** Freeze a sum body. On the source side only, learn R with R(enc(u)) ≈ enc(−u), then freeze it. Keep ONE symbol table E for the target. Apply R at no slot (x+y), the second input (x−y), the first (y−x) or the answer (−(x+y)). The other four sign patterns equal these by a global flip.

**What is forced and what is open.** If body and R are exact on the encoder's circle, suitable symbols exist; that is algebra. Open: R is learned only on the circle, while a target's symbols start at random points of a 128-dimensional space. Does fitting reach symbols where both parts work?

**Arms, equal tries:** composed R; same body without R; same body with an equally trained *wrong* relation, the half-turn u → u + 1/2 (which algebra says cannot give x−y); X4b's bodies trained directly on each law; untrained body with R.

**Choice and rejection.** The system tries all four compositions briefly and picks by validation. Include tables that are truly not Z48 under any renaming: D24, and Z2×Z24, which may be partly true through its Z24 quotient. Report a symmetry rule beside it; it names the laws free of charge, so choosing is not the hard part.

**First, a pilot on seeds that will not be reused:** does R generalise off the circle at all? Stop if composed fits on x−y do not beat the same body without R.

**Costs to report:** training of body and R, all tries, against one body per law.
