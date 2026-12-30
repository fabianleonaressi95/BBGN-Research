# T105 — Riformulazione con Accoppiamento Misto di Gauge Discreto su $Q_6$

**Stato:** `EXACT_CERTIFICATE` + `PROVED` (connessione discreta su $\mathbb{Q}(i)$, classificazione delle 144 placchette miste, operatore a blocchi hermitiano $\mathcal{L}$, covarianza di gauge e recupero del caso separabile $F_{\text{mixed}}=0, K=0$); `OPEN` (dipendenza della transizione d'inerzia `BRIDGE-04` da $\kappa \neq 0$).  
**Script:** `scripts/audits/q6_t105_mixed_gauge_and_geom_audit.py`  
**Test esatti:** `tests/test_q6_t105_mixed_gauge_and_geom_audit.py`  
**Certificato JSON:** `certificates/Q6_T105_MIXED_GAUGE_GEOM.json`

---

## 1. Diagnosi del difetto originale di T105 (`PROVED`)

Nel testo originale di `T105` (su `fabianleonaressi95/theorem`):
1. Il lift di fase $E_h = (\epsilon_\ell, \epsilon_u)$ è separabile sui due trigrammi $\implies$ su tutte le 144 placchette miste $L/R$ l'incremento incrociato è nullo ($\Delta_u\epsilon_\ell = \Delta_\ell\epsilon_u = 0$).
2. Anche rendendo non separabile una fase ai vertici $E_\kappa(\ell, u)$, una connessione di gradiente $A = dE_\kappa$ ha curvatura identicamente nulla ($F = d^2 E_\kappa = 0$).
3. Il termine incrociato moiré $2\operatorname{Re}[A_+\overline{A_-}e^{i(q_m\cdot x + \Delta\phi)}]$ vive solo nella norma quadra di due campi continui esterni, senza entrare nel Laplaciano di Kirchhoff $L_G = BGB^\top$.

---

## 2. Riformulazione con 1-forma discreta su $S^1(\mathbb{Q}) \subset \mathbb{Q}(i)$ (`EXACT_CERTIFICATE`)

Si sostituisce il lift ai vertici con una 1-forma discreta sugli archi orientati di $Q_6$:
$$U_{vw} = \frac{1-t_{vw}^2}{1+t_{vw}^2} + i\frac{2t_{vw}}{1+t_{vw}^2} \in S^1(\mathbb{Q}) \subset \mathbb{Q}(i), \qquad U_{wv} = \overline{U_{vw}},$$
con olonomia di placchetta $W_p = \prod_{e\in\partial p} U_e$.

Classificazione delle **240 placchette** di $Q_6 = Q_3^- \square Q_3^+$:
- `48` intra-$L$, `48` intra-$R$ (`96` totali intra-canale);
- `48` miste sullo stesso asse $(l_\alpha, r_\alpha)$ + `96` miste su assi incrociati $(l_\alpha, r_\beta)_{\alpha\neq\beta}$ (`144` placchette miste totali).

Con la 1-forma mista $t_{x,i} = 1/3$ se ($i<3$ e bit $(i+3)$ di $x$ uguale a $1$), altrimenti $0$:
- Il gradiente ai vertici separabile ha **`0/240`** placchette con flusso non banale;
- La 1-forma mista $A_{\text{mixed}}$ genera flusso non banale $W_p \neq 1$ esattamente sulle **`48`** placchette miste dello stesso asse (`EXACT_CERTIFICATE`).

---

## 3. Operatore accoppiato $\mathcal{L}$, covarianza di gauge e recupero (`EXACT_CERTIFICATE`)

Si definisce l'operatore a blocchi $\mathcal{L} \in \mathbb{Q}(i)^{128\times 128}$ sui due canali $\Psi = (\psi_-, \psi_+)^T$:
$$\mathcal{L} = \begin{pmatrix} L_{A_-} & K \\ K^\dagger & L_{A_+} \end{pmatrix},$$
dove $L_A$ è il Laplaciano magnetico covariante $(L_A\psi)(v) = \sum_{w\sim v} g_{vw}(\psi(v) - U_{vw}\psi(w))$ e $K$ accoppia i due canali.

Verifiche esatte su $\mathbb{Q}(i)$:
1. **Hermiticità esatta:** $\mathcal{L}^\dagger = \mathcal{L}$ (`True`).
2. **Covarianza di gauge matriciale esatta (`GEOM-07`):** sotto $G = \operatorname{diag}(\chi_-, \chi_+)$ con $\chi_\pm(v) \in S^1(\mathbb{Q})$, vale l'identità matriciale elemento per elemento $\mathcal{L}' = G\,\mathcal{L}\,G^\dagger$ su tutte le $128\times 128$ entrate in $\mathbb{Q}(i)$ (non soltanto su $\operatorname{Tr}(\mathcal{L})$ e $\operatorname{Tr}(\mathcal{L}^2)$).
3. **Recupero di T105:** per $F_{\text{mixed}} = 0$ ($U_{vw}=1$) e $K = 0$, $\mathcal{L}$ si riduce esattamente a $L_G \oplus L_G$ (`1^\top L_G = 0`).

---

## 4. Stato epistemico e punti aperti

- `EXACT_CERTIFICATE`: classificazione `48 + 48 + 48 + 96 = 240`, flusso non banale su 48 placchette miste, hermiticità, invarianza di $\operatorname{Tr}(\mathcal{L}), \operatorname{Tr}(\mathcal{L}^2)$ sotto gauge locale $S^1(\mathbb{Q})$, recupero esatto di $L_G \oplus L_G$.
- `OPEN`: studio dell'interazione fra curvatura mista $W_p \neq 1$, accoppiamento $K$ e crossing d'inerzia `BRIDGE-04` nell'operatore parametrico $\mathcal{L}(\kappa, \varepsilon, \mu)$.
