# D005 independent replay

**Established as stated** for the frozen finite gate only. Park scaling. Prior art is the pending result 4f28af6 against 4bcc1aa and 0cb2c60. Prediction of exact non-time agreement (90%) hit. Review restrictions precluded a prediction commit.

All three packet commands ran with bytecode disabled and one OpenBLAS thread. Exit 0 each, zero stderr lines, no observed overruns under the 60 s and 512 MiB watchdog. Verbatim stdout saved under scratch/review_d005 in pytest, experiments.d005 and scripts.d005_summary respectively. Key lines follow.

- PASS Toy
```
..                                                                       [100%]
2 passed in 0.02s
```
- PASS Run. Comparing decoded rows after deleting only the four time arrays per row gave
```
96 identical excluding times
```
- PASS Score
```
max bytes 841
P1-P6 32 32 0 27 96 16
```

Independent check.py on replay data, no repository imports, zero errors. For each clean row and comparator X, tested whether 256 times the gate difference X minus M exceeds setup M minus X. Counts in planted then unforced order were
```
0 Counter({'vs B': 32, 'vs H': 16, 'vs C': 0, 'strict': 0})
1 Counter({'vs B': 27, 'vs H': 16, 'vs C': 0, 'strict': 0})
```
C alone blocks every strict win. P3 requires eight planted wins even though P4 clears sixteen.

## Attacks and weak premises

1. PASS for finite inputs. compile_tree gets the blind operation and tree only. Neither assignments nor group labels enter the learner. Tables are reused, seeds deterministic and queries restricted to chains. No population inference.
2. PASS nested substitution. All 49 ordered atom values are checked per rule by letter expansion. Equal subtrees agree on every assignment, so substituting their values preserves equality even when dependent. Unary dummy duplication is covered by the diagonal.
3. PASS sharing and cache. All arms use the same structural dictionary and emit children first. B has 11 + 2×48 = 107 gates on every row, checked separately. Opaque cache roots restrict rematching as registered. C pays (16 two-gate terms + 4 shared one-gate terms) × 49 = 980 on every row.
4. PASS logical cost only. Parsing, copying the base vector and searching for table equality are outside the charged operation evaluations. Packed size assumes known boundaries and excludes Python overhead. For 11400 planted, C has 49 gates and four tables, giving 294 + 196 + 2 = 492 bytes. No RAM or CPU advantage follows.
5. PASS controls. Subtraction cancels x*(x*y) to y, the distinct chain retains two gates, repeated children share one gate. Every trial requires rejection of the first output incremented modulo seven. This tests the comparator. The recursive reference separately checks actual executions on sampled inputs. All 16 random gate counts survive. Python semantics and the D004 generator remain assumed.
