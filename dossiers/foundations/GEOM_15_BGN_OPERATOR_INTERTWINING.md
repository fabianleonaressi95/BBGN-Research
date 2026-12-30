# GEOM-15 — Intertwining dell'operatore BGN: criterio esatto e ostruzione anti-diagonale

**Stato:** `PROVED` (criterio di riduzione e ostruzione alla restrizione esteriore anti-diagonale ingenua); `OPEN` (intertwining dell'operatore completo con l'operatore di PR #16).
**Dipendenza:** GEOM-12, commit-base PR #18 `4156d1a`.

## 1. Pullback del coframe e riduzione dell'operatore sono affermazioni diverse

Sia (V=V_L\oplus V_R\cong\mathbb Q^3\oplus\mathbb Q^3), e (i_-(v)=(v,-v)). Il pullback della 3-forma (H_\tau=e^L_{012}-e^R_{012}) è (i_-^*H_\tau=2dx^{012}). Questo e l'identificazione dei 192 coframe edge di GEOM-12 non implicano che (K_T=\varepsilon(H_\tau)+\varepsilon(H_\tau)^*\) preservi una copia di (\Lambda^*(\mathbb Q^3)^*).

## 2. Embedding anti-diagonale canonico e ostruzione esatta

Con la metrica euclidea standard, definiamo l'embedding isometrico graduato
\[
j_k=2^{-k/2}\,\Lambda^k(i_-^*)^*:
\Lambda^k(\mathbb Q^3)^*\longrightarrow\Lambda^k(V^*).
\]
In grado uno (j_1(dx^a)=2^{-1/2}(e_L^a-e_R^a)). In grado tre l'immagine è generata da
\[
2^{-3/2}(e_L^0-e_R^0)\wedge(e_L^1-e_R^1)\wedge(e_L^2-e_R^2),
\]
che contiene otto termini (LLL, LLR, LRL, LRR, RLL, RLR, RRL, RRR). Invece (H_\tau=e_L^{012}-e_R^{012}) contiene soltanto i termini LLL e RRR. Quindi (H_\tau\notin\operatorname{im}(j_3)).

Poiché (K_T(1)=H_\tau), segue
\[
(I-jj^*)K_Tj_0(1)\ne0.
\]
Questa è un'ostruzione esatta alla **restrizione ingenua** di (K_T) alla sottalgebra esteriore anti-diagonale. Non è un'ostruzione a ogni possibile riduzione: una diversa embedding, una compressione o un operatore efficace corretto sono problemi distinti.

## 3. Criterio necessario e sufficiente di intertwining

Sia (J=\bigoplus_k j_k), (P=JJ^*), e sia (K_T) autoaggiunto. Una riduzione esatta al sottospazio (\operatorname{im}J) richiede e basta
\[
(I-P)K_TJ=0.
\]
Dato un operatore candidato (K_{3D}), l'intertwining è
\[
K_TJ=JK_{3D},
\]
equivalentemente alle due condizioni
\[
(I-P)K_TJ=0,\qquad J^*K_TJ=K_{3D}.
\]
La prima controlla la fuga nel complemento; la seconda identifica l'operatore compresso. Sono identità finite da verificare esattamente sul campo dei coefficienti (le normalizzazioni (2^{-k/2}) richiedono un'estensione esplicita di (\mathbb Q), oppure si può usare una base non normalizzata razionale).

## 4. Conseguenza per BBGN–PR #16

GEOM-12 resta esatto: il coframe di PR #16 è la proiezione anti-diagonale del coframe 6D sui 192 spigoli. Non si può però dedurre da ciò una riduzione dell'intero (K_T) mediante la sola sottalgebra esteriore anti-diagonale.

Il passo costruttivo deve scegliere una nozione:
1. **riduzione invariante:** trovare (J') con ((I-J'J'^*)K_TJ'=0);
2. **operatore efficace:** usare (J^*K_TJ), dichiarando il termine di fuga (B=(I-P)K_TJ);
3. **riduzione con ausiliari:** ampliare il settore 3D con un modulo che assorba esattamente (B).

Non si dichiara qui l'intertwining completo: resta `OPEN` finché non viene fornito (J') o un modulo ausiliario e verificata l'identità matriciale corrispondente.

## 5. Audit richiesto

Il certificato conclusivo deve contenere matrici esatte di (J,P,K_T,K_{3D}), ordinamento delle basi, rango e supporto di (B), verifica di (K_TJ-JK_{3D}=0) (oppure decomposizione in parte compressa e fuga), aggiunto e graduazione.

**Classificazione:** pullback e ostruzione della restrizione ingenua `PROVED`; intertwining completo (H_{BGN}\to K_{3D}^{PR16}) `OPEN`.
