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
