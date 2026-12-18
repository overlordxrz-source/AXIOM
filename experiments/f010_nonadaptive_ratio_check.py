"""Closed-form checks for F010 Corollary 2.8 (n <= 40, all 2 <= K < n): A/N equals the displayed formula,
B/N = (3-2x)/(4-3x), and A/N > 9/13. This is the committed form of the inline check whose output line
"closed-form ratio checks (n<=40): 2223; failures: 0" was appended to results/F010_nonadaptive/check.stdout
on 2026-12-18 without the script being committed (flagged by REVIEW_F010_COR28)."""
from fractions import Fraction as Fr
U = lambda m: Fr(2**m - 1, 2 * (3 * 2**m - 2))
bad = c = 0
for n in range(3, 41):
    for K in range(2, n):
        M = 2**K; x = Fr(1, 2**(n - K)); e = 8 if K % 2 == 0 else 16
        F = 3 * (1 - x) / (26 * M - e - (20 * M - e) * x); N = Fr(1, 2**K) * U(n - K); B = (1 - x) / (2**(K + 1) * (4 - 3 * x))
        c += 3
        bad += (F / N != 6 * M * (3 - 2 * x) / (26 * M - e - (20 * M - e) * x)) + (B / N != (3 - 2 * x) / (4 - 3 * x)) + (not F / N > Fr(9, 13))
print(f"closed-form ratio checks (n<=40): {c}; failures: {bad}")
