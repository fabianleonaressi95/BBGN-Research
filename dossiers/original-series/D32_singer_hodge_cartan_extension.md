# D32 — Estensione Covariante Singer–Hodge–Cartan del Teorema D31 su $Q_6$

**Data:** 2026-12-30  
**Base:** PR #13 (`D31_T171_Q6_discrete_hodge_channels.md`)  
**Script riproducibile:** `scripts/audits/q6_d32_singer_hodge_cartan.py`  
**Certificato JSON:** `certificates/Q6_D32_SINGER_HODGE_CARTAN.json`  
**Test unitari:** `tests/test_q6_d32_singer_hodge_cartan.py`

---

## Risposta Matematica Centrale

> *La cancellazione gradiente–rotore dei due settori ($D_A^{(1)} F_L = -D_A^{(1)} F_R$), dimostrata in D31 per i cobordi scalari $d_0, d_1$, sopravvive al trasporto di Cartan e alla torsione BBGN?*

**Risposta (`PROVED` + `EXACT_CERTIFICATE` + `NUMERIC`):** **NO nel caso curvo generale.** La cancellazione sopravvive **se e solo se** la connessione di trasporto sugli spigoli è **piatta** ($D_A^{(1)} D_A = 0$). Sotto il trasporto curvo $SO(3)$ di Cartan su $Q_6$ (`scripts/audit_q6_se3_cartan_bianchi.py`), la cancellazione si rompe esattamente per il termine di curvatura d'olonomia sulle placchette. Inoltre, l'azione ciclica di Singer $C_7$ (`T253`) **non** è un automorfismo del cubo $Q_6$ e non commuta con i cobordi cubici.

---

## 1. Costruzione Covariante ($D_A, D_A^{(1)}$) e Teorema di Ostruzione di Curvatura

Sul fibrato banale di rango $3$, $C^0(Q_6; \mathbb{R}^3) \cong \mathbb{R}^{192}$, $C^1(Q_6; \mathbb{R}^3) \cong \mathbb{R}^{576}$, $C^2(Q_6; \mathbb{R}^3) \cong \mathbb{R}^{720}$, fissato il trasporto di Cartan $U_{x,y} \in SO(3)$ su ciascuno dei $384$ spigoli orientati:
$$(D_A \Psi)_{x,i} = U_{x, x+e_i}^T \Psi_{x+e_i} - \Psi_x,$$
$$(D_A^{(1)} F)_{x;i,j} = F_{x,i} + U_{x, x+e_i}^T F_{x+e_i, j} - U_{x, x+e_j}^T F_{x+e_j, i} - F_{x, j}.$$

**Teorema (Difetto covariante L/R — `PROVED`):** per qualsiasi $0$-cocatena $\Psi \in C^0(Q_6; \mathbb{R}^3)$ e decomposizione $F = D_A \Psi = F_L + F_R$ ($F_L = P_L F,\ F_R = P_R F$):
$$(D_A^{(1)} F_L + D_A^{(1)} F_R)_{x;i,j} = (D_A^{(1)} D_A \Psi)_{x;i,j} = \bigl(U_{x,i}^T U_{x+i, j}^T - U_{x,j}^T U_{x+j, i}^T\bigr)\, \Psi_{x+e_i+e_j}.$$

- **Regime piatto / gauge puro ($U_{x,y} = I_3$ o $g_y g_x^{-1}$, `EXACT_CERTIFICATE`):** $\|D_A^{(1)} D_A\|_F = 0.0$, $\|D_A^{(1)} F_L\|_F = 1/24 \simeq 0.041667$, $\|D_A^{(1)} F_L + D_A^{(1)} F_R\|_F = 0.0$. La cancellazione D31 **sopravvive**.
- **Regime curvo Cartan $SO(3)$ (`build_se3_links()`, `NUMERIC`):** $\|D_A^{(1)} D_A\|_F = 17.6895$, $\operatorname{rank}(D_A^{(1)} D_A) = 108$, errore sull'identità di curvatura $= 4.93 \times 10^{-18}$. Su $\Psi = \dot p \otimes e_1$ (sezione T171), $\|D_A^{(1)} F_L + D_A^{(1)} F_R\|_F = \mathbf{0.093083} > 0$, con difetto non nullo su **$216$ placchette** ($120$ miste $L/R$ + $96$ pure $LL/RR$). Inoltre $\operatorname{im}(D_A)$ e $\operatorname{im}((D_A^{(1)})^T)$ non sono ortogonali.

---

## 2. Confronto con la Torsione BBGN (`H_BGN = e^{012} - e^{345}`, `K_T`)

- **Torsione nulla / connessione piatta:** $D_A^{(1)} D_A = 0$, cancellazione D31 esatta.
- **Torsione affine-teleparallela BBGN ($T = db$ su $Q_6$, `q6_affine_teleparallel_torsion.py`):** la parte rotazionale è **piatta** ($U_e = I_6$), quindi $D_A^{(1)} D_A = 0$ resta valido se la torsione traslazionale non entra in $D_A^{(1)}$; la torsione $T_{x;ij}$ si concentra sui soli $96$ quadrati puri ($48$ sinistra + $48$ destra, $0$ misti).
- **Operatore algebrico $K_T = \varepsilon(H_{\mathrm{BGN}}) + \varepsilon(H_{\mathrm{BGN}})^*$ su $\Lambda^*(\mathbb{R}^6)$:** $\operatorname{rank}(K_T) = 28$, $\dim\ker(K_T) = 36$, $S_\Lambda K_T S_\Lambda^T = -K_T$; è un operatore algebrico sull'algebra esterna, distinto da una connessione geometrica $D_A$ sui cochain cubici.

---

## 3. Ostruzione di Singer su $Q_6$ (`PROVED` + `EXACT_CERTIFICATE`)

La matrice di Singer $S_{\text{Fano}} = \begin{pmatrix}0&0&1\\1&0&1\\0&1&0\end{pmatrix}$ su $\mathbb{F}_2^3$ (`T253`) **non** conserva il peso di Hamming ($\operatorname{wt}(001)=1 \mapsto \operatorname{wt}(110)=2$):
- Applicando $S_{\text{Fano}}$ al solo settore sinistro $V_L$: **`32` spigoli su `192` vengono rotti** (mappati a coppie non adiacenti nel cubo).
- Applicando $S_{\text{Fano}} \oplus S_{\text{Fano}}$ a entrambi i settori: **`64` spigoli su `192` vengono rotti**.
- Pertanto `preserves_q6_cube_graph = False`: l'azione di Singer **non** è un automorfismo del 2-scheletro cubico $Q_6$ e non può intrecciare $D_A, D_A^{(1)}$ o $P_L, P_R$ sul cubo standard (richiede invece il complesso di incidenza di Fano / $B_7$).

---

## 4. Tabella Epistemica Riepilogativa

| Affermazione | Stato Epistemico |
|---|---|
| Identità di curvatura $(D_A^{(1)} D_A \Psi)_{x;i,j} = (U_{x,i}^T U_{x+i,j}^T - U_{x,j}^T U_{x+j,i}^T)\Psi_{x+i+j}$ | `PROVED` + `NUMERIC` (`err = 4.93e-18`) |
| Conservazione di $D_A^{(1)} F_L = -D_A^{(1)} F_R$ nel caso piatto ($U=I_3$) | `EXACT_CERTIFICATE` |
| Rottura di $D_A^{(1)} F_L = -D_A^{(1)} F_R$ sotto connessione curva Cartan (`0.093083` su 216 facce) | `NUMERIC` |
| Non-compatibilità cubica di Singer $C_7$ (`32` / `64` spigoli rotti su `192`) | `PROVED` + `EXACT_CERTIFICATE` |
| Identificazione di $K_T$ algebrico con una connessione geometrica su $Q_6$ | `OPEN` (non fusi) |
