# What can a better way of discovering save at most? (ceiling for the owner's capability 4)
*23 December 2026, night. Elementary; known in substance (section 6). Not reviewed yet. Checks: [code](../../../experiments/ladder/ceiling.py), [output](../../../results/LADDER/ceiling.txt). Builds on [COST_OF_EXPERIENCE](COST_OF_EXPERIENCE.md), which already asked on 20 December "does discovery itself improve?" and named the test: a change of world.*

**In short.** Wipe everything a system knows, keep only its improved way of discovering (length ℓ bits), and send it into a new field.
1. Over the *whole* field, however long, it saves at most ℓ bits of surprise against a good fresh learner.
2. In *computing* it can save up to a factor 2^ℓ. That is enormous, and it is the only place where a large gain can come from.
3. Such a mechanism is found cheaply only by **stairs**: small steps, each rewarded on its own. Three steps of 10 bits cost 1,536 tries, one step of 30 bits 537 million.
4. In a made-up world the gain is whatever the builder put in. **Such a world can test a learner, but it cannot speak for the founding idea.** The open question about nature is whether its problems come with stairs.

## 1. Setting
A *way of discovering* M is a program that, given what has been solved in this field so far, gives every candidate for the next solution a probability M(S_k | S_1 … S_{k−1}). It is written in a language that the fresh learner has too; ℓ(M) is its length in bits (no program is the beginning of another). All that is carried into the new field is M. *Surprise* of a solution: log₂ 1/M(S_k | …). Trying candidates in order of probability finds it within 2^surprise tries ([Result 1](COST_OF_EXPERIENCE.md)).

## 2. Ceiling in evidence
**For every n and every sequence S_1 … S_n:** surprise(fresh) − surprise(with M) ≤ ℓ(M), summed over the whole field.
*Proof.* The fresh learner mixes all ways of discovering M′ with weights 2^(−ℓ(M′)); these add up to at most 1. So it gives the sequence at least the probability 2^(−ℓ(M)) · M(S_1 … S_n). Take logarithms. ∎
*Check:* 4,000 random families, exceeded 0 times; the bound is reached (1.000 of it). Control, a fresh learner that does not have M in its language: exceeded 3,408 times.
**Limits.** This is about surprise, not tries: for tries in total see the example in section 4. It is relative to the shared language. And the fresh learner's mixing is *not* charged here; that is section 3.

## 3. Ceiling in computing
**If a solution can be checked, a fresh learner finds it in at most 2^ℓ(M) times the time M needs** (plus the cost of switching): run every M′ with the share 2^(−ℓ(M′)) of the time. (Levin's search.) So with the same language nothing is ever strictly unavailable, only too dear. "Previously unavailable" has to mean *beyond the budget before, within it afterwards*. This is the project's old distinction: representable, reachable, learned.
At 50 bits the factor is 10^15. Then no fresh start catches up in practice, and experience can decide everything.

## 4. When it pays, everything charged
Example, exact: a solution is 8 places filled from 10 signs that are new in every field; the way of discovering is *which* places are equal (966 ways, 9.9 bits).
|problems per field|first field aside: fresh / carried over|whole bill of 20 fields, with / without carrying over|
|---|---|---|
|1|965 times|.05|
|10|97 times|.06|
|100|11 times|.14|
|1,000|2.0 times|.53|
|10,000|1.10 times|.92|

Surprise saved: 9.9 bits in every row, as section 2 says. **So capability 4 pays with many short fields, not with few long ones.** In a long field a fresh learner finds the way of discovering again. And with a kept part of fixed length the saving per field is bounded for ever: *progressively* cheaper discovery needs a kept part that keeps growing.

## 5. Stairs
Finding a mechanism of 30 bits: at once 5.4·10^8 tries; in three steps 1,536; with the middle step missing 524,800; in three steps with a choice that grows by one bit each time 3,584. Each step must be rewarded *by itself* on some problem that comes in time. This is the exact form in which "knowledge that builds on knowledge" can beat any single search, and also where it breaks: one missing rung.

## 6. Known work
- Section 2 is the standard bound for mixtures; section 3 is Levin's search. For transfer between tasks: [Mahmud and Ray 2007](https://papers.nips.cc/paper_files/paper/2007/hash/b83aac23b9528732c23cc7352950e880-Abstract.html) (search summary only). A system built on it: Schmidhuber's OOPS, 2004 (raw notes, not rechecked).
- Stairs in neural networks: [Abbe and others 2021](https://arxiv.org/abs/2108.10573) (search summary only).
- **Capability 4 is claimed in print.** [Hyperagents](https://arxiv.org/abs/2603.19461), section 5.2, read in the source: agents that improved themselves on paper review and robotics were moved to maths grading. Carrying over only the improving part gives a gain of .620 [.550, .660], only the task part .100 [0, .560], neither 0 [0, .130]; 5 runs each. By their own account (appendix F) compute was *not* matched: earlier runs of about 84 million tokens (appendix D.2) are not charged, and the fresh arm did not get that budget.
- **And disputed.** [Surina and others, December 2026](https://arxiv.org/abs/2612.06167), sections 4.3 and 4.4, read in the source: with initial and evolved agents editing the *same* targets, the evolved ones are not consistently better, though mostly shorter in tokens. One added sentence in the starting prompt (where the old results are stored) narrows a related Hyperagents gap substantially; one more closes it. *My reading:* there the carried-over advantage was worth about one sentence, as the ceiling allows. They did not repeat the test in a new field.
- Not found in what I read: a charged comparison with stored contents wiped, the length of the kept part measured, and equal total budget for the fresh start. **Novelty is not established.**

## 7. What a fair test needs
**Strongest surviving hypothesis:** where problems come with stairs, a system that keeps its improved way of discovering reaches kinds of description that an equal total budget without it does not reach.
**Strongest competing explanation:** the gain is one short hint that a fresh start could be given or would find itself, or stored contents in disguise.
|part|purpose|
|---|---|
|unit = one whole life of the learner, not one problem|problems of one life share everything|
|fresh start with the *same total* budget, earlier fields included|the main rival|
|contents wiped, way of discovering kept; its length in bits measured|if the saving exceeds that length, the fresh rival is weaker than it should be, or contents were smuggled in|
|fresh start given the best short hint|excludes the one-sentence explanation|
|kept part of equal length from unrelated fields|excludes "any head start helps"|
|same problems, one rung removed; same problems, shuffled order|is it really the stairs?|
|learner that is told the builder's family|upper limit|

**A made-up world is only the positive control.** The part that can refute the founding idea is a count in *natural* collections, without any learner: put their kinds of description in order; how long is each one, given the earlier ones, and how long without them? **Stop rule (fixed now):** if for more than half of the kinds the largest single step is over 40 bits (about 10^12 tries), or if a shuffled collection has stairs that are as good, then no learner of our size can climb there and none is built.
Which collection, and in which language lengths are measured, is open. The language can be chosen so that stairs appear; it has to be fixed before looking.
