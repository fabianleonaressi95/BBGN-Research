# BRIDGE-01 — Quadrato cubicale = somma orientata di due triangoli di Freudenthal

**Collega:** PR #12 (inerzia esatta Freudenthal) e PR #16 (D34 Cartan–Hodge su Q6).  
**Script:** `scripts/audits/q6_square_freudenthal_chain_map.py`  
**Test:** `tests/test_q6_square_freudenthal_chain_map.py`

## 1. Risultato combinatorio esatto

Per ogni quadrato cubicale di (Q_6), con base (x) e direzioni (i<j) non attive in (x), poniamo
(x_i=x+e_i), (x_j=x+e_j), (x_{ij}=x+e_i+e_j). La diagonale di Freudenthal è (x	o x_{ij}), e il quadrato è la somma orientata

[
Q(x;i,j)=[x,x_i,x_{ij}]+[x,x_{ij},x_j].
]

La seconda faccia ha orientamento opposto all'ordinamento crescente dei suoi vertici. Pertanto la diagonale interna compare una volta con ciascun segno e si cancella:

[
partial Q=[x,x_i]+[x_i,x_{ij}]-[x_j,x_{ij}]-[x,x_j].
]

Questa è esattamente la frontiera cubicale orientata. Non è un'identità soltanto metrica o approssimata: è un'identità di catene a coefficienti interi.

## 2. Certificato Q6

Lo script enumera il 3-scheletro di Freudenthal generato dalle catene massimali nei 160 cubi tridimensionali coordinati di (Q_6), e verifica separatamente tutti i 240 quadrati cubicali.

Esiti attesi e verificati dal test:
- 64 vertici, 192 spigoli cubicali, 240 quadrati;
- ogni quadrato ha esattamente due triangoli Freudenthal;
- 480 triangoli distinti usati dalle 240 decomposizioni;
- 192 spigoli di bordo cubicali e 240 diagonali interne distinti;
- cancellazione esatta di tutte le 240 diagonali interne;
- uguaglianza integrale della frontiera per tutti i 240 quadrati.

## 3. Cosa collega — e cosa non collega ancora

Il certificato costruisce la mappa geometrica (S_2:C_2^{cub}(Q_6;mathbb Z)	o C_2^{simp}(Q_6;mathbb Z)), quadrato per quadrato, e ne verifica la compatibilità con il bordo su ciascuna cella.

**Non** identifica automaticamente:
- le fibre locali del complesso sheaf-valued di PR #12 (la dimensione 1720 è la dimensione totale di (C^1), non il numero di spigoli cubicali);
- le fibre (mathbb Q^3) sugli spigoli cubicali di PR #16 ((C^1congmathbb Q^{576}));
- i trasporti Cartan lungo la diagonale con il prodotto dei trasporti sui lati;
- le matrici di Gram/Hodge e, quindi, le inerzie.

Per passare da questo certificato geometrico al ponte operatoriale servono mappe di fibre (R_0,R_1,R_2), trasporti coerenti e una verifica esatta della relazione di cochain-map con le convenzioni dei due script. In presenza di curvatura, il trasporto lungo la diagonale e quello lungo i due lati possono differire: tale difetto va misurato come olonomia, non ignorato.

## 4. Prossimo lemma necessario

Costruire il trasferimento sulle fibre e verificare una relazione del tipo
[
R_1D_A=D_0R_0
]
nel regime piatto; nel regime curvo registrare il residuo esplicito dovuto all'olonomia. Solo dopo si può confrontare la forma quadratica trasferita e applicare una congruenza razionale (eventualmente con complemento di Schur) per l'inerzia.

**Stato:** `EXACT_CERTIFICATE` per la decomposizione geometrica dei 240 quadrati; `OPEN` per il ponte Hodge–Cartan e il trasferimento d'inerzia.
