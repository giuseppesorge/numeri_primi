/-
# I primi non sono atomi assoluti: la decomposizione nei numeri complessi

L'idea: "i numeri primi non sono indivisibili, ma scomponibili in numeri
complessi". È vera, ed è il punto di partenza della teoria algebrica dei
numeri (Gauss, 1832). Qui la mettiamo in forma verificata dal kernel.
-/
import Numeriprimi.Contributi
import Mathlib.NumberTheory.SumTwoSquares
import Mathlib.RingTheory.IntegralClosure.IsIntegralClosure.Basic
import Mathlib.Analysis.Complex.Polynomial.Basic

/-!
## Contenuto

"Primo" non è una proprietà di un numero: è una proprietà di un numero
*dentro un anello*. Allargando `ℤ` agli interi di Gauss `ℤ[i] = {a + bi}`:

1. **Esempi concreti**: `5 = (2+i)(2-i)`, `13 = (3+2i)(3-2i)`,
   `2 = -i(1+i)²`; invece `3` e `7` restano primi.
2. **La legge di decomposizione** (`legge_di_decomposizione`): un primo `p`
   resta primo in `ℤ[i]` se e solo se `p ≡ 3 (mod 4)`; altrimenti
   `p = π · π̄` con `π` primo di Gauss.
3. **Spezzarsi davvero vs ramificare**: per `p` dispari i due fattori `π`, `π̄`
   sono primi *diversi* (`fattori_non_associati`); per `p = 2` sono lo stesso
   primo a meno di unità (`due_ramifica`).
4. **Entrambi i destini capitano infinite volte**
   (`infiniti_primi_inerti`, `infiniti_primi_che_si_spezzano`), via Dirichlet.
5. **Nessun atomo assoluto** (`nessun_atomo_assoluto`): nell'anello di *tutti*
   gli interi algebrici (dentro `ℂ`) non esiste alcun elemento irriducibile.
   Anche i primi di Gauss si spezzano, salendo di anello: `2 + i = √(2+i)²`.

Nessun `sorry`: è tutta matematica classica. Il valore qui è capire che cosa
sopravvive quando gli atomi si dissolvono: non i primi, ma la *legge* con cui
si spezzano (qui: il resto modulo 4, cioè il carattere `χ₄`).
-/

namespace NumeriPrimi

open GaussianInt

local notation "ℤ[i]" => GaussianInt

/-!
## 1. Esempi concreti

Un intero di Gauss `a + bi` si scrive `⟨a, b⟩`. Le uguaglianze qui sotto sono
calcoli finiti: li decide il kernel.
-/

/-- `5 = (2 + i)(2 - i)`: in `ℤ[i]` il 5 non è più un atomo. -/
theorem cinque_si_spezza : (5 : ℤ[i]) = ⟨2, 1⟩ * ⟨2, -1⟩ := by decide

/-- `13 = (3 + 2i)(3 - 2i)`. -/
theorem tredici_si_spezza : (13 : ℤ[i]) = ⟨3, 2⟩ * ⟨3, -2⟩ := by decide

/-- `2 = -i · (1 + i)²`: il 2 *ramifica* (un solo primo, al quadrato). -/
theorem due_ramifica : (2 : ℤ[i]) = ⟨0, -1⟩ * ⟨1, 1⟩ ^ 2 := by decide

/-- I due fattori di `2 = (1+i)(1-i)` sono lo stesso primo a meno dell'unità
`-i`: `(1 + i)·(-i) = 1 - i`. -/
theorem uno_piu_i_associato_al_coniugato :
    Associated (⟨1, 1⟩ : ℤ[i]) (star ⟨1, 1⟩) :=
  ⟨⟨⟨0, -1⟩, ⟨0, 1⟩, by decide, by decide⟩, by decide⟩

/-- `5` **non** è primo in `ℤ[i]`. -/
theorem cinque_non_primo : ¬ Prime (5 : ℤ[i]) := by
  haveI : Fact (Nat.Prime 5) := ⟨by norm_num⟩
  intro h
  have := mod_four_eq_three_of_nat_prime_of_prime 5 (by exact_mod_cast h)
  omega

/-- `3` resta primo anche in `ℤ[i]`. -/
theorem tre_resta_primo : Prime (3 : ℤ[i]) := by
  haveI : Fact (Nat.Prime 3) := ⟨by norm_num⟩
  exact_mod_cast prime_of_nat_prime_of_mod_four_eq_three 3 (by norm_num)

/-- `7` resta primo anche in `ℤ[i]`. -/
theorem sette_resta_primo : Prime (7 : ℤ[i]) := by
  haveI : Fact (Nat.Prime 7) := ⟨by norm_num⟩
  exact_mod_cast prime_of_nat_prime_of_mod_four_eq_three 7 (by norm_num)

/-!
## 2. La legge di decomposizione

Lo strumento è la **norma** `N(a + bi) = a² + b²`, che è moltiplicativa:
`N(zw) = N(z) N(w)`, e vale `1` esattamente sulle unità `±1, ±i`.
-/

/-- Un intero di Gauss di norma prima è primo. Se `π = x · y`, allora
`p = N(x) · N(y)` in `ℕ`, quindi uno dei due fattori ha norma `1`, cioè è
un'unità. -/
theorem primo_di_gauss_di_norma_prima {π : ℤ[i]} {p : ℕ} (hp : p.Prime)
    (hn : π.norm = p) : Prime π := by
  rw [← irreducible_iff_prime, irreducible_iff]
  refine ⟨fun hu => ?_, fun x y hxy => ?_⟩
  · -- un'unità ha norma 1, ma la norma di `π` è `p > 1`
    have h1 : π.norm.natAbs = 1 := Zsqrtd.norm_eq_one_iff.mpr hu
    rw [hn, Int.natAbs_natCast] at h1
    exact hp.one_lt.ne' h1
  · have hnat : x.norm.natAbs * y.norm.natAbs = p := by
      rw [← Int.natAbs_mul, ← Zsqrtd.norm_mul, ← hxy, hn, Int.natAbs_natCast]
    rcases hp.eq_one_or_self_of_dvd _ ⟨_, hnat.symm⟩ with h | h
    · exact Or.inl (Zsqrtd.norm_eq_one_iff.mp h)
    · refine Or.inr (Zsqrtd.norm_eq_one_iff.mp ?_)
      rw [h] at hnat
      exact Nat.eq_of_mul_eq_mul_left hp.pos (by rw [hnat, mul_one])

/-- **Un primo non congruo a 3 modulo 4 si spezza in `ℤ[i]`**: `p = π · π̄`
con `π` primo di Gauss. È il teorema dei due quadrati di Fermat riletto come
fattorizzazione: `p = a² + b² = (a + bi)(a - bi)`. -/
theorem si_spezza_in_gauss (p : ℕ) [hp : Fact p.Prime] (h : p % 4 ≠ 3) :
    ∃ π : ℤ[i], Prime π ∧ (p : ℤ[i]) = π * star π := by
  obtain ⟨a, b, hab⟩ := Nat.Prime.sq_add_sq h
  have hnorm : (⟨a, b⟩ : ℤ[i]).norm = p := by
    rw [Zsqrtd.norm_def]
    push_cast [← hab]
    ring
  refine ⟨⟨a, b⟩, primo_di_gauss_di_norma_prima hp.out hnorm, ?_⟩
  rw [← Zsqrtd.norm_eq_mul_conj, hnorm]
  simp

/-- Se `p = π · π̄` con `π` primo di Gauss, allora `p` non è primo in `ℤ[i]`:
nessuno dei due fattori è un'unità. -/
theorem non_primo_se_si_spezza {p : ℕ} {π : ℤ[i]} (hπ : Prime π)
    (h : (p : ℤ[i]) = π * star π) : ¬ Prime (p : ℤ[i]) := by
  intro hp'
  rcases hp'.irreducible.isUnit_or_isUnit h with hu | hu
  · exact hπ.not_unit hu
  · refine hπ.not_unit (Zsqrtd.norm_eq_one_iff.mp ?_)
    rw [← Zsqrtd.norm_conj]
    exact Zsqrtd.norm_eq_one_iff.mpr hu

/-- **La legge di decomposizione dei primi in `ℤ[i]`.** Per ogni primo `p`:

* `p` resta primo in `ℤ[i]` se e solo se `p ≡ 3 (mod 4)`;
* `p` si scrive `π · π̄` con `π` primo di Gauss se e solo se `p ≢ 3 (mod 4)`.

I due destini sono quindi alternativi ed esaustivi, e a decidere è soltanto il
resto di `p` modulo 4. -/
theorem legge_di_decomposizione (p : ℕ) [Fact p.Prime] :
    (Prime (p : ℤ[i]) ↔ p % 4 = 3) ∧
    ((∃ π : ℤ[i], Prime π ∧ (p : ℤ[i]) = π * star π) ↔ p % 4 ≠ 3) := by
  refine ⟨prime_iff_mod_four_eq_three_of_nat_prime p, ⟨?_, si_spezza_in_gauss p⟩⟩
  rintro ⟨π, hπ, hp⟩ h3
  exact non_primo_se_si_spezza hπ hp (prime_of_nat_prime_of_mod_four_eq_three p h3)

/-!
## 3. Spezzarsi davvero: per `p` dispari i due fattori sono primi diversi

Per `p = 2` i fattori `1 + i` e `1 - i` coincidono a meno di unità
(`uno_piu_i_associato_al_coniugato`): il 2 *ramifica*. Per `p` dispari no:
se `π = a + bi` dividesse `π̄`, dividerebbe `π + π̄ = 2a`, quindi (norme)
`p ∣ 4a²`, da cui `p ∣ a`; ma `0 < a² ≤ p` rende impossibile `p ∣ a`.
-/

/-- Per un primo dispari `p = a² + b²`, i fattori `a + bi` e `a - bi` non sono
associati: `p` si spezza in due primi di Gauss *distinti*. -/
theorem fattori_non_associati {p : ℕ} (hp : p.Prime) (hodd : p ≠ 2) {a b : ℤ}
    (hab : a ^ 2 + b ^ 2 = p) :
    ¬ Associated (⟨a, b⟩ : ℤ[i]) (star ⟨a, b⟩) := by
  intro hass
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have hnorm : (⟨a, b⟩ : ℤ[i]).norm = p := by rw [Zsqrtd.norm_def, ← hab]; ring
  -- `π` divide `π + π̄ = 2a`
  have hsum : (⟨a, b⟩ : ℤ[i]) + star ⟨a, b⟩ = ((2 * a : ℤ) : ℤ[i]) := by
    ext <;> simp [two_mul]
  have hdvd : (⟨a, b⟩ : ℤ[i]) ∣ ((2 * a : ℤ) : ℤ[i]) :=
    hsum ▸ dvd_add dvd_rfl hass.dvd
  -- passando alle norme: `p ∣ (2a)²`
  have hnd : (p : ℤ) ∣ (2 * a) * (2 * a) := by
    obtain ⟨w, hw⟩ := hdvd
    have := congrArg Zsqrtd.norm hw
    rw [Zsqrtd.norm_mul, Zsqrtd.norm_intCast, hnorm] at this
    exact ⟨w.norm, this⟩
  -- `p` primo dispari: `p ∣ a`
  have h2 : ¬ (p : ℤ) ∣ 2 := by
    intro h
    have : p ∣ 2 := by exact_mod_cast h
    exact hodd ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp this)
  have hpa : (p : ℤ) ∣ a := by
    rcases hpZ.dvd_or_dvd hnd with h | h <;>
      exact (hpZ.dvd_or_dvd h).resolve_left h2
  -- ma `a² ≤ p < p²`: resta solo `a = 0`, cioè `p = b²`, impossibile per un primo
  obtain ⟨c, rfl⟩ := hpa
  have hp1 : (1 : ℤ) < p := by exact_mod_cast hp.one_lt
  have hpp : (p : ℤ) < (p : ℤ) ^ 2 := by nlinarith
  rcases eq_or_ne c 0 with rfl | hc
  · have hb : b ^ 2 = p := by simpa using hab
    obtain ⟨e, rfl⟩ := hpZ.dvd_of_dvd_pow (dvd_of_eq hb.symm)
    have he : e ≠ 0 := by
      rintro rfl
      have : ((p : ℤ) * 0) ^ 2 = 0 := by ring
      linarith
    have he2 : 1 ≤ e ^ 2 := by
      have : 0 < e ^ 2 := by positivity
      linarith
    have hexp : ((p : ℤ) * e) ^ 2 = (p : ℤ) ^ 2 * e ^ 2 := by ring
    nlinarith [mul_nonneg (sq_nonneg (p : ℤ)) (sub_nonneg.mpr he2)]
  · have hc2 : 1 ≤ c ^ 2 := by
      have : 0 < c ^ 2 := by positivity
      linarith
    have hexp : ((p : ℤ) * c) ^ 2 = (p : ℤ) ^ 2 * c ^ 2 := by ring
    nlinarith [mul_nonneg (sq_nonneg (p : ℤ)) (sub_nonneg.mpr hc2), sq_nonneg b]

/-!
## 4. Entrambi i destini capitano infinite volte

Qui si innesta `Contributi.lean`: i primi `4k + 3` sono esattamente quelli che
restano primi in `ℤ[i]`, e Dirichlet dice che sono infiniti; così come i primi
`4k + 1`, che si spezzano.
-/

/-- Esistono infiniti primi che restano primi in `ℤ[i]` (primi *inerti*). -/
theorem infiniti_primi_inerti (n : ℕ) :
    ∃ p > n, p.Prime ∧ Prime (p : ℤ[i]) := by
  obtain ⟨p, hpn, hpp, hp3⟩ := infiniti_primi_4k_piu_3 n
  haveI : Fact p.Prime := ⟨hpp⟩
  exact ⟨p, hpn, hpp, prime_of_nat_prime_of_mod_four_eq_three p hp3⟩

/-- Esistono infiniti primi che si spezzano in `ℤ[i]`. -/
theorem infiniti_primi_che_si_spezzano (n : ℕ) :
    ∃ p > n, p.Prime ∧ ∃ π : ℤ[i], Prime π ∧ (p : ℤ[i]) = π * star π := by
  have ha : IsUnit (1 : ZMod 4) := isUnit_one
  obtain ⟨p, hpn, hpp, hp4⟩ := Nat.forall_exists_prime_gt_and_eq_mod ha n
  haveI : Fact p.Prime := ⟨hpp⟩
  have : (p : ZMod 4) = ((1 : ℕ) : ZMod 4) := by exact_mod_cast hp4
  have hmod : p ≡ 1 [MOD 4] := (ZMod.natCast_eq_natCast_iff _ _ _).mp this
  have h1 : p % 4 = 1 := by simpa [Nat.ModEq] using hmod
  exact ⟨p, hpn, hpp, si_spezza_in_gauss p (by omega)⟩

/-!
## 5. Nessun atomo assoluto

Anche i primi di Gauss si spezzano, se si allarga ancora l'anello. Al limite,
nell'anello di **tutti** gli interi algebrici (i numeri complessi che sono
radici di un polinomio monico a coefficienti interi), ogni elemento `x` ha una
radice quadrata `y` che è ancora un intero algebrico: `x = y · y`. Quindi lì
dentro **non esiste alcun elemento irriducibile**.

È la forma più forte, e vera, dell'idea di partenza. E spiega perché non
distrugge l'aritmetica: gli atomi sono relativi all'anello; ciò che resta
invariante è *come* un primo si spezza salendo di anello.
-/

/-- Nell'anello di tutti gli interi algebrici complessi nessun elemento è
irriducibile: ogni `x` è il quadrato di un altro intero algebrico. -/
theorem nessun_atomo_assoluto (x : integralClosure ℤ ℂ) : ¬ Irreducible x := by
  intro hx
  -- `ℂ` è algebricamente chiuso: esiste `y` con `y ^ 2 = x`
  obtain ⟨y, hy⟩ := IsAlgClosed.exists_pow_nat_eq (x : ℂ) (n := 2) (by norm_num)
  -- `y` è intero su `ℤ` perché lo è `y ^ 2 = x`
  have hyint : IsIntegral ℤ y := IsIntegral.of_pow (n := 2) (by norm_num) (hy ▸ x.2)
  have hxy : x = (⟨y, hyint⟩ : integralClosure ℤ ℂ) * ⟨y, hyint⟩ :=
    Subtype.ext (by simp [← hy, sq])
  -- irriducibile => uno dei due fattori (uguali) è un'unità => `x` è un'unità
  have hu : IsUnit (⟨y, hyint⟩ : integralClosure ℤ ℂ) :=
    (hx.isUnit_or_isUnit hxy).elim id id
  exact hx.not_isUnit (hxy ▸ hu.mul hu)

end NumeriPrimi
