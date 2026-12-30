# Review of MISSING1 (31 December 2026, independent reviewer)
Programs and logs: `results/MISSING1/review/`. The registered program reran identically. My own judge draws no starts.

**Verdict: OPEN stands and the figures are right. The general claim falls: this is "text home, binary other" again, seen twice in the same files.**

## What falls
1. **It is the old contrast.** Of 90 flagged pairs in pairs and bits, 75 are text home, binary other (text: under 2% of bytes over 127 in whole files). All 75 beat ten; of the other 15, five do, four of them with .mfl (UTF-16 text) as the other type, in bits.
   - The rule "home text, other binary" separates as well or better: difference +.60 and +.79, the flag +.57 and +.69.
   - One trait, "a byte over 127", also beats the whole list: +.61 and +.76.
   - Without the traits about high bits and zeros, four flagged pairs remain in each of the two worlds: gains .00 and -.64.
   - Within text, flagged minus not: pairs +.01, bits +.21 (all .mfl).
2. **Pairs and bits are one material.** Both take the place from the same file hash: 98% of the bits objects lie inside a pairs object of the same type. Counted as one beside phrases: flagged +.05 [-.11, +.20], difference +.44 [+.26, +.59]. Still OPEN.
3. **p < .001 does not test missing traits.** Profiles dealt out only within text and within binary still give +.53 of +.57 and +.65 of +.69. The small rest is significant (p about .001) but rests on .ctb and .mfl. In made-up two-family worlds where no function reads a listed trait, p was under .05 in 12 of 12 sets (8 of 12 in a second setting); the verdict was never HELD.
4. **Phrases, the only usable world without binary types, does not support the prediction:** flagged -.15 (yours -.12). Its difference, +.24, is +.04 once home and other-type means are removed.
5. **The rival was weak.** Against "the other uses more different symbols" the flag leads by +.12 [-.01, +.26], not +.28.
6. **Few facts.** In bits, 55 to 74% of what others refute for text homes needs a byte over 127. Thousands of pairs of chains amount to 12 to 30 patterns per text home.

## What holds
- Flags come from the reference half only; chances, redraws and the rule are correct. Mine (yours): flagged +.12 (+.15), difference +.50 (+.50), flag minus rival +.28 (+.28).
- The pooled difference survives every setting: threshold .02 to .5, "seen in at most 10%", 1 to 20 home checks, 2 to 20 starting objects, equal home weights, near-duplicates dropped (+.31 to +.54). "Beats ten" depends on them.
- Without functions written close to a trait: flagged +.08, difference +.46. Shared authorship is not the main cause.
- Zeros may add a little: in pairs, .ctb gains only from binary types with zeros. Bits does not repeat this.
- Registration was followed. Power is adequate for two families (HELD in 11 of 12); no registered made-up world had family as a rival explanation.

## Changes to READING.md
- Strike "**Held:** a missing trait tells apart ... finding the idea." Write: "Flags separate, but no better than 'home is text, other is binary'. Beyond that contrast nothing is secured for missing traits."
- After "(second question: yes)" add: "against the registered rival only; the text/binary rule does as well or better."
- "Three usable worlds together": add "but pairs and bits are the same places in the same files: two materials."
- "p < .001": add "dealt out across text and binary, so no test of traits beyond that."
- ".msg lacks 'all letters'" is wrong: the flag came from "in order"; "all letters" flagged nothing.
- "That may be the old fact again and not a general rule": write "That is mostly the old fact again; a general rule is not shown."
- Add the forecasts: OPEN had .30; flags better than the rival .35, came true.

## Next step
Let this line rest. Reopen only with many unrelated gaps inside one family, and the family rule and home and other-type means registered as rivals.
