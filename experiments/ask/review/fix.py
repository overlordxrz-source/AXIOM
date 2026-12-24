p='/Users/overlord/Projects/AXIOM/research/reviews/REVIEW_WHAT_TO_ASK.md'
s=open(p).read()
a=s.index('- **(C) credits the wrong thing.**'); b=s.index('- **The rivals are weak in four places.**')
s=s[:a]+'''- **(C) credits the wrong thing.** "Which word follows which" is a table of pair counts about *objects*: rival 4, ability 1 or 2, not a builder of questions. Plain syntax can pass it: made-up languages sharing nothing but the grammar of patterns save 0 to 1% with 3 languages, 5 to 6% with 10, **12% with 40** (three seeds each) [dev.py, infile.py]. Growth beyond 40 is my extrapolation.
- **The design's count on the three development files alone** (each file coded from the other two, two ways of splitting) [dev.py]: (A) 10%; (B) median 95 to 98 bits; (C) 5 to 9%. As a miniature it would be dropped by (B) and by (C). The real files save more than my syntax control of the same size, so there may be something beyond syntax. Two files of experience say little about 675.
'''+s[b:]
a=s.index('## 4. A better count')
s=s[:a]+'''## 4. A better count
**Step 1, a made world with known answers (tests the measuring stick; precise enough to register).** *KEYS:* a domain has two visible names u1, u2 (0 to 30, never repeated in a life). Its key is (a1·u1 + b1, a2·u2 + b2) modulo 31; a (not 0) and b are secret and the same in all domains. An object is 12 random bits. A question is (key, position): "yes" if the key is right and that bit is 1. A proposal is 12 bits, right or wrong. One object per domain, 12 domains, 300 lives. Each arm asks the key it holds likeliest; a "no" halves that key's weight [keys2.py, keys3.py; keys.py had a fault and is discarded]. Mean questions per object in domains 3 to 12, in brackets the sum over all 12, practice included:
|version|fresh|stored + one-word edit|word counts|"never the same word again"|relation|told the key|
|---|---|---|---|---|---|---|
|same key everywhere|1,485 (17,841)|16 (1,580)|15 (1,585)|6,420 (72,118)|14 (3,133)|12.5 (150)|
|**key by the secret rule**|1,479 (17,800)|2,168 (24,969)|1,888 (22,045)|949 (12,403)|**14 (3,145)**|12.5 (150)|
|keys re-dealt|1,417 (17,063)|1,628 (19,330)|1,538 (18,332)|2,413 (27,268)|1,416 (17,055)|12.5 (150)|

- *Floors (proved: before the first success all answers are "no", so the order is fixed):* 961.5 questions if all 961 keys are equally likely; 609 on average over domains 3 to 12 for an arm that knows only that words never repeat. So the gap from counts to the best asker far exceeds 40%.
- *What it separates:* "select", "relation" and "nothing to learn". **Not ability 3:** the relation arm was *given* the class "straight line modulo 31", so it is rival 4 with the right class, and next to it no room is left (14 against 12.5). Rival 4 with a free key per name equals *fresh*. Ability 3 would mean forming that class unaided. Calculation was not charged.

**Step 2, the Vim world counted in questions: a sketch, not run, not ready to register.** *Objects:* patterns without the features above, one spelling per operator, turned into smallest automata; same automaton = same object; fix first how word and line edges are read (with them 57 to 85% of the texts are affected). *Units:* groups of files, 30 held out. *Candidates:* **one pool for all arms**, all arms' draws plus the truth, so that arms differ only in their chances; a truth the arm did not draw unaided counts as a failure at a fixed cap. *Questions:* shortest strings separating two candidates, most even split under the arm's chances. *Arms:* syntax only; same file so far; counts; editor with any number of changes; variable-length context model (rival 4); a stand-in for the best asker, fitted on the held-out group *without the target*. *Bill:* questions, wrong proposals, automaton steps. *Rule, one-sided:* stop if the gap to the stand-in is under 40% for counts or under a margin fixed beforehand for rival 4 (lower 95% limit, by groups). A large gap is only permission to go on, because the stand-in is no proved bound.

## Not checked
The figures 676 and 20,600; anything about the whole folder; the literature, including the cited papers; whether step 2 is feasible; the exact best asker in KEYS (only bounded); whether a natural world like KEYS exists.
'''
open(p,'w').write(s)
