#!/usr/bin/env python3
"""
pi_linguaggio.py — leggere pi greco come testo e cercarci dentro le parole.

L'IDEA
------
Scriviamo pi greco non in base 10 ma in base 27, e leggiamo ogni cifra come un
carattere:  0 = spazio, 1 = a, 2 = b, ..., 26 = z.  Cosi' pi greco DIVENTA una
stringa infinita di lettere e spazi, senza scelte arbitrarie di allineamento:
ogni posizione e' un carattere. Cercare una parola = cercare una sottostringa.

    pi = 3 . c  [spazio] ...   (la parte intera 3 sarebbe la lettera "c";
                                noi leggiamo solo la parte dopo la virgola,
                                la posizione 1 e' la prima cifra frazionaria)

Perche' base 27 e non "due cifre decimali per lettera"? Perche' e' la codifica
piu' densa possibile: una parola di n caratteri la si aspetta entro ~27^n
posizioni, mentre con coppie di cifre decimali servirebbero ~100^n cifre.

COSA E' VERO E COSA NO (onesta' prima di tutto)
-----------------------------------------------
1. "Pi greco contiene ogni testo" NON e' un teorema. Sarebbe vero se pi greco
   fosse un numero NORMALE (ogni blocco di cifre compare con la frequenza
   attesa), cosa che tutti credono e i dati confermano, ma nessuno ha
   dimostrato. Non e' nemmeno dimostrato che ogni cifra compaia infinite volte.
2. Anche dandolo per vero, un testo di n caratteri compare per la prima volta
   attorno alla posizione 27^n. Per n = 6 servono ~400 milioni di caratteri;
   per la Divina Commedia (n ~ 500.000) la posizione e' un numero con ~700.000
   cifre: non calcolabile, ne' ora ne' mai (l'universo osservabile ha ~10^80
   atomi).
3. Il punto profondo: l'INDIRIZZO del testo dentro pi greco e' lungo quanto il
   testo stesso. Pi greco non "contiene" informazione piu' di quanto la
   contenga l'elenco di tutte le stringhe possibili: per ritrovare la Commedia
   devi gia' averla. Il comando `indirizza` lo fa vedere con i numeri.

USO
---
    python3 pi_linguaggio.py cerca dante amor pi zeta      # prima occorrenza
    python3 pi_linguaggio.py leggi 1 200                   # 200 caratteri dalla pos. 1
    python3 pi_linguaggio.py stima "nel mezzo del cammin"  # dove ce lo aspettiamo
    python3 pi_linguaggio.py stima --file commedia.txt
    python3 pi_linguaggio.py stima --lunghezza 530000      # ~ Divina Commedia
    python3 pi_linguaggio.py trova dante                   # qualunque parola...
    python3 pi_linguaggio.py trova "nel mezzo del cammin di nostra vita"   # ...o frase
    python3 pi_linguaggio.py trova --file canzone.txt      # ...o canzone, libro
    (`trova` = `indirizza`: posizione esatta se il testo compare intero,
     altrimenti la scomposizione in frammenti (posizione, lunghezza))

Opzione globale:  -n N   quanti caratteri di pi greco in base 27 calcolare
                         (default 2.000.000; il risultato va in cache).

Richiede gmpy2 (pip install gmpy2). Pi greco e' calcolato con la serie di
Chudnovsky (binary splitting) e poi convertito esattamente in base 27.
"""

import argparse
import math
import os
import sys
import time
import unicodedata

try:
    import gmpy2
    from gmpy2 import mpz
except ImportError:
    sys.exit("Serve gmpy2:  pip install gmpy2")

ALFABETO = " abcdefghijklmnopqrstuvwxyz"          # cifra k in base 27 -> ALFABETO[k]
BASE = len(ALFABETO)                               # 27
LOG10_BASE = math.log10(BASE)                      # cifre decimali per carattere
_CIFRE_GMP = "0123456789abcdefghijklmnopq"         # come gmpy2 scrive la base 27
_TRADUCI = str.maketrans(_CIFRE_GMP, ALFABETO)
CACHE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".cache_pi")


# --------------------------------------------------------------------------
# Pi greco
# --------------------------------------------------------------------------
def pi_decimale(cifre):
    """floor(pi * 10^cifre) come intero, con Chudnovsky + binary splitting."""
    C3_24 = mpz(640320) ** 3 // 24

    def bs(a, b):
        if b - a == 1:
            if a == 0:
                p = q = mpz(1)
            else:
                p = mpz(6 * a - 5) * (2 * a - 1) * (6 * a - 1)
                q = mpz(a) ** 3 * C3_24
            t = p * (13591409 + 545140134 * a)
            return p, q, (-t if a & 1 else t)
        m = (a + b) // 2
        p1, q1, t1 = bs(a, m)
        p2, q2, t2 = bs(m, b)
        return p1 * p2, q1 * q2, t1 * q2 + p1 * t2

    termini = cifre // 14 + 2                      # ~14,18 cifre per termine
    _, q, t = bs(0, termini)
    radice = gmpy2.isqrt(mpz(10005) * mpz(10) ** (2 * cifre))
    return q * 426880 * radice // t


def pi_testo(n, verbose=True):
    """I primi n caratteri della parte frazionaria di pi greco in base 27."""
    percorso = os.path.join(CACHE_DIR, f"pi_base27_{n}.txt")
    if os.path.exists(percorso):
        with open(percorso, encoding="ascii") as f:
            testo = f.read()
        if len(testo) == n:
            return testo
    if verbose:
        print(f"[calcolo {n:,} caratteri di pi greco in base 27...]", file=sys.stderr)
    t0 = time.time()
    guardia = 30                                   # cifre decimali di sicurezza
    cifre = int(n * LOG10_BASE) + guardia
    p = pi_decimale(cifre)                         # pi * 10^cifre
    x = p * mpz(BASE) ** n // mpz(10) ** cifre     # floor(pi * 27^n)
    grezzo = x.digits(BASE)                        # "3" + n cifre frazionarie
    assert grezzo[0] == "3" and len(grezzo) == n + 1
    testo = grezzo[1:].translate(_TRADUCI)
    os.makedirs(CACHE_DIR, exist_ok=True)
    with open(percorso, "w", encoding="ascii") as f:
        f.write(testo)
    if verbose:
        print(f"[fatto in {time.time() - t0:.1f} s, salvato in cache]", file=sys.stderr)
    return testo


# --------------------------------------------------------------------------
# Testo <-> alfabeto di 27 simboli
# --------------------------------------------------------------------------
def normalizza(s):
    """Minuscole, niente accenti, tutto cio' che non e' a-z diventa spazio."""
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = "".join(c if "a" <= c <= "z" else " " for c in s)
    return " ".join(s.split())


def in_cifre(s):
    """La stringa come sequenza di cifre in base 27 (per mostrarla)."""
    return [ALFABETO.index(c) for c in s]


def potenza_leggibile(n_caratteri):
    """27^n scritto in modo umano."""
    esp = n_caratteri * LOG10_BASE
    if esp < 15:
        return f"{BASE ** n_caratteri:,}"
    mant = 10 ** (esp - math.floor(esp))
    return f"{mant:.2f} x 10^{math.floor(esp):,}"


# --------------------------------------------------------------------------
# Comandi
# --------------------------------------------------------------------------
def cmd_cerca(args):
    pi = pi_testo(args.n)
    print(f"Cerco nei primi {len(pi):,} caratteri di pi greco (base 27).\n")
    for grezza in args.parole:
        parola = normalizza(grezza)
        if not parola:
            continue
        pos = pi.find(parola)
        attesa = potenza_leggibile(len(parola))
        if pos < 0:
            print(f"  '{parola}': NON trovata. Attesa attorno alla posizione ~{attesa}"
                  f" ({len(parola)} caratteri -> 27^{len(parola)}).")
            continue
        quante = pi.count(parola)
        a, b = max(0, pos - 12), min(len(pi), pos + len(parola) + 12)
        contesto = pi[a:pos] + "[" + pi[pos:pos + len(parola)] + "]" + pi[pos + len(parola):b]
        print(f"  '{parola}': posizione {pos + 1:,}  "
              f"(occorrenze: {quante:,}; attesa ~{attesa})")
        print(f"      cifre base 27: {in_cifre(parola)}")
        print(f"      contesto: ...{contesto}...")


def cmd_leggi(args):
    pi = pi_testo(max(args.n, args.posizione + args.lunghezza))
    pezzo = pi[args.posizione - 1: args.posizione - 1 + args.lunghezza]
    print(f"pi greco, base 27, posizioni {args.posizione:,}-"
          f"{args.posizione + len(pezzo) - 1:,}:\n")
    for i in range(0, len(pezzo), 80):
        print("  " + pezzo[i:i + 80])


def _testo_da_args(args):
    if args.file:
        with open(args.file, encoding="utf-8", errors="replace") as f:
            return normalizza(f.read())
    if not args.testo:
        sys.exit("Dammi un testo oppure --file PERCORSO.")
    return normalizza(" ".join(args.testo))


def cmd_stima(args):
    if args.lunghezza:
        n = args.lunghezza
        print(f"Testo ipotetico di {n:,} caratteri (alfabeto di 27 simboli).\n")
    else:
        testo = _testo_da_args(args)
        n = len(testo)
        print(f"Testo normalizzato: {n:,} caratteri (alfabeto di 27 simboli).")
        print(f"Inizio: '{testo[:60]}{'...' if n > 60 else ''}'\n")
    esp = n * LOG10_BASE
    print(f"SE pi greco e' normale (congettura, non teorema), la prima occorrenza")
    print(f"e' attesa attorno alla posizione 27^{n:,} = {potenza_leggibile(n)}.")
    print(f"Solo per SCRIVERE quella posizione servono ~{math.ceil(esp):,} cifre decimali:")
    print(f"l'indirizzo e' lungo quanto il testo ({n:,} caratteri = "
          f"{math.ceil(esp):,} cifre decimali di informazione).\n")
    # Tempo: il record di calcolo di pi greco e' dell'ordine di 10^14 cifre.
    record = 14
    if esp <= record:
        print(f"Raggiungibile: il record mondiale e' ~10^{record} cifre decimali.")
    else:
        print(f"Il record mondiale di calcolo di pi greco e' ~10^{record} cifre:")
        print(f"mancano {esp - record:,.0f} ordini di grandezza. Per confronto: atomi")
        print("nell'universo osservabile ~10^80. Non e' una questione di computer")
        print("piu' potenti: e' fuori da qualunque fisica.")
    k = int(math.log(args.n) / math.log(BASE))
    print(f"\nCon {args.n:,} caratteri calcolati ci si aspetta di trovare quasi tutte")
    print(f"le stringhe fino a ~{k} caratteri, e praticamente nessuna oltre ~{k + 2}.")


def cmd_indirizza(args):
    """Scompone il testo in frammenti presenti in pi greco: (posizione, lunghezza)."""
    testo = _testo_da_args(args)
    totale = len(testo)
    if args.max_caratteri and totale > args.max_caratteri:
        testo = testo[:args.max_caratteri]
    pi = pi_testo(args.n)
    frammenti = []
    i = 0
    while i < len(testo):
        pos, lung = -1, 0
        # allunga finche' il frammento compare ancora dentro pi greco
        while i + lung < len(testo):
            # la prima occorrenza del frammento piu' lungo non puo' precedere
            # quella del suo prefisso: si riparte da li'
            p = pi.find(testo[i:i + lung + 1], max(pos, 0))
            if p < 0:
                break
            pos, lung = p, lung + 1
        frammenti.append((pos + 1, lung, testo[i:i + lung]))
        i += lung

    n = len(testo)
    if len(frammenti) == 1:
        print(f"TROVATO INTERO alla posizione {frammenti[0][0]:,} di pi greco.\n")
    else:
        print(f"Non compare intero (atteso attorno a ~{potenza_leggibile(n)}): "
              f"lo ricompongo a frammenti.\n")
    print(f"Testo: {n:,} caratteri"
          + (f" (i primi di {totale:,})" if n < totale else "")
          + f"; pi greco: primi {len(pi):,} caratteri in base 27.\n")
    mostra = frammenti if args.tutti else frammenti[:25]
    print("  posizione   lung  frammento")
    for pos, lung, pezzo in mostra:
        print(f"  {pos:>9,}   {lung:>4}  '{pezzo}'")
    if len(mostra) < len(frammenti):
        print(f"  ... ({len(frammenti) - len(mostra):,} altri frammenti; --tutti per vederli)")

    # verifica: ricostruisco il testo usando SOLO pi greco e gli indirizzi
    ricostruito = "".join(pi[p - 1:p - 1 + l] for p, l, _ in frammenti)
    assert ricostruito == testo, "ricostruzione fallita"

    bit_testo = n * math.log2(BASE)
    bit_lung = math.log2(max(l for _, l, _ in frammenti) + 1)
    bit_indirizzi = len(frammenti) * (math.log2(len(pi)) + bit_lung)
    print(f"\nRicostruzione da pi greco + indirizzi: OK ({len(frammenti):,} frammenti, "
          f"lunghezza media {n / len(frammenti):.2f}).")
    print(f"Informazione nel testo:       {bit_testo:>12,.0f} bit")
    print(f"Informazione negli indirizzi: {bit_indirizzi:>12,.0f} bit  "
          f"({bit_indirizzi / bit_testo:.2f} volte il testo)")
    print("\nMorale: il testo 'c'e'' dentro pi greco, ma dire DOVE costa piu' che")
    print("scrivere il testo. Pi greco e' una biblioteca senza catalogo.")


def main():
    ap = argparse.ArgumentParser(
        description="Pi greco in base 27 letto come testo.",
        formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    ap.add_argument("-n", type=int, default=2_000_000,
                    help="caratteri di pi greco (base 27) da usare [2.000.000]")
    sub = ap.add_subparsers(dest="comando", required=True)

    c = sub.add_parser("cerca", help="prima occorrenza di una o piu' parole")
    c.add_argument("parole", nargs="+")
    c.set_defaults(f=cmd_cerca)

    c = sub.add_parser("leggi", help="legge pi greco come testo da una posizione")
    c.add_argument("posizione", type=int)
    c.add_argument("lunghezza", type=int, nargs="?", default=400)
    c.set_defaults(f=cmd_leggi)

    for nome, fn, aiuto in (
            ("stima", cmd_stima, "dove ci si aspetta un testo (anche lunghissimo)"),
            ("indirizza", cmd_indirizza, "scompone un testo in frammenti trovati in pi greco")):
        c = sub.add_parser(nome, help=aiuto,
                           aliases=["trova"] if nome == "indirizza" else [])
        c.add_argument("testo", nargs="*")
        c.add_argument("--file", help="file di testo (UTF-8)")
        if nome == "stima":
            c.add_argument("--lunghezza", type=int,
                           help="basta la lunghezza in caratteri, senza il testo")
        if nome == "indirizza":
            c.add_argument("--max-caratteri", type=int, default=5000,
                           help="usa solo i primi N caratteri del testo [5000; 0 = tutti]")
            c.add_argument("--tutti", action="store_true", help="mostra tutti i frammenti")
        c.set_defaults(f=fn)

    args = ap.parse_args()
    if getattr(args, "posizione", 1) < 1:
        ap.error("la posizione parte da 1")
    args.f(args)


if __name__ == "__main__":
    main()
