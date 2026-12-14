# Hypothesis dependency graph (AXIOM-001)

Arrows read "is needed to test" or "would be evidence for". A dashed arrow is a *motivation*, not a logical
dependency. No arrow runs from one hypothesis's verdict to another's: the ledgers are independent.

```mermaid
graph TD
  subgraph Foundations
    D1[Problem tuple & kinds<br/>RESEARCH_CHARTER §2]
    D2[Route r = φ,S,ψ<br/>validity, commuting square]
    D3[Cost model C_total<br/>amortised vs per-instance]
    D4[Distribution D<br/>NFL: claims are D-relative]
  end
  subgraph Infrastructure
    U[AXIOM Universe<br/>generators, renderers, oracles, verifiers]
    BL[BlindInstance + leakage tests]
    E1[E001 harness calibration<br/>positive / negative / invalid-map controls]
  end
  subgraph H1
    H1S[H1-S strong: false/ill-posed]
    H1R1[H1-R1 beneficial routes exist: textbook]
    H1R2[H1-R2 blind selection pays for itself]
  end
  subgraph H2
    H2S[H2-S strong incl. biology: untestable here]
    H2R[H2-R transfer-utility topology adaptation]
    H2M[H2-M targeted vs random ablation]
  end
  subgraph H3
    H3S[H3-S strong: untestable here]
    H3R[H3-R factorised relational workspace]
    H3M[H3-M causal interventions on workspace]
  end
  UE[U-E unifying empirical bet]

  D1 --> D2 --> D3
  D4 --> D3
  D1 --> U
  D2 --> U
  U --> BL --> E1
  D3 --> E1
  E1 --> H1R1
  E1 --> H1R2
  U --> H2R
  U --> H3R
  H2R --> H2M
  H3R --> H3M
  H1R2 --> UE
  H2R --> UE
  H3R --> UE
  H1S -.motivates.-> H1R2
  H2S -.motivates.-> H2R
  H3S -.motivates.-> H3R
  H2R -.becomes Module 7 of.-> H3R
```

## Critical path

1. Universe + verifiers + leakage tests (done in AXIOM-002 v0, two families).
2. E001: harness calibration. Must reproduce known answers (a known-beneficial route wins asymptotically, a
   known-harmful route loses, an invalid route is caught). If the harness cannot reproduce textbook facts, nothing
   built on it counts.
3. H1-R2 needs the **blind** arm (E002+): no new theory, only measurement. Cheapest next decisive test.
4. H2-R and H3-R both need trained neural baselines (AXIOM-003) before any of their own mechanisms.
5. U-E is last and needs all three.

## Shared risk

H1-R2, H2-R and H3-R all depend on the same universe. A flaw in the universe (leaked structure, surface cues that
reveal the family) would inflate all three at once. Leakage tests are therefore on the critical path for every
hypothesis.
