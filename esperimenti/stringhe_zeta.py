# Da dove escono le 26 dimensioni della stringa bosonica?
#
# L'energia di punto zero della stringa e' (D-2)/2 * (1+2+3+...).
# La somma divergente, regolarizzata, vale zeta(-1) = -1/12: la si vede
# emergere come termine costante della somma smussata
#   S(eps) = sum n*exp(-eps*n) = 1/eps^2 - 1/12 + O(eps^2)
# La consistenza quantistica (primo stato eccitato a massa nulla) impone
#   (D-2)/24 = 1  =>  D = 26.

import numpy as np
from mpmath import zeta

print("zeta(-1) =", zeta(-1))
print()
print("  eps     [sum n*e^(-eps n)] - 1/eps^2")
for eps in [0.1, 0.05, 0.02, 0.01, 0.005]:
    n = np.arange(1, int(60 / eps))
    s = np.sum(n * np.exp(-eps * n))
    print(f"  {eps:<8}{s - 1/eps**2:+.8f}")
print()
print("-> il termine finito tende a -1/12 =", -1/12)
print()
# energia di punto zero: E0 = (D-2)/2 * zeta(-1) = -(D-2)/24
# consistenza (primo stato eccitato a massa nulla): (D-2)/24 = 1
D = 2 + int(round(2 / (-float(zeta(-1).real))))
print("dimensione critica stringa bosonica: D = 2 + 24 =", D)
