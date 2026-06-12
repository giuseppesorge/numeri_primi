/-
# Distribuzione dei numeri primi — dimostrazioni formali in Lean 4

Ogni `theorem` in questo file è verificato dal kernel di Lean: se il file
compila, le dimostrazioni sono corrette al 100%, senza possibilità di errore
umano.

Contenuto:
1. Infinità dei primi (Euclide, ~300 a.C.) — dimostrata da zero qui sotto
2. Postulato di Bertrand (Chebyshev, 1852)
3. Teorema di Dirichlet sulle progressioni aritmetiche (1837)
4. Non-annullamento di ζ sulla retta Re(s) = 1 — il cuore del Teorema dei
   Numeri Primi (Hadamard / de la Vallée Poussin, 1896)
5. L'enunciato formale dell'Ipotesi di Riemann — ciò che andrebbe dimostrato
-/
import Mathlib.Data.Nat.Prime.Infinite
import Mathlib.NumberTheory.Bertrand
import Mathlib.NumberTheory.LSeries.PrimesInAP
import Mathlib.NumberTheory.LSeries.RiemannZeta
import Mathlib.NumberTheory.LSeries.Nonvanishing

namespace NumeriPrimi

/-!
## 1. L'infinità dei numeri primi (dimostrazione di Euclide, da zero)

Per ogni `n` esiste un primo `p ≥ n`. L'argomento: il più piccolo fattore
primo di `n! + 1` non può essere `≤ n`, perché ogni `k ≤ n` (con `k ≥ 2`)
divide `n!`, quindi se dividesse anche `n! + 1` dividerebbe la differenza `1`,
assurdo.
-/
theorem infiniti_primi (n : ℕ) : ∃ p, n ≤ p ∧ p.Prime := by
  -- `p` è il più piccolo fattore primo di `n! + 1`
  set p := (n.factorial + 1).minFac with hp_def
  -- `n! + 1 ≠ 1` perché `n! > 0`, quindi `minFac` produce davvero un primo
  have h_ne_one : n.factorial + 1 ≠ 1 := by
    have := n.factorial_pos
    omega
  have hp_prime : p.Prime := Nat.minFac_prime h_ne_one
  refine ⟨p, ?_, hp_prime⟩
  -- supponiamo per assurdo `p < n`
  by_contra h_lt
  push_neg at h_lt
  -- allora `p` divide `n!` ...
  have h_dvd_fact : p ∣ n.factorial :=
    Nat.dvd_factorial hp_prime.pos (le_of_lt h_lt)
  -- ... ma `p` divide anche `n! + 1` (è il suo fattore minimo) ...
  have h_dvd_succ : p ∣ n.factorial + 1 := Nat.minFac_dvd _
  -- ... quindi `p` divide la differenza, cioè `1`: assurdo per un primo
  have h_dvd_one : p ∣ 1 := (Nat.dvd_add_right h_dvd_fact).mp h_dvd_succ
  exact hp_prime.one_lt.ne' (Nat.dvd_one.mp h_dvd_one)

/-!
## 2. Postulato di Bertrand

Per ogni `n ≥ 1` esiste un primo `p` con `n < p ≤ 2n`. Primo risultato
quantitativo sulla *densità* dei primi: in ogni intervallo `(n, 2n]` ce n'è
almeno uno.
-/
theorem bertrand (n : ℕ) (hn : n ≠ 0) : ∃ p, p.Prime ∧ n < p ∧ p ≤ 2 * n :=
  Nat.exists_prime_lt_and_le_two_mul n hn

/-!
## 3. Teorema di Dirichlet

In ogni progressione aritmetica `a, a + q, a + 2q, …` con `gcd(a, q) = 1`
cadono infiniti primi: i primi si distribuiscono tra tutte le classi di resto
ammissibili. La dimostrazione in Mathlib usa le L-funzioni di Dirichlet — la
stessa famiglia di oggetti dell'Ipotesi di Riemann generalizzata.
-/
theorem dirichlet {q : ℕ} [NeZero q] (a : ZMod q) (ha : IsUnit a) (n : ℕ) :
    ∃ p > n, p.Prime ∧ (p : ZMod q) = a :=
  Nat.forall_exists_prime_gt_and_eq_mod ha n

/-!
## 4. ζ(s) ≠ 0 per Re(s) ≥ 1

Il passo analitico decisivo dietro il Teorema dei Numeri Primi: la zeta di
Riemann non si annulla sulla retta `Re(s) = 1` (né a destra di essa). Da qui
segue `π(x) ~ x / log x`. L'Ipotesi di Riemann spingerebbe questa regione
senza zeri fino a `Re(s) > 1/2`.
-/
theorem zeta_non_nulla_su_re_ge_uno {s : ℂ} (hs : 1 ≤ s.re) :
    riemannZeta s ≠ 0 :=
  riemannZeta_ne_zero_of_one_le_re hs

/-!
## 5. L'Ipotesi di Riemann — l'enunciato formale

`RiemannHypothesis` è definita in Mathlib come:

  ∀ (s : ℂ), riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * (n + 1)) → s ≠ 1 →
    s.re = 1 / 2

cioè: ogni zero di ζ che non sia uno zero banale (`-2, -4, -6, …`) ha parte
reale `1/2`. Qui sotto la enunciamo come obiettivo. `sorry` segnala a Lean
una dimostrazione mancante: è esattamente il problema del millennio, aperto
dal 1859. Chiunque sostituisca quel `sorry` con una dimostrazione accettata
dal kernel vince il Millennium Prize.
-/
theorem ipotesi_di_riemann : RiemannHypothesis := by
  sorry

/-- Conseguenza già dimostrabile *oggi*: nessuno zero (banale o no) ha parte
reale `≥ 1`. È il confine esterno della regione che RH descrive. -/
theorem zeri_hanno_re_lt_uno {s : ℂ} (hz : riemannZeta s = 0) :
    s.re < 1 := by
  by_contra h
  push_neg at h
  exact zeta_non_nulla_su_re_ge_uno h hz

end NumeriPrimi
