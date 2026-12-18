# F024 blind predictions (2026-12-18), written after computing only M and N (`results/F024/blind_MN.jsonl`), before any adaptive search

The new couplings on the bridge graph G2 (K = 2) were chosen after F024's main run:
- **CROSS:** a1 ≤ b1 and a2 ≤ b2;
- **NEAR:** |a1 − b1| ≤ g/4;
- **PAIR:** a1 = b2;
- **CAP:** each route's total ≤ g.

|coupling|g|M|N|saddle?|prediction|p|
|---|---|---|---|---|---|---|
|CROSS|4, 8|0|0|trivial|no gain (forced: M = N)|— (not a prediction)|
|NEAR|4, 8|1, 2|1, 2|yes|no gain (forced)|— (not a prediction)|
|PAIR|4|2|4|no|**gain** (A < N)|.80|
|PAIR|8|5|8|no|**gain**|.80|
|CAP|4|2|4|no|**gain**|.80|
|CAP|8|5|8|no|**gain**|.80|
|PAIR and CAP|4, 8|–|–|–|A = M in all four|.40|

The basis for .80: a missing saddle went with a gain in 2/2 shortest-path cells, 18/18 F010 cells and 1,686/2,370
Boolean cells (71%).
