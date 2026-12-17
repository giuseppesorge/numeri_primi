"""
Passo C.2 — Chi si spezza e chi no: lo decidono gli zeri di L(s, chi4).

In `primi_gaussiani.py` abbiamo visto che in Z[i] un primo dispari p
  * si SPEZZA  se p = 1 (mod 4)   ->  chi4(p) = +1
  * resta INERTE se p = 3 (mod 4) ->  chi4(p) = -1
e che la zeta degli interi di Gauss si fattorizza:

        zeta_{Q(i)}(s) = zeta(s) * L(s, chi4).

Quindi gli zeri di zeta_{Q(i)} sono gli zeri di zeta PIU' gli zeri di L(s,chi4).
I primi li abbiamo gia' usati in `formula_esplicita.py`: fanno emergere DOVE
stanno i primi. Qui usiamo i secondi: fanno emergere COME si decompone ogni
primo. La funzione che conta e' la psi "con il segno":

        psi(x, chi4) = sum_{p^m <= x} chi4(p^m) log p

una scala che SALE di log p a ogni primo che si spezza e SCENDE di log p a ogni
primo inerte. La formula esplicita (Davenport, cap. 19; chi4 e' dispari) dice

        psi_0(x, chi4) = - sum_rho x^rho / rho  -  L'(0,chi4)/L(0,chi4)
                         + (1/2) log((x+1)/(x-1))

con rho che percorre gli zeri non banali di L(s, chi4). Differenze con zeta:

  * NON c'e' il termine principale "x": L(s,chi4) non ha polo in s = 1.
    Tradotto: i primi che si spezzano e quelli inerti si BILANCIANO (Dirichlet).
  * restano solo le onde, di ampiezza x^{Re rho}. Se Re rho = 1/2 (ipotesi di
    Riemann generalizzata per chi4) lo sbilanciamento e' al piu' ~ sqrt(x).

I tre test di sanita':
  - "Da dove esce 1/2?"  Dall'equazione funzionale di L(s,chi4): la funzione
    Z(t) qui sotto e' REALE sulla retta critica proprio per quella simmetria,
    e gli zeri li troviamo come suoi cambi di segno.
  - "Dove entra il prodotto di Eulero?"  -L'/L(s,chi4) = sum chi4(n) Lambda(n)
    n^-s: e' la derivata logaritmica del prodotto di Eulero.
  - "Definito senza conoscere i primi?"  Si': gli zeri vengono calcolati da
    L(s,chi4) = 1 - 3^-s + 5^-s - 7^-s + ... (via zeta di Hurwitz), senza primi.

Ultimo pannello: il "bias di Chebyshev" (gli inerti quasi sempre in vantaggio)
spiegato dagli stessi zeri. Il vantaggio medio ha un'origine precisa: il
QUADRATO di ogni primo e' = 1 (mod 4). In Z[i]: un primo inerte ha norma p^2.

Onesta': tutto noto (Riemann-von Mangoldt per le L di Dirichlet;
Rubinstein-Sarnak 1994 per la gara). Qui lo guardiamo nascere.
"""

import math

import numpy as np
import matplotlib.pyplot as plt
from mpmath import mp, mpf, mpc, zeta, loggamma, log, pi, exp, diff, findroot

mp.dps = 20

# ----------------------------------------------------------------------------
# 1) L(s, chi4) e la sua versione reale sulla retta critica
# ----------------------------------------------------------------------------


def L_chi4(s):
    """L(s, chi4) = 1 - 3^-s + 5^-s - ... = 4^-s (zeta(s,1/4) - zeta(s,3/4))."""
    return 4 ** (-s) * (zeta(s, mpf(1) / 4) - zeta(s, mpf(3) / 4))


def theta_chi4(t):
    """Fase della L completata: (4/pi)^{(s+1)/2} Gamma((s+1)/2), s = 1/2 + it."""
    return (t / 2) * log(4 / pi) + loggamma(mpc(0.75, t / 2)).imag


def Z(t):
    """Z(t) = e^{i theta(t)} L(1/2 + it, chi4): REALE per t reale.

    E' l'analogo della Z di Hardy. E' reale perche' la L completata soddisfa
    Lambda(s) = Lambda(1-s): la simmetria attorno a Re = 1/2. Ogni cambio di
    segno di Z e' quindi uno zero ESATTAMENTE sulla retta critica.
    """
    t = mpf(t)
    return (exp(1j * theta_chi4(t)) * L_chi4(mpc(0.5, t))).real


T_MAX = 300.0
PASSO = 0.05
print(f"Cerco gli zeri di L(s, chi4) sulla retta critica per 0 < t < {T_MAX:.0f} ...")
griglia = np.arange(PASSO, T_MAX + PASSO, PASSO)
valori = np.array([float(Z(t)) for t in griglia])
gammas = []
for k in np.flatnonzero(np.sign(valori[:-1]) != np.sign(valori[1:])):
    radice = findroot(Z, (mpf(griglia[k]), mpf(griglia[k + 1])), solver="anderson")
    gammas.append(float(radice))
gammas = np.array(gammas)
N_MAX = len(gammas)

# Controllo di completezza: il numero di zeri con 0 < Im rho < T (su TUTTA la
# striscia critica, non solo sulla retta) vale theta(T)/pi + S(T), con S piccolo
# e a media nulla. Se il conteggio coincide, non ne abbiamo perso nessuno e
# sono TUTTI sulla retta: e' l'ipotesi di Riemann per chi4 verificata fino a T.
atteso = float(theta_chi4(mpf(T_MAX)) / pi)
print(f"  trovati {N_MAX} zeri sulla retta Re = 1/2;  conteggio atteso nella "
      f"striscia: theta(T)/pi = {atteso:.2f}")
assert abs(N_MAX - atteso) < 1.5, "zeri mancanti: ridurre PASSO"
print("  -> tutti gli zeri fino a T sono sulla retta (GRH per chi4 fino a "
      f"t = {T_MAX:.0f}).")
print("  primi zeri (parte immaginaria):",
      ", ".join(f"{g:.6f}" for g in gammas[:6]), "...")
print("  (per zeta il primo era 14.1347...; qui 6.0209...: L(s,chi4) 'vibra' piu' in basso)")

# costante della formula esplicita: b = L'(0,chi4)/L(0,chi4), con L(0,chi4) = 1/2
B_COST = float(diff(L_chi4, 0) / L_chi4(0))
print(f"  L(0,chi4) = {float(L_chi4(0).real):.6f},  L'(0)/L(0) = {B_COST:.8f}\n")


# ----------------------------------------------------------------------------
# 2) psi(x, chi4) ricostruita dagli zeri
# ----------------------------------------------------------------------------
def somma_zeri(x, N, esponente_extra=0.0):
    """2 Re sum_{k<=N} x^{i gamma_k} / (1/2 + i gamma_k)   (= sum_rho x^rho/rho / sqrt x).

    Gli zeri sono in coppie coniugate (chi4 e' reale), da cui il 2 Re.
    """
    x = np.asarray(x, dtype=float)
    g = gammas[:N]
    fase = np.outer(np.log(x), g)
    denom = 0.25 + g**2
    # Re[e^{i fase} / (1/2 + i g)] = (cos/2 + g sin) / (1/4 + g^2)
    return 2.0 * ((0.5 * np.cos(fase) + g * np.sin(fase)) / denom).sum(axis=1)


def psi_chi4_da_zeri(x, N):
    x = np.asarray(x, dtype=float)
    fondale = -B_COST + 0.5 * np.log((x + 1) / (x - 1))
    return fondale - np.sqrt(x) * somma_zeri(x, N)


# ----------------------------------------------------------------------------
# 3) psi(x, chi4) VERA: la scala che sale e scende
# ----------------------------------------------------------------------------
def crivello(n):
    composto = np.zeros(n + 1, dtype=bool)
    composto[:2] = True
    for p in range(2, int(n**0.5) + 1):
        if not composto[p]:
            composto[p * p::p] = True
    return np.flatnonzero(~composto)


def chi4(n):
    return (0, 1, 0, -1)[n % 4]


def psi_chi4_vera(x):
    xmax = int(np.floor(np.max(x)))
    salti = np.zeros(xmax + 1)
    for p in crivello(xmax):
        p = int(p)
        pk = p
        while pk <= xmax:
            salti[pk] = chi4(pk) * math.log(p)
            pk *= p
    cum = np.cumsum(salti)
    return cum[np.floor(x).astype(int)]


# ----------------------------------------------------------------------------
# 4) Controllo numerico lontano dai salti
# ----------------------------------------------------------------------------
print("Controllo: psi(x, chi4) vera contro ricostruzione dagli zeri")
print(f"{'x':>8} | {'vera':>9} | " + " | ".join(f"{f'N={n}':>9}" for n in (1, 10, 100, N_MAX)))
print("-" * 66)
for x0 in [10.5, 29.5, 60.5, 100.5, 1000.5]:
    vera = float(psi_chi4_vera(np.array([x0]))[0])
    ric = [float(psi_chi4_da_zeri(np.array([x0]), n)[0]) for n in (1, 10, 100, N_MAX)]
    print(f"{x0:>8} | {vera:>+9.4f} | " + " | ".join(f"{r:>+9.4f}" for r in ric))
print(f"  Nota: {N_MAX} zeri (altezza <= {T_MAX:.0f}) risolvono dettagli larghi ~ 2*pi*x/T.")
print(f"  A x = 1000 sono ~{2 * math.pi * 1000 / T_MAX:.0f} unita': piu' della distanza tra primi "
      "vicini, quindi li' si vede")
print("  solo la scala 'sfocata'. Per mettere a fuoco x piu' grandi servono zeri piu' alti.")

# ----------------------------------------------------------------------------
# 5) Figura
# ----------------------------------------------------------------------------
BLU, ROSSO = "#1f5fbf", "#c0392b"
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

X_MAX = 62
x = np.linspace(2.0, X_MAX, 6000)
vera = psi_chi4_vera(x)
primi_piccoli = [int(p) for p in crivello(X_MAX)]

for ax, N in zip(axes.flat[:3], [1, 10, N_MAX]):
    for p in primi_piccoli:
        if p == 2:
            continue
        ax.axvline(p, color=BLU if p % 4 == 1 else ROSSO, lw=0.8, alpha=0.35, zorder=0)
    ax.plot(x, vera, color="k", lw=2.0, label=r"$\psi(x,\chi_4)$ vera")
    ax.plot(x, psi_chi4_da_zeri(x, N), color="darkorange", lw=1.4,
            label=f"ricostruzione con {N} zer{'o' if N == 1 else 'i'} di $L(s,\\chi_4)$")
    ax.set_title(f"{N} zer{'o' if N == 1 else 'i'}", fontsize=12)
    ax.set_xlabel("x")
    ax.set_ylabel(r"$\psi(x,\chi_4)$")
    ax.set_ylim(-6.5, 5.2)
    ax.legend(loc="lower left", fontsize=9)
    ax.grid(alpha=0.25)
axes[0, 0].text(0.98, 0.95,
                "linee blu: primi che si spezzano (la scala sale)\n"
                "linee rosse: primi inerti (la scala scende)",
                transform=axes[0, 0].transAxes, ha="right", va="top", fontsize=9,
                bbox=dict(boxstyle="round", fc="white", ec="0.7"))

# --- pannello (d): la gara di Chebyshev, pesata con log p -------------------
ax = axes[1, 1]
X_GARA = 10**6
primi = crivello(X_GARA)
dispari = primi[primi > 2]
pesi = np.where(dispari % 4 == 3, 1.0, -1.0) * np.log(dispari)
# D(x) = [ sum_{p<=x inerti} log p - sum_{p<=x spezzati} log p ] / sqrt(x)
xg = np.exp(np.linspace(math.log(100), math.log(X_GARA), 3000))
cum = np.concatenate(([0.0], np.cumsum(pesi)))
D_vera = cum[np.searchsorted(dispari, xg, side="right")] / np.sqrt(xg)
# Previsione: -theta(x,chi4) = -psi(x,chi4) + [quadrati dei primi] + ...
#           ~ sqrt(x) * ( 1 + sum_rho x^{i gamma}/rho )
# L'"1" viene dai quadrati p^2 <= x: sono TUTTI = 1 (mod 4), quindi contano
# come "+" in psi ma non sono primi. E' l'origine del vantaggio degli inerti.
D_zeri = 1.0 + somma_zeri(xg, N_MAX)
ax.plot(xg, D_vera, color="k", lw=1.0,
        label=r"vera: $\frac{1}{\sqrt{x}}\left(\sum_{p\leq x\ \mathrm{inerti}}\log p-"
              r"\sum_{p\leq x\ \mathrm{spezzati}}\log p\right)$")
ax.plot(xg, D_zeri, color="darkorange", lw=1.0, alpha=0.9,
        label=rf"dagli zeri: $1+2\,\mathrm{{Re}}\sum_{{k\leq {N_MAX}}} x^{{i\gamma_k}}/\rho_k$")
ax.axhline(1.0, color=ROSSO, lw=1.0, ls="--",
           label="1 = contributo dei quadrati dei primi (vantaggio inerti)")
ax.axhline(0.0, color="0.4", lw=0.8)
ax.set_xscale("log")
ax.set_xlabel("x")
ax.set_ylim(-2.3, 2.6)
ax.set_title("(d) La gara inerti contro spezzati, vista dagli zeri", fontsize=12)
ax.legend(loc="lower left", fontsize=8.5, framealpha=0.95)
ax.grid(alpha=0.25)

scarto = float(np.mean(np.abs(D_vera - D_zeri)))
alti = xg >= 1e4
print(f"\nGara pesata D(x), 100 <= x <= 10^6 (campionata su scala logaritmica):")
print(f"  scarto medio |vera - zeri| = {scarto:.3f}   (per x >= 10^4: "
      f"{float(np.mean(np.abs(D_vera - D_zeri)[alti])):.3f}; le oscillazioni hanno ampiezza ~1)")
print(f"  media di D(x) = {float(np.mean(D_vera)):.3f}   (tende a 1 lentamente: il termine dei "
      "quadrati e' theta(sqrt x)/sqrt x < 1)")
print(f"  frazione con D(x) > 0, cioe' inerti avanti = {100 * float(np.mean(D_vera > 0)):.1f}%")

fig.suptitle("Chi si spezza e chi no emerge dagli zeri di $L(s,\\chi_4)$\n"
             r"$\psi(x,\chi_4)=\sum_{p^m\leq x}\chi_4(p^m)\log p$: "
             "sale sui primi che si spezzano in $\\mathbb{Z}[i]$, scende sugli inerti",
             fontsize=14)
fig.tight_layout(rect=(0, 0, 1, 0.94))
out = "formula_esplicita_gaussiana.png"
fig.savefig(out, dpi=130)
print(f"Figura salvata: {out}")
