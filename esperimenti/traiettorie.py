# Tre esperimenti sulle "traiettorie" dei numeri primi
#
# 1. La spirale conica (proiezione dall'alto = spirale di Sacks):
#    i primi si allineano lungo curve quadratiche.
# 2. La traiettoria complessa t ↦ ζ(1/2 + it): la curva costruita
#    dall'interferenza delle spirali dei primi; gli zeri sono i
#    passaggi per l'origine.
# 3. Berry–Keating sperimentale: sommando onde cos(γ·t) sugli zeri γ
#    della zeta emergono picchi esattamente in t = log(p^k), i
#    "periodi delle orbite" del sistema dinamico sconosciuto.

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpmath import mp, zeta, zetazero

mp.dps = 15

def sieve(n):
    is_p = np.ones(n + 1, dtype=bool)
    is_p[:2] = False
    for i in range(2, int(n**0.5) + 1):
        if is_p[i]:
            is_p[i*i::i] = False
    return is_p

fig, axes = plt.subplots(1, 3, figsize=(21, 7))

# ---- 1. Spirale conica (vista dall'alto: spirale di Sacks) ----
N = 20000
n = np.arange(1, N + 1)
r = np.sqrt(n)                      # quota/raggio sul cono
theta = 2 * np.pi * np.sqrt(n)      # avvolgimento
x, y = r * np.cos(theta), r * np.sin(theta)
is_p = sieve(N)[1:]

ax = axes[0]
ax.scatter(x[~is_p], y[~is_p], s=0.2, color="#dddddd")
ax.scatter(x[is_p], y[is_p], s=1.2, color="#1a1a72")
# la traiettoria di Eulero n² + n + 41, ricchissima di primi
ne = np.arange(0, int(np.sqrt(N)) - 1)
ve = ne**2 + ne + 41
ve = ve[ve <= N]
re_, te_ = np.sqrt(ve), 2 * np.pi * np.sqrt(ve)
ax.plot(re_ * np.cos(te_), re_ * np.sin(te_), color="crimson", lw=1.2,
        label="n² + n + 41 (Eulero)")
ax.set_title("1. Numeri 1–20000 sul cono (vista dall'alto)\nblu = primi; "
             "le traiettorie visibili sono polinomi quadratici")
ax.legend(loc="lower right")
ax.set_aspect("equal"); ax.axis("off")

# ---- 2. La traiettoria complessa ζ(1/2 + it) ----
ts = np.linspace(0.1, 50, 2500)
vals = [complex(zeta(complex(0.5, t))) for t in ts]
zx = np.array([v.real for v in vals]); zy = np.array([v.imag for v in vals])

ax = axes[1]
ax.plot(zx, zy, lw=0.8, color="#1a1a72")
ax.plot(0, 0, "o", color="crimson", ms=8, zorder=5)
ax.annotate("ogni passaggio per 0\nè uno zero di ζ", (0, 0),
            textcoords="offset points", xytext=(15, -25), color="crimson")
ax.set_title("2. La traiettoria complessa t ↦ ζ(1/2 + it),  t ∈ [0, 50]\n"
             "interferenza delle spirali p^(-s) di tutti i primi")
ax.set_xlabel("Re"); ax.set_ylabel("Im")
ax.set_aspect("equal"); ax.grid(alpha=0.3)

# ---- 3. I periodi log(p^k) nascosti negli zeri ----
NZ = 120
gammas = np.array([float(zetazero(k).imag) for k in range(1, NZ + 1)])
tt = np.linspace(0.3, 2.6, 4000)
# sovrapposizione delle "onde" degli zeri: picchi attesi in t = log(p^k)
f = np.cos(np.outer(gammas, tt)).sum(axis=0)

ax = axes[2]
ax.plot(tt, -f, lw=0.9, color="#1a1a72")
for pk, lbl in [(2, "log 2"), (3, "log 3"), (4, "log 4"), (5, "log 5"),
                (7, "log 7"), (8, "log 8"), (9, "log 9"), (11, "log 11")]:
    ax.axvline(np.log(pk), color="crimson", lw=0.7, ls="--")
    ax.text(np.log(pk), ax.get_ylim()[1] * 0.0 + (-f).max() * 1.02, lbl,
            rotation=90, ha="right", va="top", color="crimson", fontsize=8)
ax.set_title("3. Onde dei primi %d zeri di ζ: −Σ cos(γ·t)\n"
             "i picchi cadono esattamente in t = log(pᵏ)" % NZ)
ax.set_xlabel("t"); ax.set_ylabel("ampiezza")
ax.grid(alpha=0.3)

plt.tight_layout()
out = "traiettorie_primi.png"
plt.savefig(out, dpi=110)
print("salvato:", out)
print("primi 10 zeri (parte immaginaria):", np.round(gammas[:10], 4))
