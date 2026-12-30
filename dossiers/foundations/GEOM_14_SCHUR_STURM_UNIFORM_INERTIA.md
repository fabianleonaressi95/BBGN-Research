# GEOM-14 — Complemento di Schur Critico e Inerzia Uniforme $(1127, 1, 0)$ su $\mathbb{Q}/\mathbb{Z}$ per $|\kappa| \le 1/50$

**Stato:** `EXACT_CERTIFICATE` + `PROVED` (certificazione puramente razionale/intera su $\mathbb{Q}/\mathbb{Z}$, senza `eigh`/`eigvalsh` né `float64` nella dimostrazione).  
**Script & Certificato:** `scripts/audits/q6_geom12_13_14_audit.py` $\to$ `certificates/Q6_GEOM12_13_14_AUDIT.json`.

---

## 1. Testimone intero $q \in \mathbb{Z}^{564}$ e decomposizione $2 \oplus 1126$ indipendente da $\kappa$ (`PROVED`)

Fissato un vettore intero testimone $q \in \mathbb{Z}^{564}$ (con norma quadra esatta $\|q\|_2^2 \in \mathbb{Z}_{>0}$), il sottospazio bidimensionale $V_2 = \operatorname{span}_{\mathbb{Q}}\{(q, 0),\; (0, q)\} \subset \mathbb{Q}^{1128}$ è invariante sotto $\begin{pmatrix} 0 & \kappa I_{564} \\ \kappa I_{564} & 0 \end{pmatrix}$. Pertanto l'accoppiamento fuori diagonale $B_0$ fra $V_2$ e $V_\perp = V_2^\perp$ è **indipendente da $\kappa$** ed è dato esattamente dai residui razionali $r_L = A_-^{\text{left}} q - \alpha_L q$ e $r_R = A_-^{\text{right}} q - \alpha_R q$ su $\mathbb{Q}$, dove $\alpha_L = \frac{q^T A_-^{\text{left}} q}{\|q\|_2^2} \in \mathbb{Q}$ e $\alpha_R = \frac{q^T A_-^{\text{right}} q}{\|q\|_2^2} \in \mathbb{Q}$.

---

## 2. Certificazione esatta su $\mathbb{Z}$ della positività di $A_\perp(\kappa)$ (`EXACT_CERTIFICATE` + `PROVED`)

Si costruiscono le matrici razionali con shift di rango 1:
$$M_L = A_-^{\text{left}} + \frac{q q^T}{\|q\|_2^2} - \frac{1}{20} I_{564}, \qquad M_R = A_-^{\text{right}} + \frac{q q^T}{\|q\|_2^2} - \frac{1}{20} I_{564}.$$
Mediante congruenza unitaria diadica e controllo globale di Weyl $\|E\|_\infty$ su $\mathbb{Z}$ (`0` righe fallite per entrambe), si certifica che $M_L$ e $M_R$ hanno **inerzia esatta `(564, 0, 0)`** (`EXACT_CERTIFICATE`). Poiché $q^T x = 0$ su $q^\perp$, il termine di rango 1 si annulla identicamente su $q^\perp$, dimostrando rigorosamente $\lambda_{\min}(A_\perp(0)) > \frac{1}{20}$. Per Weyl, per ogni $|\kappa| \le \frac{1}{50}$:
$$\lambda_{\min}(A_\perp(\kappa)) > \frac{1}{20} - \frac{1}{50} = \frac{3}{100} > 0.$$

---

## 3. Maggiorazione esatta su $\mathbb{Q}$ del resto di Schur e segno di $\det S_{\text{crit}}(\kappa)$ (`EXACT_CERTIFICATE` + `PROVED`)

Il resto di Schur $R(\kappa) = B_0 A_\perp(\kappa)^{-1} B_0^T$ soddisfa su tutta la finestra $|\kappa| \le 1/50$:
$$\|R(\kappa)\|_2 \le R_{\max} := \frac{100}{3}\,\frac{\|r_L\|_2^2 + \|r_R\|_2^2}{\|q\|_2^2} \in \mathbb{Q}.$$
Verificato esattamente su $\mathbb{Q}$:
$$\alpha_L + R_{\max} < 0, \qquad \alpha_R - R_{\max} > 0, \qquad (\alpha_L + R_{\max})(\alpha_R - R_{\max}) < 0.$$
Pertanto i due elementi diagonali di $S_{\text{crit}}(\kappa)$ hanno segno opposto e $\det S_{\text{crit}}(\kappa) < 0$ uniformemente per ogni $|\kappa| \le \frac{1}{50}$ (con discriminante di Sturm negativo $4\alpha_L\alpha_R < 0$). Per il teorema di additività di Haynsworth, $\operatorname{In}\mathcal{A}_-(\kappa) = (1127, 1, 0)$ su tutta la finestra $|\kappa| \le \frac{1}{50}$.
