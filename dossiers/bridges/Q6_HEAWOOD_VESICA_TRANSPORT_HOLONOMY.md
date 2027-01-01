# Q6–Fano–Heawood–vesica: trasporto locale, olonomia e ostruzione planare

**Stato:** EXACT_COMBINATORIAL_CERTIFICATE per il trasporto in gauge lessicografico, le olonomie calcolate, l'ostruzione di planarità e l'ostruzione alla scelta GL-equivarante di orientazioni. **OPEN** per un embedding geometrico 3D canonico nella vesica e per l'accoppiamento Cartan/BBGN.

## 1. Oggetti e frame locali

Sia \(\mathcal F\) il piano di Fano con sette punti e sette rette. Ogni retta
\[
L=\{p_0,p_1,p_2\}
\]
porta il piano euclideo
\[
E_L=\{(x_0,x_1,x_2)\in\mathbb R^3:x_0+x_1+x_2=0\}.
\]
I tre vettori centrati \(u_i=e_i-\frac13(1,1,1)\) hanno norma quadrata \(2/3\), prodotto scalare reciproco \(-1/3\), e somma zero. Sono quindi una terna locale equiangolare a 120°.

Il grafo di Heawood \(H\) è il grafo bipartito d'incidenza: 7 nodi-punto, 7 nodi-retta, 21 flag. È cubico: ogni nodo ha tre flag incidenti. Il lato delle rette induce il grafo completo \(K_7\), perché due rette Fano distinte si incontrano in un unico punto.

## 2. Connessione discreta in un gauge esplicito

Ordiniamo i tre punti di ogni retta secondo l'ordine numerico crescente. Questo è un **gauge di calcolo**, non una scelta geometrica intrinseca.

Per due rette distinte \(L,M\), sia \(p=L\cap M\). Definiamo
\[
T_{L\to M}:\mathbb R^L\to\mathbb R^M
\]
come l'unica biiezione dei tre punti che:
1. fissa il punto condiviso \(p\);
2. è pari rispetto agli ordini locali scelti.

La matrice di \(T_{L\to M}\) è una matrice di permutazione ortogonale e preserva i sottospazi a somma zero. Inoltre
\[
T_{M\to L}=T_{L\to M}^{-1}.
\]
La restrizione a \(E_L\) è quindi un'isometria tra i frame locali.

Questa regola rende il trasporto completamente determinato una volta fissato il gauge. Non va però presentata come connessione canonica GL-equivarante: il paragrafo 5 dimostra l'ostruzione.

## 3. Oloonomia sui cicli di sei flag

Tre rette \(L_1,L_2,L_3\) a due a due distinte definiscono il trasporto composto
\[
\operatorname{Hol}(L_1,L_2,L_3)
=T_{L_3\to L_1}T_{L_2\to L_3}T_{L_1\to L_2}.
\]
Se le tre rette non sono concorrenti, i tre punti d'intersezione a coppie sono distinti e il triangolo nel grafo delle rette corrisponde a un ciclo semplice di lunghezza sei in Heawood.

L'audit esaustivo sui 35 insiemi di tre rette trova:
- 7 terne concorrenti: olonomia identità;
- 28 terne non concorrenti, corrispondenti ai 28 cicli semplici di lunghezza sei;
- fra questi 28 cicli, 7 hanno olonomia identità e 21 olonomia non banale;
- ogni olonomia non banale è un 3-ciclo, cioè una rotazione di \(\pm120^\circ\) sul piano locale \(E_L\).

La ripartizione è certificata per il gauge lessicografico fissato. Il conteggio totale delle 21 olonomie non banali è il risultato del calcolo in questo gauge; non lo eleviamo a invariante intrinseco sotto tutte le possibili inversioni indipendenti delle orientazioni locali. Il dato geometrico certo è che la connessione scelta non è piatta.

## 4. Ostruzione: Heawood non entra in una vesica piana senza incroci

Il grafo di Heawood è connesso, bipartito, cubico, senza ponti e di girth almeno 6. Ha
\[
V=14,\qquad E=21.
\]
Se fosse planare, la formula di Eulero darebbe
\[
F=E-V+2=9.
\]
Ma, poiché ogni faccia di un embedding planare ha bordo di lunghezza almeno 6,
\[
6F\le 2E=42,
\]
e quindi \(F\le7\), contraddizione.

**Conclusione:** non è possibile disegnare tutti i 21 flag come archi non intersecanti su una singola superficie piana della vesica. La vesica intesa come regione 2D può contenere la proiezione del grafo solo accettando incroci, oppure una struttura di sovrappasso/sottopasso. Per un embedding senza incroci occorre usare il volume tridimensionale, o una superficie di genere almeno uno. L'audit certifica il limite inferiore di genere orientabile \(g\ge1\); non costruisce ancora una parametrizzazione toroidale o una realizzazione 3D canonica.

Questa è una correzione geometrica sostanziale: la figura a due lobi è un supporto intuitivo, ma non può essere interpretata come un embedding planare letterale del grafo di Heawood che preservi tutte le incidenze.

## 5. Ostruzione alla scelta di un orientamento GL-equivarante

Il gruppo \(GL(3,2)\) ha ordine 168 ed è transitivo sulle rette Fano. Lo stabilizzatore di una retta induce su quei tre punti l'intero gruppo
\[
S_3.
\]
In particolare contiene permutazioni che invertono ogni orientazione ciclica della terna. Non esiste dunque una scelta di orientazione ciclica su ciascuna retta che sia fissata dallo stabilizzatore; per transitività, **non esiste una scelta globale GL(3,2)-equivariante di orientazioni delle sette rette**.

Quindi:
- il frame metrico non orientato (terna equiangolare) è GL-equivarante;
- un orientamento ciclico locale scelto per ogni retta non può essere GL-equivarante;
- la connessione pari definita sopra è ben definita dopo la scelta del gauge, ma non è una connessione canonica del solo piano di Fano.

Per recuperare la simmetria senza scegliere arbitrariamente un orientamento, il passo successivo è lavorare con il doppio rivestimento delle rette orientate (14 stati: due orientazioni per ciascuna delle 7 rette) e formulare il trasporto come dato sul fibrato, non come una sezione scelta. Questo è il candidato naturale per la connessione BBGN.

## 6. Interpretazione per la vesica e la trifase

Il collegamento rigoroso attuale è:
- i due lati bipartiti di Heawood sono i due canali (punti e rette);
- i 21 flag sono i raccordi;
- ogni nodo ha tre flag incidenti, che possono essere rappresentati localmente da tre direzioni a 120°;
- i trasporti fra frame producono olonomie discrete, che sul piano locale agiscono come rotazioni di 120°.

Non è ancora dimostrato che tali direzioni siano le direzioni fisiche degli assi cartesiani \(X,Y,Z\), né che la connessione coincida con la torsione BBGN/Cartan. Inoltre la non-planarità impedisce di realizzare il grafo completo come semplice disegno senza incroci dentro una singola lente 2D.

## 7. Riproduzione

\`\`\`bash
python scripts/audits/q6_heawood_vesica_transport_holonomy.py
\`\`\`

L'audit usa soltanto la libreria standard Python. Controlla tutti i 168 elementi di \(GL(3,2)\), le 42 direzioni di trasporto fra rette, le 35 terne di rette, la connettività dopo la rimozione di ogni flag e la contraddizione di Eulero per la planarità.
