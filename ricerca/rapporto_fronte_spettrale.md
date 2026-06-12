# Il fronte spettrale di RH (Hilbert–Pólya, 2017–2026) — rapporto verificato

*Ricerca multi-agente del 10/06/2026: 20 fonti, 25 affermazioni chiave
verificate adversarialmente — 25 confermate, 0 respinte (3-0 unanime su tutte).*

## Sintesi

Il programma Hilbert–Pólya non è dimostrato, ma si è spostato in modo netto
dalla fisica euristica alla teoria rigorosa degli operatori. La linea oggi più
credibile è Connes–Consani–Moscovici, che ha *inglobato* l'idea di
Berry–Keating dentro un quadro dove l'autoaggiunzione si dimostra.

## 1. Berry–Keating (H = xp): il difetto diagnosticato dagli autori stessi

- SIAM Review 1999: la quantizzazione di `H = xp` riproduce il conteggio
  liscio degli zeri `t/2π·log(t/2πe) + 7/8`, **compresa la costante 7/8**.
- Difetto fatale, dichiarato dagli autori: il moto classico è illimitato →
  spettro continuo; "il problema maggiore che resta è trovare condizioni al
  contorno che rendano xp un operatore hermitiano ben definito a spettro
  discreto". Mai trovate.
- Tutti i successori hanno sbattuto sullo stesso muro (tutti verificati 3-0):
  - **Sierra (2014)**: fermione di Dirac in spaziotempo di Rindler — gli zeri
    appaiono solo per fasi al contorno legate alla *fase di zeta*: dato
    aritmetico inserito a mano.
  - **Oscillatore di Born generalizzato (JHEP 2023)**: la regolarizzazione
    migliore esistente; riproduce il conteggio liscio ordine per ordine
    (verificato fino a m=8), ma — ammissione testuale degli autori — "nessuna
    evidenza diretta di una relazione con i numeri primi o con la zeta è
    emersa". Solo la parte liscia, mai l'aritmetica.

## 2. Bender–Brody–Müller (PRL 2017): condizionale, e conceduto

- L'operatore è non-hermitiano; la realtà degli autovalori è argomentata via
  simmetria PT ("allowing for the possibility", non un teorema); la metrica è
  dichiarata euristica dagli autori; RH seguirebbe solo "se l'analisi può
  essere resa rigorosa".
- **Critica di Bellissard** (arXiv:1704.02644): l'impulso sulla semiretta non
  ammette estensioni autoaggiunte; le autofunzioni (zeta di Hurwitz sulla
  retta critica) non sono L²; lo spazio di Hilbert è ambiguo.
- **Concessione decisiva (Bender & Brody 2018**, J. Phys. A 51, 135203):
  perfino l'autoaggiunzione *nota* dell'operatore di Berry–Keating su L²(ℝ₊)
  **non basterebbe per RH**, perché le autofunzioni `x^{-z}` fuori dalla retta
  critica non sono escluse. La linea BBM è, di fatto, chiusa come via di
  dimostrazione.
- Morale: è la conferma vivente della regola "da dove esce 1/2?" — senza un
  meccanismo che escluda gli zeri fuori retta, nessun operatore basta.

## 3. Il ponte dimostrato: xp sopravvive dentro il programma Connes

- **PNAS 2022** (Connes–Moscovici, peer-reviewed): gli autovalori negativi
  dell'estensione autoaggiunta dell'operatore prolato sferoidale riproducono
  rigorosamente il comportamento ultravioletto dei *quadrati* degli zeri.
  Le autofunzioni vivono nello spazio di Sonin.
- **Ann. Funct. Anal. 2024** (premio Best Paper 2025): identità di struttura
  dimostrata — **l'operatore prolato = (operatore di scala)² + graduazione
  dei polinomi ortogonali**, dove l'operatore di scala è unitariamente
  equivalente a (xp+px)/2. **L'intuizione di Berry–Keating è letteralmente
  dentro il programma di Connes, come teorema.** Esteso al caso semilocale.

## 4. Zeta Spectral Triples (arXiv:2511.22755, nov 2025) — il fronte vivo

- Operatori **genuinamente autoaggiunti** (garanzia rigorosa via estensione
  del teorema di Carathéodory–Fejér per matrici di Toeplitz, Connes–van
  Suijlekom CMP 2025), costruiti come perturbazioni di rango uno della tripla
  spettrale dell'operatore di scala su [λ⁻¹, λ], **usando solo prodotti di
  Eulero sui primi p ≤ λ²**.
- Spettri che coincidono numericamente con i primi ~50 zeri: errore 2.5·10⁻⁵⁵
  sul primo zero, ~10⁻³ sul cinquantesimo.
- **Il varco residuo**: la convergenza per N, λ → ∞ è congetturale, e gli
  autori dichiarano che una dimostrazione rigorosa di tale convergenza
  stabilirebbe RH. Caveat: preprint non ancora peer-reviewed; numeri
  auto-riportati, nessuna replica indipendente trovata (giugno 2026).

## Il quadro unificato dei due rapporti

I due fronti indagati (positività e spettrale) convergono sullo **stesso
gruppo e sullo stesso muro**, visto da due lati:
- lato positività: estendere la positività di Weil dall'archimedeo al
  semilocale (⟹ RH);
- lato spettrale: dimostrare la convergenza degli spettri delle zeta
  spectral triples agli zeri (⟹ RH).
Le risposte a "da dove esce 1/2?" e "dove entra il prodotto di Eulero?" in
questo programma esistono (autoaggiunzione via Toeplitz; prodotti di Eulero
nella costruzione): è l'unico quadro noto che supera i nostri tre test di
sanità. Resta da superare il quarto: dimostrare il limite.

## Domande aperte individuate

1. Repliche indipendenti dei numeri di 2511.22755? Valutazioni di esperti
   fuori dalla scuola di Connes?
2. La linea BBM è formalmente abbandonata in letteratura?
3. Si può iniettare aritmetica vera nell'oscillatore di Born generalizzato
   senza inserire la fase di zeta a mano?

## Fonti principali

Berry–Keating SIAM Rev. 1999 · Sierra [arXiv:1404.4252](https://arxiv.org/abs/1404.4252) ·
Giordano–Negro–Tateo [arXiv:2307.15025](https://arxiv.org/abs/2307.15025) ·
BBM [arXiv:1608.03679](https://arxiv.org/abs/1608.03679) ·
Bellissard [arXiv:1704.02644](https://arxiv.org/abs/1704.02644) ·
replica BBM [arXiv:1705.06767](https://arxiv.org/abs/1705.06767) ·
concessione 2018 [arXiv:1710.04411](https://arxiv.org/abs/1710.04411) ·
PNAS 2022 [doi:10.1073/pnas.2123174119](https://www.pnas.org/doi/10.1073/pnas.2123174119) ·
prolati AFA 2024 [arXiv:2310.18423](https://arxiv.org/abs/2310.18423) ·
Zeta Spectral Triples [arXiv:2511.22755](https://arxiv.org/abs/2511.22755)
