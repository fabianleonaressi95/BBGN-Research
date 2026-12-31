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


## 10. Correzione del quadro: geometria proiettiva orientata cartesiana

La costruzione non va formulata come una geometria euclidea piana a cui si aggiungono etichette trifase. Il quadro di riferimento è la **geometria proiettiva orientata cartesiana**, con i tre assi orientati del programma:
- (X): Est–Ovest;
- (Y): Nord–Sud;
- (Z): Zenit–Nadir.

Le due direzioni opposte su ciascun asse restano distinte. La scelta di passare al quoziente proiettivo ordinario identifica invece direzioni antipodali e perde questa informazione. Perciò ogni passaggio al modello non orientato deve essere dichiarato e, quando necessario, deve essere conservato il doppio rivestimento orientato.

### 10.1 Coordinate omogenee orientate e sfera celeste

Nel chart affine cartesiano si usano coordinate ((x,y,z)), con omogeneizzazione ([X:Y:Z:W]). I punti ideali sono quelli con (W=0). Le direzioni orientate nello spazio sono rappresentate dai versori
[
mathbf n=(n_X,n_Y,n_Z)in S^2,qquad
n_X^2+n_Y^2+n_Z^2=1.
]
La sfera (S^2) è la **sfera celeste orientata**: (mathbf n) e (-mathbf n) sono direzioni opposte e non vanno identificati. Il piano proiettivo ordinario all'infinito è il quoziente antipodale (S^2/(mathbf nsim-mathbf n)=mathbb{RP}^2). Questa distinzione impedisce di confondere la sfera celeste con il piano proiettivo non orientato.

La vesica va quindi costruita in sezioni cartesiane determinate dagli assi e dai piani equatoriali, e poi letta nel chart omogeneo tridimensionale. Le fasce equatoriali non sono rette astratte scollegate dallo spazio: sono sezioni orientate, con coordinate e orientazione riferite al frame (X,Y,Z).

### 10.2 Disco di Poincaré e modello di Klein

Il disco di Poincaré non è, da solo, un piano proiettivo: le sue geodetiche sono archi circolari ortogonali al bordo e la sua metrica è iperbolica conforme. Per includerlo senza alterare l'incidenza proiettiva, si distingue:
- il disco di Poincaré (D_P={pinmathbb R^2:|p|<1}), con metrica iperbolica conforme;
- il disco di Klein (D_K={kinmathbb R^2:|k|<1}), nel quale le geodetiche iperboliche sono corde e quindi segmenti proiettivi.

La corrispondenza radiale standard è
[
k=\frac{2p}{1+|p|^2},\qquad
p=\frac{k}{1+\sqrt{1-|k|^2}}.
]
Essa manda il bordo ideale nel bordo ideale e conserva le geodetiche come insiemi, ma non è una trasformazione proiettiva euclidea globale: trasferisce la struttura iperbolica da un modello all'altro. Le incidenze proiettive vanno verificate nel modello di Klein; angoli e conformità vanno letti nel modello di Poincaré.

### 10.3 Un unico ambiente, strutture distinte

La sfera celeste e il disco di Poincaré entrano nella costruzione attraverso il medesimo frame cartesiano orientato, ma non sono identificati:
1. (S^2) registra le direzioni orientate e la struttura celeste all'infinito;
2. la carta proiettiva omogenea registra punti, rette, piani e incidenze;
3. (D_K) fornisce la realizzazione a corde della geometria iperbolica in un disco;
4. (D_P) fornisce la realizzazione conforme della stessa geometria iperbolica;
5. la vesica e le fasce trifase sono sezioni/regioni geometriche del frame, da collegare a questi modelli mediante mappe esplicite.

Non si deve affermare che il disco di Poincaré sia una sfera celeste o che la mappa Poincaré–Klein sia proiettiva. La tesi corretta è che tutte queste strutture possono essere coordinate nello stesso ambiente cartesiano-proiettivo orientato, mantenendo distinti i rispettivi invarianti.

### 10.4 Conseguenze per Pappo e Desargues

Pappo e Desargues sono teoremi di incidenza. La loro prova va formulata in coordinate omogenee nel piano proiettivo associato a una sezione cartesiana, e poi sollevata alla struttura orientata tenendo traccia del segno delle direzioni e delle scelte di rappresentante. Il passaggio al quoziente non orientato deve essere esplicito.

La dimostrazione precedente su due fasce normalizzate resta un lemma locale di incidenza, non la costruzione globale richiesta. Il dossier viene quindi riclassificato:
- **PROVED:** identità proiettive locali di Pappo e Desargues, una volta verificate dal certificato;
- **CONDITIONAL:** collocazione delle due fasce in una sezione della vesica;
- **OPEN:** costruzione globale nel frame proiettivo orientato cartesiano;
- **OPEN:** mappa canonica che colleghi vesica, tre fasi, sfera celeste, disco di Klein/Poincaré e struttura BBGN.

### 10.5 Obblighi per la prossima fase

1. Definire le coordinate omogenee orientate ([X:Y:Z:W]_+) e la regola di equivalenza, esplicitando quali rappresentanti antipodali restano distinti.
2. Specificare i piani equatoriali e le sezioni della vesica nel frame (X,Y,Z), senza ridurre prematuramente il problema a due rette arbitrarie.
3. Definire l'azione trifase di ordine tre come trasformazione cartesiana esplicita, per esempio una rotazione attorno all'asse (Z), e verificare come agisce su fasce, punti e rette.
4. Definire il bordo celeste (W=0) e il suo doppio rivestimento (S^2	o\mathbb{RP}^2).
5. Inserire il disco di Klein come chart iperbolico proiettivo e il disco di Poincaré tramite la mappa radiale precedente, tenendo distinta la metrica.
6. Rifare i certificati di Pappo e Desargues nella rappresentazione omogenea orientata, includendo i casi all'infinito e i segni.
7. Solo dopo, verificare se esiste una scelta canonica dei parametri e una compatibilità con Fano/B7/Q6.

