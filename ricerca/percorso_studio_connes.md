# Percorso di studio: dal punto di partenza al fronte Connes–Consani

Obiettivo finale: leggere e capire "Weil positivity and trace formula, the
archimedean place" ([arXiv:2006.13771](https://arxiv.org/abs/2006.13771)) —
il paper dove la positività è dimostrata nel caso semplice — e la formulazione
precisa dell'ostacolo semilocale. Stima onesta: 2–4 anni di studio serio part-time
per arrivare al livello 4. Non è un percorso per "provare idee": è il percorso per
capire *perché* le idee facili falliscono e dove si gioca la partita vera.

Ogni tappa ha un **test di uscita**: se non lo passi, la tappa non è finita.

## Tappa 0 — Analisi complessa solida (3–6 mesi)

- **Testo**: Stein & Shakarchi, *Complex Analysis* (Princeton Lectures II).
- Temi chiave: olomorfia, residui, prodotti infiniti, continuazione analitica,
  funzione Gamma, teorema di Hadamard sui prodotti.
- **Test di uscita**: dimostrare da solo, su carta, l'equazione funzionale di ζ
  (è il cap. 6-7 di Stein-Shakarchi) e spiegare perché gli zeri banali stanno
  in −2, −4, −6, …

## Tappa 1 — Teoria analitica dei numeri (6–12 mesi)

- **Testi**: Davenport, *Multiplicative Number Theory*; Edwards, *Riemann's
  Zeta Function* (Dover, economico: contiene la traduzione del paper originale
  di Riemann del 1859 — leggerlo è un'esperienza).
- Temi: prodotto di Eulero, teorema dei numeri primi con regione senza zeri,
  formula esplicita di Riemann–von Mangoldt (il "le onde degli zeri" dei
  nostri esperimenti, reso rigoroso), teorema di Dirichlet con le L-funzioni.
- **Test di uscita**: derivare la formula esplicita per ψ(x) e spiegare
  esattamente dove l'ipotesi Re(ρ) = 1/2 migliora il termine d'errore.

## Tappa 2 — Numeri p-adici e adeli (6–9 mesi)

- **Testi**: Gouvêa, *p-adic Numbers* (introduttivo); poi Ramakrishnan &
  Valenza, *Fourier Analysis on Number Fields* — che culmina nella **tesi di
  Tate (1950)**, la dimostrazione adelica dell'equazione funzionale.
- Questo è il linguaggio del nostro esperimento `stringhe_adeliche.py`: i
  fattori Γ_p e Γ_∞ sono le "zeta locali" di Tate; la formula di Freund–Witten
  è un caso della formula di Tate.
- **Test di uscita**: rifare la dimostrazione di Tate e riconoscere in essa
  i tre ingredienti del nostro script (fattori locali, prodotto, regolarizzazione).

## Tappa 3 — Analisi funzionale e teoria degli operatori (6–9 mesi)

- **Testo**: Reed & Simon, *Methods of Modern Mathematical Physics I*
  (+ il cap. su estensioni autoaggiunte del vol. II).
- Temi: spazi di Hilbert, spettro, operatori illimitati, **criteri di
  autoaggiunzione e indici di difetto di von Neumann** — il punto esatto dove
  l'hamiltoniana di Bender–Brody–Müller si rompe; operatori di Toeplitz,
  proiezioni, tracce.
- **Test di uscita**: spiegare con precisione perché "simmetrico" non implica
  "autoaggiunto", e perché per Hilbert–Pólya serve la seconda proprietà.

## Tappa 4 — Il programma Connes–Consani (12+ mesi, a regime)

In ordine di lettura:
1. Khalkhali, *What is new with Connes' approach to RH?*
   ([survey](https://www.math.uwo.ca/faculty/khalkhali/files/TehProg.pdf)) — la mappa.
2. Connes, *Trace formula in noncommutative geometry and the zeros of the
   Riemann zeta function* (Selecta Math. 1999) — il punto di partenza:
   lo spazio delle classi di adeli, la realizzazione spettrale, l'equivalenza
   con la formula di traccia.
3. Connes & Consani, *Weil positivity and trace formula, the archimedean
   place* ([arXiv:2006.13771](https://arxiv.org/abs/2006.13771)) — il teorema
   di positività nel caso semplice. **La destinazione del percorso.**
4. Connes, Consani & Moscovici, *Zeta zeros and prolate wave operators*
   ([arXiv:2310.18423](https://arxiv.org/abs/2310.18423)) e *Zeta Spectral
   Triples* (arXiv:2511.22755, 2025) — il fronte vivo.
- Riferimento d'ambiente: Connes & Marcolli, *Noncommutative Geometry,
  Quantum Fields and Motives* (PDF libero sul sito di Marcolli).
- **Test di uscita**: enunciare con tutte le ipotesi il teorema 1 di
  2006.13771 e spiegare cosa cambia nel caso semilocale.

## Binario parallelo — Lean (continuo, dal giorno 1)

La formalizzazione costringe a capire ogni passo. Progressione naturale sul
nostro progetto `numeriprimi`:
1. Formalizzare l'**enunciato** del criterio di Lagarias (equivalente
   elementare di RH: σ(n) ≤ H_n + e^{H_n}·log(H_n) per ogni n ≥ 1 — solo
   aritmetica e log!) e verificarlo numericamente per piccoli n.
2. Contribuire al progetto [PrimeNumberTheoremAnd](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd)
   (issue marcate per difficoltà).
3. A regime tappa 2: formalizzare pezzi di analisi adelica mancanti in Mathlib.

## Regole d'igiene mentale (dalle lezioni di questa sessione)

1. Ogni idea deve rispondere a: *da dove esce 1/2? dove entra il prodotto di
   Eulero? è definita senza già conoscere i primi?*
2. Diffidare delle coincidenze numeriche senza meccanismo (lezione di Epstein).
3. Le riformulazioni equivalenti (Remmen, Lagarias, Weil) spostano il problema,
   non lo riducono — sono utili se il nuovo linguaggio ha strumenti in più.
4. Il progresso reale al fronte si misura in casi parziali dimostrati
   (archimedeo ✓, semilocale ✗), non in formalismi nuovi.
