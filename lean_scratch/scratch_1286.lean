-- import mirati (non `import Mathlib`)
import Mathlib.NumberTheory.LSeries.Dirichlet
import Mathlib.NumberTheory.EulerProduct.DirichletLSeries
import Mathlib.NumberTheory.EulerProduct.Basic
import Mathlib.NumberTheory.ArithmeticFunction.Liouville

open ArithmeticFunction EulerProduct Filter Topology Nat Complex
open scoped LSeries.notation

/-- Sommando di Liouville: `n ↦ λ(n) · n^(-s)`, come `ℕ →*₀ ℂ`
    (mirror di `riemannZetaSummandHom`/`dirichletSummandHom`). -/
noncomputable def liouvilleSummandHom {s : ℂ} (hs : s ≠ 0) : ℕ →*₀ ℂ where
  toFun n := (liouville n : ℂ) * (n : ℂ) ^ (-s)
  map_zero' := by simp
  map_one' := by simp [liouville_apply_one]
  map_mul' m n := by sorry   -- FOGLIA: completa moltiplicatività (liouville_apply_mul + mul_cpow)

/-- FOGLIA: il sommando di Liouville è norma-sommabile per Re s > 1
    (|λ(n)| ≤ 1 ⇒ confronto con il sommando di ζ). -/
lemma summable_liouvilleSummand {s : ℂ} (hs : 1 < s.re) :
    Summable (fun n ↦ ‖liouvilleSummandHom (ne_zero_of_one_lt_re hs) n‖) := by
  sorry

/-- FOGLIA: la somma del sommando di Liouville è la L-serie di Liouville. -/
lemma tsum_liouvilleSummand {s : ℂ} (hs : 1 < s.re) :
    ∑' n, liouvilleSummandHom (ne_zero_of_one_lt_re hs) n = LSeries (↗(liouville)) s := by
  sorry

/-- **#1286**: la L-serie di Liouville vale ζ(2s)/ζ(s) per Re s > 1. -/
example {s : ℂ} (hs : 1 < s.re) :
    LSeries (↗(liouville)) s = riemannZeta (2 * s) / riemannZeta s := by
  -- 1 < (2s).re
  have hs2 : 1 < (2 * s).re := by
    have h2 : ((2 : ℂ) * s).re = 2 * s.re := by simp [Complex.mul_re]
    rw [h2]; linarith
  -- prodotti di Eulero di ζ in s e 2s (lemmi Mathlib)
  have hP_s : HasProd (fun p : Primes ↦ (1 - (p : ℂ) ^ (-s))⁻¹) (riemannZeta s) :=
    riemannZeta_eulerProduct_hasProd hs
  have hP_2s : HasProd (fun p : Primes ↦ (1 - (p : ℂ) ^ (-(2 * s)))⁻¹) (riemannZeta (2 * s)) :=
    riemannZeta_eulerProduct_hasProd hs2
  -- prodotto di Eulero di Liouville (= la L-serie)
  have hP_L : HasProd (fun p : Primes ↦ (1 - liouvilleSummandHom (ne_zero_of_one_lt_re hs) p)⁻¹)
      (LSeries (↗(liouville)) s) := by
    rw [← tsum_liouvilleSummand hs]
    exact eulerProduct_completely_multiplicative_hasProd (summable_liouvilleSummand hs)
  -- FOGLIA (P4 + λ(p)=-1): (1-p^{-s})⁻¹ · (1-λ(p)p^{-s})⁻¹ = (1-p^{-2s})⁻¹
  have hFG : (fun p : Primes ↦ (1 - (p : ℂ) ^ (-s))⁻¹ *
        (1 - liouvilleSummandHom (ne_zero_of_one_lt_re hs) p)⁻¹)
      = (fun p : Primes ↦ (1 - (p : ℂ) ^ (-(2 * s)))⁻¹) := by
    funext p
    sorry
  -- assemblaggio: HasProd del prodotto = HasProd di ζ(2s), valori uguali per unicità
  have hmul : HasProd (fun p : Primes ↦ (1 - (p : ℂ) ^ (-(2 * s)))⁻¹)
      (riemannZeta s * LSeries (↗(liouville)) s) := by
    have h := hP_s.mul hP_L
    rwa [hFG] at h
  have hkey : riemannZeta s * LSeries (↗(liouville)) s = riemannZeta (2 * s) :=
    hmul.unique hP_2s
  -- conclusione: ζ(s) ≠ 0 ⇒ L = ζ(2s)/ζ(s)
  have hz_ne : riemannZeta s ≠ 0 := riemannZeta_ne_zero_of_one_lt_re hs
  rw [eq_div_iff hz_ne]
  linear_combination hkey
