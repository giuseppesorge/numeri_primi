"""
Passo A.2 — Perche' serve esattamente 1/2 (la dimostrazione "in negativo").

La formula esplicita e' ESATTA qualunque sia la posizione degli zeri: con i veri
zeri di zeta ricostruisce sempre la vera psi(x). Qui facciamo un ESPERIMENTO
CONTROFATTUALE: "e se zeta avesse uno zero in 0.7 + i*gamma invece che in
1/2 + i*gamma?". Ogni zero rho contribuisce un'onda di ampiezza ~ x^{Re(rho)}.

  * Re(rho) = 1/2  ->  onda di ampiezza ~ sqrt(x)        (RH)
  * Re(rho) = 0.7  ->  onda di ampiezza ~ x^0.7  (esplode piu' in fretta)

Il termine d'errore del Teorema dei Numeri Primi e' O(x^Theta) con
Theta = sup delle parti reali degli zeri. RH <=> Theta = 1/2 <=> errore minimo
possibile. Un solo zero fuori linea (Re > 1/2) rende i primi piu' "erratici".

Questo chiude il Passo A: nel grafico precedente abbiamo visto che 1/2 fissa
l'ampiezza; qui vediamo cosa si rompe se 1/2 non vale.
"""

import numpy as np
import matplotlib.pyplot as plt
from mpmath import mp, zetazero

mp.dps = 30

N = 50  # zeri usati nella ricostruzione
print(f"Calcolo i primi {N} zeri non banali di zeta...")
gammas = np.array([float(zetazero(k).imag) for k in range(1, N + 1)])


def psi_recon(x, sigmas):
    """psi_0(x) ricostruita con zeri in rho_k = sigma_k + i*gamma_k.

    Termine della coppia coniugata: 2 Re(x^rho/rho)
      = 2 x^sigma (sigma cos(theta) + gamma sin(theta)) / (sigma^2 + gamma^2),
      con theta = gamma * ln x.
    """
    x = np.asarray(x, dtype=float)
    s = np.asarray(sigmas, dtype=float)
    lnx = np.log(x)
    theta = np.outer(lnx, gammas)                       # (len x, N)
    amp = x[:, None] ** s                               # x^sigma_k
    num = s * np.cos(theta) + gammas * np.sin(theta)
    onde = amp * num / (s**2 + gammas**2)
    somma = 2.0 * onde.sum(axis=1)
    fondale = x - np.log(2 * np.pi) - 0.5 * np.log1p(-x**-2.0)
    return fondale - somma


def psi_vera(x):
    xmax = int(np.floor(np.max(x)))
    composto = np.zeros(xmax + 1, dtype=bool)
    for p in range(2, int(xmax**0.5) + 1):
        if not composto[p]:
            composto[p * p::p] = True
    Lambda = np.zeros(xmax + 1)
    for p in range(2, xmax + 1):
        if not composto[p]:
            lp, pk = np.log(p), p
            while pk <= xmax:
                Lambda[pk] = lp
                pk *= p
    cum = np.concatenate(([0.0], np.cumsum(Lambda[1:])))
    return cum[np.floor(x).astype(int)]


# sigma di riferimento: tutti sulla linea critica
sig_on = np.full(N, 0.5)
# controfattuale: SOLO il primo zero spostato a Re = 0.7
sig_off = sig_on.copy()
sig_off[0] = 0.7

# ----------------------------------------------------------------------------
# Pannello A: ricostruzione su [2,30] — sulla linea vs primo zero a 0.7
# ----------------------------------------------------------------------------
x = np.linspace(2.0, 30.0, 4000)
vera = psi_vera(x)

fig, (axA, axB) = plt.subplots(1, 2, figsize=(14, 6))

axA.plot(x, vera, "k", lw=2.2, label=r"$\psi(x)$ vera")
axA.plot(x, psi_recon(x, sig_on), color="seagreen", lw=1.6,
         label=r"50 zeri tutti su Re$=1/2$ (RH)")
axA.plot(x, psi_recon(x, sig_off), color="crimson", lw=1.6, ls="--",
         label=r"primo zero spostato a Re$=0.7$")
axA.set_title("Ricostruzione di psi(x): la linea critica vs uno zero fuori")
axA.set_xlabel("x"); axA.set_ylabel(r"$\psi(x)$")
axA.legend(loc="upper left", fontsize=9); axA.grid(alpha=0.25)

# ----------------------------------------------------------------------------
# Pannello B: ampiezza di UNA singola onda (primo zero) per Re crescente,
#   su un range piu' ampio -> l'esplosione x^sigma
# ----------------------------------------------------------------------------
xx = np.linspace(2.0, 500.0, 6000)
g1 = gammas[0]
for sigma, col in [(0.5, "seagreen"), (0.7, "darkorange"), (0.9, "crimson")]:
    inviluppo = 2 * xx**sigma / np.sqrt(sigma**2 + g1**2)
    axB.plot(xx, inviluppo, col, lw=2,
             label=fr"inviluppo $\sim x^{{{sigma}}}$  (Re$={sigma}$)")
    axB.plot(xx, -inviluppo, col, lw=2)
# l'onda vera (Re=0.5) dentro il suo inviluppo, per dare il senso
onda = 2 * xx**0.5 * (0.5 * np.cos(g1*np.log(xx)) + g1*np.sin(g1*np.log(xx))) \
       / (0.25 + g1**2)
axB.plot(xx, onda, color="0.4", lw=0.6, alpha=0.7)
axB.set_title("Ampiezza dell'onda di un singolo zero: cresce come x^{Re(rho)}")
axB.set_xlabel("x"); axB.set_ylabel("contributo dell'onda")
axB.legend(loc="upper left", fontsize=9); axB.grid(alpha=0.25)

fig.suptitle("Passo A.2 — perche' serve esattamente Re(rho)=1/2: "
             "fuori linea l'errore esplode come x^{Re(rho)}", fontsize=13)
fig.tight_layout(rect=(0, 0, 1, 0.96))
out = "formula_esplicita_off_line.png"
fig.savefig(out, dpi=130)
print(f"Figura salvata: {out}")

# ----------------------------------------------------------------------------
# Numeri: scarto |ricostruzione - vera| sulla coda [25,30], on-line vs off-line
# ----------------------------------------------------------------------------
coda = (x >= 25)
err_on = np.abs(psi_recon(x, sig_on)[coda] - vera[coda]).mean()
err_off = np.abs(psi_recon(x, sig_off)[coda] - vera[coda]).mean()
print(f"\nScarto medio |ricostruzione - psi vera| su x in [25,30]:")
print(f"  tutti su Re=1/2 : {err_on:.4f}")
print(f"  uno a Re=0.7    : {err_off:.4f}   (x{err_off/err_on:.1f} peggiore)")
print("\nNB: a x piccolo il danno e' contenuto; il punto e' che l'inviluppo")
print("x^0.7 batte definitivamente x^0.5 al crescere di x (pannello B).")
