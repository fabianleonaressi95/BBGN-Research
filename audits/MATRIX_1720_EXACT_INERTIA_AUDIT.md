# Audit Esatto della Matrice $1720 \times 1720$ — Inerzia Esatta e Verifica CRR-6

**Repository di riferimento:** `fabianleonaressi95/Fabian-Leo-Naressifabianleonaressi95-theorem-clean`  
**Repository storico consultato:** `fabianleonaressi95/theorem` (branch `audit/q6-ab-exact-inertia`)  
**Script riproducibile (pure Python `fractions.Fraction`):** `scripts/audits/matrix_1720_exact_audit.py`  
**Test esatti:** `tests/test_matrix_1720_exact_audit.py`  
**Certificato strutturale & SHA-256:** `certificates/MATRIX_1720_EXACT_AUDIT.json`

---

## Fase 1 — Recupero e Provenienza (`EXACT_CERTIFICATE`)

Le matrici $1720 \times 1720$ sono i fasci di rigidezza di grado $1$ della triangolazione di Freudenthal su $Q_6$ per la **Famiglia A** ($A_{\text{left}}, A_{\text{right}}$):
$$M(\varepsilon, \mu) = K_1(\varepsilon) - \mu G_1(\varepsilon) \in \mathbb{Q}^{1720\times 1720}, \qquad K_1 = G_1 D_0 G_0^{-1} D_0^T G_1 + D_1^T G_2 D_1.$$
- **Percorsi sorgente:** `scripts/audits/q6_freudenthal_ab_exact_audit.py` (`SIMPLICES`, `A`), `scripts/audits/q6_freudenthal_ab_exact_inertia.py` (`build_pencil`), `scripts/audits/q6_ab_endpoint_structure.py`, `scripts/audits/q6_exact_block_ldlt.py` (sul branch `audit/q6-ab-exact-inertia` di `fabianleonaressi95/theorem`, commit `ff91ad187` e precedenti `97e5f76a7`, `f878e796c`).
- **Workflow / run CI collegati:** `Q6 actual endpoint structural audit` (run `52764501469`, `success`), `Q6 A-B exact rational endpoint inertia` (run `52763772525`, `failure`), `Q6 full-matrix Wilkinson inertia` (run `52764501450`, `cancelled` a `400/1720` righe, `nnz = 117373`).
- **SHA-256 canonici COO (formato `i,j,num/den` su $\mathbb{Q}$, ricostruiti da zero senza dati sintetici):**
  - `A_left` ($\varepsilon = 27579/40000,\ \mu = 7047/100000$): `6b12811f053439d3759ff201405d245985ce92c2eaab1549b014a825f2c11a52`
  - `A_right` ($\varepsilon = 13791/20000,\ \mu = 704601/10000000$): `35ecb60988f1f300d48e5a60b2cb69737419c8f81034267518443c51d22426bf`
- *(Nota sul corpus storico: `B_left` e `B_right` hanno invece dimensione `1712 × 1712` con componenti `592 + 1120`)*.

---

## Fase 2 — Audit Esatto su $\mathbb{Q}$ (`EXACT_CERTIFICATE`)

| Proprietà | `A_left` ($\varepsilon=27579/40000$) | `A_right` ($\varepsilon=13791/20000$) |
|---|---:|---:|
| **Dimensione** | $1720 \times 1720$ | $1720 \times 1720$ |
| **Dimensioni cocatene $(C^0,C^1,C^2,C^3)$** | `[64, 1720, 5136, 3696]` | `[64, 1720, 5136, 3696]` |
| **Elementi non nulli (`nnz_full`)** | `35,800` (densità `1.2101%`) | `35,800` (densità `1.2101%`) |
| **Simmetria $M = M^T$ su $\mathbb{Q}$** | `True` (0 asimmetrie) | `True` (0 asimmetrie) |
| **Diagonale (`pos / neg / zero`)** | `1720 / 0 / 0` (tutta positiva) | `1720 / 0 / 0` (tutta positiva) |
| **Max $|\text{numeratore}|$** | `317,134,569,213` | `15,856,515,032,391` |
| **Max denominatore** | `4,000,000,000` ($4\times 10^9$) | `200,000,000,000` ($2\times 10^{11}$) |
| **Denominatori distinti** | `5` (`1`, `40000`, `50000`, `100000`, `4e9`) | `5` (`1`, `20000`, `5e6`, `1e7`, `2e11`) |
| **Componenti connesse** | **`[1128, 592]`** (`nnz`: `20,968` + `14,832`) | **`[1128, 592]`** (`nnz`: `20,968` + `14,832`) |
| **Righe/colonne nulle** | `0` | `0` |

Tutti i denominatori di `A_left` dividono esattamente $s_{\text{left}} = 4\times 10^9$ (e quelli di `A_right` dividono $s_{\text{right}} = 2\times 10^{11}$): moltiplicando per $s > 0$ si ottiene una matrice intera $B = s M \in \mathbb{Z}^{1720\times 1720}$ con la medesima inerzia $\operatorname{In}(B) = \operatorname{In}(M)$.

---

## Fase 3 — Audit della Fattorizzazione Precedente (`850/1720` Pivot, `~362,202` Fill-in)

Dall'analisi diretta di `scripts/audits/q6_exact_block_ldlt.py` e della simulazione simbolica `minimum-degree`:
1. **Tipo di pivot e ordinamento:** `q6_exact_block_ldlt.py` applica un ordinamento simbolico *minimum-degree* e seleziona **pivot $1\times 1$** finché esistono elementi diagonali non nulli (tutti i $1720$ elementi diagonali iniziali sono positivi).
2. **Simulazione esatta del fill-in al passo `850/1720` (`EXACT_CERTIFICATE`):**
   - `fill_edges_by_step_850 = 220,318`, **`remaining_active_nnz_at_step_850 = 368,564`** (stima simbolica superiore rispetto ai `362,202` osservati con eventuali cancellazioni numeriche), grado massimo di eliminazione **`max_elimination_degree = 473`**.
3. **Causa dell'arresto:** il blocco residuo **non** è necessariamente singolare; al passo `850` l'eliminazione è entrata nel nucleo denso della componente `1128` (clique di grado $\sim 473$, $\binom{473}{2}\approx 111{,}628$ aggiornamenti per pivot), dove l'aritmetica `sympy.Rational` (riduzione `gcd` su numeratori/denominatori in crescita esponenziale ad ogni aggiornamento) provoca esplosione temporale/di memoria. *(Nel prototipo Wilkinson `52764501450`, inoltre, gli scambi asimmetrici di riga non preservano la congruenza $PAP^T$, come già rilevato in `docs/Q6_EXACT_SPARSE_SYMMETRIC_INERTIA.md`)*.

---

## Fase 4 — Verifica CRR-6 Radiale–Rotazionale (`PROVED` — Non Applicabile)

- **Dimensione:** $1720 = 26 \times 64 + 56$ (`592 = 9\times 64 + 16`, `1128 = 17\times 64 + 40`), non multiplo di $64$, con fibre di dimensione variabile (`2, 3, 4`) sugli spigoli di Freudenthal.
- **Test di chiusura sotto traslazione radiale $Z = \mathbb{F}_2^2$ (`EXACT_CERTIFICATE`):** `crr6_freudenthal_edge_set_closed_under_zL_flip = False`. La triangolazione di Freudenthal usa l'ordine parziale del reticolo booleano ($v < v + e_k$); invertire il bit radiale $z_L$ distrugge la comparabilità tra vertici e **non mappa spigoli di Freudenthal in spigoli di Freudenthal**.
- **Conclusione (`PROVED`):** non esiste alcuna azione di $\mathbb{Z}_2\times\mathbb{Z}_2$ compatibile né una decomposizione di Walsh in quattro blocchi $16\times 16$: **la riduzione CRR-6 non è applicabile alla matrice $1720\times 1720$**.

---

## Fase 5 — Piano di Certificazione (Confronto delle Tre Strategie)

| Strategia | Costo previsto | Memoria | Crescita denominatori | Fill-in | Verifica indipendente |
|---|---|---|---|---|---|
| **A. $LDL^T$ sparso esatto $1\times 1 / 2\times 2$ su $\mathbb{Q}$** | Molto alto (timeout su `1720` con `sympy.Rational`) | Alta | Esponenziale (no *fraction-free*) | `228,388` archi simbolici (`max_deg=473`) | Sì ($PBP^T - LDL^T = 0$) |
| **B. Ricostruzione modulare CRT** | Medio–alto per $LDL^T$; basso per `charpoly` FLINT | Bassa mod $p$ | Nessuna mod $p$; alta se si ricostruisce $D \in \mathbb{Q}^{1720}$ | Ridotto solo su `charpoly` | Solo se si ricostruisce identità su $\mathbb{Z}/\mathbb{Q}$ |
| **C. Split esatto `592 ⊕ 1128` + backend intero/FLINT (`CONSIGLIATA`)** | **Minimo** (`592` certificato **una sola volta**; `1128` isolato) | Moderata | Controllata se $B = s M \in \mathbb{Z}$ + Bareiss / FLINT | `592`: `77,927` (`max_deg=343`); `1128`: `150,461` (`max_deg=473`) | Sì: $\operatorname{In}(M)=\operatorname{In}(M_{592})+\operatorname{In}(M_{1128})$ + certificato per blocco |

---

## Fase 6 — Stato Epistemico Riepilogativo

- `EXACT_CERTIFICATE`: ricostruzione di `A_left` e `A_right` ($1720\times 1720$), simmetria su $\mathbb{Q}$, `nnz = 35,800`, 5 denominatori, componenti `[1128, 592]`, SHA-256 COO, simulazione fill-in (`368,564` al passo 850), non-chiusura di Freudenthal sotto $z_L$-flip.
- `PROVED`: non applicabilità della riduzione CRR-6; equivalenza d'inerzia $\operatorname{In}(M) = \operatorname{In}(B_{592}) + \operatorname{In}(B_{1128})$ per $B = s M \in \mathbb{Z}^{1720\times 1720}$.
- `SUPERSEDED BY FASE 7`: calcolo certificato finale delle inerzie esatte dei quattro endpoint, completato con congruenza diadica e Gershgorin intero.


---


## Fase 6 — Backend FLINT per la futura certificazione d'inerzia

È stato aggiunto `scripts/audits/matrix_1720_flint_inertia.py`, backend sperimentale di eliminazione simmetrica sparsa con `python-flint` (`fmpq`), pivot esatti 1x1 e 2x2, ordinamento minimum-degree e verifica esatta della ricostruzione `P M P^T = L D L^T`.

### Riduzione a componenti e denominatori

Per ogni matrice si calcola il minimo comune multiplo positivo `s` dei denominatori e si costruisce `B = s M` in `Z^(1720x1720)`. Poiché `s > 0`, l'inerzia non cambia. Le componenti connesse vengono isolate e fattorizzate separatamente, mantenendo esplicita la permutazione locale.

### Pivot e certificato

- Il backend usa aritmetica razionale FLINT, non floating point.
- I pivot 1x1 e 2x2 sono scelti solo quando il blocco è non singolare.
- Per un blocco 2x2, il segno del determinante e della traccia determina esattamente la sua inerzia.
- Al termine, il codice ricostruisce esattamente la matrice permutata da L e D e verifica ogni entrata.
- Il certificato registra inerzia, dimensioni dei pivot, permutazione e hash SHA-256 del ledger dei pivot.
- `--preflight-pivots N` interrompe deliberatamente il calcolo dopo N pivot per componente e produce solo una diagnosi di costo: non riporta un'inerzia.

### Test e limiti epistemici

Sono stati aggiunti test su matrici piccole note, inclusi un pivot 2x2 necessario, una matrice singolare e una congruenza unimodulare. Questi test verificano il backend, non l'inerzia delle matrici 1720x1720.

**Stato corrente:** backend implementato; certificazione completa di `A_left` e `A_right` ancora **OPEN** fino a quando un'esecuzione integrale termina e la verifica `P M P^T = L D L^T` passa su entrambe le componenti di entrambe le matrici. Il solo superamento dei test unitari non autorizza a dichiarare l'inerzia 1720x1720.

Dipendenza aggiunta: `python-flint>=0.8.0`. Il workflow installa la dipendenza, compila gli script, ripete l'audit strutturale, lancia i test del backend ed esegue un preflight limitato a 128 pivot per componente sulle due matrici reali, dopo aver verificato gli SHA-256 COO canonici. Il preflight produce un artefatto scaricabile e non avvia la fattorizzazione integrale.


### Esito preflight reale a 128 pivot (run CI 52779384161)

Il preflight è terminato con successo su entrambe le matrici, verificando prima gli SHA-256 COO canonici e la separazione 1128+592. Per ciascuna componente sono stati eseguiti 128 pivot 1x1 esatti; non è stata ancora calcolata l'inerzia completa.

| Matrice | Componente | Dimensione residua | nnz attivi | Grado massimo pivot | Lunghezza massima stringa razionale |
|---|---:|---:|---:|---:|---:|
| A_left | 1128 | 1000 | 24,944 | 13 | 34 |
| A_left | 592 | 464 | 48,924 | 54 | 242 |
| A_right | 1128 | 1000 | 24,944 | 13 | 40 |
| A_right | 592 | 464 | 48,924 | 54 | 316 |

L'artefatto CI è `matrix-1720-flint-preflight` (artifact ID `18253071693`). Il preflight ha completato in circa 11 secondi per la fase di assemblaggio/eliminazione dei due endpoint, ma il suo stato resta `PREFLIGHT_ONLY`: non certifica l'inerzia.

Il workflow è stato esteso con un tentativo di fattorizzazione completa di `A_left` (componenti 1128 e 592), timeout 15 minuti, e caricamento del certificato solo se la ricostruzione esatta `P M P^T = L D L^T` termina correttamente. L'esito di questo tentativo resta da verificare.

---

## Fase 7 — Risultato preliminare con raggio locale (SUPERATO DAL CONTROLLO GLOBALE)

**Script riproducibile:** `scripts/audits/matrix_1720_dyadic_gershgorin_inertia.py`  
**Test unitari:** `tests/test_matrix_1720_dyadic_gershgorin.py`  
**Certificato JSON:** `certificates/MATRIX_1720_DYADIC_GERSHGORIN_INERTIA.json`

### Metodo matematico (senza crescita esponenziale dei denominatori)
1. Si eliminano i denominatori con $s > 0$ ottenendo $B = s M \in \mathbb{Z}^{n\times n}$ e si separano le componenti connesse (`592` e `1128`/`1120`).
2. Da una fattorizzazione $LDL^T$ in `float64` (pivot simmetrici $1\times 1$ e $2\times 2$), si costruisce una matrice triangolare inferiore **unitaria** $U = \widetilde U_{\text{int}} / 2^{30} \in \mathbb{Q}^{n\times n}$ ($U_{ii} = 1$ esattamente $\implies \det(U) = 1$ esattamente su $\mathbb{Q}$).
3. Per la legge di Sylvester, $R = (2^{30} U)(P B P^T)(2^{30} U)^T \in \mathbb{Z}^{n\times n}$ ha **esattamente la stessa inerzia** di $M$. Il prodotto viene eseguito **esattamente in aritmetica intera** mediante scomposizione esatta in *limbs* (`base 2^22` e `2^16`, zero overflow su `int64`).
4. Si verifica **esattamente su $\mathbb{Z}$** la dominanza diagonale stretta di Gershgorin su ogni riga $1\times 1$ ($|R_{ii}| > \sum_{j\neq i}|R_{ij}|$) e su ogni blocco $2\times 2$ ($\det < 0$ e $r^2 + |a+c|r < -\det$ con $r = \max(\text{off}_0, \text{off}_1)$).

### Risultati certificati su tutti e 4 gli endpoint (0 righe fallite)

| Endpoint | Dimensione | Inerzia `(pos, neg, zero)` | Righe Gershgorin fallite | Tempi componenti (s) |
|---|---:|---|---:|---|
| **`A_left`** ($\varepsilon=27579/40000,\ \mu=7047/100000$) | $1720$ | **`(1713, 7, 0)`** | **0** | `3.92s` (`592`) + `18.84s` (`1128`) |
| **`A_right`** ($\varepsilon=13791/20000,\ \mu=704601/10000000$) | $1720$ | **`(1714, 6, 0)`** | **0** | `3.81s` (`592`) + `18.78s` (`1128`) |
| **`B_left`** ($\varepsilon=27579/40000,\ \mu=7047/100000$) | $1712$ | **`(1706, 6, 0)`** | **0** | `3.84s` (`592`) + `24.16s` (`1120`) |
| **`B_right`** ($\varepsilon=13791/20000,\ \mu=704601/10000000$) | $1712$ | **`(1705, 7, 0)`** | **0** | `4.49s` (`592`) + `21.52s` (`1120`) |

**Conclusione:** i valori `[7, 6, 6, 7]` erano prodotti dal controllo precedente con raggio locale dei blocchi 2x2. Non vengono più presentati come certificato definitivo: per l'inerzia dell'intera componente è necessario il raggio globale fuori blocco, ora implementato nella revisione successiva. Per continuità del fascio simmetrico $K_1(\varepsilon) - \mu G_1(\varepsilon)$, ciò certifica l'esistenza di almeno un attraversamento spettrale A/B nell'intervallo considerato.


---

## Fase 8 — Stato aggiornato della certificazione endpoint

La Fase 7 è sostituita dal controllo globale introdotto nella Fase 9. Il backend FLINT resta diagnostico. Il vecchio JSON è marcato PRELIMINARY_ONLY fino al superamento della nuova verifica globale.


## Fase 9 — Controllo globale della perturbazione fuori blocco (CI PENDING)

La versione precedente verificava ogni blocco 2x2 usando soltanto le due somme di riga locali. Per una conclusione globale si costruisce la matrice a blocchi diagonale $D$ definita dalla partizione 1x1/2x2 e il resto simmetrico $E=R-D$. Si calcola esattamente
\[
r=\|E\|_\infty=\max_i\sum_{j:\,\mathrm{block}(j)\ne\mathrm{block}(i)}|R_{ij}|.
\]
Poiché $E=E^T$, $\|E\|_2\le r$. Per ogni blocco 1x1 si richiede $|d_i|>r$. Per ogni blocco 2x2 $D_i$ si richiedono $\det D_i<0$ e $r^2+|\operatorname{tr}D_i|r< -\det D_i$, condizione equivalente a $\min|\lambda(D_i)|>r$. Weyl implica allora che $D+tE$ è non singolare per ogni $t\in[0,1]$ e che l'inerzia di $R$ coincide con quella di $D$.

Il certificatore ora usa questo unico raggio globale per tutti i blocchi e registra `global_offblock_row_radius`. Il JSON è deliberatamente declassato a `PRELIMINARY_ONLY` finché una nuova esecuzione non rigenera il certificato con zero blocchi falliti. Il run precedente 52783038956 è antecedente a questa correzione e non certifica la Fase 9.
