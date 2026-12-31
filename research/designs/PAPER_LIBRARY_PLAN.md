# Paper library on the PC: a plan (31 December 2026)
**Decided by the owner, 31 December, 22:16:** the context fix comes first; "if u really need the library if u think itll take too long to rebuild it here ill transfger the files". So step 1 (copy from the Mac) stands; steps 2 and 3 have no yes and wait.
**Status:** plan only. Nothing downloaded or built; every download needs the owner's yes. Outside papers only, not AXIOM's own notes. The owner's words: [sidenote](../directives/2026-12-29_LIBRARY_SIDENOTE.md), [clarification](../directives/2026-12-29_LIBRARY_CLARIFIED.md): many papers, and the best way to see the relationships between them, across distant subjects.

## What exists
AXIOM-Library on the Mac, 10 GB by our notes. The records show passages of arXiv papers (from the Common Pile collection) and LibreTexts textbooks, and searches by keyword, by meaning, for an author's wording and for a bridge between two ideas (`scripts/recall.py papers` calls them). It is not on this PC, so its exact contents were not checked. `papers`, TABLES1, KEEP and RELAY need it.

## Sources and sizes (from search results on 31 December; check again before any download)
|source|what|size|fits (69 GB free)?|
|---|---|---|---|
|Mac library, copied by disk|passages, textbooks, finished indexes|10 GB|yes, no download|
|arXiv metadata snapshot ([mirror](https://huggingface.co/datasets/librarian-bots/arxiv-metadata-snapshot))|titles and abstracts of about 2.2 to 2.5 million papers, listed as CC0|about 2.1 GB, 3.8 GB unpacked|yes|
|small language model for search by meaning|runs on this PC's graphics card|under 1 GB (my estimate)|yes|
|index over all abstracts|made here|about 2 GB (2.5 million x 384 numbers x 2 bytes)|yes|
|Semantic Scholar [citations](https://api.semanticscholar.org/datasets/v1/release/latest)|who cites whom|30 files of 8.5 GB, 255 GB|no|
|OpenAlex [snapshot](https://help.openalex.org/access/snapshot/)|records of all fields|about 745 GB packed|no|
|Common Pile, papers ([paper](https://arxiv.org/abs/2506.05209))|full texts|about 370 GB|no, only a slice|

## Copy or build new?
**Copy first, then add abstracts.** Copying keeps finished work and makes four old programs run again. Its limit is breadth. The abstracts add breadth for about 2 GB. Building everything new would repeat the Mac's work. Unknown: whether the Mac's program runs on Windows; the data should, being SQLite.

## Steps, each can be the last
1. Copy the folder from the Mac by USB disk; test ten known searches.
2. With a yes: abstracts and the search model, about 3 GB. Time 1,000 abstracts before indexing all.
3. Relationships: link papers from *different* fields that are close in meaning but share few words; show each link with both passages, so it can be checked. Citations only for a chosen part, later.

## What it would let AXIOM do
- **Before any claim:** look for published work by idea, on this PC. Today's checks rested on extracts from web searches.
- **HRLR:** real material for links between far fields, instead of made-up worlds.
- **VC, second half:** find real problems from unrelated fields that may share a structure. Needed because "same build" was our own definition in the latest tests.

**Not promised:** closeness in meaning is a lead, not a shared structure. RATE1 found true far pairs rare (about 1 in 3,200) and a finder no better than word meaning there. Step 3 therefore needs a test with known pairs before its links are trusted.
