# When does every question have a cheapest route, and finitely many of them?
*25 December 2026. Elementary; the lemma about sums is old (B. H. Neumann, 1949, from memory, not looked up). Not claimed to be new. Status: proof written here, review pending.*

**Why this note.** In a message to the owner I wrote: "N is at least 1 when a valid route exists and every step has a minimum price." **That sentence is wrong.** Astra's example: one-step routes R₁, R₂, R₃ … with bills 1 + 1/n. Every step costs more than 1, each route is beaten by the next, there is no cheapest. The longer text in [HYPOTHESES](../../../HYPOTHESES.md) had the missing condition (finitely many different steps, and this very example); the short message dropped it. "Finitely many steps" is enough, but more than is needed. Here is the exact condition.

## Setting
A list of possible **steps**, finite or infinite, each with a fixed **price** of 0 or more. A **route** is a finite list of steps; its **bill** is the sum of its prices. A **question** is given by the routes that count as valid for it; any non-empty set of routes is allowed. **N** = number of valid routes with the least bill, each written-out route counted for itself.
*Endless descent* = prices p₁ > p₂ > p₃ > … that never stop.

## Result
**(1) Every question has a cheapest route exactly when the prices contain no endless descent.**
**(2) Every question has a cheapest route and only finitely many of them (N = 1, 2, 3 …) exactly when, in addition, no step is free and no price is shared by infinitely many steps.**

## Proof
*Needed in both parts.* If the prices hold no endless descent, every endless list of prices contains an endless part that never goes down (take the least value that still occurs further on, then the next, and so on).

**(1), if.** Suppose bills b₁ > b₂ > … of routes without end. Leave out free steps; that changes no bill. The prices above 0 have a least one, c, because there is no endless descent. So each of these routes has at most b₁/c steps. Infinitely many have the same number k of steps. Write each as its k prices in rising order. Pick an endless part in which the first price never goes down, inside it one in which the second never goes down, and so on, k times. Then the bills never go down either. Contradiction. So the bills of a question hold no endless descent, and a non-empty set without endless descent has a least member.
**(1), only if.** Given prices p₁ > p₂ > …, take the question whose valid routes are exactly these single steps. It has no cheapest route.
**(2), if.** By (1) a least bill b exists. Suppose infinitely many different routes have the bill b. No step is free, so each has at most b/c steps; infinitely many have the same number k. As above, take an endless part in which all k prices never go down. The sum stays b, so no price can rise either: all these routes use the same k prices. Each price belongs to finitely many steps, so there are only finitely many such routes. Contradiction.
**(2), only if.** An endless descent: (1). A free step s: the routes s, ss, sss … all cost 0, N is infinite. One price for infinitely many steps: take exactly these single steps, N is infinite. ∎

## What follows
- **A least price above 0 is not enough** (1 + 1/n). It is not even an extra demand: without endless descent the prices above 0 have a least one by themselves.
- **Finitely many different steps are enough, but not needed.** "Write down the number k", priced by its count of digits, is an endless list of steps, and both conditions hold. In general: whole-number prices of at least 1 and finitely many steps at each price, for example programs priced by length or by running steps. **So for digital machines with such a bill the first half of the Vagalinski Conjecture holds for every single question that has a valid route.**
- **It cannot hold for every question if the steps form a continuum.** Prices without endless descent are countable, with finitely many steps each, so the steps are countable. A knob that can be turned to any real number breaks a condition. Single questions can still have a best answer there (for example when the settings form a closed, bounded range and the bill has no downward jumps), but that has to be shown for each.
- **To exist is not to be found.** If validity can be checked in finite time and the steps up to each price can be listed, trying routes in order of their bill finds a cheapest one, at a cost that usually grows exponentially. If validity cannot be checked, none of this gives a way.
- **It is about one question.** For a method that must serve a whole family, "bill" has to be defined first (worst case, mean, method length); without that a best method can fail to exist (Blum).

## What it does not say
Nothing on how low the least bill is, on how many of the N routes are *really* different (that needs a rule for "same idea"), on bills that are not sums, on plans with dice, and nothing on the second half of the conjecture: whether structure shared by unrelated fields decides which routes are best. If a bare right answer counts as a valid route, the cheapest one is usually to say the stored answer, and the statement is empty; charge finding, translating and checking, or ask for a proof.
