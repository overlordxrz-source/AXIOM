# Own objection to section 2, point 4, written while the design was with the reviewer (24 December 2026)
*Kept separate so that the reviewed text does not change under the reviewer's hands. To be merged with the review.*

**The shares in point 4 assume that every task pays for its own search. A sensible rival does not.** All tasks of a field use one language. If every task is asked at the *same* first places, the list of functions is built once, indexed by the answers at those places, and each task is one look-up. So breadth is paid **once per language**, not once per task.
- *Plain:* C1(n) once, n = length of the longest task to be reached.
- *With a helper:* cost of finding it + C2(n'), n' = longest length after rewriting, once.
- The share q of tasks that use the helper then hardly matters. What matters is whether the helper brings tasks within reach that plain listing cannot reach at the same total budget: 10 words cost 531,451 with one word; the same tasks at 7 words with a helper 27,821.
**Consequences for EXTEND1:** (1) every arm gets the shared list; (2) the main number is *tasks identified at equal total budget*, not combinations per task; (3) the field needs tasks beyond the budget of plain listing, and shorter ones from which a helper can be learned; (4) the dial is the distance between the two, not q.
