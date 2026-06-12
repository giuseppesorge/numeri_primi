# Piano d'attacco — PNT+ issue #1286: `LSeries_liouville_eq`

**Obiettivo (in `PrimeNumberTheoremAnd/IwaniecKowalskiCh1.lean:1444`):**
```lean
lemma LSeries_liouville_eq {s : ℂ} (hs : 1 < s.re) :
    LSeries (↗(liouville : ArithmeticFunction ℤ)) s = riemannZeta (2 * s) / riemannZeta s := by
  sorry
```
Cioè la serie di Dirichlet di Liouville: ∑ λ(n)/nˢ = ζ(2s)/ζ(s) per Re(s)>1.

**Stato:** issue libera (nessun assegnatario), `task`. È il bersaglio del primo
`claim` realistico. Tutta la matematica necessaria è GIÀ in Mathlib (vedi sotto):
è un lavoro di assemblaggio, non di teoria nuova.

## La matematica (pulita)

λ è completamente moltiplicativa con λ(p) = −1 su ogni primo. Quindi il sommando
f(n) := λ(n)·n⁻ˢ è completamente moltiplicativo e, per Re(s)>1,
$$\sum_n \lambda(n)n^{-s} = \prod_p (1-\lambda(p)p^{-s})^{-1} = \prod_p (1+p^{-s})^{-1}.$$
Identità algebrica chiave (su ogni primo):
$$(1+p^{-s})^{-1} = \frac{1-p^{-s}}{1-p^{-2s}} = \frac{(1-p^{-2s})^{-1}}{(1-p^{-s})^{-1}}.$$
Prendendo il prodotto su p e usando il prodotto di Eulero di ζ in s e in 2s:
$$\prod_p (1+p^{-s})^{-1} = \frac{\prod_p (1-p^{-2s})^{-1}}{\prod_p (1-p^{-s})^{-1}}
   = \frac{\zeta(2s)}{\zeta(s)}.$$
Nota convergenza: serve Re(s)>1 per ζ(s) e Re(2s)>1 ⟺ Re(s)>1/2 per ζ(2s);
entrambe coperte da `hs : 1 < s.re`.

## I lemmi Mathlib confermati (firme verificate in cache)

1. **Prodotto di Eulero generale** (`Mathlib/NumberTheory/EulerProduct/Basic.lean:356`):
   ```lean
   theorem EulerProduct.eulerProduct_completely_multiplicative_tprod
       {f : ℕ →*₀ F} (hsum : Summable (‖f ·‖)) :
       ∏' p : Primes, (1 - f p)⁻¹ = ∑' n, f n
   ```
2. **Prodotto di Eulero di ζ** (`EulerProduct/DirichletLSeries.lean:96`):
   ```lean
   theorem riemannZeta_eulerProduct_tprod (hs : 1 < s.re) :
       ∏' p : Primes, (1 - (p : ℂ) ^ (-s))⁻¹ = riemannZeta s
   ```
   (lo stesso con `2*s` dà ζ(2s); ipotesi `1 < (2*s).re` da `hs`.)
3. **Sommabilità del sommando di ζ** (`DirichletLSeries.lean:57`):
   `summable_riemannZetaSummand (hs : 1 < s.re)`. Poiché |λ(n)|=1, il sommando di
   Liouville ha la STESSA norma → riusare questa per la sommabilità.
4. **Liouville è già in Mathlib** (`NumberTheory/ArithmeticFunction/Liouville.lean`):
   `liouville`, `liouville_apply`, `liouville_apply_mul` (⇒ compl. moltiplicativa),
   `isMultiplicative_liouville`, `liouville_ne_zero`.
   ⚠️ PNT+ ridefinisce un proprio `liouville` (riga 1394, `(-1)^Ω`). Primo
   sotto-passo utile: lemma `pnt.liouville n = Mathlib.liouville n` (sono uguali),
   così riusiamo i lemmi Mathlib. In alternativa lavorare con la def PNT+.

## Scomposizione in sotto-passi Lean (ognuno piccolo)

- **P0.** (eventuale) Allineare il `liouville` di PNT+ a quello di Mathlib, o
  provare i fatti minimi su quello di PNT+: `liouville 1 = 1`, `liouville (p) = -1`
  per p primo, completa moltiplicatività. (C'è già `isCompletelyMultiplicative_liouville`
  nel file PNT+, ma è anch'esso `sorry` — o lo proviamo o usiamo Mathlib.)
- **P1.** Definire il sommando `g : ℕ →*₀ ℂ`, `g n = λ(n) * n^(-s)` come
  monoide-con-zero hom (prodotto di due compl. molt.: λ e `n ↦ n^(-s)`).
- **P2.** `LSeries (↗liouville) s = ∑' n, g n` (svolgere la def. di `LSeries`/
  `LSeries.term`: `LSeries f s = ∑' n, f n / n^s`).
- **P3.** Applicare (1) a `g` con sommabilità da (3):
  `∑' n, g n = ∏' p, (1 - g p)⁻¹`.
- **P4.** Pointwise sui primi: `(1 - g p)⁻¹ = (1 - (p)^(-2s))⁻¹ * (1 - (p)^(-s))`
  usando `liouville p = -1` e l'identità algebrica. (Attenzione ai casi p=0/1:
  qui p è primo, quindi p≥2 e i denominatori ≠ 0 per |p^{-s}|<1.)
- **P5.** Spezzare `∏' p, (Aₚ * Bₚ) = (∏' p Aₚ) * (∏' p Bₚ)` (serve multipliability
  di entrambi i fattori — segue dai prodotti di Eulero convergenti).
- **P6.** `∏' p, (1-(p)^(-2s))⁻¹ = ζ(2s)` via (2); `∏' p, (1-(p)^(-s)) =
  (∏' p,(1-(p)^(-s))⁻¹)⁻¹ = ζ(s)⁻¹` via (2). Combinare → `ζ(2s) * ζ(s)⁻¹ =
  ζ(2s)/ζ(s)`.

## Rischi / punti delicati (onesti)

- Il passo **P5** (tprod di un prodotto = prodotto di tprod) richiede
  `Multipliable` di entrambi i fattori; cercare `tprod_mul`/`Multipliable.tprod_mul`.
- Il passo **P4** con gli inversi: `riemannZeta_eulerProduct_tprod` dà
  `∏ (1-p^{-s})⁻¹`, non `∏ (1-p^{-s})`; gestire l'inverso del prodotto
  (`tprod_inv` o riscrivere l'identità di P4 tutta in termini di fattori `(...)⁻¹`).
- `2 * s` vs `s`: la firma di ζ-Euler usa `(p)^(-s)`; per ζ(2s) sostituire `s := 2*s`
  e controllare che `(p)^(-(2*s)) = ((p)^(-s))^2` dove serve.

## Flusso operativo quando attacchiamo

1. `claim` sulla issue #1286 (commento `claim`).
2. fork + branch; editare `IwaniecKowalskiCh1.lean`.
3. costruire incrementalmente: `lake build PrimeNumberTheoremAnd.IwaniecKowalskiCh1`
   (la prima volta è lenta; poi solo questo file).
4. PR → `propose #PR` sulla issue → `awaiting-review`. Discussione su Zulip
   canale PrimeNumberTheorem+.

**Conclusione:** #1286 è fattibile. Nessun ostacolo di teoria; il lavoro è
collegare 4 lemmi Mathlib e curare convergenza/inversi. Buon primo contributo.
