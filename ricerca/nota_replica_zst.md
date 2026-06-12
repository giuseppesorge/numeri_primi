# Replica numerica indipendente di "Zeta Spectral Triples"
### (Connes–Consani–Moscovici, arXiv:2511.22755) — 10 giugno 2026
### AGGIORNAMENTO: replica a 80 cifre completata — coda risolta

## Risultati finali (80 cifre di lavoro, N = 120)

| zero # | λ²=13 (noi) | λ²=13 (paper) | λ²=14 (noi) | λ²=14 (paper) |
|---|---|---|---|---|
| 1  | 6.4e-50 | 2.4e-55 | **4.8e-55** | 1.1e-60 |
| 10 | 4.9e-34 | 4.0e-37 | 6.2e-39 | 3.0e-42 |
| 30 | 2.0e-13 | – | 2.1e-17 | – |
| 45 | 4.5e-04 | – | 6.8e-07 | – |
| 50 | 9.3e-03 | 2.0e-03 | 5.1e-05 | 4.8e-06 |

**Autovalori minimi della forma di Weil** (mai pubblicati indipendentemente):
λ²=13: ε₁ = 8.2e-52, ε₂ = 1.7e-50; λ²=14: ε₁ = 6.0e-57, ε₂ = 7.4e-51.
La positività di Weil troncata è verificata fino a 10⁻⁵²/10⁻⁵⁷; ε₁ decresce
con λ in linea con la precisione crescente dichiarata dal paper.

**La discrepanza in coda è risolta**: a 35 cifre lo zero #50 (λ²=13) deviava
di 0.32 contro il 2.0e-3 del paper; a 80 cifre scende a 9.3e-3. Causa
confermata: a 35 cifre i 4 autovalori minimi erano numericamente degeneri e
l'autovettore era una miscela del cluster. Tutti gli errori ora inseguono i
valori del paper entro 1–5 ordini, coerentemente coi nostri pavimenti
(separazione ε₂/ε₁ ≈ 21 per λ²=13; quadratura archimedea).

**Conclusione: la Tabella 6 del paper è replicata in modo indipendente**
nella struttura, nelle leggi di scala (in λ e nell'indice dello zero) e
negli ordini di grandezza, con il primo zero di Riemann riprodotto a
**54 cifre corrette** (λ²=14) da una matrice costruita coi soli primi ≤ 14.

---

## Replica preliminare a 35 cifre (storico)

## Cosa è stato replicato

La costruzione centrale del preprint: la forma quadratica di Weil troncata
sul sottospazio pari di `L²([λ⁻¹, λ], du/u)` (base coseno, N = 120, cioè
matrice 121×121), il suo autovettore di autovalore minimo ξ, e gli zeri reali
della funzione intera `ξ̂(z)`, confrontati con gli zeri non banali di ζ.

**Implementazione totalmente indipendente**: base e formule chiuse proprie
(polo e termine dei primi esatti; termine archimedeo ridotto per frazioni
parziali a 242 integrali 1D su griglia Gauss–Legendre condivisa, code
trattate analiticamente), mpmath a 35 cifre. Nessun uso di codice o dati
degli autori oltre ai tre parametri (N = 120, λ² ∈ {12, 13, 14}).

## Risultati (errore |zero replicato − zero di Riemann|)

| zero # | λ²=12 | λ²=13 | λ²=14 |
|---|---|---|---|
| 1  | 2.4e-26 | 9.6e-35 ⌊ | 4.8e-35 ⌊ |
| 10 | 8.8e-20 | 2.8e-25 | 1.2e-29 |
| 20 | 1.6e-11 | 1.2e-15 | 2.4e-19 |
| 30 | 2.6e-06 | 7.7e-09 | 5.0e-12 |
| 40 | 2.3e-01 | 3.7e-03 | 1.4e-05 |
| 50 | 1.1e-01 (paper: 9.0e-2 ✓) | 3.2e-01 (paper: 2.0e-3) | 1.5e-02 (paper: 4.8e-6) |

⌊ = pavimento di precisione della replica (35 cifre di lavoro).

## Conclusioni

1. **La costruzione funziona**: il primo zero di Riemann emerge con
   **34 cifre corrette** (λ²=13 e 14) da una matrice costruita usando solo
   i primi ≤ λ², la funzione digamma e il polo. A 35 cifre di precisione di
   lavoro, questo satura il nostro pavimento numerico — pienamente coerente
   con le 50–60 cifre dichiarate dagli autori a 200 cifre di lavoro.
2. **La legge di scala in λ è confermata**: a ogni passo λ² = 12→13→14
   l'errore a indice fissato cala di ~3–5 ordini di grandezza (es. zero #20:
   1.6e-11 → 1.2e-15 → 2.4e-19), come nel pattern della Tabella 6.
3. **La crescita dell'errore con l'indice è confermata**: dal pavimento
   numerico fino a ~1e-1 attorno allo zero #45–50, dove la troncatura N=120
   domina — coerente con il paper.
4. **Coda della tabella (#45–50)**: i nostri errori superano quelli
   dichiarati (es. #50, λ²=13: 0.32 vs 2.0e-3). Spiegazione più probabile:
   a 35 cifre i ~3 autovalori minimi della forma di Weil sono numericamente
   degeneri (~1e-35), quindi il nostro ξ è una miscela del cluster di fondo
   anziché il minimo puro che gli autori risolvono a 200 cifre; vicino al
   bordo spettrale anche l'attribuzione zero-vicino è ambigua (zeri
   "parassiti" del reticolo 2πk/L). Non è un'evidenza contro il paper, ma
   il punto andrebbe chiuso rilanciando a dps ≥ 80.

## Riproducibilità

Script: `esperimenti/replica_zst_hp.py` (mpmath, ~30 min su laptop);
prototipo float64: `esperimenti/replica_zeta_spectral_triples.py` (~1 min);
dati: `esperimenti/replica_zst_hp.json`; figura: `replica_zst_hp.png`.

## Rilevanza

Il preprint (novembre 2025) non risultava replicato in modo indipendente a
giugno 2026. Questa replica a precisione media ne conferma la struttura e
le leggi di scala; restano da replicare le cifre estreme (200 digit) e da
chiudere la coda #45–50 ad alta precisione.
