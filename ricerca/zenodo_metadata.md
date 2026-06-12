# Metadati Zenodo — da incollare nel form

**Title:**
Independent numerical replication of "Zeta Spectral Triples" (Connes-Consani-Moscovici, arXiv:2511.22755)

**Authors:** Sorge, Giuseppe

**Description (campo Description, accetta HTML/testo):**

Independent numerical replication of the construction in "Zeta Spectral
Triples" by A. Connes, C. Consani and H. Moscovici (arXiv:2511.22755,
November 2025): the truncated Weil quadratic form on the even subspace of
L2([1/lambda, lambda], d*u) (cosine basis, N = 120) is reimplemented from
scratch in Python/mpmath at 80 working digits, its minimal eigenvector is
extracted, and the real zeros of its Fourier transform are compared with
the nontrivial zeros of the Riemann zeta function, for lambda^2 = 12, 13, 14.

Key results: the first Riemann zero is reproduced to 54 correct digits
(lambda^2 = 14) from a 121x121 matrix built using only the primes up to 14,
the digamma function and the pole term; the lambda-scaling law and the
error growth with zero index reported in Table 6 of the paper are
confirmed; the minimal eigenvalues of the truncated Weil form are measured
(eps_1 = 8.16e-52 for lambda^2 = 13, eps_1 = 6.01e-57 for lambda^2 = 14),
confirming truncated Weil positivity at that scale. The implementation
shares no code or data with the original paper beyond the three public
parameters. Includes a methodological caveat on eigenvalue degeneracy at
standard (35-digit) precision.

The implementation was carried out with the assistance of AI tooling, under
the author's direction, with independent validation of the numerics.

**Resource type:** Software
**License:** MIT License
**Keywords:** Riemann hypothesis; Riemann zeta function; Weil positivity;
spectral triples; noncommutative geometry; numerical replication;
Hilbert-Polya
**Related identifiers:** arXiv:2511.22755 (is supplemented by / cites)
**Version:** 1.0.0
**Publication date:** 2026-06-10
