# Passo C — I primi non sono atomi assoluti: la decomposizione nei numeri complessi

**L'idea di partenza:** i numeri primi non sono indivisibili, ma scomponibili
in numeri complessi.

**Verdetto onesto:** l'idea è **vera**, ed è **nota dal 1832** (Gauss). Non è
una scoperta nuova e non è una scorciatoia per RH. È però la porta d'ingresso
della teoria algebrica dei numeri, e si innesta con precisione su ciò che
abbiamo già nel repo (`Contributi.lean`, la formula esplicita, la funzione
theta). Questo file dice che cosa è vero, che cosa abbiamo verificato, e dove
l'idea smette di essere banale.

---

## 1. La precisazione che rende l'idea vera

Detta alla lettera, "scomponibili in numeri complessi" è troppo facile: in ℂ
(che è un campo) *ogni* numero non nullo divide ogni altro, e
`5 = √5 · √5 = (5/2) · 2`. Dentro un campo la parola "primo" non significa
nulla.

"Primo" non è una proprietà di un numero: è una proprietà di un numero
**dentro un anello di interi**. L'idea diventa matematica quando si sceglie
l'anello. La scelta più naturale: gli **interi di Gauss**

    ℤ[i] = { a + bi : a, b ∈ ℤ }.

Lì dentro c'è ancora divisione con resto, quindi fattorizzazione unica, quindi
ha senso chiedersi chi è primo. E la risposta cambia:

| primo `p` | destino in ℤ[i] | esempio |
|---|---|---|
| `p = 2` | **ramifica**: un solo primo, al quadrato | `2 = −i·(1+i)²` |
| `p ≡ 1 (mod 4)` | **si spezza** in due primi distinti | `5 = (2+i)(2−i)`, `13 = (3+2i)(3−2i)` |
| `p ≡ 3 (mod 4)` | **inerte**: resta primo | `3, 7, 11, 19, 23, …` |

"Si spezza" equivale a "è somma di due quadrati": `p = a² + b² = (a+bi)(a−bi)`
(teorema di Fermat). Quindi: **metà** dei primi smette di essere indivisibile,
l'altra metà no. E i pezzi (`2+i`, `3+2i`, …) sono a loro volta indivisibili
*in ℤ[i]*: gli atomi non spariscono, cambiano.

## 2. Che cosa abbiamo verificato

### Lean — `numeriprimi/Numeriprimi/Gaussiani.lean` (zero `sorry`)

Tutto verificato dal kernel; gli assiomi sono solo i tre standard
(`verifica.lean`).

- `cinque_si_spezza`, `tredici_si_spezza`, `due_ramifica`: i calcoli concreti.
- `legge_di_decomposizione`: per ogni primo `p`, `p` resta primo in ℤ[i] ⟺
  `p ≡ 3 (mod 4)`; `p = π·π̄` con `π` primo di Gauss ⟺ `p ≢ 3 (mod 4)`.
- `fattori_non_associati`: per `p` dispari i due fattori sono primi *diversi*
  (vero spezzamento); per `p = 2` coincidono a meno di unità
  (`uno_piu_i_associato_al_coniugato`): ramificazione.
- `infiniti_primi_inerti`, `infiniti_primi_che_si_spezzano`: entrambi i destini
  capitano infinite volte. Il primo usa direttamente `infiniti_primi_4k_piu_3`
  di `Contributi.lean`: i "primi 4k+3" erano già, senza saperlo, i primi che
  resistono in ℤ[i].
- `nessun_atomo_assoluto`: nell'anello di **tutti** gli interi algebrici
  (dentro ℂ) **non esiste alcun elemento irriducibile**: ogni `x` è il quadrato
  di un altro intero algebrico. È la forma più forte, e vera, dell'idea.

Cosa viene da Mathlib e cosa è nostro: il teorema dei due quadrati e il
criterio "`p` primo in ℤ[i] ⟺ `p ≡ 3 (mod 4)`" sono in Mathlib. Nostri sono il
passaggio "norma prima ⟹ primo di Gauss", la forma `p = π·π̄` con `π` primo,
la non-associazione dei fattori, gli enunciati "infinite volte" e
`nessun_atomo_assoluto`.

### Python — `esperimenti/primi_gaussiani.py`

- Spezza ogni `p ≡ 1 (mod 4)` in modo **costruttivo** (radice di −1 mod `p`,
  poi algoritmo di Euclide in ℤ[i]): tutti i 39 175 primi di quel tipo sotto
  10⁶ decomposti; nessuno dei 39 322 primi `≡ 3 (mod 4)` è somma di due
  quadrati (forza bruta).
- Fattorizzazione unica: 20 000 interi di Gauss casuali fattorizzati e
  ricomposti.
- `r₂(n) = 4·Σ_{d|n} χ₄(d)` per ogni `n ≤ 10⁶`: contare i punti del reticolo su
  un cerchio (geometria) = sommare un carattere sui divisori (aritmetica).
- `ζ_{ℚ(i)}(2) = ζ(2)·L(2,χ₄) = 1.5067030099` in tre modi: somma sul reticolo,
  prodotto di Eulero per tipo di primo, valore esatto `π²/6 · G`.
- `∏_p (1 − χ₄(p)/p)⁻¹ → π/4`: con i primi fino a 10⁶ l'errore è 1.7·10⁻⁶.
- Gara di Chebyshev: gli inerti sono avanti per il 99.52% degli `x ≤ 10⁶`;
  primo sorpasso a `x = 26861`.

### Python — `esperimenti/formula_esplicita_gaussiana.py`

- Trova i primi 203 zeri di `L(s,χ₄)` (primo zero: `γ₁ = 6.020949…`) come cambi
  di segno di una funzione reale sulla retta critica; il conteggio coincide con
  quello atteso nella striscia (203 contro 203.15): **fino ad altezza 300 sono
  tutti su Re = 1/2**. (Verifica numerica in virgola mobile, non una
  dimostrazione rigorosa con aritmetica a intervalli.)
- Ricostruisce `ψ(x,χ₄) = Σ χ₄(pᵐ) log p` — la scala che **sale** sui primi che
  si spezzano e **scende** sugli inerti — sommando le onde di quegli zeri.
- Spiega il vantaggio degli inerti: la gara pesata, divisa per `√x`, oscilla
  attorno a **1**, non attorno a 0, e gli zeri ne riproducono le oscillazioni
  (scarto medio 0.08 per `x ≥ 10⁴`).

## 3. La lettura: il prodotto di Eulero "sa" come si spezza ogni primo

La zeta di ℤ[i] conta gli interi di Gauss per norma. La fattorizzazione unica
in ℤ[i] le dà un prodotto di Eulero sui primi di Gauss; raggruppandoli per
primo razionale:

    ζ_{ℚ(i)}(s) =  (1 − 2⁻ˢ)⁻¹ · ∏_{p≡1 (4)} (1 − p⁻ˢ)⁻² · ∏_{p≡3 (4)} (1 − p⁻²ˢ)⁻¹
                =  ζ(s) · L(s, χ₄)

- si spezza → due primi di norma `p` → fattore `(1 − p⁻ˢ)⁻²`;
- inerte → un primo di norma `p²` → fattore `(1 − p⁻²ˢ)⁻¹`;
- ramifica → un primo di norma 2.

Il carattere `χ₄` (`+1` se si spezza, `−1` se inerte) è **tutta** l'informazione
nuova. Conseguenze, ognuna verificata sopra:

1. `L(1,χ₄) = π/4 ≠ 0` ⟹ i due destini hanno densità 1/2 e 1/2 (Dirichlet).
   Il valore `π/4` è l'area del cerchio: è la formula del numero di classi per
   ℚ(i), e dice che ℤ[i] ha fattorizzazione unica.
2. `L(s,χ₄)` non ha polo in `s = 1` ⟹ `ψ(x,χ₄)` non ha termine principale:
   restano solo le onde degli zeri, di ampiezza `x^{Re ρ}`.
3. Il quadrato di ogni primo è `≡ 1 (mod 4)`. In `ψ(x,χ₄)` i quadrati contano
   come "+", ma non sono primi: tolti quelli, ai primi veri resta uno
   sbilanciamento di `−√x`. Ecco perché gli inerti sono quasi sempre avanti
   (Chebyshev 1853; Rubinstein–Sarnak 1994: sotto GRH e indipendenza lineare
   degli zeri, nel 99.59% dei casi in densità logaritmica). Nel linguaggio di
   ℤ[i]: un primo inerte "pesa" `p²`, non `p`.

## 4. I tre test di sanità

1. **Da dove esce 1/2?** Dall'equazione funzionale di `ζ_{ℚ(i)}`, che ha la
   stessa origine di quella di ζ: la sua funzione theta è `θ(t)²`, la somma di
   `e^{−π(a²+b²)t}` su ℤ² invece che su ℤ, e `θ(1/t)² = t·θ(t)²`. È la
   `theta_equazione_funzionale.py` in dimensione 2.
2. **Dove entra il prodotto di Eulero?** È la fattorizzazione unica in ℤ[i].
   Dove la fattorizzazione unica fallisce (vedi §5) il prodotto va fatto sugli
   *ideali* primi.
3. **È definito senza conoscere i primi?** Sì: `r₂(n)` conta punti di un
   reticolo su un cerchio, e gli zeri di `L(s,χ₄)` si calcolano dalla serie
   `1 − 3⁻ˢ + 5⁻ˢ − …`. I primi escono dopo.

## 5. Perché non avvicina RH (e che cosa dà invece)

`ζ_{ℚ(i)} = ζ · L(χ₄)`: gli zeri della zeta di Gauss sono gli zeri di ζ **più**
quelli di `L(s,χ₄)`. Spezzare i primi non semplifica RH: la raddoppia (RH per
`ζ_{ℚ(i)}` ⟺ RH per ζ **e** GRH per `χ₄`). Non è un caso isolato: per ogni
estensione di Galois `K` di ℚ la zeta `ζ_K` è ζ per una funzione intera
(Aramata–Brauer), quindi porta con sé tutti gli zeri di ζ più altri. In
generale è la congettura di Dedekind, ancora aperta.

Quello che l'idea dà è un cambio di domanda. Gli atomi dipendono dall'anello:

- in ℤ[i] si spezzano i `p ≡ 1 (mod 4)`; in ℤ[ω] (`ω³ = 1`) i `p ≡ 1 (mod 3)`;
  in ℤ[√2] i `p ≡ ±1 (mod 8)`. Ogni primo si spezza in infiniti anelli e resta
  inerte in infiniti altri;
- in ℤ[√−5] la fattorizzazione unica **fallisce**:
  `6 = 2·3 = (1+√−5)(1−√−5)`. È qui che l'idea ingenua si rompe davvero e
  bisogna passare dai numeri agli **ideali** (Kummer, Dedekind);
- al limite, tra tutti gli interi algebrici, **non resta nessun atomo**
  (`nessun_atomo_assoluto`).

Ciò che sopravvive a tutti i cambi di anello non sono i primi, ma la **legge
con cui si spezzano**. Per ℤ[i] la legge è una congruenza (mod 4). Per tutte le
estensioni abeliane di ℚ è ancora una congruenza (teoria dei corpi di classe).
Per le non abeliane non lo è più: per `x³ − 2` la legge è scritta nei
coefficienti di una forma modulare. Capire quella legge in generale è il
programma di Langlands. È lì, non in RH, che porta questa idea.

## 6. Prossimi passi possibili

1. **Dove l'idea si rompe:** ℤ[√−5], fattorizzazione non unica, numero di
   classi. Esperimento: contare le fattorizzazioni distinte; il numero di classi
   esce di nuovo da un valore `L(1,χ)`.
2. **Un'altra legge:** gli interi di Eisenstein ℤ[ω] (reticolo esagonale,
   `p = a² − ab + b²`), con lo stesso schema Lean + Python. Confronto delle due
   "gare".
3. **La prima legge non abeliana:** come si spezza `p` nel campo di `x³ − 2`.
   Tre destini invece di due, con densità 1/6, 1/2, 1/3 (Chebotarev). Il caso
   1/2 è ancora una congruenza (`p ≡ 2 mod 3`); gli altri due no: nessuna
   congruenza su `p` li distingue.
4. **Lean:** enunciare e dimostrare `r₂(n) = 4·Σ_{d|n} χ₄(d)`, cioè
   `ζ_{ℚ(i)} = ζ·L(χ₄)` coefficiente per coefficiente. Da controllare prima che
   cosa esiste già in Mathlib.
