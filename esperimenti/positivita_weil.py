# Il campo di battaglia del millennio: il funzionale di Weil.
#
# Formula esplicita di Weil (forma Iwaniec-Kowalski 5.12): per una funzione
# test h pari (qui h = trasformata del triangolo g, quindi h = |.|^2 >= 0,
# cioe' della forma "g convoluta con se stessa" richiesta dal criterio):
#
#   somma_zeri h(gamma) = h(i/2) + h(-i/2)                      [polo, > 0]
#                       - 2 sum_n Lambda(n)/sqrt(n) g(log n)    [primi, < 0]
#                       + (1/2pi) int h(t) (Re psi(1/4+it/2) - log pi) dt  [arch]
#
# CRITERIO DI WEIL: RH <=> il lato destro e' >= 0 per OGNI g di questo tipo.
# Il lato sinistro (somma sugli zeri) lo conferma se RH e' vera; il problema
# del millennio e' dimostrare la positivita' del lato destro SENZA usare gli
# zeri. Qui calcoliamo entrambi i lati (validazione incrociata) e scomponiamo
# la battaglia: polo vs primi vs termine archimedeo.

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpmath import mp, mpf, mpc, sin, sinh, log, sqrt, pi, digamma, quad, zetazero

mp.dps = 20

# ---- funzione test: g = triangolo di semi-larghezza a  =>  h >= 0 ----
def h_reale(t, a):      # h(t) = a * (sin(at/2)/(at/2))^2, h(0)=a
    if abs(t) < 1e-12:
        return mpf(a)
    x = a * t / 2
    return a * (sin(x) / x) ** 2

def h_polo(a):          # h(i/2) + h(-i/2) = 2a*(sinh(a/4)/(a/4))^2
    x = mpf(a) / 4
    return 2 * a * (sinh(x) / x) ** 2

def g_triangolo(u, a):
    return max(mpf(0), 1 - abs(mpf(u)) / a)

def von_mangoldt(N):
    lam = np.zeros(N + 1)
    for p in range(2, N + 1):
        if all(p % q for q in range(2, int(p**0.5) + 1)):
            pk = p
            while pk <= N:
                lam[pk] = np.log(p)
                pk *= p
    return lam

def lati(a, gammas, lam):
    # lato zeri
    lhs = 2 * sum(h_reale(g, a) for g in gammas)        # zeri in coppie ±gamma
    # lato aritmetico-geometrico
    polo = h_polo(a)
    N = int(np.exp(a)) + 1
    primi = -2 * sum(mpf(lam[n]) / sqrt(n) * g_triangolo(np.log(n), a)
                     for n in range(2, min(N, len(lam))) if lam[n] > 0)
    arch = (1 / (2 * pi)) * quad(
        lambda t: h_reale(t, a) * (digamma(mpc(0.25, t / 2)).real - log(pi)),
        [-60, 0, 60])
    return float(lhs), float(polo), float(primi), float(arch)

print("carico i primi 200 zeri di zeta...")
gammas = [zetazero(k).imag for k in range(1, 201)]
lam = von_mangoldt(2000)

print(f"{'a':>4} | {'polo':>9} {'primi':>9} {'arch':>9} | {'totale W(g*g~)':>14} | {'lato zeri':>10}")
As = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0, 6.5, 7.0]
ris = []
for a in As:
    lhs, polo, primi, arch = lati(a, gammas, lam)
    tot = polo + primi + arch
    ris.append((a, polo, primi, arch, tot, lhs))
    print(f"{a:>4} | {polo:>9.4f} {primi:>9.4f} {arch:>9.4f} | {tot:>14.4f} | {lhs:>10.4f}")

ris = np.array(ris)
fig, ax = plt.subplots(figsize=(11, 7))
ax.plot(ris[:,0], ris[:,1], "o-", color="#2e7d32", label="polo  h(i/2)+h(−i/2)  (spinge +)")
ax.plot(ris[:,0], ris[:,2], "s-", color="#b71c1c", label="primi  −2Σ Λ(n)/√n·g(log n)  (spinge −)")
ax.plot(ris[:,0], ris[:,3], "^-", color="#e65100", label="termine archimedeo (il posto ∞ di Connes)")
ax.plot(ris[:,0], ris[:,4], "k-", lw=2.5, label="TOTALE = funzionale di Weil W(g⋆g̃)")
ax.plot(ris[:,0], ris[:,5], "k--", lw=1, alpha=0.6, label="verifica: somma sugli zeri (deve coincidere)")
ax.axhline(0, color="gray", lw=0.8)
ax.set_xlabel("semi-larghezza a della funzione test (primi inclusi: n ≤ e^a)")
ax.set_ylabel("contributo")
ax.set_title("Il campo di battaglia del millennio: positività di Weil\n"
              "RH ⟺ la curva nera non scende MAI sotto zero, per nessuna funzione test")
ax.legend(loc="upper left", fontsize=9)
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("positivita_weil.png", dpi=120)
print("salvato: positivita_weil.png")
