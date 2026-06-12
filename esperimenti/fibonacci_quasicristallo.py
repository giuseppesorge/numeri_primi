# La proposta di Dyson (2009): gli zeri della zeta come quasicristallo.
#
# Un quasicristallo 1D e' un insieme di punti aperiodico la cui "diffrazione"
# |sum_n exp(i k x_n)|^2 mostra picchi netti (spettro puramente puntiforme).
#
# - Il quasicristallo di Fibonacci: punti x_n = floor(n*phi), phi = sezione
#   aurea. E' IL quasicristallo per antonomasia: aperiodico, picchi netti
#   alle frequenze legate a phi.
# - Gli zeri della zeta: SE vale RH, la formula esplicita dice che la
#   "diffrazione" degli zeri ha picchi esattamente in k = log(p^m).
#   Dyson: classificare tutti i quasicristalli 1D -> riconoscere tra essi
#   quello degli zeri -> dimostrare RH.
#
# Qui calcoliamo le due diffrazioni fianco a fianco.

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpmath import zetazero

fig, axes = plt.subplots(1, 2, figsize=(16, 6))

# ---- 1. Diffrazione del quasicristallo di Fibonacci ----
phi = (1 + np.sqrt(5)) / 2
N = 3000
xs = np.floor(np.arange(1, N + 1) * phi)          # sequenza di Beatty di phi
ks = np.linspace(0.1, 8, 6000)
diff_fib = np.abs(np.exp(1j * np.outer(ks, xs)).sum(axis=1))**2 / N

ax = axes[0]
ax.plot(ks, diff_fib, lw=0.7, color="#1a6b1a")
# picchi teorici: k = 2*pi*(m + m'*phi)/(phi+2), combinazioni intere
peaks = sorted({2 * np.pi * (m + mp * phi) / (phi + 2)
                for m in range(-3, 7) for mp in range(-3, 7)})
for k0 in peaks:
    if 0.1 < k0 < 8:
        ax.axvline(k0, color="crimson", lw=0.5, ls="--", alpha=0.5)
ax.set_title("Quasicristallo di FIBONACCI: punti ⌊n·φ⌋\n"
             "diffrazione con picchi alle frequenze auree (linee rosse)")
ax.set_xlabel("k"); ax.set_ylabel("intensità")

# ---- 2. "Diffrazione" degli zeri della zeta ----
NZ = 150
gammas = np.array([float(zetazero(j).imag) for j in range(1, NZ + 1)])
ts = np.linspace(0.3, 3.3, 6000)
diff_zeta = np.abs(np.exp(1j * np.outer(ts, gammas)).sum(axis=1))**2 / NZ

ax = axes[1]
ax.plot(ts, diff_zeta, lw=0.7, color="#1a1a72")
primepows = [(2,1),(3,1),(2,2),(5,1),(7,1),(2,3),(3,2),(11,1),(13,1),(2,4),
             (17,1),(19,1),(23,1),(5,2),(3,3)]
for p, m in primepows:
    k0 = m * np.log(p)
    if 0.3 < k0 < 3.3:
        ax.axvline(k0, color="crimson", lw=0.5, ls="--", alpha=0.6)
        ax.text(k0, diff_zeta.max()*0.97, f"log {p}{'^'+str(m) if m>1 else ''}",
                rotation=90, ha="right", va="top", fontsize=7, color="crimson")
ax.set_title("Quasicristallo degli ZERI DI ZETA (primi %d zeri)\n"
             "diffrazione con picchi in k = log(pᵐ) — le potenze dei primi" % NZ)
ax.set_xlabel("k"); ax.set_ylabel("intensità")

plt.tight_layout()
plt.savefig("fibonacci_vs_zeta_quasicristallo.png", dpi=110)
print("salvato: fibonacci_vs_zeta_quasicristallo.png")
