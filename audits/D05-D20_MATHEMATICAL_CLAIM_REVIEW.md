# Audit tecnico intermedio D05–D20: verifiche matematiche e limiti documentali

Data: 2026-12-30  
Stato: **PARZIALE — non equivale alla chiusura dell'audit D01–D20**

Questo addendum registra controlli sulle formulazioni effettivamente lette nei dossier importati e le conseguenze matematiche deducibili dalle definizioni. Non sostituisce gli script e gli output originali, che devono ancora essere recuperati dal repository sorgente.

## D05 — realizzazione affine di B7

La parametrizzazione
\[
p(t)=((1-t^2)/(1+t^2),2t/(1+t^2),0)
\]
è razionale per ogni parametro razionale. Per i sette valori t=-3,...,3 i punti sono distinti sulla circonferenza unitaria. I dati combinatori dichiarati (9 vertici, 21 spigoli, 14 triangoli) danno chi=2; la struttura a bipiramide triangolata è una sfera.

**Precisazione:** queste osservazioni dimostrano la razionalità dei punti e verificano la combinatoria attesa, ma non sostituiscono il certificato dei 14 piani di supporto stretti. Fino al recupero dello script `q6_b7_affine_reconstruction_stdlib.py` e del relativo output, la specifica certificazione geometrica resta **artefatto da recuperare**.

I pesi del fascio sono dati separati dalla geometria affine: non sono ricavati dalla parametrizzazione p(t).

## D06 — benchmark Q6/NN

Tutte le metriche predittive riportate nel dossier sono **NUMERIC**. Le formule di conteggio dei parametri possono essere esatte una volta fissate architettura, dimensioni e vincoli, ma la riduzione dichiarata per GL(3,2) richiede la dimostrazione che il commutante abbia effettivamente dimensione 11 nel modulo e nella rappresentazione usati. La formula non va generalizzata a un layer diverso senza ricostruire la rappresentazione.

Il dossier dichiara script e JSON per i benchmark sintetici e GazeBaseVR, ma non sono presenti nel nuovo repository. Di conseguenza accuratezze, intervalli, split, latenza e affermazioni su leakage sono **claim numerici importati, non riprodotti in questo repository**. In particolare, la frase “nessun leakage” non può essere certificata dal solo testo riassuntivo.

La tabella stessa contiene risultati negativi per BBGN–Q6 rispetto a MLP/M3 in Regime A e risultati favorevoli alle baseline classiche in Regime B: mantenere entrambi, senza selezionare soltanto l'evidenza favorevole.

## D07 — fascio scalare B7

Sia q_v>0 per ogni vertice e si usino le mappe di restrizione definite dal peso del vertice opposto. Per una faccia t=[u,v,w] e un vertice v, entrambe le composizioni vertice-faccia sono il prodotto dei due pesi rimanenti: la compatibilità dei 42 quadrati segue direttamente.

Con le matrici diagonali
\[
S_0(v,v)=q_v^{-1},\quad S_1([u,v],[u,v])=(q_uq_v)^{-1},\quad
S_2([u,v,w],[u,v,w])=(q_uq_vq_w)^{-1},
\]
si ottiene
\[
S_1D_0S_0^{-1}=\partial_0,\qquad S_2D_1S_1^{-1}=\partial_1.
\]
Quindi il complesso è isomorfo al complesso simpliciale ordinario per ogni scelta positiva di q. Poiché B7 è una triangolazione di S², i Betti razionali sono (1,0,1). Questo fornisce una **dimostrazione matematica** della nilpotenza e della coomologia, indipendente dal JSON storico. Le specifiche matrici e i ranghi possono comunque essere controllati con RREF esatta.

**Convenzione di ordinamento da rendere esplicita:** il vettore scritto in D07 come q*=(3,3,1,6,11,8,11,6,1) è ordinato (A,B,v0,...,v6). D05 scrive prima i sette pesi equatoriali (1,6,11,8,11,6,1) e poi q_A=q_B=3. I dati coincidono, ma l'ordine differisce.

## D08–D09 — selezione dei pesi e curvatura

La non unicità topologica dei pesi è provata dalla gauge precedente: tutti i q positivi danno lo stesso tipo di complesso e la stessa coomologia. Pertanto q* non è determinato dalla sola topologia o dalla coomologia.

Le formule di Forman riportate in D09 dipendono dalla metrica/stalk inner product scelta e non sono invarianti sotto la sola equivalenza di gauge del complesso. La positività dei 21 valori dichiarati deve essere verificata contro la definizione e la tabella dell'Esempio 5.3 della fonte primaria, non dedotta dalla sola gauge. I valori elencati nel dossier restano **da confrontare voce per voce** con il testo originale e da ricalcolare con aritmetica esatta recuperando lo script.

La dimostrazione in D11 per i pesi C7-invarianti è più forte di una verifica su cinque valori razionali: se la formula riportata per un raggio è corretta, F1(a_i)=(r²+3)-(4+r²)=-1 per ogni r>0. Il controllo finito dei cinque valori è ridondante e non deve essere presentato come fondamento della quantificazione universale; il fondamento è l'identità simbolica.

## D10 e D18–D20 — connessione, difetto di catena e torsione

Occorre distinguere tre oggetti:
1. il fascio scalare di D07, il cui cobordo soddisfa D1D0=0;
2. il trasporto matriciale di rango 2 associato a una connessione;
3. l'operatore deformato di D18, in cui il cobordo di grado 1 è ulteriormente modificato da un blocco costruito a partire dalla torsione.

Se la connessione ha curvatura non nulla, in generale D1^alpha D0^alpha non è zero. In tal caso gli operatori sono differenziali covarianti discreti con difetto di curvatura, non il cobordo di un complesso di cocatene e non definiscono automaticamente coomologia sheaf. I corrispondenti operatori di tipo Laplaciano possono essere positivi semidefiniti come somme A^T A, ma ciò non ripristina la nilpotenza.

In D20 l'identità R^{alpha,kappa}=M_{alpha,kappa}R^alpha è algebrica. Per il blocco
\[
M_t=I_2+\kappa\begin{pmatrix}T_x&-T_y\\T_y&T_x\end{pmatrix}
\]
il determinante è
\[
\det M_t=(1+\kappa T_x)^2+\kappa^2T_y^2.
\]
L'equivalenza tra annullamento e rango del difetto prima/dopo la deformazione richiede che **tutti** i blocchi siano invertibili. Il determinante può annullarsi nel caso T_y=0 e 1+κT_x=0: la condizione non è automaticamente garantita per ogni parametro.

Le statistiche numeriche di D10, D18 e D19 (norme, autovalori e valori singolari in regimi curvi) non diventano certificati esatti per il fatto che il limite piatto abbia un rango razionale. Ogni regime deve avere i propri dati, precisione, soglie e controllo di stabilità. In particolare, un rango inferito da una soglia floating-point è **NUMERIC**, non EXACT_CERTIFICATE.

## D13a — gauge razionale SO(2)

La parametrizzazione di Weierstrass dà esattamente c²+s²=1 per t razionale; per t=1/5 si ottengono c=12/13 e s=5/13. Ciò certifica l'appartenenza a SO(2,Q) della singola matrice. La coniugazione globale dei 21 trasporti richiede ancora le matrici esplicite, l'orientazione degli archi e il controllo simbolico di ogni blocco. Un residuo floating-point prossimo a zero non sostituisce questo controllo.

## D14–D17 — ponte e operatore esterno su Q6

Il fatto che un 2-ciclo z soddisfi ∂₂z=0 implica <db,z>=<b,∂₂z>=0 per Stokes discreto, con convenzioni di pairing coerenti. Questo non prova un'equivalenza tra i complessi B7 e Q6, né un'intertwining di trasporto, né una cobordism equivalence.

Per K_T=ε(H)+ε(H)*, con H=e012-e345, la proprietà H∧H=0 segue dalla disparità del grado 3. La conseguente struttura spettrale dichiarata va comunque verificata costruendo la matrice nella base esterna ordinata e calcolando rango e polinomio minimo esattamente. Le perturbazioni di D17 mescolano risultati simbolici e numerici: non attribuire loro una rigidità universale senza un teorema con ipotesi precise. L'appartenenza di una 3-forma all'orbita aperta generica di GL(6,R) non basta, da sola, a dimostrare tutte le conclusioni spettrali riportate per K.

## Fonti primarie e limiti della verifica corrente

- Guadagnuolo, Borgi, Thanou, Liò, arXiv:2610.28455, https://arxiv.org/abs/2610.28455. La fonte definisce la decomposizione Bochner–Forman e il teorema discreto di Bochner; il teorema fornisce un **limite superiore** alla prima coomologia sotto le proprie ipotesi, non un'implicazione generale H¹=0.
- Borgi, Severino, Silvestri, Liò, arXiv:2608.28853, https://arxiv.org/abs/2608.28853. La fonte riguarda trasporto equivarante euclideo appreso; non dimostra automaticamente equivarianza gauge locale o proprietà specifiche della costruzione Q6.
- Sparavigna–Baldi, PHILICA 560 (2016), record istituzionale https://iris.polito.it/handle/11583/2629007.

Le fonti sopra sono state identificate e i rispettivi abstract/record bibliografici consultati. Il confronto integrale di tutte le definizioni, lemmi, teoremi, pagine e tabelle resta aperto. Non dichiarare D01–D20 AUDITED finché non è completato.

## Stato

- Dimostrazioni ricavabili direttamente dalle definizioni: registrate sopra.
- Affermazioni numeriche: non riprodotte in questa nuova repository.
- Script e JSON originali: da recuperare e verificare con hash.
- D01–D20: **AUDIT IN CORSO**.
