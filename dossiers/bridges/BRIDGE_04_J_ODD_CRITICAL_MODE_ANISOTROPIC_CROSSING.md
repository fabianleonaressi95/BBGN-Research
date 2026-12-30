# BRIDGE-04 — Certificazione Esatta del Modo Critico $J$-Dispari e Isolamento del Crossing tra `A_left` e `A_right`

**Stato del dossier:** `CLOSED` (`EXACT_CERTIFICATE` + `PROVED` per l'inerzia di $A_-$, la semplicità e l'isolamento del modo critico sull'intero segmento `[A_left, A_right]`; `NUMERIC` per le derivate di Hellmann–Feynman).  
**Script:** `scripts/audits/q6_bridge04_j_odd_crossing.py`  
**Test esatti:** `tests/test_q6_bridge04_j_odd_crossing.py`  
**Certificato JSON:** `certificates/Q6_BRIDGE04_J_ODD_CROSSING.json`

---

## 1. Riduzione esatta al blocco $J$-dispari $564\times 564$ (`EXACT_CERTIFICATE`)

Dalla commutazione esatta $[J, M_{\text{vec}}(\varepsilon,\mu)] = 0$ (vedi [BRIDGE-02](BRIDGE_02_I_CHING_Q6_ANISOTROPY.md)), la restrizione di $M_{\text{vec}}$ al sottospazio $J$-dispari ($Jv = -v$) definisce la matrice simmetrica razionale $A_-(\varepsilon,\mu) \in \mathbb{Q}^{564\times 564}$.

Mediante congruenza diadica unitaria e controllo globale di Weyl $\|E\|_\infty$ su $\mathbb{Z}$ (`0` righe fallite su tutti i casi):

| Configurazione | Inerzia `(pos, neg, zero)` su $A_-$ | Stato epistemico |
|---|---:|---|
| $\varepsilon = 0,\ \mu = \mu_{\text{left}}$ | **`(564, 0, 0)`** | `EXACT_CERTIFICATE` |
| `A_left` ($\varepsilon = 27579/40000,\ \mu = 7047/100000$) | **`(563, 1, 0)`** | `EXACT_CERTIFICATE` |
| `A_right` ($\varepsilon = 13791/20000,\ \mu = 704601/10000000$) | **`(564, 0, 0)`** | `EXACT_CERTIFICATE` |

Pertanto l'unico autovalore negativo acquisito da `A_left` rispetto a $\varepsilon=0$ (e perso in `A_right`) appartiene interamente al blocco $J$-dispari $A_-$.

---

## 2. Semplicità e isolamento lungo il segmento `A_left -> A_right` (`PROVED` + `EXACT_CERTIFICATE`)

Per escludere altri attraversamenti intermedi lungo il segmento lineare $A_-(t) = (1-t) A_-^{\text{left}} + t A_-^{\text{right}}$ ($t \in [0, 1]$), si certifica l'inerzia delle matrici traslate di $s = 3/100$:
- $A_-^{\text{left}} - \frac{3}{100} I_{564}$ ha inerzia esatta **`(563, 1, 0)`** (`EXACT_CERTIFICATE`).
- $A_-^{\text{right}} - \frac{3}{100} I_{564}$ ha inerzia esatta **`(563, 1, 0)`** (`EXACT_CERTIFICATE`).

Dunque $\lambda_2(A_-^{\text{left}}) > 3/100 = 0.03$ ad entrambi gli estremi. Inoltre, la norma esatta della differenza soddisfa:
$$\|A_-^{\text{right}} - A_-^{\text{left}}\|_2 \le \|A_-^{\text{right}} - A_-^{\text{left}}\|_\infty \approx 3.667\times 10^{-3} \ll 0.03.$$

Per la disuguaglianza di Weyl (`PROVED`), per **ogni** $t \in [0, 1]$:
$$\lambda_2(A_-(t)) \ge \lambda_2(A_-^{\text{left}}) - t \|A_-^{\text{right}} - A_-^{\text{left}}\|_2 > 0.03 - 0.00367 > 0.0263 > 0.$$
Ne segue che lungo l'intero segmento $[0, 1]$:
1. Il modo critico $\lambda_1(t)$ è **strettamente semplice** ($\lambda_1(t) < \lambda_2(t)$);
2. Nessun altro autovalore può attraversare lo zero;
3. Poiché $\lambda_1(0) < 0 < \lambda_1(1)$, esiste almeno un crossing $t_c \in (0, 1)$ del solo modo critico $\lambda_1$.

---

## 3. Bilancio dei due parametri $(\varepsilon, \mu)$ (`NUMERIC`)

Le derivate di Hellmann–Feynman su $\lambda_1$ in `A_left` valgono:
$$\frac{\partial \lambda_1}{\partial \varepsilon} \approx -0.20554 < 0, \qquad \frac{\partial \lambda_1}{\partial \mu} \approx -2.70016 < 0.$$
Tra `A_left` e `A_right`, $\Delta\varepsilon = +7.5\times 10^{-5}$ spinge $\lambda_1$ verso il basso, ma $\Delta\mu = -9.9\times 10^{-6}$ prevale leggermente ($\Delta\lambda_1 \approx +1.132\times 10^{-5}$), portando $\lambda_1$ da $-1.033\times 10^{-5}$ a $+9.83\times 10^{-7}$.
