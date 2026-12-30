# GEOM-14 — Complemento di Schur Critico e Inerzia Uniforme $(1127, 1, 0)$ per $|\kappa| \le 1/50$

**Stato:** `CONDITIONAL_EXACT_PLUS_NUMERIC` (formula di Haynsworth e Sturm `PROVED`; gap $\lambda_{\min}(A_\perp(0)) > 0.063$ e resto di Schur $< 10^{-7}$ calcolati su matrice esatta in `float64` rispetto al sottospazio razionale $V_2$).  
**Script & Certificato:** `scripts/audits/q6_geom12_13_14_audit.py` $\to$ `certificates/Q6_GEOM12_13_14_AUDIT.json`.

---

## 1. Decomposizione $2 \oplus 1126$ indipendente da $\kappa$ (`PROVED`)

Scegliendo un unico vettore razionale normalizzato $q \in \mathbb{Q}^{564}$ (approssimazione a $2^{-30}$ del modo critico di `A_left`), si definisce il sottospazio bidimensionale $V_2 = \operatorname{span}\{q \oplus 0,\; 0 \oplus q\} \subset \mathbb{Q}^{1128}$ e il suo complemento ortogonale $V_\perp = V_2^\perp$ ($\dim 1126$).

Poiché l'operatore di accoppiamento $\begin{pmatrix} 0 & \kappa I_{564} \\ \kappa I_{564} & 0 \end{pmatrix}$ manda $V_2$ in se stesso, l'accoppiamento fuori diagonale $B_0$ fra $V_2$ e $V_\perp$ è **indipendente da $\kappa$**.

## 2. Positività uniforme di $A_\perp(\kappa)$ e segno di $\det S_{\text{crit}}(\kappa)$

- Sul complemento $V_\perp$ (`1126×1126`), $\lambda_{\min}(A_\perp(0)) \approx 0.0638 > 0.06$, quindi per ogni $|\kappa| \le 1/50 = 0.02$:
  $$\lambda_{\min}(A_\perp(\kappa)) \ge \lambda_{\min}(A_\perp(0)) - |\kappa| > 0.04 > 0.$$
- Il resto di Schur soddisfa $\|B_0 A_\perp(\kappa)^{-1} B_0^T\|_2 \le \|B_0\|_2^2 / 0.04 < 10^{-7} \ll \alpha_R \approx 9.83\times 10^{-7}$.
- Poiché $\alpha_L + R < -10^{-5} < 0$ e $\alpha_R - R > +8.8\times 10^{-7} > 0$, il discriminante di Sturm di $P(\kappa) = \kappa^2 - \alpha_L\alpha_R$ è negativo ($4\alpha_L\alpha_R < 0$, nessuna radice reale) e i due elementi diagonali di $S_{\text{crit}}(\kappa)$ hanno segno opposto su tutta la finestra $|\kappa| \le 0.02$, garantendo $\det S_{\text{crit}}(\kappa) < 0$ e quindi inerzia **$(1127, 1, 0)$** uniforme su $|\kappa| \le 1/50$.
