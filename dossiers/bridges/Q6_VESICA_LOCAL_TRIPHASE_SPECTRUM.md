# Q6–Fano–vesica: local trifase e spettro esatto

**Stato:** EXACT_CERTIFICATE per gli spettri dei blocchi, l'equilibrio locale a 120° e l'ostruzione alla colorazione globale; OPEN per l'embedding euclideo della vesica.

## 1. Risultato nuovo: trifase locale, non colorazione globale

Per ogni retta Fano (L=\{p_0,p_1,p_2\}) si considera il piano
\[
E_L=\{(x_0,x_1,x_2)\in\mathbb R^3:x_0+x_1+x_2=0\}
\]
e la terna
\[
u_i=e_i-\frac13(1,1,1),\qquad i=0,1,2.
\]
Si verifica esattamente
\[
u_0+u_1+u_2=0,\qquad
\lVert u_i\rVert^2=\frac23,\qquad
u_i\cdot u_j=-\frac13\quad(i\ne j).
\]
I tre vettori sono quindi equiangolari a 120°. Ogni retta Fano porta una propria terna locale; il trasporto di una trasformazione (g\in GL(3,2)) permuta i tre punti della retta e trasporta la terna locale in modo equivarante. L'audit controlla tutte le 168 trasformazioni.

**Distinzione decisiva:** non esiste una singola colorazione globale dei sette punti Fano con tre colori tale che ogni retta contenga un punto di ciascun colore. Se ogni retta contenesse un punto di un dato colore, quel colore avrebbe 7 incidenze; ma ogni punto appartiene a 3 rette, quindi il numero di incidenze di quel colore dovrebbe essere (3n). L'equazione (3n=7) è impossibile. La trifase coerente è dunque necessariamente **locale sulle rette/flag**, non una colorazione globale dei sette punti.

Questo chiarisce il collegamento con la vesica: le tre fasi possono essere lette come tre direzioni equiangolari locali nel raccordo fra i due lati, ma non possono essere assegnate come tre etichette globali ai sette punti Fano. Un embedding euclideo richiede ancora di specificare come i frame locali si raccordano lungo i 21 flag.

## 2. Spettro esatto dell'Hamiltoniano (H_F)

L'Hamiltoniano è la somma diretta dei cinque blocchi (0\oplus K_7\oplus K_7\oplus L(\mathcal H)\oplus L(\mathcal N)). I polinomi caratteristici dei tre tipi di blocco non banali sono:

\[
\chi_{K_7}(x)=(x-6)(x+1)^6,
\]
\[
\chi_{L(\mathcal H)}(x)
=(x-4)(x+2)^8(x^2-2x-1)^6,
\]
\[
\chi_{L(\mathcal N)}(x)
=(x-6)(x+2)^{15}(x^2-4x+2)^6.
\]

Quindi:

| Blocco | Autovalori (molteplicità) |
|---|---|
| punto (K_7) | (6^1,(-1)^6) |
| linea (K_7) | (6^1,(-1)^6) |
| line graph Heawood | (4^1,(-2)^8,(1+\sqrt2)^6,(1-\sqrt2)^6) |
| line graph nonincidenza | (6^1,(-2)^{15},(2+\sqrt2)^6,(2-\sqrt2)^6) |
| stato nullo | (0^1) |

Lo spettro completo ha dimensione 64:
\[
\begin{aligned}
\operatorname{Spec}(H_F)=
&\{0^1,6^3,(-1)^{12},4^1,(-2)^{23},\\
&(1+\sqrt2)^6,(1-\sqrt2)^6,
(2+\sqrt2)^6,(2-\sqrt2)^6\}.
\end{aligned}
\]

I polinomi sono calcolati e fattorizzati esattamente con SymPy su matrici intere; non sono fit numerici.

## 3. Trasferimento quantistico: esclusione del trasferimento perfetto

Per (U(t)=e^{-itH_F}), l'ampiezza tra blocchi distinti è identicamente zero, perché i cinque settori sono sottospazi riducenti.

Nei due blocchi (K_7), per vertici distinti:
\[
|U_{uv}(t)|=\frac{|e^{-i6t}-e^{it}|}{7}\le\frac27<1.
\]
Quindi non c'è perfect state transfer in (K_7).

Per i due line graph, la simmetria rende ogni autovalore presente nel supporto spettrale di ogni vertice. Il criterio spettrale necessario per il perfect state transfer richiede che i gap supportati siano commensurabili. Nel blocco d'incidenza compare il rapporto
\[
\frac{3+\sqrt2}{3-\sqrt2}=\frac{11+6\sqrt2}{7},
\]
irrazionale; nel blocco di nonincidenza compare
\[
\frac{4+\sqrt2}{4-\sqrt2}=\frac{9+4\sqrt2}{7},
\]
anch'esso irrazionale. Pertanto il modello (H_F), con i pesi unitari qui definiti, **non ammette perfect state transfer fra vertici distinti in nessuno dei blocchi**.

Questo non esclude trasferimento ad alta fedeltà, trasferimento probabilistico, modifiche con pesi o termini di accoppiamento, né il perfect transfer del diverso Hamiltoniano standard (A(Q_6)).

## 4. Ampiezze di ritorno

Per completezza, usando la transitività sui vertici dei blocchi, l'ampiezza di ritorno è:

\[
A_{K_7}(t)=\frac{e^{-i6t}+6e^{it}}7,
\]
\[
A_{I}(t)=\frac{e^{-i4t}+8e^{i2t}
+6e^{-i(1+\sqrt2)t}+6e^{-i(1-\sqrt2)t}}{21},
\]
\[
A_{N}(t)=\frac{e^{-i6t}+15e^{i2t}
+6e^{-i(2+\sqrt2)t}+6e^{-i(2-\sqrt2)t}}{28}.
\]
Queste formule sono ampiezze diagonali; non vanno confuse con le ampiezze fra due vertici distinti.

## 5. Che cosa abbiamo e che cosa manca

- **EXACT_CERTIFICATE:** spettri e polinomi caratteristici dei blocchi; spettro completo di (H_F); frame equiangolare locale; equivarianza locale rispetto a (GL(3,2)); impossibilità della colorazione globale rainbow; esclusione del perfect state transfer nel modello unit-weight.
- **OPEN:** embedding dei 14 vertici e 21 flag in una vesica euclidea orientata; regola di connessione/trasporto fra i frame locali; compatibilità con gli assi cartesiani (X,Y,Z) e con le direzioni antipodali.
- **OPEN:** accoppiamento con la torsione BBGN/Cartan. Non si aggiunge un termine arbitrario prima di avere definito il trasporto geometrico.

## 6. Riproduzione

\`\`\`bash
python scripts/audits/q6_vesica_local_triphase_spectrum.py
\`\`\`

L'audit usa aritmetica esatta e richiede SymPy. Il workflow dedicato installa la dipendenza e controlla i polinomi caratteristici, le molteplicità, le identità del frame e l'azione di (GL(3,2)).


## 7. Audit source

The exact computations are implemented in `scripts/audits/q6_vesica_local_triphase_spectrum.py`; the CI workflow runs that script after installing SymPy.
