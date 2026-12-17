import sys; p='research/reviews/REVIEW_X5.md'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('The rejection claim holds only for the two false laws tested, and it is not evidence that false tables are refused: the registered procedure accepted a false table that differs from x+y in 8 of 2,304 cells, with two of four bodies.','The rejection result holds for the two distant false laws tested and does not extend to near misses: in an exploratory test the registered procedure accepted a false table differing from x+y in 8 of 2,304 cells, with two of four bodies, although two of those cells were among the given entries and an exact check refuses the table from them.')
r('**Refuted as a general meaning of acceptance** ("So acceptance meant the mapping was right") once false tables include near misses','**Not established as a general meaning of acceptance** ("So acceptance meant the mapping was right"): one accepted near-miss answer puts two symbols on the same position')
r('"Rejects false tables" in general: **refuted** by example|','Not established for near misses: one was accepted (exploratory, chosen to find the edge)|')
r('|Z2×Z24 ceiling near .5; "shares a true half"|**Refuted**|','|Z2×Z24 ceiling near .5 (report), caps at 50% (protocol)|**Refuted**; "shares a true half" is vague rather than wrong|')
r('* **The bar itself passes','''* **The falsehood was visible in the given entries.** With 2 swaps, 2 of the 8 altered cells are among the entries used for fitting and none is in validation. Elimination on the same 921 entries finds that no candidate law fits, for every altered table above. The acceptance rule looks only at validation, so it never sees those contradictions. Requiring the accepted answer to agree with *all* given entries would refuse this table; I did not test what that would cost on true tables.
* **What was accepted.** Body 5504's accepted answer is the exact renaming of the *unaltered* x+y: right about the nearby law, wrong about this table. Body 5501's has one symbol out of place, sharing a position with another.
* **The bar itself passes''')
r('One try went from .27 free to .909, so polishing can do more than "sharpen a found answer" (X5.md:49).','On my clean x−y tables no try below .5 free was rescued, which agrees with X5.md:49; on a false table one went from .27 to .909, still rejected.')
r('and that one 0.35% away was accepted in review.','that one 0.35% away was accepted in review, and that the rule ignores contradictions among the fitted entries.')
r('groups.py, gate.py,','groups.py, gate.py, seen.py, fix.py (edits to this file),'); r('gate.out, plan_first','gate.out, seen.out, plan_first'); r('is a copy of near2.jsonl','is a copy of near2.jsonl; tsa.LAV8/ is empty')
r('replace "ceiling near .5" and "a true half" with','replace "ceiling near .5" with'); r('Line 48 and row :13:','Line 48 (row :13 to match):')
open(p,'w').write(s)
