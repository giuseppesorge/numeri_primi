/-
# Il criterio di Lagarias: RH in linguaggio elementare

Lagarias (2002), basandosi su Robin (1984), ha dimostrato che l'Ipotesi di
Riemann equivale a una disuguaglianza puramente aritmetica: per ogni n ≥ 1

    σ(n) ≤ Hₙ + exp(Hₙ) · log(Hₙ)

dove σ(n) è la somma dei divisori di n e Hₙ = 1 + 1/2 + ⋯ + 1/n.

Attenzione alla natura dei `sorry` qui sotto:
* `lagarias_sse_rh` è un TEOREMA NOTO (Lagarias 2002) non ancora
  formalizzato da nessuno — un possibile progetto di formalizzazione vero;
* il `sorry` di `nessuno_zero_a_destra` in RH.lean è invece il problema
  del millennio. Due specie diverse di lacuna.

Verifica numerica (Python, questa sessione): il criterio vale per ogni
n ≤ 10⁶; il caso più stretto è n = 12 (σ = 28 contro limite 28.32).
-/
import Numeriprimi.RH

namespace NumeriPrimi

open Real Finset

/-- L'`n`-esimo numero armonico `Hₙ = 1 + 1/2 + ⋯ + 1/n`, come reale. -/
noncomputable def armonico (n : ℕ) : ℝ := ∑ k ∈ range n, 1 / (k + 1 : ℝ)

/-- La somma dei divisori `σ(n)`, come reale. -/
def sommaDivisori (n : ℕ) : ℝ := ∑ d ∈ n.divisors, (d : ℝ)

/-- **Il criterio di Lagarias**: per ogni `n ≥ 1`,
`σ(n) ≤ Hₙ + exp(Hₙ)·log(Hₙ)`. Enunciato del tutto elementare —
divisori, somme finite, esponenziale e logaritmo. -/
def CriterioLagarias : Prop :=
  ∀ n : ℕ, 1 ≤ n →
    sommaDivisori n ≤ armonico n + Real.exp (armonico n) * Real.log (armonico n)

/-- Il caso `n = 1` del criterio, dimostrato: `σ(1) = 1`, `H₁ = 1`,
`log 1 = 0`, quindi il limite vale `1` e `1 ≤ 1`. -/
theorem criterio_lagarias_uno :
    sommaDivisori 1 ≤ armonico 1 + Real.exp (armonico 1) * Real.log (armonico 1) := by
  simp [sommaDivisori, armonico]

/-- **Teorema di Lagarias (2002)**: il criterio elementare equivale
all'Ipotesi di Riemann. Matematica dimostrata (su carta) ma mai
formalizzata: questo `sorry` è colmabile con un (grosso) progetto di
formalizzazione, non richiede matematica nuova. -/
theorem lagarias_sse_rh : CriterioLagarias ↔ RiemannHypothesis := by
  sorry

/-- Conseguenza della catena: per dimostrare RH basta il criterio
elementare, e viceversa — combinato con la nostra riduzione, il criterio
di Lagarias equivale anche a "nessuno zero a destra della retta critica". -/
theorem lagarias_sse_nessuno_zero_a_destra :
    CriterioLagarias ↔ ∀ s : ℂ, ZeroNonBanale s → s.re ≤ 1 / 2 :=
  lagarias_sse_rh.trans rh_sse_nessuno_zero_a_destra

end NumeriPrimi
