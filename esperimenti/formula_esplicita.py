"""
Passo A — I primi emergono dagli zeri di Riemann.

Mostra "in diretta" la FORMULA ESPLICITA di Riemann-von Mangoldt:

    psi_0(x) = x  -  sum_rho  x^rho / rho  -  log(2*pi)  -  (1/2) log(1 - x^-2)

dove:
  * psi(x) = sum_{p^m <= x} log p   e' la funzione di Chebyshev: conta i primi
    e le loro potenze, pesati per log p. Salta di log p in ogni primo p, di
    log p (piu' piccolo, in proporzione) in ogni potenza p^m.
  * la somma e' sui ZERI NON BANALI rho = 1/2 + i*gamma di zeta. Ogni zero
    aggiunge un'ONDA. Sommando piu' zeri, le onde si sommano e... compaiono
    i gradini esattamente sui primi e sulle potenze di primi.
  * log(2*pi) e il termine (1/2)log(1 - x^-2) vengono dal polo in s=1 e dagli
    zeri banali (-2,-4,...): sono il "fondale" liscio.

Questo e' il senso preciso della frase "gli zeri controllano la distribuzione
dei primi". Non e' una metafora: e' un'uguaglianza, e qui la guardiamo nascere.

Gli zeri NON sono hardcoded: mpmath li calcola (mp.zetazero). Cosi' l'esperimento
e' onesto secondo i nostri tre test: l'1/2 esce da dove stanno gli zeri, il
prodotto di Eulero entra via la derivata logaritmica di zeta (= somma su Lambda),
e psi e' definita SENZA conoscere gli zeri (la formula li collega ai primi).
"""

import numpy as np
import matplotlib.pyplot as plt
from mpmath import mp, zetazero

mp.dps = 30  # cifre per il calcolo degli zeri

# ----------------------------------------------------------------------------
# 1) Gli zeri non banali: parte immaginaria gamma_k di rho_k = 1/2 + i*gamma_k
# ----------------------------------------------------------------------------
N_MAX = 200  # quanti zeri precalcolare (i primi N_MAX, ordinati per altezza)
print(f"Calcolo i primi {N_MAX} zeri non banali di zeta (mpmath)...")
gammas = np.array([float(zetazero(k).imag) for k in range(1, N_MAX + 1)])
print(f"  gamma_1 = {gammas[0]:.6f}  (il famoso 14.1347...)")
print(f"  gamma_2 = {gammas[1]:.6f}")
print(f"  gamma_{N_MAX} = {gammas[-1]:.6f}\n")


# ----------------------------------------------------------------------------
# 2) psi APPROSSIMATA dalla formula esplicita, con i primi N zeri
# ----------------------------------------------------------------------------
def psi_da_zeri(x, N):
    """psi_0(x) ricostruita sommando le onde dei primi N zeri.

    Per ogni coppia coniugata 1/2 +- i*gamma:
        x^rho/rho + x^rhobar/rhobar = 2 Re(x^rho/rho)
    con rho = 1/2 + i*gamma  ->  x^rho = sqrt(x) * e^{i gamma ln x}.
    """
    x = np.asarray(x, dtype=float)
    g = gammas[:N]
    lnx = np.log(x)
    sqx = np.sqrt(x)
    # onda del k-esimo zero, vettorizzata su x: 2 Re( x^rho / rho )
    # x^rho/rho = sqrt(x) e^{i g lnx} * (1/2 - i g)/(1/4 + g^2)
    denom = 0.25 + g**2                              # |rho|^2
    # broadcasting: (len(x), N)
    phase = np.outer(lnx, g)                         # g * ln x
    cos, sin = np.cos(phase), np.sin(phase)
    # Re[ e^{i phase} (1/2 - i g) ] = (1/2)cos + g sin
    onde = sqx[:, None] * (0.5 * cos + g * sin) / denom
    somma_zeri = 2.0 * onde.sum(axis=1)
    fondale = x - np.log(2 * np.pi) - 0.5 * np.log1p(-x**-2.0)
    return fondale - somma_zeri


# ----------------------------------------------------------------------------
# 3) psi VERA (a gradini): sum_{p^m <= x} log p  =  sum_{n<=x} Lambda(n)
# ----------------------------------------------------------------------------
def psi_vera_su_griglia(x):
    xmax = int(np.floor(x.max()))
    # crivello di Eratostene: chi e' davvero primo
    composto = np.zeros(xmax + 1, dtype=bool)
    for p in range(2, int(xmax**0.5) + 1):
        if not composto[p]:
            composto[p * p::p] = True
    # von Mangoldt: Lambda(p^m) = log p, altrimenti 0
    Lambda = np.zeros(xmax + 1)
    for p in range(2, xmax + 1):
        if not composto[p]:  # p primo
            lp = np.log(p)
            pk = p
            while pk <= xmax:
                Lambda[pk] = lp
                pk *= p
    cum = np.concatenate(([0.0], np.cumsum(Lambda[1:])))  # cum[n] = psi(n)
    idx = np.floor(x).astype(int)
    return cum[idx]


# ----------------------------------------------------------------------------
# 4) Figura: psi vera vs ricostruzione con N zeri crescenti
# ----------------------------------------------------------------------------
X_MAX = 30
x = np.linspace(2.0, X_MAX, 4000)
psi_true = psi_vera_su_griglia(x)

livelli_N = [1, 5, 25, 100]
fig, axes = plt.subplots(2, 2, figsize=(13, 9), sharex=True, sharey=True)

# potenze di primi <= X_MAX, per le linee verticali
def potenze_di_primi(n):
    out = []
    for p in range(2, n + 1):
        if all(p % d for d in range(2, int(p**0.5) + 1)):
            pk = p
            while pk <= n:
                out.append((pk, p))
                pk *= p
    return out

pps = potenze_di_primi(X_MAX)

for ax, N in zip(axes.flat, livelli_N):
    for pk, p in pps:
        ax.axvline(pk, color="0.85", lw=1, zorder=0)
    ax.plot(x, psi_true, color="k", lw=2.2, label=r"$\psi(x)$ vera (gradini)")
    ax.plot(x, psi_da_zeri(x, N), color="crimson", lw=1.6,
            label=fr"ricostruzione con {N} zer{'o' if N==1 else 'i'}")
    ax.set_title(f"{N} zer{'o' if N==1 else 'i'}", fontsize=12)
    ax.legend(loc="upper left", fontsize=9)
    ax.grid(alpha=0.25)

for ax in axes[-1]:
    ax.set_xlabel("x")
for ax in axes[:, 0]:
    ax.set_ylabel(r"$\psi(x)$")

fig.suptitle("I primi emergono dagli zeri di Riemann — formula esplicita\n"
             "ogni zero = un'onda; piu' onde = i gradini sui primi e sulle loro potenze",
             fontsize=14)
fig.tight_layout(rect=(0, 0, 1, 0.95))
out = "formula_esplicita.png"
fig.savefig(out, dpi=130)
print(f"Figura salvata: {out}")

# ----------------------------------------------------------------------------
# 5) Tabella numerica: quanto e' buona la ricostruzione a x = 29.5 (subito
#    dopo il primo 29) al crescere di N?
# ----------------------------------------------------------------------------
x0 = 29.5
vero = float(psi_vera_su_griglia(np.array([x0]))[0])
print(f"\nControllo a x = {x0}:  psi vera = {vero:.4f}")
print(f"{'N zeri':>8} | {'psi ricostruita':>16} | {'errore':>10}")
print("-" * 42)
for N in [1, 5, 25, 100, 200]:
    approx = float(psi_da_zeri(np.array([x0]), N)[0])
    print(f"{N:>8} | {approx:>16.4f} | {approx - vero:>+10.4f}")
