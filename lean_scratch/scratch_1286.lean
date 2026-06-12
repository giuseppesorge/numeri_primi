-- import mirati (non `import Mathlib`)
import Mathlib.NumberTheory.LSeries.Dirichlet
import Mathlib.NumberTheory.EulerProduct.DirichletLSeries
import Mathlib.NumberTheory.EulerProduct.Basic
import Mathlib.NumberTheory.ArithmeticFunction.Liouville
import Mathlib.NumberTheory.LSeries.Convolution

open ArithmeticFunction EulerProduct Filter Topology Nat Complex
open scoped LSeries.notation

/-- Sommando di Liouville: `n ↦ λ(n) · n^(-s)`, come `ℕ →*₀ ℂ`
    (mirror di `riemannZetaSummandHom`/`dirichletSummandHom`). -/
noncomputable def liouvilleSummandHom {s : ℂ} (_hs : s ≠ 0) : ℕ →*₀ ℂ where
  toFun n := (liouville n : ℂ) * (n : ℂ) ^ (-s)
  map_zero' := by simp
  map_one' := by simp [liouville_apply_one]
  map_mul' m n := by
    rw [liouville_apply_mul, Nat.cast_mul, natCast_mul_natCast_cpow m n (-s)]
    push_cast
    ring

/-- FOGLIA: il sommando di Liouville è norma-sommabile per Re s > 1
    (|λ(n)| ≤ 1 ⇒ confronto con il sommando di ζ). -/
lemma summable_liouvilleSummand {s : ℂ} (hs : 1 < s.re) :
    Summable (fun n ↦ ‖liouvilleSummandHom (ne_zero_of_one_lt_re hs) n‖) := by
  apply Summable.of_nonneg_of_le (fun n => norm_nonneg _) ?_ (summable_riemannZetaSummand hs)
  intro n
  simp only [liouvilleSummandHom, riemannZetaSummandHom, MonoidWithZeroHom.coe_mk, ZeroHom.coe_mk,
    norm_mul]
  have hlb : ‖(liouville n : ℂ)‖ ≤ 1 := by
    rcases eq_or_ne n 0 with rfl | hn
    · simp
    · rw [liouville_apply hn]; push_cast; simp [norm_pow]
  calc ‖(liouville n : ℂ)‖ * ‖(n : ℂ) ^ (-s)‖
      ≤ 1 * ‖(n : ℂ) ^ (-s)‖ := mul_le_mul_of_nonneg_right hlb (norm_nonneg _)
    _ = ‖(n : ℂ) ^ (-s)‖ := one_mul _

/-- FOGLIA: la somma del sommando di Liouville è la L-serie di Liouville. -/
lemma tsum_liouvilleSummand {s : ℂ} (hs : 1 < s.re) :
    ∑' n, liouvilleSummandHom (ne_zero_of_one_lt_re hs) n = LSeries (↗(liouville)) s := by
  rw [LSeries]
  refine tsum_congr fun n => ?_
  rcases eq_or_ne n 0 with rfl | hn
  · rw [LSeries.term_zero, _root_.map_zero]
  · rw [LSeries.term_of_ne_zero hn]
    show (liouville n : ℂ) * (n : ℂ) ^ (-s) = (liouville n : ℂ) / (n : ℂ) ^ s
    rw [cpow_neg, div_eq_mul_inv]

/-- **#1286** (con il `liouville` di Mathlib): L-serie di Liouville = ζ(2s)/ζ(s). -/
lemma LSeries_liouville_mathlib {s : ℂ} (hs : 1 < s.re) :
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
    have hp0 : (p : ℂ) ≠ 0 := by exact_mod_cast p.2.pos.ne'
    have hlio : (liouville (p : ℕ) : ℂ) = -1 := by
      rw [liouville_apply p.2.pos.ne', cardFactors_apply_prime p.2]; norm_num
    have hx2 : (p : ℂ) ^ (-(2 * s)) = (p : ℂ) ^ (-s) * (p : ℂ) ^ (-s) := by
      rw [show -(2 * s) = -s + -s by ring, cpow_add _ _ hp0]
    simp only [liouvilleSummandHom, MonoidWithZeroHom.coe_mk, ZeroHom.coe_mk]
    rw [hlio, hx2, ← mul_inv]; congr 1; ring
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

/-- **Passo-ponte P0**: il `liouville` di PNT+ (`toArithmeticFunction (fun n => (-1)^Ω n)`)
    è uguale al `liouville` di Mathlib (entrambi: 0 in 0, (-1)^Ω(n) altrimenti). -/
lemma liouville_bridge :
    toArithmeticFunction (fun n => (-1 : ℤ) ^ cardFactors n) = (liouville : ArithmeticFunction ℤ) := by
  ext n
  rcases eq_or_ne n 0 with rfl | hn
  · simp [toArithmeticFunction]
  · rw [liouville_apply hn]
    simp [toArithmeticFunction, hn]

/-- **#1286 nella forma esatta di PNT+**: con `liouville` definito come in
    `IwaniecKowalskiCh1.lean` (`toArithmeticFunction (fun n => (-1)^Ω n)`),
    la L-serie vale ζ(2s)/ζ(s). Segue dal ponte + dimostrazione su Mathlib. -/
example {s : ℂ} (hs : 1 < s.re) :
    LSeries (↗(toArithmeticFunction (fun n => (-1 : ℤ) ^ cardFactors n))) s
      = riemannZeta (2 * s) / riemannZeta s := by
  rw [liouville_bridge]
  exact LSeries_liouville_mathlib hs
