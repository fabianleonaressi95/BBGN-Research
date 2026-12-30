# Q6 Freudenthal A/B — trasferimento dell'inerzia esatta

**Provenienza:** `fabianleonaressi95/theorem`, PR [#2008](https://github.com/fabianleonaressi95/theorem/pull/2008) e [#2001](https://github.com/fabianleonaressi95/theorem/pull/2001); contesto PR #2007 (test) e #2006 (decisione metodologica).

## Oggetto
Certificare l'inerzia esatta `(n_+, n_-, n_0)` di quattro matrici simmetriche razionali agli estremi dei pencil Q6 Freudenthal A/B, costruiti come `M(epsilon, mu) = K(epsilon) - mu G(epsilon)`. I conteggi negativi attesi nel codice sono A-left 7, A-right 6, B-left 6, B-right 7: sono target, non risultati certificati finché i calcoli completi non terminano con evidenza esatta.

## File trasferiti
- `q6_freudenthal_ab_exact_audit.py`: dati geometrici Freudenthal, basi locali e assemblaggio esatto.
- `q6_freudenthal_ab_exact_inertia.py`: costruzione dei pencil e matrici endpoint razionali.
- `q6_exact_block_ldlt.py`: LDLᵀ sparso simmetrico-indefinito su QQ, minimum-degree, pivot 1×1/2×2, aggiornamenti esatti e verifica di `P A P^T = L D L^T`.
- `q6_freudenthal_ab_charpoly_inertia.py`: metodo indipendente con polinomio caratteristico esatto via FLINT dopo eliminazione dei denominatori positivi. La simmetria reale garantisce radici reali; le variazioni di segno contano gli autovalori negativi e la molteplicità della radice zero dà la nullità.
- Due file di test razionali; workflow breve di compilazione e regressione, non certificazione degli endpoint.

## Confini epistemici
1. I test piccoli non certificano le matrici endpoint di dimensione 1720.
2. `EXACT_CERTIFICATE` richiede tutti e quattro i calcoli completi, parametri, dimensioni, hash, nullità, conteggi d'inerzia e verifica esatta della fattorizzazione o del certificato polinomiale.
3. Il metodo LDLᵀ usa pivot simmetrici 1×1/2×2; non è una completa implementazione Bunch–Kaufman a soglia.
4. Nessuna novità è rivendicata per LDLᵀ sparso, pivoting 1×1/2×2, minimum-degree o metodo del polinomio caratteristico.
5. L'inerzia agli estremi può sostenere l'esistenza di un crossing sotto le ipotesi appropriate; **l'unicità resta OPEN** e richiede una dimostrazione distinta.
6. Timeout, cancellazioni, workflow incompleti e ricostruzioni fallite non sono risultati matematici.

## Letteratura
- Ashcraft, Grimes & Lewis (1999), *Accurate Symmetric Indefinite Linear Equation Solvers*, DOI 10.1137/S0895479896296921.
- Ashcraft & Liu (1998), *Robust Ordering of Sparse Matrices using Multisection*, DOI 10.1137/S0895479896299081.
- George & Ng (1988), *On the Complexity of Sparse QR and LU Factorization of Finite-Element Matrices*, DOI 10.1137/0909057.
- Lourenco & Moreno-Centeno (2022), *Exactly Solving Sparse Rational Linear Systems via Roundoff-Error-Free Cholesky Factorizations*, DOI 10.1137/20M1371592 (SPD scope, non LDLᵀ indefinito).
- Druinsky, Carlebach & Toledo (2015), *Wilkinson's Inertia-Revealing Factorization and Its Application to Sparse Matrices*, arXiv:1511.08547 (alternativa sperimentale, non collegata al certificato endpoint).

## Separazione
Questo filone resta distinto dagli audit preesistenti delle matrici 1720/Gershgorin, dalle decomposizioni CRR-6 radiale/trasversa/Schur e dai dossier geometrici BBGN B7/Q6. Non identificare questi oggetti senza mappe esplicite di spazi, basi e congruenze.

## Gate di accettazione
- [ ] Eseguire il preflight nel repository di destinazione.
- [ ] Confrontare hash, dimensioni e parametri dell'assemblaggio sorgente/destinazione.
- [ ] Eseguire i quattro endpoint e conservare log e certificati JSON.
- [ ] Confrontare LDLᵀ e polinomio caratteristico dove fattibile.
- [ ] Misurare fill-in, memoria, crescita dei coefficienti e tempi.
- [ ] Lasciare OPEN l'unicità del crossing finché non è dimostrata.
- [ ] Nessun merge senza autorizzazione esplicita.

I file provengono dai branch PR #2008 e #2001, non mergeate al momento del trasferimento. La copia non modifica né chiude le PR sorgenti.
