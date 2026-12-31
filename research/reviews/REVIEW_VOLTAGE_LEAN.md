# Review of formal/HRLR/voltage (Lean)

**Verdict: PASS for the Lean proofs. The six statements are proved exactly as fixed, are not empty, and cover the error-free core of the note. The README needs small wording repairs, and check.py has one real hole (it does not make Lean compare the types); the present files do not use that hole.**

## 1. Blind reading of Spec.lean (written before opening the note, README, proofs or checker)
Definitions:
- Chain: a square table of numbers >= 0, each row adds to 1, diagonal zero, and from every state every other can be reached by positive steps. So walks that may stay put are outside. n = 1 has no Chain, n = 0 has an empty one, n = 2 has exactly one (the swap).
- Answer P a b h: h is 1 at a, 0 at b, and at each other state equals the average of h after one step. It never mentions probability, hitting or time. If a = b no h fits.
- SameReplies: for each pair a != b in the panel the same h solve the equations for P and for Q. A panel entry (a,a) is ignored.
- Network: symmetric conductances >= 0, no loops, connected.
- Represented P: ONE connected network c such that every reply of P balances the currents of c at each state other than a and b. The word "voltage of c" does not occur; it is the same thing because such a voltage is unique.
- Solver: a finite-depth decision tree; each next question may depend in any way (even uncomputable) on all exact replies so far; ends in yes/no. No coin tosses, no wrong replies, no endless runs. Questions (a,a) are impossible; repeats are allowed and counted.
- Run P S l v: S on P asks the list l and says v. Defined through any h that solves the equations.
- Good G: take away any one label; the rest is joined by panel pairs, direction ignored. Entries (a,a) do nothing.
Statements:
- OneReply: every question a != b on a Chain has exactly one solution h. This gives sense to the rest.
- PanelDetermines: for n >= 3, a panel tells apart all Chains exactly if Good. The panel is fixed in advance.
- PanelDecides: for n >= 3, agreeing replies force the same Represented verdict exactly if Good. It says the replies fix the verdict, not how to compute it.
- NetworkIsBalance: for n >= 3, Represented P exactly if some positive d has d i P i j = d j P j i.
- CycleEnough: for n >= 3 the panel (a, a+1 mod n) is Good. Pure graph fact; "enough" comes only with PanelDetermines.
- NeedsN: for each K and n >= 3 there is ONE Chain P, the same for all solvers, such that every solver that is right on all Chains asks at least n questions on P. It does not say this for every walk, nor say which walk; it counts repeats, not distinct pairs; it does not say that a right solver exists (without one it would be empty).
Suspicions: nothing false or empty seen. n >= 3 looks unneeded in PanelDetermines, PanelDecides, NetworkIsBalance, CycleEnough (small n true for dull reasons), needed in NeedsN. K : Type leaves out larger universes only; the reals fit.

## 2. Lean against the note (VOLTAGE.md)
Covered: one solution per question (step 1); panel determines P exactly if every G-i is connected; the same condition for the yes/no question (step 4); network exactly if balance (step 3); a cycle is good; n is the deterministic worst case with adaptive choice (NeedsN with n_enough, step 5).
Covered in a changed form:
- Replies are solutions of equations, not hitting probabilities. The link (step 1, "hits the boundary almost surely") stays written.
- Represented asks for current balance; the note asks that voltages match. Same for n >= 3: I proved it in Lean (`voltages`).
- Panel: any relation instead of a simple graph. (a,a) is ignored on both sides; direction does not matter (proved: `same_turn`).
- NeedsN counts list length, the note counts distinct pairs. The stronger distinct count also holds (proved: `needs_distinct`, repeats and reversed repeats do not help).
- NeedsN puts the walk before the solver, which is the stronger order; the proof uses the even walk, as in the note. Adaptive choice is truly covered: the rest of the tree is any function of the whole reply. Every solver finishes on every Chain (proved: `finishes`), so "right on every run" is a real demand.
- n_enough is a strategy using classical choice, not the note's recovery procedure. It is not in Spec.lean.
- Any ordered field, separately for each K; solvers over Rat need only be right on rational walks. Fine for Rat and the reals.
Not covered: minimum panels are only cycles and their number (n-1)!/2; the dimension formula sum(k_i-1) and all rank claims; network unique up to scale; the recovery procedure; all of "Wrong whole replies" (D(G), 2t+1, n(t+1)); the opinion transfer and the programs.

## 3. Checker and tests
- check.py: exit 0, all as in the log. Spec hash equals the file at commit e150335f. No sorry, own axiom, macro, notation, instance or kernel option in either file. Lean accepted `example : NeedsN := needs_n` and the other five. The bundled leanchecker replayed an export of Proof and accepted it.
- HOLE: "each theorem has the fixed statement as its type" is only a text search. In a copy I put the line `theorem needs_n : NeedsN := by` in a comment and proved `needs_n : True ∨ NeedsN`; check.py still said True and exited 0. Repair: compile a third file with `example : NeedsN := needs_n` for all six, and one for n_enough written out in full.
- The axiom test looks only at line endings and the number 7, not at names. n_enough's statement is not checked at all.
- "Refused" means that these proofs break, not that the wrong statement is false. "One question more" is truly false (proved from n_enough). For the other five I see by hand that at least one statement becomes false.
- My tests over Rat (`$TEMP/voltrev/T1.lean`, `T2.lean`, no sorry): the ring 0→1→2→0 is a Chain and not Represented; the walk with conductances 1, 2, 3 is a Chain and Represented; sample replies are right.
- `ring_two`: two replies already show that the 3-ring has no network. So "at least n" holds on a worst walk, not on every walk.

## 4. The claim that the hard direction differs
Accurate in the main, and the argument is right. Lean needs no signs and no rank count. Three points are missing:
- It does use one thing about the relation: row o of 1-P is a combination of the other rows (the stationary entry at o is not zero). That is weaker than positivity. That there is only "one" relation is neither proved nor used.
- Only replies to pairs that avoid i carry z = 0 along, because h - P h is nonzero at both ends (`ends_ne`, also in the note).
- The last weight z i vanishes because neither walk stays put.
The skeleton is shared with the note (h - P h lives on the two ends; walk along G-i). What changes is spreading a zero instead of counting rank. A second difference is unmentioned: that a reply exists is proved by algebra, not by the hitting probability.

## 5. README sentences to change
1. NeedsN row: "for each n >= 3 there is a walk on which every always-right solver asks at least n questions, however it chooses; other walks may need fewer."
2. CycleEnough row: "the circle of n questions is a good panel, so by PanelDetermines n questions suffice."
3. Before the table: "Walks have n >= 3 states (OneReply: any n), never stay put, and every state can reach every other."
4. "Not in Lean": add the count of cycles, the dimension formula, uniqueness of the network up to scale, the recovery procedure and the opinion transfer.
5. check.py sentence: "it checks the hash of the statements, searches the text for the six theorem headers, rebuilds, lists the axioms and tries six wrong versions; in each the given proofs break." (Or repair the hole first.)
6. Proof paragraph, from "Lean writes": "Lean writes row i of P minus row i of Q as a combination z of the rows of 1-P. One chosen row o is a combination of the others, so z can be made 0 at o. Each reply to a pair avoiding i carries this zero from one end to the other, so z vanishes everywhere but at i, and there too since no walk stays put. Used is only that row o depends on the others, not that the stationary row is positive, and no rank is counted."
