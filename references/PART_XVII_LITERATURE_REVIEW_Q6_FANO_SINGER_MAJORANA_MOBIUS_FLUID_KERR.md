# PART XVII — Bibliografia ragionata e verifica di compatibilità
## Q6–Fano–Singer, Hodge, Majorana, Möbius, fluidi geometrici e giunzioni Kerr

**Repository:** fabianleonaressi95/BBGN-Research  
**Branch:** research/master-q6-majorana-psu-mobius-integration  
**PR:** [#57 — Master Integration](https://github.com/fabianleonaressi95/BBGN-Research/pull/57)

> Una citazione bibliografica non certifica un risultato BBGN. Un'identità finita verificata da uno script non dimostra automaticamente un teorema continuo, una legge fisica o un'equivalenza fra modelli.

## 1. Risultato centrale

La letteratura sostiene separatamente: (i) la costruzione ciclica di Singer e la differenza D={0,1,3} per PG(2,2); (ii) le rappresentazioni reali dei gruppi ciclici e la teoria di Clifford/Spin; (iii) DEC, FEEC e Hodge; (iv) la formulazione geometrica dei flussi e degli stress nei fluidi; (v) l'ostruzione all'orientabilità tramite w1 e le giunzioni Darmois–Israel/Barrabès–Israel.

Non risulta dalla letteratura citata una dimostrazione già pronta della catena
Q6 → PG(2,2) → C7 → metrica anisotropa → Majorana/PSU–Anti-Twin → Möbius–Cartan–fluido–Kerr.
Questa catena è il problema di ricerca della Parte XVII, non un risultato da attribuire agli autori citati.

Il primo ostacolo è concreto: il ciclo di Singer agisce sui sette punti non nulli di F2^3, ma la sua azione lineare non preserva l'adiacenza standard del cubo Q3. Quindi l'azione diagonale sui due canali di Q6=F2^3⊕F2^3 non è, senza una nuova definizione di adiacenza, un gruppo di automorfismi del grafo cubico standard.

## 2. Singer, Fano e rappresentazione reale di C7

### 2.1 Fonti

**[S1]** J. Singer, “A theorem in finite projective geometry and some applications to number theory,” *Transactions of the American Mathematical Society* 43(3) (1938), 377–385. DOI: [10.1090/S0002-9947-1938-1501951-4](https://doi.org/10.1090/S0002-9947-1938-1501951-4).  
Risultato: indicizzazione ciclica dei punti di un piano proiettivo finito mediante una collineazione regolare; le rette sono i traslati di una differenza di piano.

**[S2]** J. W. P. Hirschfeld, *Projective Geometries over Finite Fields*, 2nd ed., Oxford Mathematical Monographs, Oxford University Press, 1998. Uso: PG(2,q), collineazioni e cicli di Singer.

**[S3]** J. H. van Lint and R. M. Wilson, *A Course in Combinatorics*, 2nd ed., Cambridge University Press, 2001. Uso: disegni di blocchi, differenze cicliche e geometrie finite.

**[S4]** J.-P. Serre, *Linear Representations of Finite Groups*, Graduate Texts in Mathematics 42, Springer, 1977. Uso: caratteri, decomposizione di rappresentazioni reali e proiettori.

### 2.2 Il piano di Fano

Per PG(2,2), i sette punti sono i sette vettori non nulli di F2^3. Una retta è un sottospazio vettoriale bidimensionale e contiene tre punti non nulli. Con la numerazione ciclica di Singer si può usare D={0,1,3} in Z/7Z. I sette traslati di D sono le sette rette; le sei differenze ordinate non nulle percorrono una volta ciascuna le sei classi non nulle modulo 7.

D={0,1,3} è una convenzione ciclica standard, non una scelta di coordinate reali XYZ e non dimostra che i tre assi cartesiani siano le tre direzioni della retta Fano.

### 2.3 Generatore esplicito su F2^3

Sia alpha una radice di x^3+x+1 in F8, con alpha^3=alpha+1. Nella base (1,alpha,alpha^2), la moltiplicazione per alpha è
\[
S=\begin{pmatrix}0&0&1\\1&0&1\\0&1&0\end{pmatrix}\in GL(3,2).
\]
In F2, S^7=I e i sette vettori non nulli formano un'unica orbita. Questa è l'azione Singer sui punti Fano.

**Avvertenza:** S è una matrice su F2. Non va trattata come una matrice reale ortogonale di ordine 7: la stessa matrice di interi vista su R non è la rappresentazione reale del gruppo C7.

### 2.4 Decomposizione reale corretta

L'azione regolare di C7 sui sette punti induce una rappresentazione di permutazione reale su R^7:
\[
\mathbb R^7\cong \mathbf1\oplus W_1\oplus W_2\oplus W_3,\qquad
\dim_{\mathbb R}W_j=2.
\]
Le componenti bidimensionali corrispondono alle coppie di caratteri complessi chi_j, chi_{-j}, j=1,2,3. Se P è la matrice di permutazione del generatore ciclico:
\[
P_0=\frac17\sum_{k=0}^{6}P^k,\qquad
P_j=\frac27\sum_{k=0}^{6}\cos(2\pi jk/7)P^k,\quad j=1,2,3.
\]
Sono proiettori ortogonali mutuamente ortogonali e P0+P1+P2+P3=I7.

La famiglia di metriche positive C7-invarianti è
\[
G_{C7}=\lambda_0P_0+\lambda_1P_1+\lambda_2P_2+\lambda_3P_3,\quad\lambda_j>0.
\]
Il gruppo C7 non fissa i quattro coefficienti. Per determinarli serve un dato aggiuntivo: forma bilineare, energia, misura, kernel o vincolo di normalizzazione.

Non identificare W1,W2,W3 con i sei assi binari di Q6: la rappresentazione reale qui è di dimensione 7 e agisce sui sette punti Fano.

## 3. Compatibilità Singer–cubo e spettro Q6

### 3.1 Ostruzione all'adiacenza cubica

Il grafo standard Q3 collega x,y in F2^3 quando la distanza di Hamming è 1. Con S sopra,
\[
S(0,0,1)^T=(1,1,0)^T.
\]
e3 è adiacente a 0, ma Se3 ha peso di Hamming 2 e non è adiacente a 0. Dunque S non è un automorfismo di Q3. Lo stesso controesempio, in uno dei due canali, dimostra che S⊕S non preserva l'adiacenza standard di Q6.

Il gruppo degli automorfismi del grafo cubico standard è F2^6 ⋊ S6; non coincide con GL(6,2). Il ciclo Singer agisce correttamente sulla geometria Fano astratta, ma non è lecito affermare che agisca come simmetria del grafo cubico Q6 standard. Per collegare i due oggetti occorre costruire una nuova struttura (insieme di generatori, complesso equivarante o mappa di incidenza) e verificarla.

### 3.2 Spettro esatto del cubo pesato

Per Qn con pesi positivi wi sulle n direzioni:
\[
L_w=\sum_{i=1}^{n}w_i(I-X_i),
\]
dove Xi inverte la coordinata i. Le funzioni di Walsh
\[
\chi_A(x)=(-1)^{\sum_{i\in A}x_i}
\]
sono autovettori e
\[
L_w\chi_A=2\left(\sum_{i\in A}w_i\right)\chi_A.
\]
Per Q6 si hanno 64 autovalori contati con molteplicità, indicizzati dai sottoinsiemi delle sei direzioni.

Questa è anisotropia rispetto alle direzioni del cubo. Non coincide con la metrica C7-invariante sul modulo reale R7. Una mappa che trasferisca la seconda alla prima deve essere costruita e dimostrata.

### 3.3 Neurogeometria

**[N1]** G. Citti and A. Sarti, “Neurogeometry of Perception: Isotropic and Anisotropic Aspects,” *Axiomathes* 32 (2022), 817–840. DOI: [10.1007/s10516-019-09426-1](https://doi.org/10.1007/s10516-019-09426-1); preprint [arXiv:1906.03495](https://arxiv.org/abs/1906.03495).  
L'anisotropia corticale è modellata tramite statistiche di co-occorrenza dei bordi nelle immagini. È un riferimento per anisotropia percettiva, non dimostra che essa sia generata da Singer o dalla metrica Q6.

## 4. Calcolo esterno discreto, Hodge e connessioni

**[H1]** M. Desbrun, A. N. Hirani, M. Leok and J. E. Marsden, *Discrete Exterior Calculus*, arXiv:math/0508341 (2005), [arXiv](https://arxiv.org/abs/math/0508341).  
Riferimento per cochain, operatori discreti, dualità e Hodge star su complessi simpliciali.

**[H2]** D. N. Arnold, R. S. Falk and R. Winther, “Finite element exterior calculus, homological techniques, and applications,” *Acta Numerica* 15 (2006), 1–155. DOI: [10.1017/S0962492906210018](https://doi.org/10.1017/S0962492906210018).

**[H3]** D. N. Arnold, R. S. Falk and R. Winther, “Finite element exterior calculus: from Hodge theory to numerical stability,” *Bulletin of the American Mathematical Society* 47(2) (2010), 281–354. DOI: [10.1090/S0273-0979-10-01278-4](https://doi.org/10.1090/S0273-0979-10-01278-4); [PDF](https://sites.math.rutgers.edu/~falk/papers/bull1278.pdf).

Per un complesso
\[
C^0\xrightarrow{d_0}C^1\xrightarrow{d_1}C^2,\quad d_1d_0=0,
\]
il Laplaciano di Hodge sul grado k è
\[
\Delta_k=d_{k-1}d_{k-1}^{*}+d_k^{*}d_k.
\]
Con prodotti scalari rappresentati da matrici Gram Gk:
\[
d_k^*=G_k^{-1}d_k^TG_{k+1}.
\]
La sola espressione d*Gd non rappresenta in generale l'intero Laplaciano sul grado intermedio: manca il termine dd*.

Per la derivata esterna covariante:
\[
d_\nabla^2\omega=F_\nabla\wedge\omega.
\]
Quindi d_nabla^2=0 solo se la curvatura agisce trivialmente (in particolare per connessione piatta). Su un complesso discreto con trasporti sugli spigoli, la composizione covariante lungo una faccia misura l'olonomia: se questa non è identità, la composizione non si annulla automaticamente.

**Vincolo:** prima di chiamare (C•(Q6;E),d_nabla) un complesso, verificare esattamente d_{k+1}d_k=0. Se la connessione è curva, occorre una costruzione diversa o una formulazione Hodge/Dirac che non presupponga falsamente d_nabla^2=0.

## 5. Majorana, Clifford e strutture Pin

**[M1]** M. F. Atiyah, R. Bott and A. Shapiro, “Clifford Modules,” *Topology* 3, Supplement 1 (1964), 3–38. DOI: [10.1016/0040-9383(64)90003-5](https://doi.org/10.1016/0040-9383(64)90003-5).

**[M2]** H. B. Lawson, Jr. and M.-L. Michelsohn, *Spin Geometry*, Princeton Mathematical Series 38, Princeton University Press, 1989.

**[M3]** P. Royston, “A Brief Discussion of Spinors,” [didactic PDF](https://homes.psd.uchicago.edu/~sethi/Teaching/P487-W2005/Royston.pdf). Supporto didattico per condizioni di realtà e dipendenza dalla segnatura, non sostituisce i testi standard.

**[M4]** “Spinor conventions,” appendice tecnica in un articolo JHEP (2023), [PDF](https://scoap3-prod-backend.s3.cern.ch/media/files/81559/10.1007/JHEP11%282023%29145_a.pdf). Esempio esplicito della dipendenza del quadrato della coniugazione di carica dalle convenzioni euclidee.

Una struttura reale Majorana su una rappresentazione complessa è data da un operatore antilineare J, compatibile con Spin e con le matrici di Clifford, con quadrato determinato dalla segnatura e dalle convenzioni. Una struttura quaternionica/symplectic-Majorana ha invece quadrato −I.

Quindi:
- una matrice lineare P_Maj con P_Maj^2=+I è un'involuzione;
- una relazione unitaria T J_Q6=P_Maj T certifica un intertwining fra le involuzioni specificate;
- nessuna delle due, isolatamente, dimostra una condizione Majorana fisica.

Per una struttura Majorana occorrono antilinearità, quadrato corretto, compatibilità con gamma(v), equivarianza Spin/Pin e segnatura. Il test esistente rimane un intertwiner finito, non una prova completa di identificazione fisica.

## 6. Möbius, orientabilità e classi caratteristiche

**[T1]** J. Milnor and J. D. Stasheff, *Characteristic Classes*, Annals of Mathematics Studies 76, Princeton University Press, 1974.

**[T2]** J. Milnor, *Lectures on Characteristic Classes*, notes by J. Stasheff, [PDF](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnorcc.pdf). La retta non banale su S1, il fibrato di Möbius, ha w1 non nullo.

Il criterio è:
\[
E\text{ orientabile}\iff w_1(E)=0.
\]
Per la retta di Möbius su S1, w1 è il generatore non nullo di H1(S1;Z2).

Uno scambio di fogli tau^2=I, da solo, non dimostra la non orientabilità. Nel modello PSU–Anti-Twin già presente nel repository è specificata l'inversione trasversa ell→−ell e l'audit esistente controlla det=−1 per tale transizione: questo è il dato orientante per il mapping torus considerato. La Parte XVII deve però identificare esplicitamente il fibrato reale e la classe w1 che quella transizione rappresenta; non estendere il risultato a un semplice sheet swap privo di inversione trasversa. Le strutture Pin sono sollevamenti del fibrato ortonormale al gruppo Pin appropriato; non vanno identificate con SU(2)→SO(3).

## 7. Fluidi geometrici e dissipazione a due fogli

**[F1]** A. D. Gilbert and J. Vanneste, “A Geometric Look at Momentum Flux and Stress in Fluid Mechanics,” *Journal of Nonlinear Science* 33 (2023), article 31. DOI: [10.1007/s00332-023-09887-0](https://doi.org/10.1007/s00332-023-09887-0); preprint [arXiv:1911.06613](https://arxiv.org/abs/1911.06613).

Il lavoro formula flusso di quantità di moto e stress come forme a valori in 1-forme, e la divergenza come derivata esterna covariante. Fornisce una derivazione variazionale coordinate-free per modelli Euler, Euler incomprimibile, Euler-alpha, MHD e acque basse; discute dissipazione e Navier–Stokes.

Per due velocità v+,v− e identificazione isometrica J:
\[
f_+=-\kappa(v_+-J^{-1}v_-),\quad
f_-=-\kappa(v_--Jv_+)
\]
produce nel bilancio dell'energia cinetica
\[
\langle v_+,f_+\rangle+\langle v_-,f_-\rangle
=-\kappa\|v_+-J^{-1}v_-\|^2\le0
\]
per kappa≥0. Per J=I, il termine è −4 kappa ||S_rel||² con S_rel=(v+−v−)/2.

Questo è un termine dissipativo nel bilancio energetico, non automaticamente un potenziale conservativo negativo. Una formulazione coerente può richiedere una funzione di dissipazione di Rayleigh o una struttura metriplettica/gradiente. La derivazione comune Navier–Stokes–gauge–Cartan resta OPEN finché non vengono specificati azione, dissipazione, vincoli di incomprimibilità, proiettore di Leray e trasporto fra fogli.

## 8. Giunzioni Israel, Barrabès–Israel e Kerr rotante

**[K1]** W. Israel, “Singular hypersurfaces and thin shells in general relativity,” *Il Nuovo Cimento B* 44 (1966), 1–14; erratum, 48 (1967), 463.

**[K2]** C. Barrabès and W. Israel, “Thin shells in general relativity and cosmology: The lightlike limit,” *Physical Review D* 43 (1991), 1129–1142. DOI: [10.1103/PhysRevD.43.1129](https://doi.org/10.1103/PhysRevD.43.1129).

**[K3]** P. Musgrave and K. Lake, “Junctions and thin shells in general relativity using computer algebra: I. The Darmois–Israel formalism,” *Classical and Quantum Gravity* 13 (1996), 1885. DOI: [10.1088/0264-9381/13/7/018](https://doi.org/10.1088/0264-9381/13/7/018). Include esempi di giunzioni non nulle, tra cui l'unione di soluzioni Kerr con masse e momenti angolari differenti nel limite di rotazione lenta.

Per una giunzione timelike occorre: (1) definire metriche e ipersuperficie; (2) identificare coordinate intrinseche e verificare h_ij^+=h_ij^-; (3) costruire normali coerenti e calcolare K_ij^±; (4) calcolare [K_ij] e S_ij con convenzioni di segno dichiarate; (5) controllare condizioni di energia e regolarità. Per una superficie nulla serve il formalismo Barrabès–Israel.

Musgrave–Lake giustifica un confronto nel limite di rotazione lenta; non fornisce una soluzione generale per la giunzione esatta Möbius–Kerr proposta. Il matching rotante esatto a a≠0 resta OPEN.

## 9. Matrice di trasferibilità

| Tema | Letteratura stabilisce | Importabile | Non dimostrato per BBGN |
|---|---|---|---|
| Singer/Fano | Ciclo regolare sui 7 punti; D={0,1,3} | Azione C7 e incidenza Fano | Singer automorfismo del grafo Q6 |
| Rappresentazione reale | R7=1⊕2⊕2⊕2 | Metriche C7-invarianti a 4 parametri | Identificazione dei tre piani con assi Q6 |
| Spettro Q6 | Diagonalizzazione Walsh del cubo pesato | Formula 2 sum_{i in A} wi | Derivazione dei wi da Singer |
| Hodge/DEC | Complessi, aggiunti, Laplaciani e stabilità | Definizioni e ipotesi | d_nabla^2=0 per connessione curva |
| Majorana | Struttura reale antilineare Clifford/Spin | Criteri per l'intertwiner | P_Maj^2=I come prova Majorana |
| Möbius | w1 non nullo per la retta di Möbius | Criterio topologico | Fogli scambiati = Möbius senza inversione |
| Fluidi | Formulazione geometrica e variazionale | Linguaggio di flussi e stress | Azione comune BBGN già derivata |
| Kerr | Israel per shell non nulle; Barrabès–Israel per shell nulle | Procedura di matching | Giunzione esatta Möbius–Kerr rotante |

## 10. Programma di lavoro conseguente

1. Costruire la permutazione sui sette punti e verificare proiettori P0,P1,P2,P3, ortogonalità e somma a identità.
2. Conservare il controesempio Se3=e1+e2 e non usare C7≤Aut(Q6) per il cubo standard.
3. Definire una mappa Fano–Q6 con dominio, codominio, azione e adiacenza espliciti.
4. Derivare i parametri della metrica da un oggetto geometrico o energetico indipendente.
5. Verificare d_{k+1}d_k=0 con i trasporti reali.
6. Estendere l'intertwiner a una struttura reale antilineare Clifford-covariante.
7. Calcolare la funzione di transizione e w1 del mapping torus.
8. Separare azione conservativa e dissipazione e derivare il bilancio energetico.
9. Completare il matching Kerr delle prime e seconde forme fondamentali.

### Stato epistemico

- **PROVED / SOURCE-ESTABLISHED:** teorema di Singer; struttura del piano Fano; decomposizione reale della rappresentazione regolare di C7; formula Walsh del cubo pesato; formule DEC/FEEC; criterio w1; formalismi Israel e Barrabès–Israel.
- **EXACT_CERTIFICATE:** generatore S in GL(3,2), ordine 7, orbita dei sette punti e fallimento dell'adiacenza cubica standard (audit allegato).
- **CONDITIONAL:** trasferimento di una metrica Fano–Singer a un operatore Q6, una volta definita la mappa.
- **OPEN:** anisotropia Singer canonica sul Q6 cubico; Majorana fisica dell'intertwiner; azione gauge–fluido–Cartan comune; matching Möbius–Kerr esatto rotante.

## 11. Bibliografia essenziale

- Arnold, D. N.; Falk, R. S.; Winther, R. (2006), *Acta Numerica* 15, 1–155, DOI 10.1017/S0962492906210018.
- Arnold, D. N.; Falk, R. S.; Winther, R. (2010), *Bull. AMS* 47, 281–354, DOI 10.1090/S0273-0979-10-01278-4.
- Atiyah, M. F.; Bott, R.; Shapiro, A. (1964), *Topology* 3, Suppl. 1, 3–38, DOI 10.1016/0040-9383(64)90003-5.
- Barrabès, C.; Israel, W. (1991), *Phys. Rev. D* 43, 1129–1142, DOI 10.1103/PhysRevD.43.1129.
- Citti, G.; Sarti, A. (2022), *Axiomathes* 32, 817–840, DOI 10.1007/s10516-019-09426-1.
- Desbrun, M.; Hirani, A. N.; Leok, M.; Marsden, J. E. (2005), *Discrete Exterior Calculus*, arXiv:math/0508341.
- Gilbert, A. D.; Vanneste, J. (2023), *J. Nonlinear Sci.* 33, 31, DOI 10.1007/s00332-023-09887-0.
- Israel, W. (1966), *Il Nuovo Cimento B* 44, 1–14.
- Lawson, H. B.; Michelsohn, M.-L. (1989), *Spin Geometry*, Princeton University Press.
- Milnor, J.; Stasheff, J. (1974), *Characteristic Classes*, Princeton University Press.
- Musgrave, P.; Lake, K. (1996), *Class. Quantum Grav.* 13, 1885, DOI 10.1088/0264-9381/13/7/018.
- Serre, J.-P. (1977), *Linear Representations of Finite Groups*, Springer GTM 42.
- Singer, J. (1938), *Trans. AMS* 43, 377–385, DOI 10.1090/S0002-9947-1938-1501951-4.


## 12. Hypercube automorphisms and the derived halved-cube carrier

**[Q1]** P. Gregor (lecturer), O. Trunda (scribe), *Hypercube Problems, Lecture 3: Structure of the Automorphism Group* (2012), [course notes PDF](https://kti.mff.cuni.cz/~gregor/hypercube/hypercubes_lec3.pdf). The notes derive
\[
\operatorname{Aut}(Q_n)\cong \mathbb F_2^n\rtimes S_n,
\]
with translations and coordinate permutations. In particular, for n=6 the group order is \(2^6\cdot6!=46080\), not divisible by 7. Hence the standard Q6 cube graph has no subgroup C7 and no faithful Singer action by graph automorphisms.

This group-theoretic obstruction complements the explicit Hamming-weight counterexample. It does not prevent an abstract C7 action on the 64-state set; it prevents that action from acting by automorphisms of the standard cube graph.

Part XVII-C uses a different carrier: the halved Q6 graph on even-parity vertices with edges at Hamming distance 2, followed by its clique complex. The B7 map there is an exact simplicial embedding but is not claimed to be an embedding into the standard cubical cell complex.
