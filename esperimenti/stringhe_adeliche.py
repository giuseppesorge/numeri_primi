# La formula adelica di Freund-Witten (1987): l'ampiezza di Veneziano
# della stringa reale per il prodotto di tutte le sue versioni p-adiche
# (una per ogni primo) vale esattamente 1.
#
# Ingredienti (a + b + c = 1):
#   gamma locale p-adica:  G_p(s) = (1 - p^(s-1)) / (1 - p^(-s))
#   gamma locale reale:    G_inf(s) = pi^(1/2-s) * Gamma(s/2) / Gamma((1-s)/2)
#   ampiezza locale:       A_v(a,b) = G_v(a) * G_v(b) * G_v(c)
#
# Il prodotto su tutti i p dei G_p e' zeta(s)/zeta(1-s) (continuazione
# analitica: il prodotto naive converge solo per Re(s)>1), e l'equazione
# funzionale di Riemann dice esattamente G_inf(s) * zeta(s)/zeta(1-s) = 1.
# La formula di Freund-Witten E' l'equazione funzionale travestita da fisica:
# il mondo reale e tutti i mondi p-adici si compensano a vicenda.

import numpy as np
from mpmath import mp, mpc, zeta, gamma, pi, power, fabs

mp.dps = 25

def G_inf(s):
    return power(pi, mpc(0.5) - s) * gamma(s / 2) / gamma((1 - s) / 2)

def G_fin(s):  # prodotto su TUTTI i p, via continuazione analitica
    return zeta(s) / zeta(1 - s)

def G_p(s, p):
    return (1 - power(p, s - 1)) / (1 - power(p, -s))

def sieve(n):
    is_p = np.ones(n + 1, dtype=bool); is_p[:2] = False
    for i in range(2, int(n**0.5) + 1):
        if is_p[i]: is_p[i*i::i] = False
    return np.nonzero(is_p)[0]

print("=== 1. Identita' locale-globale: G_inf(s) * prod_p G_p(s) = 1 ===")
for s in [mpc(0.3, 0.7), mpc(0.5, 14.134725), mpc(0.8, -2.5)]:
    v = G_inf(s) * G_fin(s)
    print(f"  s = {complex(s):.6g}:  |G_inf * G_fin| - 1 = {float(fabs(v) - 1):+.2e}")

print()
print("=== 2. Freund-Witten: A_inf * prod_p A_p = 1  (a+b+c=1) ===")
for (a, b) in [(mpc(0.3, 0.4), mpc(0.25, -0.1)), (mpc(0.6, 1.2), mpc(0.2, 0.3))]:
    c = 1 - a - b
    A_inf = G_inf(a) * G_inf(b) * G_inf(c)
    A_fin = G_fin(a) * G_fin(b) * G_fin(c)
    print(f"  a={complex(a):.3g}, b={complex(b):.3g}:  A_inf*A_fin = "
          f"{complex(A_inf * A_fin):.12g}")

print()
print("=== 3. Perche' serve la continuazione analitica ===")
print("prodotto parziale su p <= P di G_p(s), s = 0.3+0.7i,")
print("confrontato con il valore regolarizzato zeta(s)/zeta(1-s):")
s = mpc(0.3, 0.7)
target = G_fin(s)
for P in [100, 1000, 10000, 100000]:
    prod = mpc(1)
    for p in sieve(P):
        prod *= G_p(s, int(p))
    print(f"  P = {P:>6}: |prodotto parziale / regolarizzato| = "
          f"{float(fabs(prod / target)):.4f}")
print("-> il prodotto naive NON converge (Re(s)<1): i mondi p-adici")
print("   si bilanciano col reale solo attraverso la continuazione analitica,")
print("   cioe' attraverso l'equazione funzionale — la stessa simmetria")
print("   s <-> 1-s formalizzata in RH.lean.")
