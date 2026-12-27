# Every piece is known, the link is not: when does finding the link pay? (27 December 2026, 18:54)
**Status:** derived by the primary session, checked by counting ([program](../../../experiments/pieces/pieces.py), outputs in [results/PIECES](../../../results/PIECES/)). **NOT REVIEWED.**
**Question** ([the owner and Astra, 18:50](../../directives/2026-12-27_KNOWN_PIECES_UNKNOWN_LINK.md)): can a relationship between facts a solver already knows cut the work dramatically, and when does finding it cost less than it saves? Nearest tried: [BOXES](../../preregistrations/BOXES.md) (all pieces in view, not joined: 0 of 8; told that pieces can be joined: 7 of 8), [CLUES_TOGETHER](CLUES_TOGETHER.md) (clues that bring *information*), [SKIP_REASONS](SKIP_REASONS.md) (ceiling m + 1 for choosing among known ways). Different now: the relation brings **no information at all**, only less work.

## 1. Two capabilities, and a test that tells them apart
- **Missing knowledge:** what the solver knows leaves more than one answer open. No amount of thinking settles it. A connection helps by bringing *information*.
- **Unseen link:** what it knows settles the answer already. The link follows from known facts, so it carries zero information. It can only save *work*.
- **Test:** give the pieces without the link, the link without the pieces, both, neither. Pieces alone enough: knowledge was missing. Only both enough: the link was missing too. BOXES is such a table: neither 0, pieces 0, link 0, both 7 of 8. *(The sentence there also told something about that world, which forms occur in it. So it is not the pure case.)*

## 2. For one question, a link never saves the *best* solver more than it costs to find
**Theorem 1.** Let r follow from what is known, D the least work to find and prove it, W the least work for the question, W_r the same with r given. Then **W <= D + W_r**. *Proof:* find r, then use it; that is one way to solve the question.
So if being told a link saves an enormous amount on a single question, one of two things is true: *the link is just as hard to find*, or *the solver's own way was not the best one*. Finding links is not something beside good solving, it is a part of it. It pays (i) against the way a solver actually has, (ii) over many questions, D once against the saving each time, (iii) if something outside points at the link cheaply. **(iii) is the place of HRLR.**

## 3. How large can the saving be? Two kinds of link
World: b known operations; one step = looking up what one operation does at one place; the goal lies d operations away.
**(a) Links that only say "these two ways end at the same place"** (for example: A then B is the same as B then A). Against a solver that tries all orders they are worth an exponential factor, but only in number: of ten operations, one exchangeable pair leaves 93% of the work at d = 8, 15 of the 45 pairs 27%, all 45 one part in 4,000 ([table](../../../results/PIECES/growth.txt); formula of Cartier and Foata, against counting 300 of 300).
**But a solver that merely remembers where it has been gets nearly all of that without knowing any link.**
**Theorem 2.** *The goal is one of the g places at distance exactly d, by lot, and is recognised only on arrival. G = number of places nearer than d. Then a solver with memory needs at most b·G steps, and no solver, whatever links it knows, needs fewer than (g + 1)/2 on average.* So all links together are worth at most a factor 2bG/(g + 1), and **at most 2b as long as the world still grows (g at least G)**.
*Proof.* With memory each nearer place is left once by each operation. Whoever does not know which of the g places is the goal sees at most one new one in a step; by lot the goal is on average the (g + 1)/2-th. *Checked:* 9,602 questions in 1,200 worlds of four sorts, a solver told *all* links against memory: no violation; in growing worlds memory paid at most b times as much. *(Where few places are left at distance d, up to 370 times: there the links nearly give the goal away.)*
**(b) Links that cut the question into parts.** If the operations fall into groups that do not touch each other **and the goal can be seen part by part**, the parts can be solved one after the other: a sum instead of a product.
|parts x operations, depth|trying all orders|memory|finding out who touches what + solving by parts|
|---|---|---|---|
|2 x 3, 2|24|19|18 + 4|
|2 x 3, 8|1,200,000|31,399|18 + 143|
|3 x 4, 9|3,000,000,000|2,849,820|**36 + 135**|
|6 x 3, 24|7·10^29|not run|54 + 445|

**So: yes, dramatically, but only by links that make partial success visible.** Links that merely remove repetition are worth little to anyone with a memory.

## 4. When is it worth looking?
**Theorem 3.** *A possible link holds with chance p. Finding out and trying it costs c, whether it holds or not; a false one shows itself in the trying; the way without it costs M. Looking pays exactly if* **p > c/M.** *Proof:* c + (1 - p)·M < M.
In (b) c grows like the *sum* of the parts and M like their *product*. So the chance that suffices falls exponentially with depth: 0.175 at depth 3, 0.006 at depth 6, 0.0015 at depth 9 (three parts; counted, the rule c/M gives 0.173, 0.006, 0.0015).
- **Easy questions: do not look, just try. Deep questions: look long, even for unlikely links.** About M/c candidates may be tried before giving up. This is a reason for what X1, X1c and E001 found with shallow or cheaply checked questions, not a proof that it was the cause.
- **What a finder is worth.** With L possible sorts of link, trying them all costs up to c·L. A finder that puts the right one at place k saves at most c·(L - k), *however large M is*. **The link can be worth a fortune while the finder is worth only the price of trying the list.** A finder decides only if c·k < M < c·L: too many links to try, few enough with the finder.
- **The link need not be exactly true.** If an operation also moves a second part at 30% of the places, solving by parts still works in 72 to 88% (each step is seen on arrival, bad ones are left out); at 60% in 5 to 33%, at 80% hardly ever. With the search as a fallback the total stays below plain memory up to about 60% ([table](../../../results/PIECES/look.txt)).

## 5. What it means
- **HRLR, second capability.** Its job is not to say *what* but *that these belong together, and where the question can be cut*. The useful thing to carry over from another field is the **sort of cut**, not the fact. A test must therefore have all pieces known, a deep question, visible parts, and more possible sorts of link than can be tried.
- **VC.** One question, one set of facts: the best way changes from "try with memory" to "look for a cut first" at p = c/M. Which way is best depends on the build (are there parts) *and* on what the solver can see (are the parts visible in the goal). With the same operations and bare names the cut is worth at most 2b.
- **Limits.** Clean parts, one sort of link, goals by lot, facts read in one direction only (reading them backwards from the goal roughly halves the depth for both; Theorem 2 is not proved for that). c the same whether the link holds or not. Nothing here was tried on a language model.
- **Known elsewhere** (from memory, not looked up): Theorem 1 is immediate; counting words with exchangeable letters is Cartier and Foata; independent subgoals and stored combinations are Korf's; that lemmas shorten proofs without bound is known from proof theory; Theorem 3 is the usual rule for opening a box at a price. **Not looked up, novelty unconfirmed:** the bound 2b in Theorem 2 and the use made of them together.
