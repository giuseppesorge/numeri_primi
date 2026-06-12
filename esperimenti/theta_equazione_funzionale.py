"""
Passo B (Tappa 0) — Il motore dell'equazione funzionale di zeta: la funzione theta.

Obiettivo di studio della Tappa 0 (Stein-Shakarchi) e' dimostrare l'EQUAZIONE
FUNZIONALE di zeta:  xi(s) = xi(1-s),  dove  xi(s) = (1/2) s(s-1) pi^{-s/2}
Gamma(s/2) zeta(s)  e' la "zeta completata". E' la simmetria s <-> 1-s, cioe' la
simmetria attorno alla retta critica Re = 1/2.

Da dove ESCE quella simmetria? Da una sola identita' quasi magica, la
trasformazione modulare della funzione theta di Jacobi:

        theta(1/t) = sqrt(t) * theta(t),     theta(t) = sum_{n in Z} e^{-pi n^2 t}

(conseguenza della sommatoria di Poisson). Riemann (1859) collega zeta a theta:

        pi^{-s/2} Gamma(s/2) zeta(s) = (1/2) integral_0^inf (theta(t)-1) t^{s/2} dt/t

Spezzando l'integrale in [0,1] e [1,inf] e usando theta(1/t)=sqrt(t)theta(t) per
ribaltare il primo pezzo, l'integrale diventa MANIFESTAMENTE simmetrico in
s <-> 1-s. Ecco perche' 1/2 e' speciale: e' l'asse di quella simmetria. Questo
collega direttamente a cio' che abbiamo gia' visto (le onde di ampiezza x^{Re rho}).

Qui VEDIAMO i due fatti prima di studiarne la dimostrazione:
  Pannello A: theta(1/t) e sqrt(t) theta(t) coincidono.
  Pannello B: xi(sigma) e' simmetrica attorno a sigma = 1/2.
"""

import numpy as np
import matplotlib.pyplot as plt
from mpmath import mp, mpf, mpc, exp, pi, sqrt, gamma, zeta

mp.dps = 30


def theta(t):
    """theta(t) = sum_{n in Z} e^{-pi n^2 t}  (somma troncata, decadimento veloce)."""
    t = mpf(t)
    return mpf(1) + 2 * sum(exp(-pi * n * n * t) for n in range(1, 80))


def xi(s):
    """zeta completata: xi(s) = (1/2) s(s-1) pi^{-s/2} Gamma(s/2) zeta(s).
    E' intera e soddisfa xi(s) = xi(1-s). Nei punti s=0,-2,-4,... il prodotto
    ingenuo fa 0*inf (zero banale di zeta contro polo di Gamma): li saltiamo."""
    s = mpc(s)
    try:
        return mpf(1) / 2 * s * (s - 1) * pi ** (-s / 2) * gamma(s / 2) * zeta(s)
    except ValueError:
        return mpf('nan')


fig, (axA, axB) = plt.subplots(1, 2, figsize=(14, 6))

# ----------------------------------------------------------------------------
# Pannello A: l'identita' modulare theta(1/t) = sqrt(t) theta(t)
# ----------------------------------------------------------------------------
ts = np.linspace(0.25, 4.0, 200)
lhs = np.array([float(theta(1.0 / t)) for t in ts])          # theta(1/t)
rhs = np.array([float(sqrt(mpf(t)) * theta(t)) for t in ts])  # sqrt(t) theta(t)

axA.plot(ts, rhs, color="navy", lw=2.5, label=r"$\sqrt{t}\,\theta(t)$")
axA.plot(ts[::6], lhs[::6], "o", color="crimson", ms=6,
         label=r"$\theta(1/t)$  (punti)")
axA.axvline(1.0, color="0.7", ls=":", lw=1)
axA.set_title(r"Identita' modulare di Jacobi:  $\theta(1/t)=\sqrt{t}\,\theta(t)$"
              "\n(il motore dell'equazione funzionale)")
axA.set_xlabel("t"); axA.set_ylabel("valore")
axA.legend(fontsize=10); axA.grid(alpha=0.25)

# ----------------------------------------------------------------------------
# Pannello B: xi(sigma) reale -> simmetria attorno a sigma = 1/2
# ----------------------------------------------------------------------------
sig = np.linspace(-1.95, 2.95, 241)  # simmetrica attorno a 0.5, evita i poli s=0,-2
xis = np.array([float(xi(mpc(s, 0)).real) for s in sig])

axB.plot(sig, xis, color="seagreen", lw=2.5, label=r"$\xi(\sigma)$ (zeta completata)")
axB.axvline(0.5, color="crimson", ls="--", lw=1.6, label=r"asse $\sigma=1/2$")
# evidenzia la simmetria: xi(sigma) vs xi(1-sigma) coincidono
axB.plot(sig, np.array([float(xi(mpc(1 - s, 0)).real) for s in sig]),
         color="orange", lw=1.0, ls=":", label=r"$\xi(1-\sigma)$ (sovrapposta)")
axB.set_title(r"Equazione funzionale:  $\xi(s)=\xi(1-s)$"
              "\nsimmetria perfetta attorno a Re$=1/2$")
axB.set_xlabel(r"$\sigma$ (asse reale)"); axB.set_ylabel(r"$\xi(\sigma)$")
axB.legend(fontsize=9); axB.grid(alpha=0.25)

fig.suptitle("Tappa 0 — l'equazione funzionale di zeta e la sua sorgente "
             "(funzione theta)", fontsize=13)
fig.tight_layout(rect=(0, 0, 1, 0.95))
out = "theta_equazione_funzionale.png"
fig.savefig(out, dpi=130)
print(f"Figura salvata: {out}")

# ----------------------------------------------------------------------------
# Controllo numerico stampato
# ----------------------------------------------------------------------------
print("\nVerifica theta(1/t) = sqrt(t) theta(t):")
for t in [0.3, 1.0, 3.0]:
    d = abs(theta(1 / t) - sqrt(mpf(t)) * theta(t))
    print(f"  t={t}: scarto = {float(d):.2e}")
print("\nVerifica xi(s) = xi(1-s):")
for s in [-1.0, 0.3, 2.0]:
    d = abs(xi(s) - xi(1 - s))
    print(f"  s={s}: scarto = {float(d):.2e}")
print("\nE il primo zero non banale: xi(1/2 + 14.134725 i) =",
      f"{complex(xi(mpc(0.5, 14.134725))):.2e}  (~0: e' uno zero di zeta)")
