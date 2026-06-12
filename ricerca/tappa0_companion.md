# Tappa 0 — Compagno di studio: dall'analisi complessa all'equazione funzionale di ζ

**Testo:** Stein & Shakarchi, *Complex Analysis* (Princeton Lectures II).
**Obiettivo / test di uscita:** dimostrare da solo, su carta, l'equazione
funzionale di ζ, e spiegare perché gli zeri banali stanno in −2, −4, −6, …
**Stima onesta:** 3–6 mesi part-time. Non è una corsa: ogni mattone serve dopo.

Questo file è la **mappa**: ti dice *dove porta* ogni capitolo, così non studi
alla cieca. Il punto d'arrivo l'abbiamo già *visto* in
`esperimenti/theta_equazione_funzionale.py` — qui impari a *dimostrarlo*.

---

## La catena logica (il filo da tenere sempre in testa)

L'equazione funzionale ξ(s) = ξ(1−s), con ξ(s) = ½·s(s−1)·π^(−s/2)·Γ(s/2)·ζ(s),
si raggiunge in 5 mattoni. Studia in quest'ordine:

1. **Olomorfia e integrale di Cauchy** (S-S cap. 1–2).
   *Perché serve:* è il linguaggio. Una funzione olomorfa è rigidissima — il
   valore su un cerchietto determina tutto. Da qui continuazione analitica:
   ζ esiste oltre Re>1 in **un solo modo**.
   *Checkpoint:* enuncia e usa la formula integrale di Cauchy; spiega perché
   due funzioni olomorfe che coincidono su un segmento coincidono ovunque.

2. **Zeri, poli, residui; il principio dell'argomento** (S-S cap. 3).
   *Perché serve:* gli "zeri ρ" delle nostre onde sono *questi* zeri. Il
   principio dell'argomento conta zeri e poli con un integrale — è l'ossatura
   della formula di Riemann–von Mangoldt che useremo nella Tappa 1.
   *Checkpoint:* conta gli zeri di una funzione in una regione via ∮ f'/f.

3. **La funzione Γ** (S-S cap. 6, prima metà).
   *Perché serve:* Γ(s/2) è il "fattore archimedeo" di ξ — la zeta del posto
   all'infinito (lo rivedremo come Γ_∞ nella Tappa 2, adeli). I suoi poli in
   s = 0, −2, −4, … sono *esattamente* gli zeri banali di ζ: ξ è intera perché
   poli di Γ e zeri banali di ζ si **cancellano**. (Nel nostro grafico li
   abbiamo saltati come 0·∞ — ecco perché.)
   *Checkpoint:* Γ(s+1)=sΓ(s); continuazione a tutto ℂ; dove sono i poli e
   perché Γ non si annulla mai.

4. **La funzione θ e la sommatoria di Poisson** (S-S cap. 4 per Poisson;
   θ è negli esercizi/cap. 6).
   *Perché serve:* è **il motore**. L'identità θ(1/t)=√t·θ(t) — quella dei
   punti rossi sulla curva blu nel nostro grafico — viene dalla sommatoria di
   Poisson applicata alla gaussiana (che è autoduale per Fourier: da qui *esce*
   il ½, come esponente di √t). Senza questa identità non c'è simmetria s↔1−s.
   *Checkpoint:* deriva θ(1/t)=√t·θ(t) da Poisson; di' dove entra
   l'autodualità della gaussiana.

5. **La rappresentazione integrale e il colpo finale** (S-S cap. 6, seconda metà).
   *Perché serve:* è il montaggio. Si parte da
   π^(−s/2)Γ(s/2)ζ(s) = ½∫₀^∞ (θ(t)−1) t^(s/2) dt/t, si spezza l'integrale in
   [0,1]∪[1,∞), si **ribalta** [0,1] con θ(1/t)=√t·θ(t), e l'espressione
   risultante è palesemente invariante per s↔1−s. Fine: ξ(s)=ξ(1−s).
   *Checkpoint = TEST DI USCITA:* rifai questo conto da zero, senza guardare.

---

## Come si aggancia a ciò che abbiamo già costruito

- Gli **zeri ρ** che davano le onde in `formula_esplicita.py` sono gli zeri di
  ξ (= zeri non banali di ζ). La simmetria ξ(s)=ξ(1−s) implica che gli zeri sono
  simmetrici attorno a Re=½: se ρ è zero, lo è 1−ρ. **RH dice che coincidono**
  (ρ e 1−ρ sulla stessa retta). Ecco perché ½ è l'asse naturale.
- Il fattore Γ(s/2) e π^(−s/2) sono i "fattori locali all'infinito": nella
  Tappa 2 (Tate) scopriremo che ζ(s) = Γ_∞(s)·∏_p Γ_p(s) e che l'equazione
  funzionale è la formula di Tate. Il nostro `stringhe_adeliche.py` è già lì.

---

## Regole d'igiene (le nostre, da non dimenticare durante lo studio)

- Ogni volta che vedi spuntare ½: chiediti *da dove esce*. (Qui: autodualità
  della gaussiana → √t → asse ½.)
- Diffida di scorciatoie sull'IR finché la Tappa 1 (formula esplicita rigorosa)
  non è solida. Vedi `rapporto_fronte_spettrale.md` per come si fallisce.
- Quando un passo ti è chiaro "a parole" ma non sapresti formalizzarlo, non è
  ancora tuo. Il binario Lean serve proprio a questo controllo.

## Prossimo passo operativo

Quando hai digerito i mattoni 3 e 4 (Γ e θ), torna qui: il colpo finale
(mattone 5) lo montiamo insieme, e se vuoi ne facciamo una verifica numerica
passo-passo dell'integrale spezzato.
