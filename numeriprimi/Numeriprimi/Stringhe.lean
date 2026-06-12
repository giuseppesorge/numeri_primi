/-
# Il ponte tra la zeta e le dimensioni della teoria delle stringhe

L'energia di punto zero della stringa bosonica è `(D-2)/2 · (1+2+3+…)`.
La somma, regolarizzata analiticamente, vale `ζ(-1) = -1/12`; la condizione
di consistenza quantistica `(D-2)/24 = 1` fissa la dimensione critica
`D = 26`. Qui dimostriamo formalmente il valore `ζ(-1) = -1/12` a partire
dalla formula generale di Mathlib `ζ(-k) = -B'(k+1)/(k+1)` (numeri di
Bernoulli), istanza della continuazione analitica della zeta.
-/
import Mathlib.NumberTheory.LSeries.HurwitzZetaValues

namespace NumeriPrimi

/-- `ζ(-1) = -1/12`: il valore che fissa a `26 = 2 + 24` le dimensioni
della stringa bosonica. -/
theorem zeta_meno_uno : riemannZeta (-1) = -1 / 12 := by
  have h := riemannZeta_neg_nat_eq_bernoulli' 1
  norm_num [bernoulli'_two] at h
  rw [h, neg_div]

end NumeriPrimi
