# PART XVII — Q6–Fano–Singer: geometria anisotropa e ponti da dimostrare

**Branch:** research/master-q6-majorana-psu-mobius-integration  
**PR:** [#57](https://github.com/fabianleonaressi95/BBGN-Research/pull/57)  
**Bibliografia critica:** [PART_XVII_LITERATURE_REVIEW_Q6_FANO_SINGER_MAJORANA_MOBIUS_FLUID_KERR.md](../../references/PART_XVII_LITERATURE_REVIEW_Q6_FANO_SINGER_MAJORANA_MOBIUS_FLUID_KERR.md)  
**Audit finito:** [PART_XVII_SINGER_Q6_COMPATIBILITY_AUDIT.py](../../certificates/PART_XVII_SINGER_Q6_COMPATIBILITY_AUDIT.py)

## 1. Oggetti da tenere distinti

Definiamo Q6=F2^3⊕F2^3 con due canali L,R. I sette vettori non nulli di ciascun canale costituiscono un insieme di punti Fano. La geometria Fano è definita dall'incidenza dei sottospazi bidimensionali di F2^3, non dall'adiacenza Hamming del cubo.

Sono oggetti distinti:
- VF=F2^3\\{0}: sette punti Fano;
- PG(2,2): sette punti e sette rette;
- Q3: grafo binario su otto vertici con adiacenza Hamming;
- Q6: prodotto cubico dei due canali, 64 vertici;
- C•(Q6): cochain del complesso cubico, celle di dimensione 0–6;
- E→Q6: eventuale fibrato interno con trasporti e connessione.

Nessuna identificazione fra questi oggetti è implicita.

## 2. Generatore Singer e prima ostruzione

Sia
\[
S=\begin{pmatrix}0&0&1\\1&0&1\\0&1&0\end{pmatrix}\in GL(3,2),
\]
la moltiplicazione per una radice di x^3+x+1. In GL(3,2), S^7=I e l'orbita di ogni punto non nullo è l'intero insieme dei sette punti Fano.

Ma S non preserva il grafo cubico standard: e3 ha peso Hamming 1, mentre Se3=e1+e2 ha peso 2. Quindi 0~e3 ma 0 non è adiacente a Se3.

La stessa ostruzione vale per S⊕S su Q6. Pertanto non si assume C7≤Aut(Q6 cubo standard). Il certificato Python controlla ordine 7, orbita Fano e fallimento dell'adiacenza in aritmetica esatta su F2.

## 3. Rappresentazione reale di Singer

L'azione regolare del ciclo sui sette punti produce una matrice di permutazione P in O(7), di ordine 7. Su R7:
\[
\mathbb R^7=V_0\oplus V_1\oplus V_2\oplus V_3,\quad
\dim(V_0,V_1,V_2,V_3)=(1,2,2,2).
\]
I proiettori ortogonali sono
\[
P_0=\frac17\sum_{k=0}^{6}P^k,\quad
P_j=\frac27\sum_{k=0}^{6}\cos(2\pi jk/7)P^k.
\]
La famiglia di metriche positive C7-invarianti è
\[
G_F=\lambda_0P_0+\lambda_1P_1+\lambda_2P_2+\lambda_3P_3,\quad\lambda_j>0.
\]
I coefficienti non sono fissati dal solo ciclo. Per una scelta canonica serve una forma energetica o un criterio geometrico indipendente.

I tre piani reali V1,V2,V3 non sono i sei assi binari di Q6. Una mappa da R7 ai cochain Q6 è un nuovo oggetto da costruire.

## 4. Due nozioni di anisotropia

### 4.1 Anisotropia cubica

Con pesi wi>0 sulle sei direzioni standard:
\[
L_w=\sum_{i=1}^{6}w_i(I-X_i).
\]
La base di Walsh diagonalizza Lw:
\[
\lambda_A=2\sum_{i\in A}w_i,\quad A\subseteq\{1,\ldots,6\}.
\]
Questa è anisotropia rispetto alle direzioni coordinate del cubo.

### 4.2 Anisotropia Singer

La metrica GF è una metrica sul modulo reale dei sette punti, organizzata per i quattro componenti irriducibili della rappresentazione regolare. Non è una metrica sul grafo Q6 fino a quando non si definisce una mappa T e si dimostra il trasferimento della forma, ad esempio GQ6=T* GF T, con domini, codomini e rango espliciti.

Non si possono dedurre i sei pesi wi dai soli quattro lambda senza specificare T, il suo nucleo e la compatibilità con il complesso cubico.

## 5. Complesso Hodge con coefficienti

Per un fibrato discreto E→Q6 specificare:
- fibra Ev su ogni vertice;
- trasporto Uvw:E_v→E_w su ogni spigolo orientato;
- metrica Gk su ogni grado di cochain;
- differenziali dk effettivi e convenzione di orientazione.

Verificare esattamente d_{k+1}d_k=0. Se il trasporto ha olonomia non banale su una faccia, la composizione covariante può essere non nulla. Non chiamare complesso una successione che fallisce questa identità.

Quando è un complesso, usare il Laplaciano completo:
\[
\Delta_k=d_{k-1}d_{k-1}^*+d_k^*d_k,\quad
d_k^*=G_k^{-1}d_k^TG_{k+1}.
\]
Separare coomologia, spettro del Laplaciano e operatori di connessione/curvatura.

## 6. Majorana: condizione più forte dell'intertwining

Il test finito esistente verifica un intertwiner fra involuzioni lineari. Per una struttura Majorana occorre un operatore antilineare J, con quadrato e covarianza dipendenti dalla segnatura e dalla rappresentazione di Clifford. Il lavoro ulteriore deve fissare firma metrica, rappresentazione gamma, coniugazione di carica, gruppo Spin/Pin e quadrato di J.

Fino ad allora l'etichetta corretta è **intertwiner antipodale/di involuzioni**, non equivalenza Majorana fisica.

## 7. Möbius e PSU–Anti-Twin

Per la retta di Möbius su S1, w1 non è nullo. Nel mapping torus PSU–Anti-Twin già specificato, la transizione trasversa ell→−ell ha determinante −1 ed è controllata dall'audit esistente. La Parte XVII deve esplicitare il fibrato reale e identificare la corrispondente classe w1, senza generalizzare il risultato al solo scambio di fogli. Distinguere antipodo Q6, scambio delle copie, involuzione combinata Anti-Twin, inversione trasversa, sollevamento Pin e segno centrale SU(2): sono operatori diversi.

## 8. Gauge–fluidi–Cartan

La letteratura di fluidi geometrici fornisce un linguaggio variazionale per flussi e stress. Per l'accoppiamento a due fogli, il termine
\[
-\kappa\|v_+-J^{-1}v_-\|^2
\]
è dissipativo nel bilancio energetico, non automaticamente un potenziale conservativo. Occorre separare azione conservativa, funzionale di dissipazione, vincolo di incomprimibilità e proiettore di Leray, trasporto PSU/Anti-Twin e connessione di Cartan. L'azione comune è OPEN.

## 9. Frolov–Kerr

Per una giunzione rotante a≠0, calcolare prima la metrica indotta e poi il salto della curvatura estrinseca. Il limite di rotazione lenta in letteratura è un confronto, non una prova del matching esatto proposto. Specificare se la superficie è timelike o null; usare Israel nel primo caso e Barrabès–Israel nel secondo.

## 10. Obblighi verificabili della Parte XVII

| ID | Obbligo | Stato |
|---|---|---|
| XVII-A | Costruire P sui 7 punti e i quattro proiettori | EXACT_CERTIFICATE da implementare |
| XVII-B | Verificare l'ostruzione Singer–adiacenza cubica | EXACT_CERTIFICATE |
| XVII-C | Definire una mappa Fano–Q6 naturale | OPEN |
| XVII-D | Derivare GQ6 da un dato geometrico indipendente | OPEN |
| XVII-E | Verificare d_{k+1}d_k=0 con i trasporti reali | OPEN |
| XVII-F | Estendere l'intertwiner a struttura antilineare Clifford-covariante | OPEN |
| XVII-G | Identificare il fibrato reale e la classe w1 associata alla transizione ell→−ell già verificata con det=−1 | CONDITIONAL / da esplicitare in coomologia |
| XVII-H | Derivare azione e dissipazione gauge–fluido–Cartan | OPEN |
| XVII-I | Calcolare matching Kerr rotante e Sij | OPEN |

## 11. Decisione metodologica

Procedere dal dato geometrico alla rappresentazione:
\[
\text{incidenza Fano}\to\text{azione Singer}\to\text{modulo reale e proiettori}
\to\text{mappa verso Q6}\to\text{forma/connessione}\to\text{operatori e settori}.
\]
Se la mappa Fano–Q6 non esiste con le proprietà richieste, mantenere l'ostruzione come risultato e passare a una struttura diversa (complesso equivarante, grafo di Cayley differente o fibrato sui punti Fano), senza modificare retroattivamente l'adiacenza cubica standard.

**Stato complessivo:** la letteratura fornisce i componenti standard; la compatibilità fra loro è l'oggetto da dimostrare. Nessuna equivalenza fisica unificata viene dichiarata in questa Parte XVII.
