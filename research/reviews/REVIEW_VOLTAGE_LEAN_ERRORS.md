# Review of the Lean part on wrong replies (formal/HRLR/voltage/SpecErrors.lean)

31 December 2026, fresh reviewer, read-only. **Verdict: PASS for the mathematics.** The five statements say what they should, are not empty, are true and are proved as fixed. **The checker has one hole** (section 3; not used in the
present files), and a few README sentences should change (section 4). The main gap against the note: its distance formula follows from Lean only up to pairs of values, not exactly.

## 1. Blind reading (written before the note, the README and the proofs were opened)

- `misses P l r`: r gives one received reply for each PLACE of the list. Counted are the places whose reply is not the reply of P. Two copies of one question are two places, may be answered differently and count separately. (a,b) and
  (b,a) are two questions. r beyond the list is ignored.
- `Repairs t l`: no received replies lie within t wrong places of two different walks. This is "only one walk is possible", not a method that finds it, and not "an error is noticed". Lost replies are not a separate case.
- `Settles t l`: the same, but the two walks need only agree on "is there a network?".
- `crossing i A l`: places (again with copies) that avoid i and have exactly one end in A. Whether i is in A does not matter.
- `Strong t l`: for every label i and every split of the other labels into two non-empty parts, at least 2t+1 places cross.
- `Proper`: no question (a,a). Needed: such a question has no right reply, so it would be a miss for every walk.
- `Simple`: no question twice, not turned round either.
- `RepairIsCut`, `SettleIsCut`: over every ordered field, for n >= 3 and a proper list, Repairs (Settles) holds exactly if Strong holds.
- `PriceAtLeast`: a proper Strong list has at least n(t+1) places. A statement about graphs only; walks enter through RepairIsCut.
- `PriceReached`: for n >= 2t+3 some list without repetition, of length exactly n(t+1), is Strong. It says "there is one", not which.
- `TooSmall`: a Strong list without repetition forces n >= 2t+3.

Emptiness: for n <= 2 Repairs would hold for every list (no walk for n = 1, one walk for n = 2), so 3 <= n is needed and is there. For n >= 3 there are many walks. t = 0 is the error-free case: every cut crossed once, that is the panel
stays connected without any one label. By hand: PriceAtLeast is true with copies. If m copies join v and i, then deg(v) - m >= 2t+1 for each i, and some m is >= 1, so deg(v) >= 2t+2. Equality forces every m <= 1, so with fewer than
2t+3 labels the price n(t+1) is never reached, even with copies (n = 3 needs 3(2t+1)). SpecErrors does not say this: for n < 2t+3 with copies it gives a lower bound that is not sharp. Not said at all: solvers that choose questions as
they go, a repair procedure, noticing errors without repairing them, lost replies.

## 2. Against the note, section "Wrong whole replies"

- Covered: tolerance of t wrong replies, for the walk (RepairIsCut) and the verdict (SettleIsCut), both directions; the price n(t+1) for n >= 2t+3 (PriceAtLeast, PriceReached); failure below that for simple panels (TooSmall).
- Changed form: **D(G) = smallest cut.** Lean gives only "D >= 2t+1 exactly if every cut >= 2t+1", for each t. That does not separate D = 1 from 2, 3 from 4, ... The exact formula is true: from the existing lemmas (keep, split,
  impostor, determines) I proved in $TEMP, for every d, "two different walks always differ in at least d replies exactly if every cut is crossed at least d times". The same for a yes against a no system I did not state separately.
- Changed form: the panel is a list, copies allowed. The lower bound is really stronger than the note's (more panels) and true. But for n < 2t+3 it is not sharp. Proved in Lean for n = 3: at least 3(2t+1) questions; for t = 1 the
  triangle asked three times (9) is Strong, while n(t+1) = 6.
- Not covered: the repair procedure (discard up to t replies, solve, check). The note itself claims nothing about noticing errors beyond t.
- Not a contradiction, but new: with copies some panel works for every n >= 3 (by hand: the circle asked 2t+1 times); the note's "fails" is for simple panels.

## 3. Attack

- check.py: exit 0, output identical to lean_errors.log. The hash of SpecErrors.lean equals the file at commit c05dd4ab. No sorry, axiom, instance, macro, notation or kernel option of its own in the files. Read as raw constants, the
  types of the five theorems are exactly the five fixed statements. leanchecker accepted an export of Errors with everything below it.
- **HOLE.** Audit.lean reads the names after importing Errors.lean, so a notation there can change them. In a copy I proved only `too_small : True or TooSmall` and ended Errors.lean with `notation "TooSmall" => (True ∨
  AxiomVoltage.TooSmall)`. check.py said all True, refused all eleven wrong versions, exit 0. The same trick on price_at_least was caught, but only because a wrong version is aimed at it. Repair (tried for too_small, it is then
  refused): write `example : _root_.AxiomVoltage.TooSmall := _root_.AxiomVoltage.too_small`, for all; better, compare the types as raw constants.
- The four new wrong versions are all really false (each refuted in Lean by me). Why check.py refuses them: "one crossing fewer" and "a dearer lower price": the counting itself fails, a real reason. "one label fewer": the circle lemmas
  ask for 2t+3 labels and get 2t+2, so the proof term does not fit; that no other panel helps is TooSmall, not this refusal. "no label taken away": only because helper lemmas (cross_yes, cross_no) no longer fit the changed definition.
  The real reason is the path 0-1-2 with t = 0: it crosses every cut, but does not fix the walk. No wrong version is aimed at TooSmall, SettleIsCut, `misses` or `Proper`.
- Own tests (T1 to T3.lean in C:/Users/ovrlrd/AppData/Local/Temp/voltrev), all accepted by Lean: circle for n = 5, t = 1 has 10 questions and is Strong; with any one question removed it is not. On it two explicit walks (the even walk;
  the same with row 0 = 0, 2/5, 1/5, 1/5, 1/5) and one table of replies with 1 miss for the first and 2 for the second: with 2 wrong replies the two are confused, with 1 the walk is fixed. `Proper` is needed: for the list [(0,0)]
  Repairs holds emptily and Strong fails.

## 4. README sentences that should change

1. "It ... lets Lean compare each theorem with its statement" and "Mended.": true of the present files, but the check can still be fooled (section 3).
2. "tries eleven wrong versions" stands next to a link to lean_after_review.log, which shows seven; link lean_errors.log. "Proved false is only 'one question more'": the four new ones are now refuted too, if the refutations are taken
   over from this review.
3. PriceAtLeast: add "for n < 2t+3 more are needed" (proved in Lean by me for n = 3; in general by hand, section 1).
4. "counts labels directly instead of deleting vertices from edge cuts in two steps": misleading. The Lean proof also deletes one end of each crossing question and finds two gaps of t+1 labels; it only does this in one count together
   with i.
5. "Not in Lean": add the exact distance formula, noticing errors without repairing them, and lost replies. "random errors": at most t wrong replies are covered however they arise; what is missing is any statement about chances.
6. RepairIsCut and SettleIsCut: say "n >= 3, every question names two different labels"; the circle in PriceReached is in the proof, not in the statement.
