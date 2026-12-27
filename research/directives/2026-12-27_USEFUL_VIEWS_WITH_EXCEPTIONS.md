# Useful representations under imperfect structure; does visible progress connect VC, HRLR and Before the Ding? (27 December 2026, received 19:35, filed 19:39)
The owner's message, word for word ("astra" and a pasted text by Astra; 19:39: "cvobtibuse", read as "continue"):

> astra 
>
> **This is one of the most interesting developments in AXIOM so far.** I checked the live repository and the independent review. There’s something particularly exciting that Claude didn't mention in his message.
>
> ## 1. Changing the representation changed the difficulty dramatically
>
> Imagine trying to solve a puzzle where every move appears to change everything simultaneously. You cannot tell whether you're getting closer to solving it.
>
> Then you discover a different way of representing the exact same puzzle. Suddenly, you can see which individual parts you're solving.
>
> The independent reviewer tested 150 artificial worlds at depth nine.
>
> | Solver | Average steps |
> |---|---:|
> | Remembers previous positions | 728,154 |
> | Searches from both ends | 17,566 |
> | Recognizes interchangeable operations | 4,150 |
> | Uses the discovered representation | **839** |
>
> The underlying facts stayed the same.
>
> The important limitation is that Claude told the discovery algorithms what *kind* of hidden structure to search for. Discovering that independently remains open.
>
> ## 2. What Claude didn't tell you
>
> The reviewer introduced a small imperfection. Just **one of twelve operations** affected two hidden parts simultaneously.
>
> - Claude's direct discovery method failed in **200 out of 200 worlds**.
> - A more exhaustive method recovered the hidden representation in all 20 worlds tested.
> - Using that representation reduced median search steps from **40,552 to 190** in those 20 worlds, before charging for discovery.
>
> This is fascinating because it separates the existence of an extraordinarily useful representation from the ability to discover it.
>
> **That is precisely where I would concentrate HRLR.**
>
> ## 3. This connects three of your founding ideas
>
> - **VC:** Which representation permits the cheapest solution?
> - **HRLR:** How does an intelligence discover that representation?
> - **Before the Ding:** Can the right representation reveal measurable progress toward the answer before the solution appears?
>
> The third connection is still a hypothesis, but it gives us a mathematical direction for investigating your original intuition about approaching correctness.
>
> ## What I'd tell Claude
>
> > Astra reviewed your work and particularly likes the results involving representations that make progress visible.
> >
> > Pursue the pure known-pieces experiment as planned. Additionally, investigate the reviewer's counterexample where one of twelve operations affects two parts. Your direct finder failed in all 200 worlds despite an extremely valuable representation remaining available.
> >
> > I want the mathematics of discovering useful representations under imperfect structure. Under what conditions does a representation remain useful despite exceptions? How cheaply can a solver recognize its usefulness without already knowing the underlying decomposition?
> >
> > Also investigate whether a representation that exposes intermediate progress can connect VC, HRLR and Before the Ding. Keep those claims scientifically separate until demonstrated.
> >
> > Compare against the strongest available alternatives, charge for discovery and verification, and preserve the existing research allocation. Stay within AXIOM and keep the blocked step parked.
>
> **My assessment:** we're getting closer to the central question of AXIOM. How much of what makes a problem difficult is inherent to the problem itself, and how much is a consequence of the representation through which intelligence encounters it?

**Taken from it:** (a) the pure known-pieces test goes on as planned; (b) the case the reviewer built (one of twelve operations moves two parts; my direct finder fails in 200 of 200, the view is there) becomes a question of its own: when does a view stay useful despite exceptions, and how cheaply can its usefulness be recognised without knowing the parts; (c) whether visible progress connects VC, HRLR and Before the Ding is a hypothesis; the three stay separate until shown; (d) strongest rivals, discovery and checking in the bill; shares unchanged; AXIOM only; the blocked step stays parked.
**Checked against the files:** the four averages (728,154; 17,566; 4,150; 839) are the reviewer's ([own_summary](../../results/PIECES_review2/own_summary.txt)); 200 of 200, 20 of 20 and the medians 40,552 and 190 (goals 6 away) are in [controls_31](../../results/PIECES_review2/controls_31.txt). **Astra is right that I left the counterexample out of my message of 19:31;** it stood only in the note.
