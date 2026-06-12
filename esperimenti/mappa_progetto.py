# Mappa visuale del progetto: l'edificio logico formalizzato in Lean,
# con lo stato di ogni mattone certificato dal kernel.

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

VERDE  = "#2e7d32"   # verificato dal kernel
ARANCIO = "#e65100"  # sorry: teorema noto, mai formalizzato
ROSSO  = "#b71c1c"   # sorry: problema del millennio

fig, ax = plt.subplots(figsize=(15, 10))
ax.set_xlim(0, 15); ax.set_ylim(0, 10); ax.axis("off")

def box(x, y, w, h, testo, colore, fs=9):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08",
                 facecolor="white", edgecolor=colore, linewidth=2.2))
    ax.text(x + w/2, y + h/2, testo, ha="center", va="center",
            fontsize=fs, color=colore, weight="bold")

def freccia(x1, y1, x2, y2, colore="#555555", stile="-"):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                 mutation_scale=16, linewidth=1.4, color=colore, linestyle=stile))

# ---- piano terra: i classici (tutti verificati) ----
box(0.4, 0.4, 2.6, 1.0, "infiniti_primi\n(Euclide, da zero)", VERDE)
box(3.4, 0.4, 2.6, 1.0, "bertrand\nprimo in (n, 2n]", VERDE)
box(6.4, 0.4, 2.6, 1.0, "dirichlet\n+ primi 4k+3", VERDE)
box(9.4, 0.4, 2.6, 1.0, "zeta_non_nulla\nsu Re(s) ≥ 1  (PNT)", VERDE)
box(12.2, 0.4, 2.4, 1.0, "zeta_meno_uno\nζ(−1) = −1/12 → D=26", VERDE)

# ---- primo piano: la struttura attorno a RH ----
box(7.0, 2.3, 3.2, 1.0, "striscia_critica\n0 < Re(s) < 1", VERDE)
box(10.6, 2.3, 3.6, 1.0, "simmetria s ↔ 1−s\n(eq. funzionale Λ(1−s)=Λ(s))", VERDE)
freccia(10.7, 0.9, 8.6, 2.3)                       # PNT → striscia
freccia(11.5, 2.8, 10.2, 2.8)                      # simmetria → striscia

# ---- secondo piano: la riduzione chiave ----
box(7.6, 4.2, 5.6, 1.1, "rh_sse_nessuno_zero_a_destra\nRH  ⟺  nessuno zero con Re(s) > 1/2", VERDE, fs=10)
freccia(8.6, 3.3, 9.4, 4.2)
freccia(12.4, 3.3, 11.4, 4.2)

# ---- il varco ----
box(8.2, 6.1, 4.4, 1.1, "nessuno_zero_a_destra\nSORRY — problema del millennio", ROSSO, fs=10)
freccia(10.4, 5.3, 10.4, 6.1, ROSSO)

# ---- la faccia elementare ----
box(1.2, 4.2, 4.6, 1.1, "CriterioLagarias\nσ(n) ≤ Hₙ + e^Hₙ·log Hₙ\n(caso n=1 dimostrato ✓, vale fino a 10⁶)", VERDE, fs=8)
box(1.2, 6.1, 4.6, 1.1, "lagarias_sse_rh\nSORRY — teorema noto (2002),\nmai formalizzato: progetto possibile", ARANCIO, fs=8)
freccia(3.5, 5.3, 3.5, 6.1, ARANCIO)
freccia(5.8, 6.65, 8.2, 6.65, "#777777", "--")

# ---- vetta ----
box(5.6, 8.2, 4.0, 1.2, "RiemannHypothesis\nogni zero non banale ha Re(s) = 1/2", ROSSO, fs=10)
freccia(10.4, 7.2, 8.4, 8.2, ROSSO)
freccia(3.5, 7.2, 6.2, 8.2, ARANCIO)

# legenda
for i, (c, t) in enumerate([(VERDE, "verificato dal kernel di Lean (nessun assioma extra)"),
                            (ARANCIO, "sorry colmabile: matematica nota, non ancora formalizzata"),
                            (ROSSO, "sorry = il problema del millennio (il varco)")]):
    ax.plot(0.5, 9.6 - i*0.45, "s", color=c, ms=12)
    ax.text(0.8, 9.6 - i*0.45, t, fontsize=9, va="center")

ax.set_title("Il progetto 'numeri primi' — edificio logico certificato (build: 3686 job, 0 errori)",
             fontsize=13, weight="bold", pad=14)
plt.tight_layout()
plt.savefig("mappa_progetto.png", dpi=120, bbox_inches="tight")
print("salvato: mappa_progetto.png")
