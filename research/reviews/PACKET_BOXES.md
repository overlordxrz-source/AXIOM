# Packet for the reviewer: BOXES and STUDY1 (exploratory, 26 December 2026)
**Claims.** (1) A plain language model (Claude Haiku) opens unknown machines with 24 tests far more often when one of four notes on its shelf, from another invented trade, describes a machine of the same build: 8 of 10 against 1 of 10, same machines, only that note exchanged. (2) It gave no wrong number on broken twins and lawless machines. (3) With the two needed halves in two different notes it solved 0 of 8; a small layer that turns each note into a runnable structure (written by the same model), combines ways of looking with ways of moving and keeps what foretells its tests solved 8 of 8 of the same and 93% of fresh ones, and refused 99%. (4) Hint control and STUDY1: see the plan files, sections with results.
**Not claimed:** that the layer invents structures in BOXES (they stand in the notes in disguise), that this is HRLR as a whole, that anything here is new in the literature.

|step|file|replay|
|---|---|---|
|rules, forecasts, course|research/preregistrations/BOXES.md, STUDY1.md (git log shows what was fixed when)|read|
|machines, notes|experiments/boxes/worlds.py, notes.py|read|
|can they be told apart?|results/BOXES/reference.txt|`python3 -B experiments/boxes/reference.py 20`|
|answers and scoring|results/BOXES/key_clean.json, answers_clean.json, solver1_clean.txt; key.json, solver1_answers.json (before the repeats), repeats.json|`python3 -B experiments/boxes/score.py KEY ANSWERS`|
|layer|experiments/boxes/layer.py, v0.py; results/BOXES/structures_from_notes.json, v0_fresh.txt|`python3 -B experiments/boxes/v0.py results/BOXES/structures_from_notes.json 20 results/BOXES/key_clean.json`|
|what the solvers did|transcripts under ~/.claude/projects/-Users-overlord-Projects-AXIOM/0b9622ef-1a9f-4607-92b2-49b72da7e435/subagents/workflows/: wf_aad38e42-cd3 (50 tries), wf_e3a6ac78-73b (15 repeats)|search the commands|

**Where I would attack:** 1. Does the shelf give the answer away by something other than the build (length, position, home strokes, words such as "card" in both texts)? 2. Is the comparison with/without fair, and what is its uncertainty with 10 machines from 5 builds? 3. The layer was built for exactly this form (looking + moving) by the maker of the world: what is left of claim 3 if that is taken into account? 4. The repeats: was the rule applied evenly, and does it favour a claim? 5. Did any solver see the source, the key, another try or outside help? (One try read files under tasks/: its own background output, as far as I can see.) 6. "No wrong number": is it care, or is UNKNOWN just the easy way out?
