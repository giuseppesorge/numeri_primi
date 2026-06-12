# Bozza email — replica indipendente ZST

**A:** Katia Consani — cconsan1@jhu.edu
**Cc:** Alain Connes — alain@connes.org; Henri Moscovici — moscovici.1@osu.edu
(indirizzi estratti dalla prima pagina di arXiv:2511.22755 e confermati dai
siti istituzionali)
**Oggetto:** Independent numerical replication of "Zeta Spectral Triples"
(arXiv:2511.22755)

---

Dear Professor Consani,

I am writing to share an independent numerical replication of the
construction in "Zeta Spectral Triples" (arXiv:2511.22755), which you
recently posted with Professors Connes and Moscovici. The replication
confirms your Table 6 — the first Riemann zero is reproduced to 54 correct
digits at λ² = 14 — and it also includes one measurement I did not find
reported in the preprint, which may interest you as an independent data
point: the minimal eigenvalues of the truncated Weil quadratic form,
ε₁ = 8.16e-52 at λ² = 13 and ε₁ = 6.01e-57 at λ² = 14.

All materials — replication note, code, raw error tables and figures — are
permanently archived and publicly available:

- DOI: 10.5281/zenodo.20629360 (https://doi.org/10.5281/zenodo.20629360)
- Code repository:
  https://github.com/giuseppesorge/zeta-spectral-triples-replication

By way of introduction: I am an electronic engineer working as a senior
manager in the IT industry, and a passionate amateur student of mathematics
and physics. I have been studying the spectral approaches to the Riemann
Hypothesis, and your preprint struck me as the natural candidate for an
independent numerical check, which to my knowledge had not yet been done.

I reimplemented the truncated Weil quadratic form on the even subspace of
L²([λ⁻¹, λ], d*u) from scratch (own basis and closed forms; the archimedean
term reduced via partial fractions to one-dimensional integrals, with tails
handled analytically through polygamma derivatives), at 80 working digits,
N = 120, λ² ∈ {12, 13, 14} — using nothing from your paper beyond these
parameters. The main findings:

- the first Riemann zero is reproduced to 54 correct digits (λ²=14),
  saturating my numerical floor, fully consistent with your Table 6;
- the λ-scaling of the errors and their growth with the zero index match
  your reported pattern across all three values of λ;
- the ε₁ values quoted above come with truncated Weil positivity confirmed
  numerically down to that scale, and ε₁ decreasing with λ as the
  convergence picture suggests;
- one methodological remark: at 35 working digits the bottom four
  eigenvalues are numerically degenerate and the resulting mixture inflates
  the errors at zeros #45–50 by roughly two orders of magnitude — anyone
  replicating at standard precision will encounter this.

The repository contains:

- `replication_note.md` — a short replication note with the method, the
  full result tables and the conclusions (the natural starting point);
- `src/replica_zst_80.py` — the main script (Python/mpmath, 80 working
  digits, ~42 minutes on a laptop);
- `src/replica_zst_hp.py` and `src/replica_zeta_spectral_triples.py` —
  the earlier 35-digit and float64 versions, kept for the methodological
  remark above;
- `results/` — the raw error tables for all 50 zeros (JSON) and the
  summary figures, including error vs zero index at both precisions with
  your Table 6 values overlaid.

To reproduce the results (Python ≥ 3.10, then `pip install mpmath numpy
scipy matplotlib`), I would suggest this order:

1. `python src/replica_zeta_spectral_triples.py` — the float64 prototype
   (~1 minute): the first six zeros emerge immediately at 1e-3/1e-4
   accuracy, together with the per-prime decomposition figure;
2. `python src/replica_zst_80.py` — the full 80-digit run (~42 minutes):
   prints the error tables for λ² = 13 and 14 against your Table 6, the
   five minimal eigenvalues of the truncated form, and writes
   `replica_zst_80.json`;
3. (optional) `python src/replica_zst_hp.py` — the 35-digit run for all
   three values of λ², which exhibits the bottom-cluster degeneracy
   mentioned above.

I should mention, in the interest of transparency, that the implementation
was carried out with the assistance of AI tooling, under my direction and
with independent validation of the numerics (the explicit-formula identity
was verified against a direct sum over the first 200 zeros before being
used).

I would be very glad to have your feedback: whether these numbers are
consistent with your own, whether the ε₁ values match what you observe, and
any corrections or suggestions you may have on the note — including anything
you think a replication of this kind should report and currently does not.

I am also considering writing this up as a short replication note for arXiv
(math.NT, possibly cross-listed to math.SP), after incorporating any
feedback. Since this would be my first arXiv submission, I would need an
endorsement: if — after looking at the materials — you consider the work
sound and suitable, I would be most grateful if you (or one of your
co-authors) would be willing to endorse it; I would then send the
endorsement code that arXiv generates. I fully understand, of course, if
you prefer not to.

Thank you for a truly beautiful construction — watching the low zeros
emerge from a handful of primes is an experience I will not forget.

With admiration and best regards,

Giuseppe Sorge
Electronic engineer; Senior IT Manager
giuseppe.sorge90@gmail.com

**Allegato:** nessuno necessario — tutto è linkato via DOI e GitHub nel
corpo della mail (più pulito e professionale; lo zip resta disponibile in
locale se mai servisse).
