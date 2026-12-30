# Audit D01–D20 — registro di verifica delle fonti e dei certificati

Data di avvio: 2026-12-30  
Stato: **IN CORSO — non dichiarare l'audit completato**

Questo registro separa tre livelli che non vanno confusi:
1. risultati dichiarati nelle note storiche;
2. risultati effettivamente enunciati nelle fonti originali;
3. verifiche riproducibili conservate nel repository corrente.

## Riscontro strutturale iniziale

- I file storici D01–D20 sono presenti in `dossiers/original-series/` (D13 è correttamente disambiguato in D13a/D13b).
- Le note bibliografiche per Borgi e Guadagnuolo sono presenti in `dossiers/author-sources/`.
- **La cartella `certificates/` contiene al momento soltanto questo README e non contiene i JSON o gli script richiamati dai dossier.** Pertanto le etichette `EXACT_CERTIFICATE` presenti nei dossier storici non sono ancora verificabili dal solo nuovo repository.
- I dossier storici richiamano script e output con percorsi del repository precedente (`scripts/audits/`, `audits/`, `theorems/`). Occorre conservare per ciascuno il link immutabile al commit/blob originario e importare gli artefatti necessari, senza ricostruire o inventare certificati.
- I tre fascicoli originali D26 Borgi, D27 Guadagnuolo e D28 comune sono stati reperiti nella Library. Sono fonti di programma e contesto, non sostituiscono gli articoli scientifici originali.

## Matrice D01–D20

Legenda: **I** = inventario e contenuto importato; **S** = confronto puntuale con fonte primaria; **C** = certificato/artifact verificato nel repository corrente.  
Il solo stato I non autorizza PROVED o EXACT_CERTIFICATE.

| ID | Oggetto | I | S | C | Prossimo controllo necessario |
|---|---|---:|---:|---:|---|
| D01 | Indice e schede bibliografiche | sì | aperto | aperto | verificare ogni riferimento, versione, DOI/arXiv e pagine indicate |
| D02 | Classici vs BBGN–Q6 | sì | aperto | n/a | separare risultati classici, analogie e costruzioni originali |
| D03 | Questioni aperte e architettura NN | sì | aperto | n/a | controllare che le proposte restino esplicitamente OPEN |
| D04 | Bibliografia paper | sì | aperto | n/a | validare metadati e corrispondenza BibTeX |
| D05 | Ricostruzione affine B7 | sì | aperto | aperto | ricostruire coordinate, orientazioni, convessità e certificati razionali |
| D06 | Esperimenti quantitativi Q6 NN | sì | aperto | aperto | verificare dataset, split, seed, baseline, log e statistiche |
| D07 | Fascio intrinseco B7 | sì | parziale | aperto | verificare definizione delle restrizioni, 42 quadrati, D1D0, gauge e ranghi esatti |
| D08 | Pesi B7 | sì | aperto | aperto | distinguere pesi pubblicati da eventuale caratterizzazione intrinseca |
| D09 | Metriche, curvatura e simmetrie B7 | sì | aperto | aperto | separare curvatura combinatoria, Forman/sheaf e curvatura della connessione |
| D10 | Fascio B7, BGTD e torsione | sì | parziale | aperto | verificare ipotesi di rango, definizione del trasporto e residui numerici |
| D11 | Orbite e principio di selezione B7 | sì | aperto | aperto | ricostruire azione di gruppo, stabilizzatori e completezza dell'enumerazione |
| D12 | Unicità, isometria e gauge BGTD | sì | aperto | aperto | verificare spazio di ricerca, equivalenza e certificazione dell'enumerazione |
| D13a | Coframe, Cartan e gauge esatto | sì | parziale | aperto | controllare parametrizzazione razionale, convenzioni di frame e identità esatte |
| D13b | Sintesi B7/BGTD/BBGN | sì | aperto | aperto | audit claim-by-claim; evitare di fondere modelli con carrier diversi |
| D14 | Ponte B7–BGTD–Cartan–Q6 | sì | parziale | aperto | verificare chain map, ciclo, torsione esatta e limiti dell'accoppiamento |
| D15 | Invariante quadratico torsione Q6 | sì | aperto | aperto | ricostruire base esterna, orientazione, normalizzazione e gauge |
| D16 | Decomposizione graduata K_T | sì | aperto | aperto | verificare grado, molteplicità spettrali e distinzione da coomologia |
| D17 | Stabilità e perturbazioni K_T | sì | aperto | aperto | controllare ipotesi generiche, soglie e certificati di rango |
| D18 | Connessione covariante B7 e torsione Cartan | sì | aperto | aperto | verificare definizione di d^alpha, curvatura e torsione |
| D19 | Indice, rango esatto e stabilità Dirac B7 | sì | aperto | aperto | verificare matrici, dominio, rango esatto e ipotesi spettrali |
| D20 | Nilpotenza, difetto di curvatura e deformazioni B7 | sì | aperto | aperto | verificare identità D1^alpha D0^alpha e dipendenza dai parametri |

## Riscontri matematici già emersi

### D07 — fascio scalare B7

La definizione importata usa il carrier con 9 vertici, 21 spigoli e 14 triangoli; gli stalk sono scalari e le restrizioni sono pesate dal vertice opposto. Per il vettore dichiarato (q^*=(3,3,1,6,11,8,11,6,1)), la nota riporta 42 quadrati commutativi, (D_1D_0=0), ranghi 8 e 13 e Betti sheaf ((1,0,1)).

La gauge diagonale proposta è un argomento algebrico controllabile direttamente dalle formule. Tuttavia, il JSON e lo script indicati nella nota non sono ancora presenti nel nuovo repository: per ora il dato numerico/rank è **CLAIM IMPORTATO, CERTIFICATO NON ANCORA REIMPORTATO**. Non promuovere qui l'etichetta a EXACT_CERTIFICATE finché l'artefatto non è disponibile e rieseguito o verificato.

### D10 — connessione BGTD

La nota stessa riporta (|D_1^\alpha D_0^\alpha|_F=187.1618) per il regime Levi-Civita e valori negativi del minimo del termine Forman in regimi curvi. Questi sono risultati **NUMERIC**, non certificati esatti. Va mantenuta la distinzione tra il Laplaciano (Delta_1^\alpha) positivo e il termine Forman (F_1^\alpha), che può essere indefinito. Il fascio scalare originale e il fibrato vettoriale di rango 2 accoppiato a SO(2) sono costruzioni diverse.

### D13a — gauge razionale

La parametrizzazione di Weierstrass (c=(1-t^2)/(1+t^2)), (s=2t/(1+t^2)) fornisce matrici SO(2) razionali quando (tin\mathbb Q). Il caso (t=1/5) dà (c=12/13), (s=5/13). L'identità (c^2+s^2=1) è una prova esatta immediata. La specifica coniugazione dei blocchi, però, richiede controllo delle convenzioni di orientazione e delle matrici effettivamente costruite; il residuo floating-point non è il certificato.

### D14 — ponte B7–Q6

La nota distingue correttamente i carrier (B7 simpliciale e 2-scheletro cubico Q6), i gruppi di struttura (SO(2) curvo e SO(6) piatto) e le rispettive coframe. L'annullamento dell'accoppiamento lineare di una 2-forma esatta su un 2-ciclo è una conseguenza del teorema di Stokes discreto, purché la catena sia effettivamente un ciclo e le convenzioni di pairing siano quelle dichiarate. Ciò non dimostra l'equivalenza completa B7–Q6 né un ponte di trasporto/cobordismo.

## Fonti primarie identificate per la fase successiva

- Guadagnuolo, Borgi, Thanou, Liò, *A Bochner–Weitzenböck Decomposition for Cellular Sheaf Laplacians, Curvature and Neural Sheaf Diffusion*, arXiv:2610.28455. Fonte primaria: https://arxiv.org/abs/2610.28455
- Borgi, Severino, Silvestri, Liò, *Equivariant Sheaf Neural Networks: Learning Geometric Transport on Graphs*, arXiv:2608.28853. Fonte primaria: https://arxiv.org/abs/2608.28853
- Sparavigna, Baldi, *A Mathematical Study of a Symbol: the Vesica Piscis of Sacred Geometry*, PHILICA 560 (2016). Record istituzionale: https://iris.polito.it/handle/11583/2629007

## Regole di chiusura dell'audit

Un dossier può essere marcato **AUDITED** soltanto quando:
- ogni affermazione sostanziale ha una fonte primaria o è esplicitamente attribuita al lavoro BBGN;
- ipotesi, convenzioni, definizioni e dominio sono riportati;
- ogni risultato computazionale ha input, codice, versione, output e hash;
- la natura esatta o numerica è dichiarata senza ambiguità;
- le affermazioni non verificate sono corrette o marcate OPEN.

Nessun workflow CI viene introdotto in questa fase. Nessuna PR viene mergiata automaticamente.


## Collegamento geometria proiettiva orientata–Q6: tre assi e due canali

Questa sezione fissa la convenzione di lavoro da usare nei dossier Q6. Non sostituisce le definizioni storiche: le rende esplicite e separa le identità finite già dimostrate dalle interpretazioni geometriche ancora aperte.

### Frame cartesiano orientato

Il riferimento ha esattamente tre assi:
- (X): Est–Ovest;
- (Y): Nord–Sud;
- (Z): Zenit–Nadir.

Ogni asse ha due direzioni opposte. Zenit e Nadir sono quindi i due versi dell'asse (Z), non due assi distinti. Il frame orientato fornisce tre coordinate e sei direzioni.

### Codifica a sei bit

Si fissa
```math
V=\mathbb F_2^3\oplus\mathbb F_2^3,
\qquad q=(l_X,l_Y,l_Z\mid r_X,r_Y,r_Z).
```
I tre bit del canale sinistro (L) e i tre bit del canale destro (R) si riferiscono, nello stesso ordine, agli assi (X,Y,Z). Pertanto (Q_6) è il prodotto di due copie binarie dello spazio coordinato tridimensionale, non una collezione di sei assi geometrici indipendenti.

La mappa di segno
```math
\epsilon:V\to\{\pm1\}^6,\qquad
\epsilon(q)_i=(-1)^{q_i}
```
è una biiezione tra i 64 stati e i 64 vertici del cubo-segno. La traslazione
```math
J(q)=q+(1,1,1\mid1,1,1)
```
corrisponde all'antipodale (x\mapsto -x). Queste sono identità **EXACT_CERTIFICATE** immediate dalla definizione, e possono essere controllate enumerando i 64 stati.

### Decomposizione Fano

La partizione per annullamento dei due canali è
```math
V=\{(0,0)\}\sqcup
((\mathbb F_2^3\setminus\{0\})\times\{0\})\sqcup
(\{0\}\times(\mathbb F_2^3\setminus\{0\}))\sqcup
((\mathbb F_2^3\setminus\{0\})^2),
```
con cardinalità (1+7+7+49=64). I due insiemi di sette elementi sono i punti non nulli dei due spazi vettoriali tridimensionali binari; il settore da 49 è il loro prodotto. Le rette di Fano sono determinate dalla dipendenza lineare binaria (per (a,b\ne0), (a\ne b), la terza coordinata è (a+b)). Questa incidenza è una struttura su $\mathbb F_2$, non un orientamento reale automatico.

La base ordinata ((X,Y,Z)) è una scelta di coordinate. L'azione astratta di (GL(3,2)) su ciascun fattore preserva la struttura vettoriale e l'incidenza di Fano, ma in generale cambia i vettori della base: non va descritta come fissaggio punto per punto degli assi nominati. Per il prodotto, (GL(3,2)\times GL(3,2)) agisce sui due canali; l'eventuale scambio dei fattori è un'ulteriore simmetria da dichiarare separatamente.

### Stato delle affermazioni

| Affermazione | Stato | Motivazione / controllo richiesto |
|---|---|---|
| Tre assi (X,Y,Z), con sei versi Est/Ovest, Nord/Sud, Zenit/Nadir | **DEFINIZIONE DEL PROGRAMMA** | Convenzione geometrica fissata; non è un teorema derivato dai dossier storici. |
| (V=\mathbb F_2^3\oplus\mathbb F_2^3), 64 stati | **PROVED** | Definizione del carrier binario e conteggio (2^6=64). |
| Partizione (1+7+7+49) | **EXACT_CERTIFICATE** | Partizione disgiunta per i quattro casi (L=0/R=0); conteggio diretto. |
| Corrispondenza dei sette vettori non nulli con i punti di ciascun piano di Fano | **PROVED** | Modello standard del piano di Fano come punti di $\mathbb F_2^3\setminus\{0\}$, rette ({a,b,a+b}). |
| Lift a $\{\pm1\}^6$ e azione antipodale di (J) | **EXACT_CERTIFICATE** | Biiezione coordinata e identità (epsilon(q+\mathbf1)=-epsilon(q)). |
| Identificazione con una geometria proiettiva reale orientata completa | **OPEN** | Occorrono la mappa proiettiva, le relazioni di orientazione e la dimostrazione di compatibilità con le incidenze binarie. |
| Riduzione (64\to60) mediante esclusione del contributo nullo | **OPEN** | Non è ancora specificato quali quattro stati si eliminino, né la mappa/fibra, né la compatibilità con (J), le azioni di gruppo e la struttura cubica. Non identificare il vettore binario nullo con un punto all'infinito. |
| Compatibilità con fibratura B7, trasporto BGTD/Cartan e torsione BBGN | **OPEN** | Richiede mappe esplicite e verifiche di commutatività/intertwining; il conteggio dei settori non basta. |

### Test finiti minimi da aggiungere ai certificati

1. Enumerare i 64 vettori e verificare che la mappa di segno sia biiettiva.
2. Verificare per tutti i 64 vettori che (\epsilon(J(q))=-\epsilon(q)).
3. Verificare la partizione disgiunta (1,7,7,49), senza sovrapposizioni.
4. Enumerare le 7 rette di ciascun piano di Fano e controllare la regola ({a,b,a+b}).
5. Verificare separatamente l'azione dei generatori dichiarati di (GL(3,2)) sui due fattori e la loro azione sul prodotto.
6. Non inserire un test (64\to60) finché la selezione dei quattro stati e la relativa mappa non sono definite matematicamente.

Questi controlli sono finiti ed eseguibili con aritmetica intera su $\mathbb F_2$; non richiedono Lean né un workflow pesante. Il loro superamento certificherebbe le identità combinatorie elencate, non l'equivalenza con B7 né la geometria proiettiva reale completa.

