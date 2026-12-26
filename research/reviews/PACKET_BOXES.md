# Packet for the reviewer: BOXES and STUDY1 (exploratory, 26 December 2026; rewritten 23:36, the first version is in git)
**Claims.**
1. A plain language model (Claude Haiku) opens unknown machines with 24 tests far more often when one of four notes on its shelf, from another invented trade, describes a machine of the same build: 8 of 10 against 1 of 10; same machines, only that note exchanged.
2. Where the two needed halves stand in two different notes, it opens 0 of 8. Told in one sentence that machines mix two trades: **7 of 8**. The same sentence without any notes: 0 of 8. So both the pieces and the form are needed, and neither alone does anything here. (An earlier reading, "combining is beyond the model", is withdrawn.)
3. In 36 of 37 failed tries on whole machines the tests they had made already singled out the true combination among 20: they lacked the view, not the data.
4. It gave no wrong number in any try, false machines and hint included.
5. A small layer (`layer.py`) that has the form built in, takes each note as a runnable structure (written by the same model) and keeps what foretells its tests, opens 8 of 8 of the same two-note machines, 93% of fresh ones, and refuses 99% of false ones. **Not claimed:** an ability the plain model lacks once it knows the form.
6. STUDY1: from fully open machines, without notes, the model found the true structure for 2 of 5 builds; a third accepted find was a memory of one machine. The rule for "first complete loop" was **not** met. With the two true finds the layer opened 40 of 40 machines of a pair never shown.
**Not claimed:** novelty, HRLR as a whole, anything beyond this made-up world.

|step|file|replay (from the repository root)|
|---|---|---|
|rules, forecasts, results|research/preregistrations/BOXES.md, STUDY1.md; `git log --format='%h %ad %s' -- FILE` shows what was fixed when|read|
|machines, notes|experiments/boxes/worlds.py, notes.py, server.py, redo.py|read|
|can they be told apart?|results/BOXES/reference.txt|`cd experiments/boxes; python3 -B reference.py 20`|
|scoring|results/BOXES/key_clean.json, answers_clean.json, solver1_clean.txt; before the repeats: key.json, solver1_answers.json, solver1.txt; repeats.json|`python3 -B score.py KEY ANSWERS`|
|controls|results/BOXES/hint.json, form.json, gull.json and .txt|`python3 -B score_extra.py ../../results/BOXES/key.json TRIES ANSWERS` (TRIES and ANSWERS are the two parts of each .json)|
|claim 3|experiments/boxes/was_it_there.py|`python3 -B was_it_there.py ../../results/BOXES/key.json ../../results/BOXES/hint.json ../../results/BOXES/hint.json`|
|layer|layer.py, v0.py; results/BOXES/structures_from_notes.json, v0_fresh.txt|`python3 -B v0.py ../../results/BOXES/structures_from_notes.json 20 ../../results/BOXES/key_clean.json`|
|STUDY1|results/STUDY1/finds.json, key.json, read.txt|`python3 -B study_read.py ../../results/STUDY1/finds.json ../../results/STUDY1/key.json 20`|
|what the solvers did|transcripts in ~/.claude/projects/-Users-overlord-Projects-AXIOM/0b9622ef-1a9f-4607-92b2-49b72da7e435/subagents/workflows/: wf_aad38e42-cd3 (50), wf_e3a6ac78-73b (15 repeats), wf_79a20db4-1cf (hint), wf_e9a9dbe7-151 (form, false machines), wf_2871a87d-ed3 (STUDY1)|`python3 audit.py DIR...`|

**Where I would attack:** 1. Does the shelf give the answer away by something other than the build (length, position, home strokes, a word in both texts)? 2. With/without: how uncertain with 10 machines from 5 builds? 3. The hint sentence: does it say more than the form (for instance "look only at these notes", or simply "try harder": did the hinted tries use more tests and commands)? 4. The repeats: was the rule applied evenly, does it favour a claim? 5. Claim 3: is "singled out among 20" fair, or does my list of 20 smuggle the answer in? 6. Did any solver see source, key, another try or outside help? 7. "No wrong number": care, or is UNKNOWN the easy way out? 8. STUDY1: was the pair mirror + jump helped by an accident of the layer or the world?
