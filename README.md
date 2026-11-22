# numeri_primi

An amateur-but-serious study of the distribution of prime numbers and the
Riemann Hypothesis (RH). The approach is deliberately honest: formalization in
Lean 4 + Mathlib, reproducible numerical experiments, and the study of the real
research front. No claim of a "solution": the goal is to understand, formalize
and verify, clearly isolating what remains open.

## Structure

- **`numeriprimi/`** — Lean 4 + Mathlib project (toolchain in `lean-toolchain`,
  build with `lake build`). Main modules:
  - `Basic.lean` — Euclid from scratch, Bertrand, Dirichlet, ζ≠0 on Re≥1, RH statement.
  - `RH.lean` — verified reduction: RH ⟺ no nontrivial zero with Re>1/2.
    The only essential `sorry` is `nessuno_zero_a_destra`, i.e. the open problem.
  - `Stringhe.lean` — ζ(−1) = −1/12.
  - `Contributi.lean` — primes of the form 4k+3.
  - `Lagarias.lean` — Lagarias criterion (the `sorry` here is the known 2002
    theorem, not yet formalized — a different species from the `sorry` in RH.lean).
- **`esperimenti/`** — Python 3.12. The explicit formula and how primes emerge
  from the zeros (`formula_esplicita*.py`), the Sacks spiral and ζ trajectories
  (`traiettorie.py`), −1/12→D=26 (`stringhe_zeta.py`), the Freund–Witten adelic
  model (`stringhe_adeliche.py`), zeros as a quasicrystal
  (`fibonacci_quasicristallo.py`), the Weil functional (`positivita_weil.py`),
  the theta function / functional equation (`theta_equazione_funzionale.py`,
  `equazione_funzionale_montaggio.py`), and the independent replication of
  *Zeta Spectral Triples* (`replica_zst*.py`).
  A side experiment, `pi_linguaggio.py`, reads π in base 27 as text (0 = space,
  1–26 = a–z), searches words in it, and shows why "π contains every book" is
  both unproven (normality) and useless (the address is as long as the text).
- **`lean_scratch/`** — working Lean files for contributions to the
  [PrimeNumberTheoremAnd](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd)
  project (e.g. `scratch_1286.lean` for issue #1286, the L-series of the
  Liouville function).
- **`ricerca/`** — reports and notes: status of the RH fronts (Connes–Consani)
  and the spectral front, study roadmap, and the notes of the published
  replication.

## Already-published replication (separate repo)

The independent replication of *Zeta Spectral Triples* (arXiv:2511.22755) is
published separately, with a Zenodo DOI, in the repository
[`zeta-spectral-triples-replication`](https://github.com/giuseppesorge/zeta-spectral-triples-replication).
Here we keep its scripts and notes as study material; the citable version stays
there.

## Three sanity tests for every idea

1. Where does the value 1/2 come from?
2. Where does the Euler product enter?
3. Is it defined without already knowing the primes?
