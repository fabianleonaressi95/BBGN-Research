# BRIDGE-03 — Codici Diagonal-Coherent (Kim 2026) su $Q_6$ e $\mathbb{F}_3$ (`EQC-1`): Casi $q=3$, $d=4$ e $k=3$

**Stato del dossier:** `CLOSED` (`PROVED` + `EXACT_CERTIFICATE` per i Problemi 6.32 ($q$-ario, $d=3$), 6.30 ($d=4$) e 6.31 ($k\ge 3$); `OPEN` il caso $d \ge 5$).  
**Script:** `scripts/audits/q6_bridge03_diagonal_coherent_codes.py`  
**Test esatti:** `tests/test_q6_bridge03_diagonal_coherent_codes.py`  
**Certificato JSON:** `certificates/Q6_BRIDGE03_DIAGONAL_COHERENT_CODES.json`

---

## 1. Problema 6.32: Estensione a $\mathbb{F}_q$ e collegamento con `EQC-1` ($q=3$) (`PROVED` / `EXACT_CERTIFICATE`)

In caratteristica $\neq 2$, la forma normale binaria $M(A,\varepsilon) = \begin{pmatrix} A & A \\ \varepsilon & \varepsilon+\mathbf{1} \end{pmatrix}$ non annulla $\Delta_m^{(q)} = \{(u,u) : u \in \mathbb{F}_q^m\}$ perché $Au + Au = 2Au \neq 0$.

La forma normale corretta su $\mathbb{F}_q$ è:
$$M_q(A, \varepsilon) = \begin{pmatrix} A & -A \\ \varepsilon & \varepsilon + \mathbf{1} \end{pmatrix}$$
con colonne di $A \in \mathbb{F}_q^{(r-1)\times m}$ punti distinti di $PG(r-2, q)$ e $2\varepsilon_i + 1 \neq 0$ in $\mathbb{F}_q$ (es. $\varepsilon = \mathbf{0}$):
- Ogni $(u,u)\in\Delta_m^{(q)}$ soddisfa $(A - A)u = 0$ e $(2\varepsilon + \mathbf{1})\cdot u = 0$, dando esattamente $|C \cap \Delta_m^{(q)}| = q^{m-1}$ (limite superiore ottimo per $d \ge 3$).
- Nessuna coppia di colonne è proporzionale: all'interno di ciascun blocco per distinzione proiettiva in $PG(r-2,q)$; tra i due blocchi sulla stessa colonna $i$ perché $(-A_i, \varepsilon_i+1) = -\lambda(A_i,\varepsilon_i) \implies \lambda=1$ e $2\varepsilon_i+1=0$, escluso per ipotesi.

**Certificato esatto ($q=3, m=4, r=3$, registro qutrit `EQC-1`):**
Codice $[8, 5, 3]_3$ con `243` parole, $d_{\min} = 3$ e $|C \cap \Delta_4^{(3)}| = 27 = 3^3$.

---

## 2. Problema 6.30: Coerenza diagonale per $d = 4$ (`PROVED` / `EXACT_CERTIFICATE`)

Per $d = 4$ su $\mathbb{F}_2$, $(u,u) \in C \cap \Delta_m$ impone $2\operatorname{wt}(u) \ge 4 \implies \operatorname{wt}(u) \ge 2$, quindi il limite $|C \cap \Delta_m| \le 2^{m-1}$ coincide con il caso $d=3$. Scegliendo colonne di $A$ tutte di peso dispari in $M(A, \mathbf{0})$, il vettore $\mathbf{1}$ appartiene allo spazio delle righe: tutte le parole hanno peso pari e $d_{\min} \ge 4$ senza ridurre $|C \cap \Delta_m| = 2^{m-1}$.

**Certificato esatto ($q=2, m=4, r=4$):**
Codice $[8, 4, 4]_2$ con `16` parole, $d_{\min} = 4$ e $|C \cap \Delta_4| = 8 = 2^3$. (Il caso $d \ge 5$ resta `OPEN`.)

---

## 3. Problema 6.31: Generalizzazione a $k \ge 3$ copie (`PROVED` / `EXACT_CERTIFICATE`)

Per $k \ge d$ copie $\Delta_m^{(k)} = \{(u,\dots,u)\} \subset (\mathbb{F}_2^m)^k$, ogni $(u,\dots,u)\neq 0$ ha peso $k\operatorname{wt}(u) \ge k \ge d$. Scegliendo una matrice di controllo a $k$ blocchi di somma nulla ($\sum_{b=0}^{k-1} H_b = 0$) con colonne tutte distinte e non nulle, l'intera diagonale $\Delta_m^{(k)}$ appartiene a $C$ ($|C \cap \Delta_m^{(k)}| = 2^m$, $100\%$) mantenendo $d_{\min} \ge 3$.

**Certificato esatto ($k=3, q=2, m=3, r=5$):**
Codice $[9, 4, 3]_2$ con `16` parole, $d_{\min} = 3$ e $|C \cap \Delta_3^{(3)}| = 8 = 2^3$.
