# GEOM-16 — Connessione curva: complesso curvo, correzione di Maurer–Cartan e ostruzione BGG

**Stato:** `PROVED` (identità di curvatura, Bianchi e criterio esatto per una correzione); `OPEN` (esistenza di una correzione finito-dimensionale per la connessione Cayley specifica di PR #16).
**Dipendenza:** GEOM-13, connessione (SO(3;\mathbb Q)) e certificato razionale del residuo Yang–Mills non nullo.

## 1. La derivata covariante curva non è nilpotente

Per una connessione (A), la derivata covariante estesa alle forme soddisfa (d_A^2\omega=F_A\wedge\omega). La nilpotenza equivale alla piattezza nella rappresentazione considerata; non va imposta in regime curvo. L'identità di Bianchi (d_AF_A=0) è invece compatibile con (F_A\ne0). GEOM-13 certifica la versione discreta non-abeliana sui 160 cubi. Il residuo Yang–Mills non nullo esclude il detour standard che richiede una connessione Yang–Mills, non ogni possibile risoluzione corretta.

## 2. Criterio generale di correzione su un modulo graduato esteso

Sia ((\mathcal E^\bullet,d_A)) il modulo graduato discreto e sia (\mathcal K^\bullet) un modulo ausiliario. Sul modulo totale (\widetilde{\mathcal E}^\bullet=\mathcal E^\bullet\oplus\mathcal K^\bullet), si cerchi un operatore di grado (+1), (\widetilde d=d_A+C). La condizione necessaria e sufficiente di nilpotenza è
\[
\boxed{d_A^2+d_AC+Cd_A+C^2=0.}
\]
Poiché (d_A^2=F_A\wedge\), diventa
\[
\boxed{F_A\wedge+[d_A,C]_{\rm gr}+C^2=0,}
\]
con ([d_A,C]_{\rm gr}=d_AC+Cd_A). Questa è l'equazione di Maurer–Cartan curva per il complesso aumentato. Non afferma che (C) esista automaticamente: l'esistenza dipende dal modulo ausiliario, dai gradi, dalle simmetrie e dalle condizioni al bordo.

## 3. Sistema finito esatto

Scrivendo (\widetilde d) in blocchi rispetto a (\mathcal E\oplus\mathcal K), la condizione (\widetilde d^2=0) produce identità di blocco lineari-quadratiche nei coefficienti razionali dei correttivi.

Per Q6/PR #16 una realizzazione finita deve:
1. fissare gradi e dimensioni di ogni (\mathcal K^k);
2. fissare il supporto locale consentito dei blocchi correttivi;
3. imporre equivarianza rispetto alle trasformazioni di gauge e alle simmetrie dichiarate;
4. risolvere (\widetilde d_{k+1}\widetilde d_k=0) su (\mathbb Q);
5. verificare rango, coomologia e riduzione al complesso piatto quando (F_A=0).

Un certificato valido è una lista di matrici razionali (\widetilde d_k) con prodotto nullo verificato esattamente. In una famiglia parametrica, i prodotti devono annullarsi identicamente nei parametri.

## 4. Bianchi: compatibilità, non soluzione

(d_AF_A=0) è la condizione geometrica di compatibilità della curvatura; non implica da sola la risolvibilità dell'equazione di Maurer–Cartan per (C). Il residuo Yang–Mills non nullo non impedisce una correzione generale, ma vieta di importare senza verifica il detour Yang–Mills standard.

Distinzione operativa:
- `curved complex`: (d_A^2=F_A\wedge), dato geometrico corretto ma non un complesso ordinario;
- `augmented cochain complex`: (\widetilde d^2=0) su un modulo esteso, da costruire e certificare;
- `BGG/detour complex`: caso speciale con ipotesi geometriche aggiuntive, da verificare separatamente.

## 5. Piano costruttivo per PR #16

Partire dalle matrici di trasporto Cayley e dalla curvatura esatta; introdurre il modulo ausiliario minimo compatibile con i gradi di (F_A\wedge); parametrizzare i blocchi (C) con coefficienti razionali e supporto sulle celle adiacenti; risolvere il sistema quadratico di nilpotenza; minimizzare la dimensione ausiliaria solo dopo aver trovato una soluzione; controllare il limite piatto e l'equivarianza di gauge. Un'eventuale inconsistenza vale soltanto per la classe di ausiliari/supporti esaminata, non come impossibilità assoluta.

## 6. Letteratura di riferimento

- S. H. Christiansen e K. Hu, *Finite Element Systems for Vector Bundles: Elasticity and Curvature*, Foundations of Computational Mathematics 23 (2023), 545–596.
- A. R. Gover, A. Latini, A. Waldron, *Metric Projective Geometry, BGG Detour Complexes and Partially Massless Gauge Theories* (2016). Le ipotesi specifiche dei detour complexes devono essere controllate prima del trasferimento al caso discreto.

**Classificazione:** identità di curvatura/Bianchi e criterio Maurer–Cartan `PROVED`; esistenza di un complesso aumentato per la connessione curva Cayley di PR #16 `OPEN`.


## 6. Exact finite-dimensional uncurving by a shifted contractible copy (EXACT_CERTIFICATE_Q)

For the specific curved D34/Cayley data, the audit rebuilds the exact rational matrices
\[
D_0:\mathbb Q^{192}\to\mathbb Q^{576},\qquad
D_1:\mathbb Q^{576}\to\mathbb Q^{720},
\]
and the nonzero curvature defect \\(F=D_1D_0\\ne0\\). The exact sparse-matrix witness is \\(F_{0,9}=244/7497\\). It then introduces one degree-shifted auxiliary copy and defines
\[
Q_0x=(D_0x,x),
\]
\[
Q_1(x,y)=(D_1x-Fy,\;x-D_0y),
\]
\[
Q_2(u,v)=u-D_1v.
\]
The dimensions are
\[
\mathbb Q^{192}\xrightarrow{Q_0}
\mathbb Q^{576}\oplus\mathbb Q^{192}
\xrightarrow{Q_1}
\mathbb Q^{720}\oplus\mathbb Q^{576}
\xrightarrow{Q_2}\mathbb Q^{720}.
\]
Because \(F=D_1D_0\), direct block multiplication gives
\[
Q_1Q_0=0,\qquad Q_2Q_1=0
\]
entry-by-entry over \(\mathbb Q\). Exactness follows without a numerical rank calculation:
- \(Q_0\) is injective from its identity component;
- if \(Q_1(x,y)=0\), its lower component gives \(x=D_0y\), hence \((x,y)=Q_0y\);
- if \(Q_2(u,v)=0\), then \(u=D_1v\), and \((u,v)=Q_1(v,0)\);
- \(Q_2\) is surjective from its identity component.

Consequently the augmented sequence is an **exact, contractible finite-dimensional complex**, with ranks \(192,576,720\). The original curved operators \(D_0,D_1\) are retained as explicit blocks, while the defect is absorbed by the auxiliary block \(-F\). The construction is natural under simultaneous gauge transformations of the original complex and its shifted copy; when \(F=0\), the correction block vanishes.

**Important scope limitation:** this is a universal acyclic uncurving/dilation (a mapping-cone-type construction), not a nontrivial BGG detour and not a theorem that the original curved cohomology is preserved. It solves the finite square-zero augmentation problem in a precise, explicit sense. A geometrically minimal, local, non-acyclic BGG resolution with prescribed cohomology remains OPEN.
