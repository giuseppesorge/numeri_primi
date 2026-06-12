# PrimeNumberTheoremAnd issue #1286: `LSeries_liouville_eq` — SOLVED

**Target (`PrimeNumberTheoremAnd/IwaniecKowalskiCh1.lean:1444`):**
```lean
lemma LSeries_liouville_eq {s : ℂ} (hs : 1 < s.re) :
    LSeries (↗(liouville : ArithmeticFunction ℤ)) s = riemannZeta (2 * s) / riemannZeta s
```
i.e. the Dirichlet series of the Liouville function: ∑ λ(n)/nˢ = ζ(2s)/ζ(s) for Re s > 1.

**Status: proved, kernel-verified, zero `sorry`.** Self-contained working proof in
`lean_scratch/scratch_1286.lean` (Mathlib's `liouville`) and
`lean_scratch/scratch_1286_pnt.lean` (PNT+'s `liouville`, the PR version). All the
mathematics is already in Mathlib: it is an assembly job, not new theory.

## The mathematics (clean)

λ is completely multiplicative with λ(p) = −1 on every prime. Hence the summand
f(n) := λ(n)·n⁻ˢ is completely multiplicative and, for Re s > 1,
$$\sum_n \lambda(n)n^{-s} = \prod_p (1-\lambda(p)p^{-s})^{-1} = \prod_p (1+p^{-s})^{-1}.$$
Key algebraic identity (per prime):
$$(1+p^{-s})^{-1} = \frac{1-p^{-s}}{1-p^{-2s}} = \frac{(1-p^{-2s})^{-1}}{(1-p^{-s})^{-1}}.$$
Taking the product over p and using the Euler product of ζ at s and 2s:
$$\prod_p (1+p^{-s})^{-1} = \frac{\zeta(2s)}{\zeta(s)}.$$
Convergence: Re s > 1 covers ζ(s), and Re 2s > 1 ⟺ Re s > 1/2 covers ζ(2s).

## The Mathlib lemmas used (signatures verified)

1. **General Euler product** (`EulerProduct/Basic.lean`):
   `EulerProduct.eulerProduct_completely_multiplicative_hasProd {f : ℕ →*₀ F}
   (hsum : Summable (‖f ·‖)) : HasProd (fun p : Primes ↦ (1 - f p)⁻¹) (∑' n, f n)`.
2. **Euler product of ζ** (`EulerProduct/DirichletLSeries.lean`):
   `riemannZeta_eulerProduct_hasProd (hs : 1 < s.re) :
   HasProd (fun p : Primes ↦ (1 - (p : ℂ) ^ (-s))⁻¹) (riemannZeta s)` (same with `2*s`).
3. **Summability / summand hom of ζ**: `summable_riemannZetaSummand`,
   `riemannZetaSummandHom` (same dir).
4. `riemannZeta_ne_zero_of_one_lt_re`, `ne_zero_of_one_lt_re`,
   `natCast_mul_natCast_cpow`, `cardFactors_mul/_one/_apply_prime`,
   `HasProd.mul`, `HasProd.unique`.

## Proof structure (the clever part)

Define `liouvilleSummandHom (λ(n)·n⁻ˢ as ℕ →*₀ ℂ)`. Then:
- `HasProd` of the ζ(s) Euler factors and of the Liouville Euler factors;
- `HasProd.mul` multiplies the two products; the factorwise identity
  `(1-p⁻ˢ)⁻¹·(1-λ(p)p⁻ˢ)⁻¹ = (1-p⁻²ˢ)⁻¹` (difference of squares + λ(p)=−1) shows
  the product equals the ζ(2s) Euler product;
- `HasProd.unique` ⇒ ζ(s)·L = ζ(2s); close with ζ(s) ≠ 0.

This **avoids inverting infinite products** — the key trick that keeps it clean.

## PR note (PNT+ context)

PNT+ defines its own `ArithmeticFunction.liouville` (= `toArithmeticFunction
(fun n => (-1)^Ω n)`) and does **not** import Mathlib's `ArithmeticFunction.Liouville`
(importing it would clash). So the PR proof works directly on PNT+'s `liouville`,
deriving the needed base facts (`liouville_apply`, `liouville_apply_mul`,
`liouville_norm_le`) from `toArithmeticFunction` + `cardFactors`. The change adds
two imports (`EulerProduct.DirichletLSeries`, `EulerProduct.Basic`) and a small
`section` with `open EulerProduct Complex`.

## Contribution workflow (PNT+)

1. comment `claim` on issue #1286;
2. fork + branch from `main`, edit `IwaniecKowalskiCh1.lean`;
3. build incrementally: `lake build PrimeNumberTheoremAnd.IwaniecKowalskiCh1`;
4. PR → `propose #PR` on the issue → `awaiting-review`. Discussion on the Zulip
   channel PrimeNumberTheorem+.
