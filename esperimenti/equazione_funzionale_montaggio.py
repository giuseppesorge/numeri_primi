"""
Passo B (Tappa 0) — IL COLPO FINALE: montare l'equazione funzionale di Riemann.

Abbiamo gia' visto (theta_equazione_funzionale.py) i due fatti separati:
l'identita' di Jacobi theta(1/t)=sqrt(t)theta(t) e la simmetria xi(s)=xi(1-s).
Qui li COLLEGHIAMO con il conto di Riemann del 1859, eseguito in cifre, cosi'
si vede COME l'identita' di theta produce la simmetria.

Sia  psi(t) = sum_{n>=1} e^{-pi n^2 t} = (theta(t)-1)/2,  e  la zeta completata
(con poli in s=0,1):

    Lambda(s) := pi^{-s/2} Gamma(s/2) zeta(s) = integral_0^inf psi(t) t^{s/2-1} dt   (Re s>1)

I 4 passi del montaggio:
  1) spezza l'integrale:  int_0^inf = int_0^1 + int_1^inf
  2) nel pezzo [0,1] poni t = 1/u  ->  diventa un integrale su [1,inf] di psi(1/u)
  3) usa la trasformazione di theta:  psi(1/u) = (sqrt(u)-1)/2 + sqrt(u) psi(u)
     (e' theta(1/u)=sqrt(u)theta(u) riscritta con psi)
  4) i pezzi elementari danno -1/s + 1/(s-1); il resto si fonde col pezzo
     [1,inf] in un integrale SIMMETRICO in s <-> 1-s:

    Lambda(s) = -1/s + 1/(s-1) + integral_1^inf psi(t) ( t^{s/2-1} + t^{(1-s)/2-1} ) dt

Sia la parte coi poli  -1/s+1/(s-1)  sia l'integrale sono INVARIANTI per
s <-> 1-s. Quindi Lambda(s)=Lambda(1-s), e xi(s)=(1/2)s(s-1)Lambda(s)=xi(1-s).
Ecco perche' 1/2 e' l'asse: nasce dal sqrt nell'identita' di theta.
"""

import numpy as np
import matplotlib.pyplot as plt
from mpmath import mp, mpf, mpc, exp, pi, gamma, zeta, quad, inf

mp.dps = 30


def psi(t):
    """psi(t) = sum_{n>=1} e^{-pi n^2 t}."""
    return mp.nsum(lambda n: exp(-pi * n * n * t), [1, inf])


def Lambda_diretta(s):
    """Lambda(s) = pi^{-s/2} Gamma(s/2) zeta(s) (definizione)."""
    s = mpc(s)
    return pi ** (-s / 2) * gamma(s / 2) * zeta(s)


def parte_poli(s):
    s = mpc(s)
    return -1 / s + 1 / (s - 1)


def parte_integrale(s):
    s = mpc(s)
    return quad(lambda t: psi(t) * (t ** (s / 2 - 1) + t ** ((1 - s) / 2 - 1)),
                [1, inf])


def Lambda_riemann(s):
    """Lambda dalla formula di Riemann (integrale spezzato + theta)."""
    return parte_poli(s) + parte_integrale(s)


# ----------------------------------------------------------------------------
# 1) Verifica numerica del montaggio
# ----------------------------------------------------------------------------
print("=== Il montaggio funziona? Lambda_diretta(s) =?= formula di Riemann ===")
print(f"{'s':>20} | {'|diretta - Riemann|':>20} | {'|L(s) - L(1-s)|':>18}")
print("-" * 66)
for s in [mpf(2), mpf(3), mpc(0.5, 14.134725), mpc(3, 5), mpc(0.25, 6)]:
    a = Lambda_diretta(s)
    b = Lambda_riemann(s)
    sym = abs(Lambda_riemann(s) - Lambda_riemann(1 - s))
    print(f"{str(s):>20} | {float(abs(a-b)):>20.2e} | {float(sym):>18.2e}")
print("\nLo scarto di simmetria e' ZERO esatto: la formula di Riemann e'")
print("MANIFESTAMENTE simmetrica in s <-> 1-s, non lo e' per caso numerico.\n")

# ----------------------------------------------------------------------------
# 2) Figura: ogni pezzo separatamente e' simmetrico attorno a sigma=1/2
# ----------------------------------------------------------------------------
fig, (axA, axB) = plt.subplots(1, 2, figsize=(14, 6))

# Parte coi poli: -1/sigma + 1/(sigma-1), sull'asse reale, evitando i poli 0 e 1
sig = np.linspace(-2.0, 3.0, 600)
mask = (np.abs(sig) > 0.06) & (np.abs(sig - 1) > 0.06)
P = np.where(mask, -1.0 / sig + 1.0 / (sig - 1), np.nan)
Pmir = np.where(mask, -1.0 / (1 - sig) + 1.0 / ((1 - sig) - 1), np.nan)
axA.plot(sig, P, color="navy", lw=2.4, label=r"$-1/\sigma + 1/(\sigma-1)$")
axA.plot(sig, Pmir, color="orange", lw=1.0, ls=":", label=r"lo stesso in $1-\sigma$")
axA.axvline(0.5, color="crimson", ls="--", lw=1.4, label=r"asse $\sigma=1/2$")
axA.set_ylim(-12, 12)
axA.set_title("Parte coi poli\n(simmetrica per $s\\leftrightarrow 1-s$)")
axA.set_xlabel(r"$\sigma$"); axA.set_ylabel("valore")
axA.legend(fontsize=9, loc="upper right"); axA.grid(alpha=0.25)

# Parte integrale, sull'asse reale
sig2 = np.linspace(-2.0, 3.0, 120)
I = np.array([float(parte_integrale(mpc(s, 0)).real) for s in sig2])
Imir = np.array([float(parte_integrale(mpc(1 - s, 0)).real) for s in sig2])
axB.plot(sig2, I, color="seagreen", lw=2.4, label=r"$\int_1^\infty \psi(t)(t^{s/2-1}+t^{(1-s)/2-1})dt$")
axB.plot(sig2, Imir, color="orange", lw=1.0, ls=":", label=r"lo stesso in $1-\sigma$")
axB.axvline(0.5, color="crimson", ls="--", lw=1.4, label=r"asse $\sigma=1/2$")
axB.set_title("Parte integrale\n(simmetrica per $s\\leftrightarrow 1-s$)")
axB.set_xlabel(r"$\sigma$"); axB.set_ylabel("valore")
axB.legend(fontsize=8, loc="upper center"); axB.grid(alpha=0.25)

fig.suptitle("Il colpo finale: Lambda(s)=Lambda(1-s) perche' OGNI pezzo della "
             "formula di Riemann e' simmetrico attorno a 1/2", fontsize=12)
fig.tight_layout(rect=(0, 0, 1, 0.94))
out = "equazione_funzionale_montaggio.png"
fig.savefig(out, dpi=130)
print(f"Figura salvata: {out}")
