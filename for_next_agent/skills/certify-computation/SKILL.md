---
name: certify-computation
description: Make a computation trustworthy enough to cite or build on. Use before running, and before reporting, any computation whose result will be relied on later, for example an exact algebra or Gröbner run, a search that found nothing, a numeric check, a benchmark, a test suite that suddenly passes, or a modular (mod p) result. Covers predictions, positive and negative controls, error counting, what transfers from mod p to characteristic 0, and tool-specific traps.
---

# Certifying a computation

A result is only as good as the evidence that the program computed what you think it computed. Every item below
comes from a real false result that was caught late.

## Before running

1. **Register a prediction.** Write the expected outcome, a probability, and the result that would make you stop.
   Commit it before the run.
2. **Decide what a wrong answer would look like**, and make sure the run could produce it.
3. **Plan both controls** (below) before looking at the real output.

## Controls (both are mandatory for anything cited)

- **Negative control.** Corrupt the input in a small, known way (add 1 to one coefficient, break one hypothesis).
  The check must now FAIL. If it still passes, the check tests nothing.
- **Positive control.** Plant a known solution of the same size and shape. The search must FIND it. "No solution
  found" without this is not a result.
- **Count the errors.** After every run, count interpreter error lines and warnings (for Singular: lines starting
  with `   ?`). A script whose every statement errored leaves its accumulator at 0 and prints "is zero: 1". Report
  the error count next to the verdict, every time.
- **Run out of precision is not termination.** If a loop stops, check whether it stopped because the answer is
  final or because the truncation order was exhausted. Rerun with more precision and see that the answer is stable.

## Order of attack

1. **Specialise first.** Replace free parameters with random numbers (mod a prime if exact). This gives the generic
   answer in seconds and tells you which symbolic computation is worth running.
2. **Then go symbolic only for what the generic answer needs.** Keep parameters as field elements with exact
   division; clearing denominators makes degrees blow up geometrically.
3. **"For all parameters" needs its own argument:**
   - identities must hold identically in the parameters (test the difference for zero, symbolically);
   - non-vanishing: compute the norm or resultant and factor it. Pure monomials in the parameters are harmless; every
     other factor is an exceptional locus that needs a separate run;
   - on an exceptional locus, parametrise it and rerun; keep unknown higher-order data as free symbols and check the
     verdict does not depend on them.
4. **Truncations must be justified.** State why terms beyond the truncation order cannot affect the coefficient you
   read. Truncating one variable too early has produced confident, wrong structure more than once.

## Modular results: what transfers

- **Non-vanishing transfers.** Nonzero mod p implies nonzero in characteristic 0 (for p-integral data).
- **Vanishing and identities do not transfer.** "Zero mod p" proves nothing by itself.
- **The escape hatch:** a characteristic-0 object whose parameters are not p-integral, or reduce to a degenerate
  value, is invisible mod p. Say so in the claim.
- Use a second prime, then lift: reconstruct over ℚ from several primes (CRT plus rational reconstruction), check
  against primes not used, and finish with an exact certificate in characteristic 0.

## Independence

- Recompute at least one key number by a different method or tool (plain Python against the CAS, a second
  algorithm, hand calculation on a small case).
- When two scripts feed one argument, check their **normalisations agree** (same ideal, same sign and scale
  conventions). A factor of 2 between two "identical" systems is common.
- After refactoring a generator, regenerate the old inputs and confirm they are byte-identical.

## Tool traps seen in practice

- **sympy:** `sympify("E")` is Euler's number and `I` is the imaginary unit; pass `locals=`. Sequential `subs` can
  substitute into its own output; use `simultaneous=True`. It cannot factor multivariate polynomials mod p.
- **Singular:** integer literals overflow silently (`(10729)^11`); write `number(10729)^11`. `jet()` truncates by
  total degree unless given a weight vector. `imap` sends missing variables to 0. A bare `{ ... }` block is invalid;
  use `if (1) { ... }`. `res` and `sres` are reserved names.
- **Any CAS:** an unsimplified radical or a symbol read as a constant will make structure "appear". Inspect one
  intermediate value by hand before trusting a pattern.

## Reporting

State: the claim, its scope (exact / mod which primes / numeric / conditional on what), the controls and their
outcomes, the error count, the command to replay it, and the log path. If a step was skipped, say so.
