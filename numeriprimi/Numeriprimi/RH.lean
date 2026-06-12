/-
# Verso l'Ipotesi di Riemann: la catena di riduzioni formali

Strategia: non attaccare RH frontalmente, ma dimostrare formalmente tutta la
struttura che la circonda, isolando con precisione chirurgica l'unico anello
mancante.

Risultati dimostrati (senza `sorry`):
* `ZeroNonBanale.completed_eq_zero` — gli zeri non banali di ζ sono zeri
  della zeta completata Λ
* `ZeroNonBanale.zeta_one_sub_eq_zero` — simmetria: se ζ(s) = 0 allora
  ζ(1-s) = 0 (via equazione funzionale Λ(1-s) = Λ(s))
* `striscia_critica` — ogni zero non banale ha 0 < Re(s) < 1
* `ZeroNonBanale.one_sub` — la riflessione di uno zero non banale è ancora
  uno zero non banale
* `rh_sse_nessuno_zero_a_destra` — **RH ⟺ nessuno zero con Re(s) > 1/2**:
  basta dimostrare metà striscia, l'altra metà segue per simmetria

Anello mancante (l'unico `sorry`):
* `nessuno_zero_a_destra` — nessuno zero non banale ha Re(s) > 1/2.
  Si sa solo da Re(s) ≥ 1 in giù (zero-free regions alla de la Vallée
  Poussin / Vinogradov–Korobov, e niente oltre): chiudere il varco
  (1/2, 1) è il problema del millennio.
-/
import Numeriprimi.Basic
import Mathlib.Analysis.SpecialFunctions.Gamma.Deligne

namespace NumeriPrimi

open Complex

/-- `s` è uno zero non banale della zeta di Riemann: la annulla, non è uno
degli zeri banali `-2, -4, -6, …`, e non è il polo `s = 1`. Le tre condizioni
ricalcano esattamente le ipotesi della definizione `RiemannHypothesis` di
Mathlib. -/
def ZeroNonBanale (s : ℂ) : Prop :=
  riemannZeta s = 0 ∧ (¬∃ n : ℕ, s = -2 * (n + 1)) ∧ s ≠ 1

/-- Uno zero non banale non è `0`, perché `ζ(0) = -1/2 ≠ 0`. -/
lemma ZeroNonBanale.ne_zero {s : ℂ} (h : ZeroNonBanale s) : s ≠ 0 := by
  rintro rfl
  have h0 := h.1
  rw [riemannZeta_zero] at h0
  norm_num at h0

/-- In uno zero non banale il fattore gamma `Γℝ` non si annulla: i suoi zeri
(nella convenzione di Mathlib) sono `0, -2, -4, …`, tutti esclusi per
ipotesi. -/
lemma ZeroNonBanale.gammaR_ne_zero {s : ℂ} (h : ZeroNonBanale s) :
    Gammaℝ s ≠ 0 := by
  rw [Ne, Gammaℝ_eq_zero_iff]
  rintro ⟨n, rfl⟩
  match n with
  | 0 => exact h.ne_zero (by norm_num)
  | (k + 1) => exact h.2.1 ⟨k, by push_cast; ring⟩

/-- Gli zeri non banali di ζ annullano anche la zeta completata
`Λ(s) = π^(-s/2) Γ(s/2) ζ(s)`: da `ζ(s) = Λ(s)/Γℝ(s)` con `Γℝ(s) ≠ 0`. -/
lemma ZeroNonBanale.completed_eq_zero {s : ℂ} (h : ZeroNonBanale s) :
    completedRiemannZeta s = 0 := by
  have hdef := riemannZeta_def_of_ne_zero h.ne_zero
  rw [h.1] at hdef
  exact (div_eq_zero_iff.mp hdef.symm).resolve_right h.gammaR_ne_zero

/-- **Simmetria degli zeri**: se `s` è uno zero non banale, anche `1 - s`
annulla ζ. È la conseguenza diretta dell'equazione funzionale
`Λ(1-s) = Λ(s)`. -/
lemma ZeroNonBanale.zeta_one_sub_eq_zero {s : ℂ} (h : ZeroNonBanale s) :
    riemannZeta (1 - s) = 0 := by
  have h1s : (1 : ℂ) - s ≠ 0 := sub_ne_zero.mpr (Ne.symm h.2.2)
  rw [riemannZeta_def_of_ne_zero h1s, completedRiemannZeta_one_sub,
    h.completed_eq_zero, zero_div]

/-- **La striscia critica**: ogni zero non banale ha `0 < Re(s) < 1`.
Il lato destro è il non-annullamento su `Re ≥ 1` (il cuore del PNT);
il lato sinistro segue riflettendo con l'equazione funzionale. -/
theorem striscia_critica {s : ℂ} (h : ZeroNonBanale s) :
    0 < s.re ∧ s.re < 1 := by
  constructor
  · by_contra hle
    push_neg at hle
    have hge : (1 : ℝ) ≤ (1 - s).re := by
      rw [sub_re, one_re]; linarith
    exact riemannZeta_ne_zero_of_one_le_re hge h.zeta_one_sub_eq_zero
  · by_contra hge
    push_neg at hge
    exact riemannZeta_ne_zero_of_one_le_re hge h.1

/-- La riflessione `1 - s` di uno zero non banale è ancora uno zero non
banale: sta nella striscia critica, quindi non può essere né uno zero
banale (che ha parte reale negativa) né il polo `1`. -/
theorem ZeroNonBanale.one_sub {s : ℂ} (h : ZeroNonBanale s) :
    ZeroNonBanale (1 - s) := by
  obtain ⟨hre0, hre1⟩ := striscia_critica h
  refine ⟨h.zeta_one_sub_eq_zero, ?_, ?_⟩
  · rintro ⟨n, hn⟩
    -- se `1 - s` fosse banale avrebbe parte reale `-2(n+1) < 0`,
    -- ma `Re(1-s) = 1 - Re(s) > 0`
    have hcast : ((-2 : ℂ) * ((n : ℂ) + 1)) = (((-2 : ℝ) * ((n : ℝ) + 1) : ℝ) : ℂ) := by
      push_cast; ring
    rw [hcast] at hn
    have hre := congrArg Complex.re hn
    rw [sub_re, one_re, ofReal_re] at hre
    have hn0 : (0 : ℝ) ≤ (n : ℝ) := n.cast_nonneg
    linarith
  · intro h1
    exact h.ne_zero (sub_eq_self.mp h1)

/-- **La riduzione chiave**: l'Ipotesi di Riemann equivale a dire che nessuno
zero non banale sta *a destra* della retta critica (`Re(s) ≤ 1/2`).
La metà sinistra è gratis: se `s` è uno zero con `Re(s) < 1/2`, la sua
riflessione `1 - s` è uno zero con `Re > 1/2`, vietato dall'ipotesi. -/
theorem rh_sse_nessuno_zero_a_destra :
    RiemannHypothesis ↔ ∀ s : ℂ, ZeroNonBanale s → s.re ≤ 1 / 2 := by
  constructor
  · intro hRH s hs
    exact le_of_eq (hRH s hs.1 hs.2.1 hs.2.2)
  · intro hhalf s hz htriv hs1
    have hs : ZeroNonBanale s := ⟨hz, htriv, hs1⟩
    have h1 := hhalf s hs
    have h2 := hhalf (1 - s) hs.one_sub
    rw [sub_re, one_re] at h2
    linarith

/-- **L'anello mancante** — il problema del millennio in forma ridotta:
nessuno zero non banale ha parte reale `> 1/2`. Lo stato dell'arte
(`striscia_critica` sopra) arriva a `Re(s) < 1`: il varco aperto è
l'intervallo `(1/2, 1)`. -/
theorem nessuno_zero_a_destra : ∀ s : ℂ, ZeroNonBanale s → s.re ≤ 1 / 2 := by
  sorry

/-- L'Ipotesi di Riemann, ottenuta dalla riduzione: dipende solo dal `sorry`
di `nessuno_zero_a_destra`. -/
theorem ipotesi_di_riemann_ridotta : RiemannHypothesis :=
  rh_sse_nessuno_zero_a_destra.mpr nessuno_zero_a_destra

end NumeriPrimi
