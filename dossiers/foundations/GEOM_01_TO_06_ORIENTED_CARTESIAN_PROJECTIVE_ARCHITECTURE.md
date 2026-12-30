# GEOM-01 — GEOM-06: Architettura Unificata dalla Geometria Proiettiva Orientata Cartesiana all'Inerzia su $Q_6$

**Collegamento:** unifica in una sola catena verificabile [T105](T105_REFORMULATION_DISCRETE_MIXED_GAUGE_COUPLING.md), [BRIDGE-01](BRIDGE_01_square_freudenthal_chain_map.md), [BRIDGE-02](BRIDGE_02_I_CHING_Q6_ANISOTROPY.md) e [BRIDGE-04](BRIDGE_04_J_ODD_CRITICAL_MODE_ANISOTROPIC_CROSSING.md).  
**Script & Certificato:** `scripts/audits/q6_t105_mixed_gauge_and_geom_audit.py` $\to$ `certificates/Q6_T105_MIXED_GAUGE_GEOM.json`.

---

## GEOM-01 — Geometria proiettiva orientata cartesiana (`CONDITIONAL` / `OPEN`)

Tre assi cartesiani orientati $X=(E,W)$, $Y=(N,S)$, $Z=(Z_{\text{en}}, Z_{\text{ad}})$ con punti all'infinito orientati distinti $X_\infty^+ \neq X_\infty^-$, $Y_\infty^+ \neq Y_\infty^-$, $Z_\infty^+ \neq Z_\infty^-$.
- **Stato:** `CONDITIONAL` come specifica assiomatica di base; l'immersione fisica calibrata $X: V(Q_6) \to \mathbb{R}^3$ e l'identificazione continua dei punti all'infinito restano `OPEN`.

## GEOM-02 — Corrispondenza esatta 6 bit / 3 assi / 2 canali (`EXACT_CERTIFICATE`)

Sul modello a 6 bit $q = (l_X, l_Y, l_Z \mid r_X, r_Y, r_Z) \in \mathbb{F}_2^3 \oplus \mathbb{F}_2^3$, la permutazione canonica $(0,1,2,3,4,5) \mapsto (0,3,1,4,2,5)$ realizza l'isomorfismo esatto:
$$\mathbb{F}_2^3 \oplus \mathbb{F}_2^3 \;\cong\; \mathbb{F}_2^2(X) \oplus \mathbb{F}_2^2(Y) \oplus \mathbb{F}_2^2(Z).$$
Conseguenze certificate su $Q_6$:
- I `192` spigoli cubicali si ripartiscono esattamente in `64_X + 64_Y + 64_Z` (`32_L + 32_R` per asse).
- I `240` quadrati si ripartiscono in `48` intra-$L$, `48` intra-$R$, `48` misti sullo stesso asse e `96` misti su assi incrociati (`144` misti totali).

## GEOM-03 — Connessione e curvatura discreta su $Q_6$ (`EXACT_CERTIFICATE`)

La connessione $A = A_X + A_Y + A_Z + A_{\text{mixed}}$ è definita sugli archi orientati (in $S^1(\mathbb{Q})$ per il modello $U(1)$ di T105, e in $SE(3;\mathbb{Q})$ per il modello D34 di PR #16). La curvatura su ogni placchetta $p$ è l'olonomia $W_p = \prod_{e\in\partial p} U_e \neq 1$, distinta dal semplice gradiente ai vertici ($d^2 = 0$).

## GEOM-04 — Gershgorin a blocchi $X, Y, Z$ (`NUMERIC` sul cubicale; limitazione `PROVED` su Freudenthal)

- **Sul complesso cubicale $Q_6$ (`NUMERIC`):** organizzando $C^1_{\text{cub}}(Q_6)$ nei tre blocchi assiali $X, Y, Z$ ($64 + 64 + 64$ spigoli), il teorema di Gershgorin a blocchi fornisce il contenimento spettrale esatto $\operatorname{Spec}(\Delta_1) \subseteq \bigcup_{\alpha\in\{X,Y,Z\}} [\lambda_{\min}(H_\alpha) - R_\alpha, \lambda_{\max}(H_\alpha) + R_\alpha]$, verificato su tutti i 192 autovalori (`all_eigenvalues_contained = True`).
- **Sul complesso di Freudenthal (`1128×1128`, PR #12):** gli spigoli diagonali ($|I|=2,3$) hanno supporto misto e il Gershgorin grezzo senza congruenza fallisce su `1128/1128` righe; la localizzazione spettrale rigorosa richiede la congruenza unitaria diadica (`BRIDGE-01` / `BRIDGE-04`).

## GEOM-05 — Collegamento con inerzia e `BRIDGE-04` (`EXACT_CERTIFICATE` + `PROVED`)

La perturbazione anisotropa $-\varepsilon P_X(\mu)$ lungo l'asse $X$ rompe la simmetria nel blocco $J$-dispari $A_-$ ($564\times 564$), producendo la transizione certificata `A_left` `(563, 1, 0)` $\to$ `A_right` `(564, 0, 0)` con isolamento dimostrato $\lambda_2 > 0.0263 > 0$ (`BRIDGE-04`). L'estensione alla superficie parametrica $(\varepsilon_X, \varepsilon_Y, \varepsilon_Z, \mu)$ resta `OPEN`.

## GEOM-06 — Riformulazione completa di T105 (`EXACT_CERTIFICATE`)

Documentata e certificata in [T105_REFORMULATION_DISCRETE_MIXED_GAUGE_COUPLING.md](T105_REFORMULATION_DISCRETE_MIXED_GAUGE_COUPLING.md).

## GEOM-07 — Covarianza matriciale esatta $\mathcal{L}' = G\mathcal{L}G^\dagger$ (`EXACT_CERTIFICATE`)

Verificata elemento per elemento su tutte le $128\times 128$ entrate di $\mathcal{L}$ in $\mathbb{Q}(i)$ per trasformazioni locali $G = \operatorname{diag}(\chi_-, \chi_+)$ in $S^1(\mathbb{Q})$ (`exact_matrix_gauge_covariance_L_prime_eq_G_L_G_dagger = True`).

## GEOM-08 — Connessione mista $J$-invariante su `T105` (`EXACT_CERTIFICATE`)

Scegliendo la 1-forma orientata $t_{x,i} = \frac{1}{3}(-1)^{x_{i+3}}$ sugli archi $i < 3$ ($t_{x,i}=0$ su $i \ge 3$), il Laplaciano magnetico $L_{A_-}^{\text{inv}}$ soddisfa **esattamente** $[J, L_{A_-}^{\text{inv}}] = 0$ su $\mathbb{Q}(i)$ mantenendo flusso misto non banale ($W_p \neq 1$) su tutte le `48` placchette miste dello stesso asse.

## GEOM-09 — Isolamento del settore $J$-dispari sotto accoppiamento $\kappa \neq 0$ (`EXACT_CERTIFICATE`)

Sul sistema accoppiato a due canali $\mathcal{L}(\kappa) \in \mathbb{Q}(i)^{128\times 128}$ con involuzione $\mathcal{J} = J \oplus J$:
- Se $A_-, A_+$ e $K$ sono $J$-invarianti (ad es. $A_-^{\text{inv}}$ di `GEOM-08`, $A_+ = 0$ e $K = \kappa I_{64}$), allora $[\mathcal{J}, \mathcal{L}(\kappa)] = 0$ **identicamente su $\mathbb{Q}(i)$ per ogni $\kappa$** (`geom09_coupled_128_J_invariant_with_J_sym_K = True`), mantenendo il settore $J$-dispari ($64\times 64$) esattamente isolato anche con $\kappa \neq 0$.
- Se invece $K$ rompe la parità antipodale (ad es. $K_x = \kappa(-1)^{x_0}$), la commutazione fallisce su tutti i `64` siti e i due settori di parità si mescolano.

## GEOM-10 — Certificazione esatta su $\mathbb{Z}/\mathbb{Q}$ di $\mathcal{A}_-(\kappa = 1/100)$ (`EXACT_CERTIFICATE`)

L'operatore accoppiato nel settore $J$-dispari $\mathcal{A}_-(1/100) = \begin{pmatrix} A_-^{\text{left}} & \frac{1}{100}I_{564} \\ \frac{1}{100}I_{564} & A_-^{\text{right}} \end{pmatrix} \in \mathbb{Q}^{1128\times 1128}$ è certificato con inerzia esatta **`(1127, 1, 0)`** (`0` righe fallite nel controllo globale di Weyl $\|E\|_\infty$ su $\mathbb{Z}$). Resta `OPEN` la sola sintesi finale `GEOM-11`.
