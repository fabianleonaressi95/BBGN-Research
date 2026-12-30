# BRIDGE-01 — Audit e Completamento del Ponte PR #12 ↔ PR #16 ↔ PR #17

**Collega:**
- **PR #12** — certificazione dell'inerzia esatta delle matrici $1720\times 1720$ (`A_left`, `A_right`) e $1712\times 1712$ (`B_left`, `B_right`).
- **PR #16** — operatore D34 Cartan–Hodge su $Q_6$ cubicale ($C^1 = \mathbb{Q}^{576}$), con trasporto $SE(3;\mathbb{Q})$.
- **PR #17** — certificato esatto della decomposizione dei 240 quadrati cubicali in 480 triangoli di Freudenthal.

**Script autosufficiente:** `scripts/audits/q6_pr12_pr16_bridge_audit.py`  
**Test esatti:** `tests/test_q6_pr12_pr16_bridge_audit.py`  
**Certificato razionale JSON:** `certificates/Q6_PR12_PR16_BRIDGE_AUDIT.json`  
**Workflow CI:** `.github/workflows/q6-pr12-pr16-bridge-audit.yml`

---

## 1. Decomposizione geometrica di base (PR #17 — `EXACT_CERTIFICATE`)

Per ogni quadrato cubicale $Q(x; i, j)$ di $Q_6$ ($i < j$, $x_i = x_j = 0$), con $x_i = x + e_i$, $x_j = x + e_j$, $x_{ij} = x + e_i + e_j$:
$$Q(x; i, j) = [x, x_i, x_{ij}] + [x, x_{ij}, x_j].$$
La diagonale interna $x \to x_{ij}$ si cancella esattamente su $\mathbb{Z}$ su tutti i 240 quadrati ($\partial(T_1 + T_2) = \partial Q$), generando 480 triangoli distinti, 192 spigoli assiali e 240 diagonali.

---

## 2. Corrispondenza esatta fra celle, ordinamenti e dimensioni (`EXACT_CERTIFICATE`)

### Biiezione dei vertici (non banale sugli indici)
- **PR #12** ordina i vertici con `itertools.product((0, 1), repeat=6)` (ordine lessicografico su $(v_0,\dots,v_5)$): l'indice `1` è $(0,0,0,0,0,1)$.
- **PR #16** ordina i vertici come interi $x = \sum_{k=0}^5 v_k 2^k \in \{0,\dots,63\}$: $x = 1$ corrisponde a $(1,0,0,0,0,0)$, che in PR #12 ha indice `32`.
- La biiezione canonica è dunque l'inversione di bit $x_{16} = \sum_{k=0}^5 v_{12}[k]\, 2^k$.

### Spiegazione delle differenze dimensionali (`1720`, `1712`, `592`, `576`, `192`, `240`)
Il 3-scheletro di Freudenthal di PR #12 ha conteggi simpliciali `[64, 592, 1440, 960]`:
- $592$ spigoli = $192$ assiali ($|I|=1$) + $240$ diagonali di quadrato ($|I|=2$) + $160$ diagonali di 3-cubo ($|I|=3$).
- $1440$ triangoli = $480$ di faccia quadrata ($|I|=2$) + $960$ interni ai 3-cubi ($|I|=3$).

Le fibre locali di PR #12 su un simplesso $\sigma$ con supporto $I(\sigma)$ sono $\mathcal{F}(\sigma) = \mathbb{Q}e_0 \oplus (\{0\} \times \operatorname{span}\{v_k : k \in I(\sigma)\}) \subseteq \mathbb{Q}^4$:
- **Componente scalare ($e_0$):** dimensione $1$ su ogni simplesso $\implies [64, 592, 1440, 960]$ (identica per A e B).
- **Componente vettoriale ($\{0\} \times \mathbb{Q}^3$):** $C^0_{\text{vec}} = 0$ (supporto vuoto sui vertici!). Su $C^1$: $192\times 1 = 192$ (assiali) $+ 240\times 2 = 480$ (diagonali di quadrato) $+$ contributo dei $160$ 3-cubi:
  - **Famiglia A** (`A_VECS`): 3 terne dipendenti `(0,1,3)`, `(1,2,4)`, `(3,4,5)` $\implies 24$ diagonali di rango 2 e $136$ di rango 3 $\implies 456$ DOF $\implies \dim C^1_{\text{vec}} = 1128$, totale $592 + 1128 = \mathbf{1720}$.
  - **Famiglia B** (`B_VECS`): 4 terne dipendenti `(0,1,3)`, `(0,4,5)`, `(1,2,4)`, `(2,3,5)` $\implies 32$ diagonali di rango 2 e $128$ di rango 3 $\implies 448$ DOF $\implies \dim C^1_{\text{vec}} = 1120$, totale $592 + 1120 = \mathbf{1712}$.
- **PR #16 (complesso cubicale con fibra costante $\mathbb{Q}^3$):** $\dim C^0 = 64\times 3 = \mathbf{192}$, $\dim C^1 = 192\times 3 = \mathbf{576}$, $\dim C^2 = 240\times 3 = \mathbf{720}$.

---

## 3. Audit Cartan sul trasporto delle diagonali (`EXACT_CERTIFICATE`)

Per ciascuno dei 240 quadrati $Q(x; i, j)$, confrontiamo su $\mathbb{Q}$ il trasporto $SE(3;\mathbb{Q})$ indotto dai due cammini triangolari $g_{\text{path1}} = g_{x_i,x_{ij}} g_{x,x_i}$ e $g_{\text{path2}} = g_{x_j,x_{ij}} g_{x,x_j}$, la cui discrepanza è l'olonomia di placchetta $(H_f, t_f) = g_{\text{path2}}^{-1} g_{\text{path1}}$, con curvatura $\Omega_f = I_3 - H_f$ e torsione di Cartan $T_f = H_f^T t_f$:

| Regime (PR #16 D34) | $\Omega_f = 0, T_f = 0$ | Solo torsione ($\Omega_f = 0, T_f \neq 0$) | Solo curvatura | Curvatura + torsione |
|---|---:|---:|---:|---:|
| `0_flat_teleparallel_SE3_Q` ($U_e = I_3$) | `144` | `96` | `0` | `0` |
| `1_curved_Cayley_BBGN_SE3_Q` | `0` | `16` (su $(0,2)$ e $(3,5)$) | `0` | `224` |

Nessun trasporto diagonale $g_{\text{diag}}$ può annullare simultaneamente il difetto sui due triangoli quando $(H_f, t_f) \neq (I_3, 0)$.

---

## 4. Mappe sulle fibre e relazione di cochain-map (`EXACT_CERTIFICATE` / `PROVED`)

- **Decomposizione ortogonale esatta in PR #12 (`PROVED`):** tutte le mappe di inclusione $X$ e la metrica $H(\varepsilon) = \operatorname{diag}(1+\varepsilon, 1-\varepsilon, 1, 1)$ sono strettamente diagonali a blocchi fra $e_0$ e $\{0\}\times\mathbb{Q}^3$. Pertanto $M(\varepsilon,\mu) = M_{\text{scalar}}(\varepsilon,\mu) \oplus M_{\text{vec}}(\varepsilon,\mu)$ (`592 ⊕ 1128` oppure `592 ⊕ 1120`).
- **Mappe sulle fibre vettoriali:** $\iota_1^{\text{axis}} : C^1_{\text{vec}} \to C^1_{\text{cub}} = \mathbb{Q}^{576}$ (restrizione ai 192 spigoli assiali ed embedding $\operatorname{span}\{v_i\} \hookrightarrow \mathbb{Q}^3$) e $\iota_2^{\text{sq}} : C^2_{\text{vec}} \to C^2_{\text{cub}} = \mathbb{Q}^{720}$ (somma orientata $T_1 + T_2$ dopo embedding in $\mathbb{Q}^3$).
- **Regime piatto senza torsione (`EXACT_CERTIFICATE`):** $\iota_2^{\text{sq}} D_{1,\text{vec}}^{\text{Freud}} = d_1^{\text{cub}} \iota_1^{\text{axis}}$ è verificata confrontando le matrici locali su **tutti i vettori di base delle fibre**: 1.200 matrici spigolo-quadrato (quattro lati + diagonale per ciascun quadrato), zero discrepanze. Per linearità, questo certifica l'identità per ogni cochain razionale; le 240 diagonali interne si cancellano esattamente.
- **Regime piatto con torsione e regime curvo (`EXACT_CERTIFICATE`):** la relazione è deformata dall'operatore di torsione $M_f = I_3 + [T_f]_\times$ e dal difetto rotazionale sui lati lontani:
  $$(D_{A,T}^{(1)} \iota_1^{\text{axis}} \alpha)_f - M_f (\iota_2^{\text{sq}} D_{1,\text{vec}}^{\text{Freud}} \alpha)_f = M_f \left[ (U_{x,x_i}^T - I_3)\alpha_{x_i,j} - (U_{x,x_j}^T - I_3)\alpha_{x_j,i} \right]$$
  controllata esattamente su un cochain razionale deterministico per ciascuno dei 240 quadrati (`240/240`); questo è un test di regressione dell'identità, non viene presentato da solo come prova universale per tutti i cochain.

---

## 5. Confronto Hodge, complemento di Schur e forme quadratiche (`EXACT_CERTIFICATE` / `PROVED`)

- **Identità di Schur sulle 240 diagonali di quadrato (`EXACT_CERTIFICATE`):** restringendo $D_{1,\text{vec}}^T G_{2,\text{vec}}(\varepsilon) D_{1,\text{vec}}$ ai 480 triangoli di faccia quadrata ($\mu=0$), il complemento di Schur che elimina i 240 blocchi diagonali $\alpha_d \in \operatorname{span}\{v_i, v_j\}$ (con ottimo $\alpha_d^* = \frac{1}{2}(u + w)$) produce esattamente $\frac{1}{2}$ dell'energia di curl cubicale nella metrica $H_{\text{vec}}(\varepsilon) = \operatorname{diag}(1-\varepsilon, 1, 1)$. L'identità universale segue dall'espansione $\|u-z\|_H^2+\|w-z\|_H^2 = \frac12\|u-w\|_H^2$ per $z=(u+w)/2$; il codice ne verifica inoltre un test razionale su ciascuno dei 240 quadrati.
- **Non-equivalenza globale (`PROVED`):** $\Delta_1^{\text{PR16}} = D_A D_A^T + (D_{A,T}^{(1)})^T D_{A,T}^{(1)}$ **non** si ottiene da $M(\varepsilon, \mu)$ per restrizione o complemento di Schur, poiché: (i) $C^0_{\text{vec}} = 0$ in PR #12 (assenza del termine $D_A D_A^T$); (ii) fibra assiale 1D vs 3D (`192` vs `576`); (iii) presenza in PR #12 di 960 triangoli interni, 160 diagonali di 3-cubo e termine $-\mu G_1(\varepsilon)$; (iv) presenza in PR #16 del trasporto $SO(3;\mathbb{Q})$, della torsione $M_f$ e della metrica $I_3$.

---

## 6. Inerzia esatta degli endpoint $1720\times 1720$ e $1712\times 1712$ (`EXACT_CERTIFICATE`)

Mediante eliminazione esatta dei denominatori $B = sM \in \mathbb{Z}^{n\times n}$, split `592 ⊕ 1128/1120`, congruenza unitaria diadica $U = \widetilde{U}_{\text{int}}/2^{30}$ ($\det U = 1$ su $\mathbb{Q}$), prodotto intero multi-limb esatto $R = (2^{30}U)(PBP^T)(2^{30}U)^T$ e controllo globale di Weyl $\|E\|_\infty$ su $\mathbb{Z}$:

| Endpoint | Dim | SHA-256 canonico COO | Comp. `592` | Comp. `1128`/`1120` | Inerzia `(pos, neg, zero)` | Righe fallite |
|---|---:|---|---|---|---|---:|
| `A_left` | `1720` | `6b12811f...` | `(592, 0, 0)` | `(1121, 7, 0)` | **`(1713, 7, 0)`** | `0` |
| `A_right` | `1720` | `35ecb609...` | `(592, 0, 0)` | `(1122, 6, 0)` | **`(1714, 6, 0)`** | `0` |
| `B_left` | `1712` | `a0d7ef05...` | `(592, 0, 0)` | `(1114, 6, 0)` | **`(1706, 6, 0)`** | `0` |
| `B_right` | `1712` | `82826ae4...` | `(592, 0, 0)` | `(1113, 7, 0)` | **`(1705, 7, 0)`** | `0` |

Lo script controlla ora tutti e quattro gli SHA-256 canonici prima della fattorizzazione, inclusi gli endpoint B. Tutti i `[7, 6, 6, 7]` autovalori negativi risiedono esclusivamente nella componente vettoriale (`1128`/`1120`), mentre la componente scalare (`592`) è strettamente definita positiva. La riduzione CRR-6 radiale–rotazionale resta **non applicabile** (`PROVED` in PR #12).

---

## 7. Limiti e problemi ancora `OPEN`

1. **Riduzione canonica da $H_{\text{BGN}}$ al coframe 3D di PR #16 (`OPEN`):** l'ansatz `bbgn_inspired_3d_edge_coframe` di D34 resta un ansatz motivato da BBGN, non ancora derivato canonicamente da $H_{\text{BGN}}$.
2. **Estensione cubicale-simpliciale con curvatura non nulla (`OPEN`):** in presenza di curvatura $\Omega_f \neq 0$, il trasporto su PR #16 non induce un complesso di cocatene ($D_{A,T}^{(1)} D_A \neq 0$), impedendo un'equivalenza di complesso con PR #12.

---

## 8. Riproduzione

```bash
python3 scripts/audits/q6_pr12_pr16_bridge_audit.py
python3 -m unittest tests/test_q6_pr12_pr16_bridge_audit.py
```


### Provenienza del certificato geometrico originario (PR #17)

La verifica geometrica autonoma introdotta da PR #17 resta conservata nel repository nei file `scripts/audits/q6_square_freudenthal_chain_map.py`, `tests/test_q6_square_freudenthal_chain_map.py` e nel workflow `.github/workflows/q6-square-freudenthal-chain-map.yml`. Essa certifica separatamente, con coefficienti interi, i 240 quadrati, i 480 triangoli distinti, i 192 spigoli assiali e le 240 diagonali interne. Il presente dossier estende quel certificato al controllo delle fibre, del trasporto Cartan e dei limiti Hodge/inerzia; non sostituisce né cancella l'audit geometrico originario.
