Pilot 1 hung: decoy m=6 cannot be built at k=4 (mask loop needs 6 distinct bits of 4). Stopped by pkill after 60 rows. Fix: cells() uses m<=k-2; Box asserts decoy_m<=k.
