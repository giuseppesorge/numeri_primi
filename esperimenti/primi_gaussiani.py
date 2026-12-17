"""
Passo C — I primi NON sono atomi assoluti: si spezzano nei numeri complessi.

L'idea di partenza: "i numeri primi non sono indivisibili, ma scomponibili in
numeri complessi". E' VERA, ed e' matematica classica (Gauss, 1832): basta
allargare gli interi Z agli INTERI DI GAUSS

        Z[i] = { a + b*i  :  a, b interi },        i^2 = -1.

In Z[i] alcuni primi "ordinari" smettono di essere primi:

        5  = (2 + i)(2 - i)          13 = (3 + 2i)(3 - 2i)
        17 = (4 + i)(4 - i)          29 = (5 + 2i)(5 - 2i)   ...

ma altri restano indivisibili anche li': 3, 7, 11, 19, 23, ...
La regola e' netta, e dipende solo dal resto di p diviso 4:

  * p = 2          RAMIFICA:  2 = -i (1+i)^2          (un fattore, al quadrato)
  * p = 1 (mod 4)  SI SPEZZA: p = (a+bi)(a-bi), cioe' p = a^2 + b^2
  * p = 3 (mod 4)  INERTE:    resta primo anche in Z[i]

(teorema dei due quadrati di Fermat). Attenzione al punto concettuale: dentro
C "intero" (un campo) la divisibilita' e' banale, ogni numero divide ogni altro.
"Primo" ha senso solo dentro un ANELLO di interi; cambiando anello cambia chi
e' atomo. Quello che sopravvive non sono gli atomi, ma la LEGGE con cui si
spezzano.

Cosa fa questo script (tutto verificato numericamente, niente hardcoded):

  1. Spezza ogni primo p = 1 (mod 4) in modo COSTRUTTIVO: trova r con
     r^2 = -1 (mod p) e calcola mcd(p, r + i) con l'algoritmo di Euclide in
     Z[i]. Nessuna ricerca a tentativi di a, b.
  2. Verifica il teorema di Fermat su tutti i primi fino a 10^6.
  3. Fattorizza interi di Gauss qualsiasi e controlla la fattorizzazione.
  4. Verifica r2(n) = 4 * sum_{d|n} chi4(d)  (punti del reticolo sul cerchio).
  5. Verifica la fattorizzazione della zeta di Q(i):
         zeta_{Q(i)}(s) = zeta(s) * L(s, chi4)
     dove chi4 e' il carattere che vale +1 sui primi che si spezzano e -1 sugli
     inerti. Il prodotto di Eulero "sa" come ogni primo si decompone.
  6. Mostra che pi/4 = prod_p (1 - chi4(p)/p)^(-1): pi greco esce dalla gara
     tra primi che si spezzano e primi inerti.
  7. La gara di Chebyshev: gli inerti (4k+3) sono quasi sempre in vantaggio.

I nostri tre test di sanita':
  - "Da dove esce 1/2?"  zeta_{Q(i)} ha la sua equazione funzionale s <-> 1-s:
    la sua theta e' theta(t)^2 (somma su Z^2 invece che su Z), stessa simmetria.
  - "Dove entra il prodotto di Eulero?"  E' la fattorizzazione unica in Z[i]:
    prodotto sui primi di Gauss, raggruppato per primo razionale.
  - "E' definito senza conoscere i primi?"  Si': r2(n) conta punti di un
    reticolo su un cerchio. Geometria pura; i primi escono dopo.

Onesta': tutto questo e' NOTO. Non avvicina RH (anzi: RH per zeta_{Q(i)}
equivale a RH per zeta PIU' RH per L(s,chi4)). Ma e' il primo gradino della
teoria algebrica dei numeri, e il carattere chi4 e' lo stesso dei primi 4k+3
di `Contributi.lean`.
"""

import math
import random

import numpy as np
import matplotlib.pyplot as plt
from mpmath import mp, mpf, zeta, catalan, pi as mp_pi

mp.dps = 30

# ============================================================================
# 0) Aritmetica esatta in Z[i]: un intero di Gauss e' una coppia (a, b) = a+bi
# ============================================================================


def g_mul(z, w):
    """(a+bi)(c+di) = (ac - bd) + (ad + bc) i."""
    a, b = z
    c, d = w
    return (a * c - b * d, a * d + b * c)


def g_norma(z):
    """N(a+bi) = a^2 + b^2. E' moltiplicativa: N(zw) = N(z) N(w)."""
    return z[0] * z[0] + z[1] * z[1]


def _div_arrotondata(n, d):
    """Intero piu' vicino a n/d (d > 0), con aritmetica intera esatta."""
    return (2 * n + d) // (2 * d)


def g_divmod(z, w):
    """Divisione euclidea in Z[i]: z = q*w + r con N(r) <= N(w)/2 < N(w).

    Si calcola z/w = z * conj(w) / N(w) nei razionali e si arrotonda parte
    reale e immaginaria all'intero piu' vicino. E' QUESTA divisione con resto
    a rendere Z[i] un dominio euclideo, quindi a fattorizzazione unica.
    """
    n = g_norma(w)
    num = g_mul(z, (w[0], -w[1]))
    q = (_div_arrotondata(num[0], n), _div_arrotondata(num[1], n))
    qw = g_mul(q, w)
    return q, (z[0] - qw[0], z[1] - qw[1])


def g_mcd(z, w):
    """Algoritmo di Euclide in Z[i] (identico a quello di Z)."""
    while w != (0, 0):
        _, r = g_divmod(z, w)
        z, w = w, r
    return z


def g_normalizza(z):
    """Tra i 4 associati (z, iz, -z, -iz) sceglie quello con a > 0, b >= 0.

    Le unita' di Z[i] sono 1, i, -1, -i: giocano il ruolo di +-1 in Z.
    Restituisce (rappresentante, k) con  z = i^k * rappresentante.
    """
    a, b = z
    k = 0
    while not (a > 0 and b >= 0):
        a, b = b, -a          # moltiplica per -i
        k += 1                # ... quindi z = i^k * (a + bi)
    return (a, b), k % 4


def g_str(z):
    a, b = z
    if b == 0:
        return f"{a}"
    if a == 0:
        return {1: "i", -1: "-i"}.get(b, f"{b}i")
    segno = "+" if b > 0 else "-"
    bb = "" if abs(b) == 1 else str(abs(b))
    return f"{a}{segno}{bb}i"


# ============================================================================
# 1) Come si spezza un primo razionale p in Z[i]
# ============================================================================


def crivello(n):
    """Tutti i primi <= n (Eratostene)."""
    composto = np.zeros(n + 1, dtype=bool)
    composto[:2] = True
    for p in range(2, int(n**0.5) + 1):
        if not composto[p]:
            composto[p * p::p] = True
    return np.flatnonzero(~composto)


def radice_di_meno_uno(p):
    """Per p = 1 (mod 4) restituisce r con r^2 = -1 (mod p).

    Se g non e' un residuo quadratico, g^((p-1)/2) = -1 (criterio di Eulero),
    quindi r = g^((p-1)/4) soddisfa r^2 = -1. Qui usiamo p = 1 (mod 4): solo
    in quel caso (p-1)/4 e' intero. Per p = 3 (mod 4) questa radice NON esiste,
    ed e' esattamente il motivo per cui p resta primo in Z[i].
    """
    assert p % 4 == 1
    for g in range(2, p):
        if pow(g, (p - 1) // 2, p) == p - 1:
            r = pow(g, (p - 1) // 4, p)
            assert (r * r + 1) % p == 0
            return r
    raise ArithmeticError("nessun non-residuo trovato (impossibile)")


def spezza(p):
    """Decomposizione di un primo razionale p in Z[i].

    Restituisce (tipo, fattori) con fattori = lista di (primo di Gauss, esponente).
    Il prodotto dei fattori vale p a meno di un'unita' (solo per p = 2).
    """
    if p == 2:
        return "ramifica", [((1, 1), 2)]          # 2 = -i (1+i)^2
    if p % 4 == 3:
        return "inerte", [((p, 0), 1)]            # resta primo, norma p^2
    # p = 1 (mod 4): p divide r^2 + 1 = (r+i)(r-i) ma non divide r+i ne' r-i
    # (r/p non e' intero) => p non e' primo in Z[i]. Il fattore comune e':
    r = radice_di_meno_uno(p)
    pi_, _ = g_normalizza(g_mcd((p, 0), (r, 1)))
    a, b = pi_
    assert a * a + b * b == p, "il mcd deve avere norma p"
    coniugato, _ = g_normalizza((a, -b))
    return "si spezza", [(pi_, 1), (coniugato, 1)]


def fattorizza_intero(n):
    """Fattorizzazione di n in Z, per divisioni successive: {p: esponente}."""
    out = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def fattorizza_gauss(z):
    """Fattorizzazione completa di un intero di Gauss z != 0.

    Restituisce (k, fattori) con  z = i^k * prod(pi^e), i pi normalizzati.
    Strategia: i primi di Gauss che dividono z stanno "sopra" i primi
    razionali che dividono la norma N(z); per ognuno si prova a dividere.
    """
    assert z != (0, 0)
    fattori = {}
    resto = z
    for p in fattorizza_intero(g_norma(z)):
        _, candidati = spezza(p)
        for pi_, _ in candidati:
            while True:
                q, r = g_divmod(resto, pi_)
                if r != (0, 0):
                    break
                resto = q
                fattori[pi_] = fattori.get(pi_, 0) + 1
    assert g_norma(resto) == 1, "deve restare solo un'unita'"
    _, k = g_normalizza(resto)
    return k, fattori


def ricomponi(k, fattori):
    z = [(1, 0), (0, 1), (-1, 0), (0, -1)][k]
    for pi_, e in fattori.items():
        for _ in range(e):
            z = g_mul(z, pi_)
    return z


# ============================================================================
# 2) Stampa: la tabella della decomposizione
# ============================================================================
print("=" * 74)
print("1) Come si decompone ogni primo negli interi di Gauss Z[i]")
print("=" * 74)
print(f"{'p':>4} | {'p mod 4':>7} | {'destino':<10} | decomposizione")
print("-" * 74)
for p in crivello(61):
    p = int(p)
    tipo, fattori = spezza(p)
    if tipo == "ramifica":
        testo = "2 = -i * (1+i)^2"
    elif tipo == "inerte":
        testo = f"{p}   (resta primo; norma {p}^2 = {p * p})"
    else:
        (a, b), _ = fattori[0]
        testo = f"{p} = ({g_str((a, b))})({g_str((a, -b))})   [{a}^2 + {b}^2]"
    print(f"{p:>4} | {p % 4:>7} | {tipo:<10} | {testo}")

# ============================================================================
# 3) Verifica del teorema dei due quadrati di Fermat fino a 10^6
# ============================================================================
print("\n" + "=" * 74)
print("2) Teorema di Fermat: p = a^2 + b^2  <=>  p = 2 oppure p = 1 (mod 4)")
print("=" * 74)
N_FERMAT = 10**6
primi = crivello(N_FERMAT)

# (a) direzione costruttiva: ogni p = 1 (mod 4) viene spezzato dall'algoritmo
n_spezzati = 0
for p in primi:
    p = int(p)
    if p % 4 == 1:
        _, fattori = spezza(p)
        (a, b), _ = fattori[0]
        assert a * a + b * b == p
        n_spezzati += 1
print(f"  p = 1 (mod 4): {n_spezzati} primi < {N_FERMAT:.0e}, TUTTI scritti come "
      f"a^2 + b^2 dall'algoritmo di Euclide in Z[i].")

# (b) direzione opposta: nessun p = 3 (mod 4) e' somma di due quadrati.
# Forza bruta su TUTTE le somme a^2 + b^2 <= N (nessuna teoria usata).
somma_di_quadrati = np.zeros(N_FERMAT + 1, dtype=bool)
lim = int(math.isqrt(N_FERMAT))
quadrati = np.arange(lim + 1, dtype=np.int64) ** 2
for a2 in quadrati:
    valori = a2 + quadrati
    somma_di_quadrati[valori[valori <= N_FERMAT]] = True
primi_3 = primi[primi % 4 == 3]
primi_1 = primi[primi % 4 == 1]
assert not somma_di_quadrati[primi_3].any()
assert somma_di_quadrati[primi_1].all()
print(f"  p = 3 (mod 4): {len(primi_3)} primi < {N_FERMAT:.0e}, NESSUNO e' somma di "
      f"due quadrati (forza bruta).")

# ============================================================================
# 4) Fattorizzazione di interi di Gauss qualsiasi
# ============================================================================
print("\n" + "=" * 74)
print("3) Fattorizzazione unica in Z[i]: esempi e controllo su 20000 casi")
print("=" * 74)


def mostra_fattorizzazione(z):
    k, f = fattorizza_gauss(z)
    unita = ["", "i * ", "-1 * ", "-i * "][k]
    pezzi = " ".join(
        f"({g_str(pi_)})" + (f"^{e}" if e > 1 else "")
        for pi_, e in sorted(f.items(), key=lambda t: (g_norma(t[0]), t[0]))
    )
    print(f"  {g_str(z):>10} = {unita}{pezzi}")


for z in [(2, 0), (5, 0), (6, 0), (30, 0), (65, 0), (7, 4), (11, 3), (1001, 0)]:
    mostra_fattorizzazione(z)
print("  (ogni primo e' scritto col rappresentante nel primo quadrante: ad esempio")
print("   2-i = -i*(1+2i), per questo 5 = (2+i)(2-i) compare come -i*(1+2i)(2+i))")

random.seed(2026)
for _ in range(20000):
    z = (random.randint(-3000, 3000), random.randint(-3000, 3000))
    if z == (0, 0):
        continue
    k, f = fattorizza_gauss(z)
    assert ricomponi(k, f) == z
    # ogni fattore ha norma prima, oppure e' un primo inerte p (norma p^2)
    for pi_ in f:
        n = g_norma(pi_)
        primo_norma = all(n % d for d in range(2, math.isqrt(n) + 1)) and n > 1
        assert primo_norma or (pi_[1] == 0 and pi_[0] % 4 == 3)
print("  20000 interi di Gauss casuali: fattorizzati e ricomposti senza errori.")
print("  Nota: 65 = 5*13 ha DUE scritture come somma di quadrati (1^2+8^2 = 4^2+7^2)")
print("  perche' si possono accoppiare i quattro fattori in due modi diversi.")

# ============================================================================
# 5) r2(n) = 4 * sum_{d | n} chi4(d)
# ============================================================================
print("\n" + "=" * 74)
print("4) Punti del reticolo sul cerchio: r2(n) = 4 * sum_{d|n} chi4(d)")
print("=" * 74)


def chi4(n):
    """Carattere di Dirichlet mod 4: +1 se n=1, -1 se n=3 (mod 4), 0 se pari.
    Sui primi dispari: +1 = si spezza, -1 = inerte."""
    return (0, 1, 0, -1)[n % 4]


N_R2 = 10**6
# lato "geometria": conta le coppie (a, b) con a^2 + b^2 = n
r2_geom = np.zeros(N_R2 + 1, dtype=np.int64)
lim = int(math.isqrt(N_R2))
asse = np.arange(-lim, lim + 1, dtype=np.int64)
q_asse = asse**2
for a2 in q_asse:
    valori = a2 + q_asse
    np.add.at(r2_geom, valori[valori <= N_R2], 1)
# lato "aritmetica": convoluzione di Dirichlet 1 * chi4, con un crivello
r2_arit = np.zeros(N_R2 + 1, dtype=np.int64)
for d in range(1, N_R2 + 1, 2):
    r2_arit[d::d] += chi4(d)
r2_arit *= 4
assert (r2_geom[1:] == r2_arit[1:]).all()
print(f"  Verificata per ogni n da 1 a {N_R2:.0e}: contare punti (geometria)")
print("  = sommare chi4 sui divisori (aritmetica). E' la forma 'coefficiente per")
print("  coefficiente' dell'identita'  zeta_Q(i)(s) = zeta(s) * L(s, chi4).")
print(f"  Esempi: r2(5) = {r2_geom[5]}, r2(7) = {r2_geom[7]}, r2(25) = {r2_geom[25]}, "
      f"r2(65) = {r2_geom[65]}")

# ============================================================================
# 6) zeta_{Q(i)}(s) = zeta(s) * L(s, chi4), tre modi di calcolarla a s = 2
# ============================================================================
print("\n" + "=" * 74)
print("5) La zeta degli interi di Gauss: zeta_Q(i)(s) = zeta(s) * L(s, chi4)")
print("=" * 74)
S = 2
# (a) somma sugli interi di Gauss non nulli, a meno di unita': (1/4) sum N(z)^-s
n_arr = np.arange(1, N_R2 + 1, dtype=np.float64)
parziale = float(np.sum((r2_geom[1:] / 4.0) / n_arr**S))
# coda: in media r2(n)/4 vale pi/4 (problema del cerchio di Gauss)
coda = (math.pi / 4) / ((S - 1) * N_R2 ** (S - 1))
lato_reticolo = parziale + coda
# (b) prodotto di Eulero, un fattore per ogni primo razionale secondo il tipo
P_EULERO = 10**6
lato_eulero = mpf(1)
for p in crivello(P_EULERO):
    p = int(p)
    x = mpf(p) ** (-S)
    if p == 2:
        lato_eulero *= 1 / (1 - x)             # ramifica: un primo di norma 2
    elif p % 4 == 1:
        lato_eulero *= 1 / (1 - x) ** 2        # si spezza: due primi di norma p
    else:
        lato_eulero *= 1 / (1 - x * x)         # inerte: un primo di norma p^2
# (c) valore esatto: zeta(2) * L(2, chi4) = (pi^2 / 6) * (costante di Catalan)
esatto = zeta(S) * catalan
print(f"  s = {S}")
print(f"  (a) somma sul reticolo Z[i] (+ coda)   = {lato_reticolo:.10f}")
print(f"  (b) prodotto di Eulero per tipo, p<1e6 = {float(lato_eulero):.10f}")
print(f"  (c) zeta(2) * L(2,chi4) = pi^2/6 * G   = {float(esatto):.10f}")
print("  Fattore locale:  si spezza -> (1-p^-s)^-2 | inerte -> (1-p^-2s)^-1 | "
      "2 -> (1-2^-s)^-1")
assert abs(lato_reticolo - float(esatto)) < 1e-7
assert abs(float(lato_eulero) - float(esatto)) < 1e-6

# ============================================================================
# 7) pi/4 dalla gara tra primi che si spezzano e primi inerti
# ============================================================================
print("\n" + "=" * 74)
print("6) pi/4 = prod_p (1 - chi4(p)/p)^-1 = L(1, chi4) = 1 - 1/3 + 1/5 - 1/7 ...")
print("=" * 74)
primi_dispari = primi[primi > 2]
segni = np.where(primi_dispari % 4 == 1, 1.0, -1.0)
log_fattori = -np.log1p(-segni / primi_dispari)
prodotto_parziale = np.exp(np.cumsum(log_fattori))
print(f"  {'primi fino a':>14} | {'prodotto parziale':>18} | {'pi/4':>12} | errore")
for soglia in [10, 100, 1000, 10**4, 10**5, 10**6]:
    idx = np.searchsorted(primi_dispari, soglia, side="right") - 1
    val = prodotto_parziale[idx]
    print(f"  {soglia:>14} | {val:>18.8f} | {math.pi / 4:>12.8f} | {val - math.pi / 4:+.2e}")
print("  Ogni primo che si spezza spinge il prodotto SU (p/(p-1)), ogni inerte GIU'")
print("  (p/(p+1)). Il fatto che converga a un numero finito e non nullo E' il")
print("  teorema di Dirichlet: meta' dei primi si spezza, meta' no.")

# ============================================================================
# 8) Quanti primi ha Z[i]? E chi vince la gara?
# ============================================================================
print("\n" + "=" * 74)
print("7) Contare: densita' 1/2 e 1/2, ma gli inerti sono quasi sempre avanti")
print("=" * 74)
e_1 = (primi % 4 == 1).astype(np.int64)
e_3 = (primi % 4 == 3).astype(np.int64)
cum_1 = np.cumsum(e_1)
cum_3 = np.cumsum(e_3)
print(f"  {'x':>9} | {'si spezzano':>11} | {'inerti':>8} | {'inerti - spezzati':>17} | "
      f"{'primi di Gauss N<=x':>19} | {'pi(x)':>7}")
for soglia in [10**2, 10**3, 10**4, 10**5, 10**6]:
    idx = np.searchsorted(primi, soglia, side="right") - 1
    n1, n3 = int(cum_1[idx]), int(cum_3[idx])
    # primi di Gauss (a meno di unita') con norma <= x:
    #   1 (sopra il 2) + 2 per ogni p = 1 (mod 4) <= x + 1 per ogni p = 3 (mod 4) <= sqrt(x)
    n3_radice = int(np.sum((primi <= math.isqrt(soglia)) & (primi % 4 == 3)))
    gauss = 1 + 2 * n1 + n3_radice
    print(f"  {soglia:>9} | {n1:>11} | {n3:>8} | {n3 - n1:>17} | {gauss:>19} | {idx + 1:>7}")
vantaggio = cum_3 - cum_1
# la gara vista su tutti gli interi x (non solo sui primi)
gara = np.zeros(N_FERMAT + 1, dtype=np.int64)
gara[primi] = e_3 - e_1
gara = np.cumsum(gara)
frazione = float(np.mean(gara[2:] > 0))
primo_sorpasso = int(np.flatnonzero(gara < 0)[0]) if (gara < 0).any() else None
print(f"  Frazione degli x <= 10^6 in cui gli inerti sono strettamente avanti: "
      f"{100 * frazione:.2f}%")
print(f"  Primo x in cui i primi che si spezzano passano in testa: {primo_sorpasso}")
print("  ('bias di Chebyshev'. La colonna dei primi di Gauss cresce come pi(x):")
print("  Z[i] ha, a meno di unita', tanti primi di norma <= x quanti Z ne ha <= x.)")

# ============================================================================
# 9) Figura
# ============================================================================
BLU, ROSSO, ORO = "#1f5fbf", "#c0392b", "#d99a00"
fig, axes = plt.subplots(2, 2, figsize=(14, 12.5))

# --- (a) i primi di Gauss nel piano complesso -------------------------------
ax = axes[0, 0]
R = 40
primi_set = set(int(p) for p in crivello(2 * R * R + 1))
xs = {"spezzato": [], "inerte": [], "ramificato": []}
ys = {"spezzato": [], "inerte": [], "ramificato": []}
for a in range(-R, R + 1):
    for b in range(-R, R + 1):
        n = a * a + b * b
        if a != 0 and b != 0:
            if n == 2:
                tipo = "ramificato"
            elif n in primi_set:
                tipo = "spezzato"       # norma = primo p = 1 (mod 4)
            else:
                continue
        else:
            m = abs(a) + abs(b)
            if m in primi_set and m % 4 == 3:
                tipo = "inerte"         # p = 3 (mod 4) sugli assi
            else:
                continue
        xs[tipo].append(a)
        ys[tipo].append(b)
ax.scatter(xs["spezzato"], ys["spezzato"], s=9, color=BLU,
           label=r"fattori di $p\equiv 1\ (4)$: $a\pm bi$, norma $p$")
ax.scatter(xs["inerte"], ys["inerte"], s=22, color=ROSSO, marker="s",
           label=r"$p\equiv 3\ (4)$: inerte, resta primo")
ax.scatter(xs["ramificato"], ys["ramificato"], s=40, color=ORO, marker="D",
           label=r"$1+i$ e associati: $2=-i(1+i)^2$")
ax.axhline(0, color="0.8", lw=0.8, zorder=0)
ax.axvline(0, color="0.8", lw=0.8, zorder=0)
ax.set_aspect("equal")
ax.set_xlim(-R - 1, R + 1)
ax.set_ylim(-R - 1, R + 1)
ax.set_xlabel("parte reale")
ax.set_ylabel("parte immaginaria")
ax.set_title("(a) I primi di Gauss nel piano complesso", fontsize=12)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.13), fontsize=8.5, ncol=1,
          framealpha=0.95)

# --- (b) p si spezza <=> il cerchio di raggio sqrt(p) tocca il reticolo -----
ax = axes[0, 1]
L = 6
gx, gy = np.meshgrid(np.arange(-L, L + 1), np.arange(-L, L + 1))
ax.scatter(gx, gy, s=6, color="0.72", zorder=1)
tt = np.linspace(0, 2 * np.pi, 400)
for p in [int(q) for q in crivello(31)]:
    r = math.sqrt(p)
    tocca = p == 2 or p % 4 == 1
    colore = ORO if p == 2 else (BLU if tocca else ROSSO)
    ax.plot(r * np.cos(tt), r * np.sin(tt), color=colore,
            lw=1.5 if tocca else 1.0, ls="-" if tocca else "--", zorder=2)
    if tocca:
        pts = [(a, b) for a in range(-L, L + 1) for b in range(-L, L + 1)
               if a * a + b * b == p]
        ax.scatter(*zip(*pts), s=34, color=colore, zorder=3, edgecolor="white", lw=0.6)
    # etichette sfalsate: i cerchi vicini (19, 23 / 29, 31) non si sovrappongono
    ang = math.radians(68 if tocca else (14 if p % 8 == 3 else 32))
    ax.text(r * math.cos(ang), r * math.sin(ang), f"{p}", color=colore, fontsize=9,
            ha="center", va="center", zorder=4,
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"))
ax.set_aspect("equal")
ax.set_xlim(-L, L)
ax.set_ylim(-L, L)
ax.set_xlabel("a")
ax.set_ylabel("b")
ax.set_title(r"(b) $p$ si spezza $\Leftrightarrow$ il cerchio $a^2+b^2=p$ tocca il reticolo"
             "\n(blu: tocca in 8 punti; rosso tratteggiato: li manca tutti)", fontsize=12)

# --- (c) la gara di Chebyshev ----------------------------------------------
ax = axes[1, 0]
ax.plot(primi, vantaggio, color=ROSSO, lw=0.7)
ax.axhline(0, color="k", lw=0.8)
ax.fill_between(primi, vantaggio, 0, where=vantaggio < 0, color=BLU, alpha=0.6)
ax.set_xscale("log")
ax.set_xlim(3, N_FERMAT)
ax.set_xlabel("x")
ax.set_ylabel(r"$\#\{p\leq x$ inerti$\}\ -\ \#\{p\leq x$ che si spezzano$\}$")
ax.set_title(f"(c) La gara: inerti (4k+3) in vantaggio per il {100 * frazione:.1f}% "
             r"degli $x\leq 10^6$", fontsize=12)
ax.grid(alpha=0.25)

# --- (d) pi/4 dal prodotto di Eulero ---------------------------------------
ax = axes[1, 1]
ax.plot(primi_dispari, prodotto_parziale, color=BLU, lw=0.9,
        label=r"$\prod_{p\leq x}\left(1-\chi_4(p)/p\right)^{-1}$")
ax.axhline(math.pi / 4, color=ROSSO, lw=1.2, ls="--", label=r"$\pi/4 = L(1,\chi_4)$")
ax.set_xscale("log")
ax.set_xlim(3, N_FERMAT)
ax.set_ylim(0.70, 0.88)
ax.set_xlabel("x")
ax.set_title(r"(d) $\pi$ esce dai primi: spezzati spingono su, inerti giu'", fontsize=12)
ax.legend(loc="upper right", fontsize=10)
ax.grid(alpha=0.25)

fig.suptitle("I primi non sono atomi assoluti: negli interi di Gauss $\\mathbb{Z}[i]$ "
             "meta' si spezza\n"
             r"$p\equiv 1\ (\mathrm{mod}\ 4)$: $p=(a+bi)(a-bi)$   |   "
             r"$p\equiv 3\ (\mathrm{mod}\ 4)$: resta primo   |   $2=-i(1+i)^2$",
             fontsize=14)
fig.tight_layout(rect=(0, 0, 1, 0.94))
out = "primi_gaussiani.png"
fig.savefig(out, dpi=130)
print(f"\nFigura salvata: {out}")
