/-
# Palestra da contributore: teoremi nello stile del progetto PNT+

Il progetto PrimeNumberTheoremAnd (Kontorovich–Tao) accetta contributi di
formalizzazione in teoria analitica dei numeri. Qui ci alleniamo derivando
da Dirichlet un enunciato completamente elementare: esistono infiniti primi
della forma `4k + 3`.
-/
import Numeriprimi.Basic

namespace NumeriPrimi

/-- **Infiniti primi ≡ 3 (mod 4)**: per ogni `n` esiste un primo `p > n`
con `p % 4 = 3`. Caso particolare di Dirichlet con enunciato in pura
aritmetica dei naturali. -/
theorem infiniti_primi_4k_piu_3 (n : ℕ) :
    ∃ p > n, p.Prime ∧ p % 4 = 3 := by
  have ha : IsUnit (3 : ZMod 4) := by decide
  obtain ⟨p, hpn, hpp, hp4⟩ := Nat.forall_exists_prime_gt_and_eq_mod ha n
  refine ⟨p, hpn, hpp, ?_⟩
  -- da `(p : ZMod 4) = 3` all'aritmetica modulare dei naturali
  have : (p : ZMod 4) = ((3 : ℕ) : ZMod 4) := by exact_mod_cast hp4
  have hmod : p ≡ 3 [MOD 4] := (ZMod.natCast_eq_natCast_iff _ _ _).mp this
  simpa [Nat.ModEq] using hmod

end NumeriPrimi
