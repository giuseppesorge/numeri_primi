-- import mirati (non `import Mathlib`): caricamento molto più rapido
import Mathlib.NumberTheory.LSeries.Dirichlet
import Mathlib.NumberTheory.EulerProduct.DirichletLSeries
import Mathlib.NumberTheory.EulerProduct.Basic
import Mathlib.NumberTheory.ArithmeticFunction.Liouville

open ArithmeticFunction EulerProduct Filter Topology Nat
open scoped LSeries.notation

/-- Scratch per PNT+ #1286: ∑ λ(n)/nˢ = ζ(2s)/ζ(s) per Re s > 1.
    Usiamo il `liouville` di Mathlib. -/
example {s : ℂ} (hs : 1 < s.re) :
    LSeries (↗(liouville)) s = riemannZeta (2 * s) / riemannZeta s := by
  -- ── Mattoni confermati: i due prodotti di Eulero di ζ ──
  -- ∏ₚ (1 - p^(-s))⁻¹ = ζ(s)
  have hz_s : ∏' p : Primes, (1 - (p : ℂ) ^ (-s))⁻¹ = riemannZeta s :=
    riemannZeta_eulerProduct_tprod hs
  -- ci serve 1 < (2s).re per applicare lo stesso a 2s
  have hs2 : 1 < (2 * s).re := by
    have h2 : ((2 : ℂ) * s).re = 2 * s.re := by simp [Complex.mul_re]
    rw [h2]; linarith
  -- ∏ₚ (1 - p^(-2s))⁻¹ = ζ(2s)
  have hz_2s : ∏' p : Primes, (1 - (p : ℂ) ^ (-(2 * s)))⁻¹ = riemannZeta (2 * s) :=
    riemannZeta_eulerProduct_tprod hs2
  -- ── Da fare (sotto-passi P1–P5 del piano) ──
  -- P1/P2/P3: LSeries (↗liouville) s = ∏ₚ (1 - λ(p)·p^(-s))⁻¹
  -- P4: per p primo, λ(p) = -1  ⇒  (1 - λ(p)p^(-s))⁻¹ = (1 - p^(-2s))⁻¹ · (1 - p^(-s))
  -- P5/P6: spezzare il prodotto e usare hz_s, hz_2s  ⇒  ζ(2s) · ζ(s)⁻¹
  sorry
