# numeri_primi

Studio amatoriale ma serio sulla distribuzione dei numeri primi e sull'Ipotesi
di Riemann (RH). Approccio dichiaratamente onesto: formalizzazione in Lean 4 +
Mathlib, esperimenti numerici riproducibili, e studio del fronte di ricerca
reale. Nessuna pretesa di "soluzione": l'obiettivo è capire, formalizzare e
verificare, isolando con chiarezza ciò che resta aperto.

## Struttura

- **`numeriprimi/`** — progetto Lean 4 + Mathlib (toolchain in `lean-toolchain`,
  build con `lake build`). Moduli principali:
  - `Basic.lean` — Euclide da zero, Bertrand, Dirichlet, ζ≠0 su Re≥1, enunciato RH.
  - `RH.lean` — riduzione verificata: RH ⟺ nessuno zero non banale con Re>1/2.
    Unico `sorry` essenziale = `nessuno_zero_a_destra`, cioè il problema aperto.
  - `Stringhe.lean` — ζ(−1) = −1/12.
  - `Contributi.lean` — primi della forma 4k+3.
  - `Lagarias.lean` — criterio di Lagarias (il `sorry` qui è il teorema noto del
    2002, non formalizzato — specie diversa dal `sorry` di RH.lean).
- **`esperimenti/`** — Python 3.12. Spirale di Sacks e traiettorie di ζ
  (`traiettorie.py`), −1/12→D=26 (`stringhe_zeta.py`), modello adelico
  Freund–Witten (`stringhe_adeliche.py`), zeri come quasicristallo
  (`fibonacci_quasicristallo.py`), funzionale di Weil (`positivita_weil.py`),
  e la replica indipendente di *Zeta Spectral Triples* (`replica_zst*.py`).
- **`ricerca/`** — rapporti e note: stato dei fronti RH (Connes–Consani) e
  spettrale, percorso di studio, e le note della replica pubblicata.

## Replica già pubblicata (repo separato)

La replica indipendente di *Zeta Spectral Triples* (arXiv:2511.22755) è
pubblicata a parte, con DOI Zenodo, nel repository
[`zeta-spectral-triples-replication`](https://github.com/giuseppesorge/zeta-spectral-triples-replication).
Qui ne conserviamo gli script e le note come materiale di studio; la versione
citabile resta quella.

## Tre test di sanità per ogni idea

1. Da dove esce il valore 1/2?
2. Dove entra il prodotto di Eulero?
3. È definita senza già conoscere i primi?
