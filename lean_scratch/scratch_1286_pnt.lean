/- Versione per il `liouville` di PNT+ (= `toArithmeticFunction (fun n => (-1)^Ω n)`),
   senza importare il Liouville di Mathlib (per replicare il contesto del file vero
   ed evitare il conflitto di nome). `pntL` qui = `liouville` di PNT+. -/
import Mathlib.NumberTheory.LSeries.Dirichlet
import Mathlib.NumberTheory.LSeries.Convolution
import Mathlib.NumberTheory.EulerProduct.DirichletLSeries
import Mathlib.NumberTheory.EulerProduct.Basic

-- replica ESATTA degli open del file IwaniecKowalskiCh1.lean + (EulerProduct Complex)
open ArithmeticFunction hiding log
open Finset Nat Real
open scoped zeta sigma
open scoped ArithmeticFunction.omega ArithmeticFunction.Omega
open scoped ArithmeticFunction.Moebius
open scoped LSeries.notation
open EulerProduct Complex

/-- Replica del `liouville` di PNT+. -/
def pntL : ArithmeticFunction ℤ := toArithmeticFunction (fun n => (-1 : ℤ) ^ cardFactors n)

-- Lemmi-base su pntL (ricavati da toArithmeticFunction + cardFactors)
lemma pntL_apply {n : ℕ} (hn : n ≠ 0) : pntL n = (-1) ^ cardFactors n := by
  simp [pntL, toArithmeticFunction, hn]

lemma pntL_one : pntL 1 = 1 := by simp [pntL, toArithmeticFunction]

lemma pntL_mul (m n : ℕ) : pntL (m * n) = pntL m * pntL n := by
  rcases eq_or_ne m 0 with rfl | hm
  · simp [pntL, toArithmeticFunction]
  rcases eq_or_ne n 0 with rfl | hn
  · simp [pntL, toArithmeticFunction]
  rw [pntL_apply (mul_ne_zero hm hn), pntL_apply hm, pntL_apply hn, cardFactors_mul hm hn, pow_add]

lemma pntL_norm_le (n : ℕ) : ‖(pntL n : ℂ)‖ ≤ 1 := by
  rcases eq_or_ne n 0 with rfl | hn
  · simp [pntL, toArithmeticFunction]
  · rw [pntL_apply hn]; push_cast; simp [norm_pow]

/-- Sommando di Liouville: `n ↦ λ(n) · n^(-s)`. -/
noncomputable def pntLSummandHom (s : ℂ) : ℕ →*₀ ℂ where
  toFun n := (pntL n : ℂ) * (n : ℂ) ^ (-s)
  map_zero' := by simp
  map_one' := by simp [pntL_one]
  map_mul' m n := by
    rw [pntL_mul, Nat.cast_mul, natCast_mul_natCast_cpow m n (-s)]
    push_cast
    ring

lemma summable_pntLSummand {s : ℂ} (hs : 1 < s.re) :
    Summable (fun n ↦ ‖pntLSummandHom s n‖) := by
  apply Summable.of_nonneg_of_le (fun n => norm_nonneg _) ?_ (summable_riemannZetaSummand hs)
  intro n
  simp only [pntLSummandHom, riemannZetaSummandHom, MonoidWithZeroHom.coe_mk, ZeroHom.coe_mk,
    norm_mul]
  calc ‖(pntL n : ℂ)‖ * ‖(n : ℂ) ^ (-s)‖
      ≤ 1 * ‖(n : ℂ) ^ (-s)‖ := mul_le_mul_of_nonneg_right (pntL_norm_le n) (norm_nonneg _)
    _ = ‖(n : ℂ) ^ (-s)‖ := one_mul _

lemma tsum_pntLSummand {s : ℂ} (hs : 1 < s.re) :
    ∑' n, pntLSummandHom s n = LSeries (↗(pntL)) s := by
  rw [LSeries]
  refine tsum_congr fun n => ?_
  rcases eq_or_ne n 0 with rfl | hn
  · rw [LSeries.term_zero, _root_.map_zero]
  · rw [LSeries.term_of_ne_zero hn]
    show (pntL n : ℂ) * (n : ℂ) ^ (-s) = (pntL n : ℂ) / (n : ℂ) ^ s
    rw [cpow_neg, div_eq_mul_inv]

/-- **#1286** per il `liouville` di PNT+: L-serie di Liouville = ζ(2s)/ζ(s). -/
lemma LSeries_pntL_eq {s : ℂ} (hs : 1 < s.re) :
    LSeries (↗(pntL)) s = riemannZeta (2 * s) / riemannZeta s := by
  have hs2 : 1 < (2 * s).re := by
    have h2 : ((2 : ℂ) * s).re = 2 * s.re := by simp [Complex.mul_re]
    rw [h2]; linarith
  have hP_s : HasProd (fun p : Primes ↦ (1 - (p : ℂ) ^ (-s))⁻¹) (riemannZeta s) :=
    riemannZeta_eulerProduct_hasProd hs
  have hP_2s : HasProd (fun p : Primes ↦ (1 - (p : ℂ) ^ (-(2 * s)))⁻¹) (riemannZeta (2 * s)) :=
    riemannZeta_eulerProduct_hasProd hs2
  have hP_L : HasProd (fun p : Primes ↦ (1 - pntLSummandHom s p)⁻¹)
      (LSeries (↗(pntL)) s) := by
    rw [← tsum_pntLSummand hs]
    exact eulerProduct_completely_multiplicative_hasProd (summable_pntLSummand hs)
  have hFG : (fun p : Primes ↦ (1 - (p : ℂ) ^ (-s))⁻¹ *
        (1 - pntLSummandHom s p)⁻¹)
      = (fun p : Primes ↦ (1 - (p : ℂ) ^ (-(2 * s)))⁻¹) := by
    funext p
    have hp0 : (p : ℂ) ≠ 0 := by exact_mod_cast p.2.pos.ne'
    have hlio : (pntL (p : ℕ) : ℂ) = -1 := by
      rw [pntL_apply p.2.pos.ne', cardFactors_apply_prime p.2]; norm_num
    have hx2 : (p : ℂ) ^ (-(2 * s)) = (p : ℂ) ^ (-s) * (p : ℂ) ^ (-s) := by
      rw [show -(2 * s) = -s + -s by ring, cpow_add _ _ hp0]
    simp only [pntLSummandHom, MonoidWithZeroHom.coe_mk, ZeroHom.coe_mk]
    rw [hlio, hx2, ← mul_inv]; congr 1; ring
  have hmul : HasProd (fun p : Primes ↦ (1 - (p : ℂ) ^ (-(2 * s)))⁻¹)
      (riemannZeta s * LSeries (↗(pntL)) s) := by
    have h := hP_s.mul hP_L
    rwa [hFG] at h
  have hkey : riemannZeta s * LSeries (↗(pntL)) s = riemannZeta (2 * s) :=
    hmul.unique hP_2s
  have hz_ne : riemannZeta s ≠ 0 := riemannZeta_ne_zero_of_one_lt_re hs
  rw [eq_div_iff hz_ne]
  linear_combination hkey
