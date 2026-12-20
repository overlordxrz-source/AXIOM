# X14: what differed from the registration
*Written as it happened, before any score.*
1. **Modal check** passed at 03:35 EST, 2026-12-20: final averages identical to the Mac's (0.7764, 0.1175, 0.2547), 62 minutes projected.
2. **Trainings** launched 03:35:12 EST. Modal interrupted at least one machine within the first two minutes; it starts such a training again from the beginning. Final count below.
3. **Trainings finished** 05:24:46 EST: 60 of 60, 6,589 s after launch, below both stops (145 minutes; $4.70). Modal interrupted machines 11 times (log lines; 10 distinct seconds); each such training restarted from its first step, so no network comes from a partial run. My cost estimate $3.91; Modal's meter rose from $24.63 to $28.30 (it can lag), within the free $30. No seed had to be rerun on the Mac. Every training record says 16,000 steps and no environment setting.
4. **Before evaluation**: all 22 registered hashes match; the 60 local networks equal the copies on the cloud volume; their hashes are in `NETWORKS.sha256`, committed before any evaluation. Evaluation runs on the Mac, output to a log that is not read until the raw scores are committed.
