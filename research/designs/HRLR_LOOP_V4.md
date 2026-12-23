# HRLR loop, version 4: the live loop (DRAFT, 23 December 2026, 02:25 GMT)
> **What the counts decided (02:45 GMT; [OWN4](../../experiments/loop3/OWN4.md) to [OWN7](../../experiments/loop3/OWN7.md), under independent review).**
> OWN4 with equal shares: own memory no better than none, so by the table below the loop was not to be built as drafted. OWN7, registered and confirmed on numbers: with *a quarter* of the places own links beat no memory, counts and re-dealt links, and more experience helps on the same later problems. But the latest proofs do as well as all proofs.
> **So: build it, with these changes, and without the words "progressively cheaper".**
> 1. Links get a quarter of the places, or the share the learner works out from its own proofs (OWN6). Equal shares are dropped.
> 2. Arms: none; links ¼; own share; latest only; links re-dealt; links from all provable theorems (positive control); **practice**: the same total work, but a part of it spent on harder tries at problems already met and missed, because proofs beyond easy reach were worth most (OWN5). All work charged.
> 3. **The question that is left, and the heart of HRLR:** is there any kind of memory for which *more* beats *latest*? If neither the live loop nor the practice arm shows that, this world gives "recent work helps nearby work" and nothing more.
> 4. Seven arms on 2,000 problems, bundles 16 to 128: about 15 hours of computing, 8 on two lanes of the Mac, no money. **Not started: needs the independent review of OWN7, a review of this design, and the owner's yes.**
*Written while OWN4's engine runs, before any of its outcomes was seen, so that what follows from each outcome is fixed. Not reviewed, nothing built, not registered.*

## Why a fourth version
Version 1 and 2 supplied the relation they claimed to test. Version 3 was stopped by its counts. The counts left one question open: **does a learner's own stock of proofs, used as counts and links, make the *same* later problems cheaper the more it holds?** [OWN4](../../experiments/loop3/OWN4.md) answers it as a *replay*, without running the engine on real bundles. Version 4 does it live.

## One round
|step|what happens|charged|
|---|---|---|
|1 meet|the next theorem of the library, in library order, name hidden|–|
|2 look|find earlier theorems that share rare symbols; read the facts their proofs used|every entry read|
|3 decide|give each order (resemblance S, own counts C, own links L) its share of the places|the running score's upkeep|
|4 try|bundles of 16, 32, 64, 128 different facts in turn, three finishers each, until closed or the budget ends|engine work of every try, failed ones too|
|5 verify|the kernel; reject proofs that use the theorem itself or later facts|yes|
|6 remember|the facts the proof *used*, linked to this theorem|every entry written|
|7 correct|the shares move with the last 30 outcomes|–|
|8 reuse|the next round starts with the larger stock|–|

**Main number:** engine work per problem until closed (a failure costs the full budget), plus reading and writing. Not "closed at 64 places", which hides the price of trying.

## Arms, equal budget
none (S only) · counts · links · links with re-dealt proofs · links from *all* provable theorems (positive control: helped in every count so far) · links, shares fixed (does the running score earn its place?) · **frozen after 1/3** · **frozen after 2/3** · **latest only**.
"Progressively cheaper" is read on the **last third** only, on the same problems: all against frozen, all against latest.

## Recognising help or harm before paying (owner, 23 December)
Known: signals recognise a *damaged* memory but not whether links *help* on a given problem (X18); reacting to outcomes saves tries. New here, because trying is now charged step by step: **the small bundle is the probe.** Sixteen facts cost little; whether to buy 64 or 128, and from which order, is decided after seeing how the engine fails on 16. Arm: shares and stopping chosen from the outcome of the small try, against the same steps without that choice.

## What each outcome of OWN4 decides
|OWN4|then|
|---|---|
|links pay (1 yes in both fields) and more experience helps (2 yes)|build version 4 as above|
|links pay in one field or none, more experience helps|build it with counts as the memory; links stay as one arm, not as the core claim|
|more experience does not help on the same problems in either field|**do not build.** This world cannot show the main claim with this kind of memory|
|3 says "nearness cannot be excluded"|build, but "progressively cheaper" may not be claimed; the honest name is "recent work helps nearby work"|

## Gates before the full run
1. **Cost.** One bundle of 64 with three finishers takes about 1.4 s here (gate R, 240 problems). Nine arms on 2,000 problems with up to four bundles: of the order of 10 to 20 hours on two lanes of the Mac, no money. **Needs the owner's yes.**
2. **Replay against live**, 200 number problems: does the live engine keep the order of the arms? If links − counts changes its sign, stop.
3. **Untouched problems.** Every field of this library has been looked at by now. The final claim needs a library nobody here has opened. None is on this Mac; a download needs the owner's yes.
4. Independent review of this design before anything is built.

## What even a full success would not show
Human statements in human order, one engine, facts supplied as true. It would show that *own* proofs make later proofs cheaper in one library: a known kind of effect. New would be the split into counts, links, amount and nearness at equal cost. It would not show transfer between fields; matching and reduction both failed at that here.
