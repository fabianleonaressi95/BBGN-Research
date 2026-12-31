# GEOM-BB-07 — Pappo e Desargues mediante fasce equatoriali trifase e vesica piscis

**Stato:** CONDITIONAL (modello di embedding) / PROVED (identità proiettive) / OPEN (identificazione geometrica intrinseca BBGN).  
**Ambito:** geometria proiettiva reale, modello euclideo di supporto, certificati simbolici.

## 1. Obiettivo e separazione dei livelli

Costruire un modello controllabile nel quale:
- due fasce equatoriali parallele ospitano le due terne di Pappo;
- le tre fasi (k=0,1,2), con (	heta_k=2\pi k/3), etichettano le tre corrispondenze;
- la vesica piscis fornisce un dominio euclideo comune che contiene entrambe le fasce;
- la mappa di coordinate verso \\(\\mathbb P^2(\\mathbb R)\\) permette di verificare le incidenze.

**Distinzione essenziale.** La vesica e gli angoli di 120° sono dati metrici/di embedding, non invarianti della geometria proiettiva. Pappo e Desargues valgono per la struttura di incidenza trasferita in \\(\\mathbb P^2(K)\\); per attribuirli alla costruzione BBGN occorre ancora dimostrare che la mappa proposta rappresenta fedelmente i punti e le rette geometriche della costruzione.

## 2. Vesica come dominio di supporto

Siano due circonferenze di raggio (R>0), con centri
[
C_L=(-d/2,0),\quad C_R=(d/2,0),\quad 0<d<2R.
]
La vesica è la lente
[
\mathcal V=\{(x,y):(x+d/2)^2+y^2\le R^2,\ (x-d/2)^2+y^2\le R^2\}.
]

Scegliamo due fasce equatoriali
[
\ell_+:y=h,\qquad \ell_-:y=-h,
]
con
[
0<h<\sqrt{R^2-d^2/4}.
]
Le due rette attraversano entrambe l'interno della lente. La sezione di ciascuna fascia con la vesica è l'intervallo
[
I_h=\left[d/2-\sqrt{R^2-h^2},\;-d/2+\sqrt{R^2-h^2}\right].
]
Perciò si possono scegliere tre ascisse distinte per fascia dentro (I_h).

La vesica qui è un supporto metrico. Non si assume che la sua frontiera sia una retta proiettiva o che la curvatura euclidea abbia significato proiettivo.

## 3. Mappa esplicita delle fasce

Per un punto affine ((x,y)), definiamo
[
\Phi(x,y)=[x:y:1]\in\mathbb P^2(\mathbb R).
]
La mappa è iniettiva sul piano affine e manda le due fasce in due rette proiettive distinte:
[
\Phi(\ell_+)\subset\{Y-hZ=0\},\qquad
\Phi(\ell_-)\subset\{Y+hZ=0\}.
]
In coordinate omogenee usiamo (P=[X:Y:Z]); le rette sono (Y-hZ=0) e (Y+hZ=0). La chiusura proiettiva aggiunge il punto all'infinito comune ([1:0:0]).

La mappa \\(\\Phi\\) preserva le incidenze perché è la carta affine standard della proiettivizzazione: un punto appartiene a una retta esattamente quando soddisfa l'equazione lineare omogenea corrispondente.

## 4. Pappo: costruzione e identità esatta

Dopo una trasformazione affine invertibile, le due fasce si possono normalizzare a (y=0) e (y=1). Siano
[
A=[a:0:1],\ B=[b:0:1],\ C=[c:0:1],
quad
A'=[a':1:1],\ B'=[b':1:1],\ C'=[c':1:1].
]
Definiamo
[
X=AB'\cap A'B,\quad
Y=AC'\cap A'C,\quad
Z=BC'\cap B'C.
]
Usando prodotto vettoriale omogeneo, per due punti (P,Q) la retta è (P\times Q), e per due rette (r,s) il loro punto d'intersezione è (r\times s). Il certificato simbolico allegato verifica
[
\det\begin{pmatrix}X^T\\Y^T\\Z^T\end{pmatrix}=0
]
identicamente nei sei parametri. Quindi (X,Y,Z) sono allineati, nei casi non degeneri; i casi degeneri si trattano per continuità/algebra proiettiva o escludendo le coincidenze che rendono non definita una delle intersezioni.

**Stato:** PROVED, identità algebrica esatta; il file di certificazione usa aritmetica simbolica.

## 5. Desargues: prospettività dal centro

Sia (O=[0:0:1]) il centro affine. Siano tre punti generici
[
A=[a_1:a_2:1],\ B=[b_1:b_2:1],\ C=[c_1:c_2:1],
]
e scegliamo
[
A'=[\lambda_Aa_1:\lambda_Aa_2:1],\
B'=[\lambda_Bb_1:\lambda_Bb_2:1],\
C'=[\lambda_Cc_1:\lambda_Cc_2:1].
]
Allora (O,A,A'), (O,B,B'), (O,C,C') sono terne collineari. Poniamo
[
X=AB\cap A'B',\quad Y=AC\cap A'C',\quad Z=BC\cap B'C'.
]
Il certificato simbolico verifica identicamente
[
\det(X,Y,Z)=0.
]
Pertanto le tre intersezioni dei lati corrispondenti sono allineate: asse di Desargues.

La parametrizzazione è un caso affine di prospettività centrale. Non impone che i tre fattori \\(\\lambda_A,\\lambda_B,\\lambda_C\\) coincidano. Per configurazioni con punti all'infinito si usa direttamente la formulazione omogenea.

**Stato:** PROVED, identità algebrica esatta per la famiglia parametrizzata.

## 6. Inserimento della trifase

Definiamo le etichette di fase
[
\theta_k=\theta_0+2\pi k/3,\quad k\in\{0,1,2\}.
]
Per Pappo, (k=0,1,2) identifica rispettivamente le coppie (A/A'), (B/B'), (C/C'). Per Desargues identifica le tre coppie di vertici corrispondenti.

Questa è, allo stato attuale, una struttura di etichettatura ciclica. Non si deve identificare automaticamente la fase (\theta_k) con una direzione fisica nel piano: tre direzioni a 120° non possono tutte giacere su due rette equatoriali parallele. Se si vuole una realizzazione angolare letterale, occorre aggiungere una mappa di proiezione dalla struttura trifase al supporto delle due fasce e provarne le proprietà.

La permutazione ciclica (k\mapsto k+1\pmod 3) agisce sulle etichette. L'equivarianza della costruzione rispetto a tale azione è immediata per la rinominazione ciclica, ma la sua interpretazione come simmetria euclidea o simmetria intrinseca BBGN resta da dimostrare.

## 7. Che cosa è dimostrato e che cosa manca

| Claim | Stato | Motivazione |
|---|---|---|
| Due fasce parallele possono essere contenute nella vesica per la condizione su (h) | PROVED | Intersezione esplicita dei dischi |
| \\(\\Phi(x,y)=[x:y:1]\\) preserva le incidenze affini | PROVED | Carta affine standard |
| Pappo per le due terne sulle fasce | PROVED | Identità simbolica del determinante |
| Desargues per triangoli prospettici dal centro | PROVED | Identità simbolica del determinante |
| Le tre fasi cicliche etichettano le tre corrispondenze | PROVED | Definizione |
| Le fasi sono tre direzioni geometriche intrinseche della vesica | OPEN | Richiede una mappa geometrica aggiuntiva |
| La costruzione BBGN seleziona canonicamente (R,d,h) e i punti | OPEN | Nessun principio di selezione ancora dimostrato |
| La vesica induce una nuova prova indipendente dei teoremi | OPEN | Il teorema trasferito è quello classico via \\(\\Phi\\) |

## 8. Prossime verifiche

1. Scegliere una normalizzazione canonica dei parametri (R,d,h), evitando scelte arbitrarie.
2. Definire come la trifase seleziona le sei coordinate (a,b,c,a',b',c').
3. Dimostrare che la selezione rispetta la permutazione ciclica e le incidenze.
4. Trattare i casi degeneri e i punti all'infinito in coordinate omogenee.
5. Confrontare la costruzione con le coordinate Fano/B7/Q6 solo dopo aver definito una mappa esplicita; non inferire un ponte dalla sola simmetria visiva.

## 9. Riferimenti classici

- Pappus, teorema esagonale: formulazione proiettiva su un campo commutativo.
- Desargues, teorema dei triangoli prospettici: formulazione proiettiva in \\(\\mathbb P^2(K)\\).
- Coordinate omogenee e dualità punto-retta: algebra lineare su (K^3).

**Nota epistemica:** la verifica simbolica certifica le identità inserite nello script; non certifica la canonicità della costruzione vesica-trifase né un'identificazione con i dossier B7/Q6.
