# BRIDGE-02 — Simmetria Antipodale $J$, Anisotropia $(H(\varepsilon), \mathcal{F}_{\text{vec}})$ e Corrispondenza $Q_6$/Esagrammi

**Stato del ponte:** `CONJECTURAL_BRIDGE` (corrispondenza combinatoria esatta; simmetria antipodale $J$ esatta `PROVED` / `EXACT_CERTIFICATE`; assenza di localizzazione causale su K'un `000000`).  
**Collegamento:** estensione esplorativa di [BRIDGE-01](BRIDGE_01_square_freudenthal_chain_map.md) sulla componente vettoriale $M_{\text{vec}}(\varepsilon, \mu) \in \mathbb{Q}^{1128\times 1128}$ (Famiglia A) e $\mathbb{Q}^{1120\times 1120}$ (Famiglia B).

---

## 1. Corrispondenza combinatoria $Q_6 \leftrightarrow$ 64 Esagrammi (`EXACT_CERTIFICATE`)

Fissata la convenzione binaria $\text{yin}=0$, $\text{yang}=1$ dal basso verso l'alto:
$$q = (l_X, l_Y, l_Z \mid r_X, r_Y, r_Z) \in \mathbb{F}_2^3 \oplus \mathbb{F}_2^3 \cong Q_6, \qquad x = \sum_{k=0}^5 q_k 2^k \in \{0,\dots,63\}.$$
In questa codifica:
- Il canale sinistro $(l_X,l_Y,l_Z)$ corrisponde al trigramma inferiore e il canale destro $(r_X,r_Y,r_Z)$ al trigramma superiore.
- Il vertice origine $q = (000 \mid 000)$ corrisponde a K'un (`000000`) e il vertice antipodale $q = (111 \mid 111)$ a Ch'ien (`111111`).
- L'involuzione antipodale $J(q) = q + (1,1,1 \mid 1,1,1)$ scambia ogni esagramma con il suo complementare.

Questa è una biiezione combinatoria fra insiemi di cardinalità 64; di per sé non implica alcuna identità spettrale sugli operatori di PR #12.

---

## 2. Vincolo strutturale esatto: simmetria antipodale $J$ su $M_{\text{vec}}(\varepsilon,\mu)$ (`PROVED` / `EXACT_CERTIFICATE`)

Sulla triangolazione di Freudenthal di $Q_6$, l'involuzione antipodale $J(v) = (1-v_0, \dots, 1-v_5)$ mappa ogni simplesso $\sigma$ in un simplesso $J(\sigma)$ avente **lo stesso supporto** $I(J(\sigma)) = I(\sigma)$, invertendo l'ordine crescente dei vertici di ogni spigolo e di ogni triangolo con il medesimo segno globale.

Ne consegue che la permutazione indotta $J$ sulle coordinate locali di $\mathcal{F}_{\text{vec}}$ **commuta esattamente su $\mathbb{Q}$** con il fascio di rigidezza vettoriale:
$$J\, M_{\text{vec}}(\varepsilon, \mu)\, J^T = M_{\text{vec}}(\varepsilon, \mu), \qquad J^2 = I.$$

Di conseguenza, $M_{\text{vec}}(\varepsilon,\mu)$ si decompone esattamente su $\mathbb{Q}$ nei due sottospazi propri di $J$:
$$M_{\text{vec}}(\varepsilon,\mu) \cong M_{\text{vec}}^{(+)}(\varepsilon,\mu) \;\oplus\; M_{\text{vec}}^{(-)}(\varepsilon,\mu) \qquad (564 \oplus 564 \text{ per Famiglia A};\ 560 \oplus 560 \text{ per Famiglia B}),$$
con proiettori razionali $P_\pm = \frac{1}{2}(I \pm J)$.

---

## 3. Comportamento del modo critico sotto $(H(\varepsilon), \mathcal{F}_{\text{vec}})$ (`NUMERIC`)

La rottura di simmetria anisotropa nella coppia $(H(\varepsilon), \mathcal{F}_{\text{vec}})$ agisce tramite il fascio lineare in $\varepsilon$:
$$M_{\text{vec}}(\varepsilon, \mu) = M_{\text{vec}}(0, \mu) - \varepsilon\, P_X(\mu), \qquad P_X(\mu) = D_{1,\text{vec}}^T \Pi_X^{(2)} D_{1,\text{vec}} - \mu \Pi_X^{(1)},$$
dove $\Pi_X$ proietta sulla coordinata orientata $X$ (Est–Ovest).

Sull'endpoint `A_left` ($\varepsilon = 27579/40000$, $\mu = 7047/100000$) e `A_right`:
1. **Attraversamento spettrale (`NUMERIC`):** a $\varepsilon = 0$ ($\mu = \mu_{\text{left}}$) si hanno $n_- = 6$ autovalori negativi; in `A_left` $n_- = 7$ ($\lambda_7 \approx -1.033\times 10^{-5}$); in `A_right` $n_- = 6$ ($\lambda_7 \approx +9.8\times 10^{-7}$).
2. **Parità $J$-dispari (`NUMERIC`):** il settimo autovettore critico $v_7$ soddisfa $\langle v_7, J v_7\rangle = -1.000000$, appartenendo interamente al settore $J$-dispari $M_{\text{vec}}^{(-)}$.
3. **Assenza di localizzazione su K'un (`NUMERIC`):** l'energia $\|v_7\|^2$ è delocalizzata su tutti i settori $(L,R)$ di $Q_6$ (`9.0%` su $(0,0)$, `18.3%` su $(0,R\neq 0)$, `23.7%` su $(L\neq 0,0)$, `49.0%` su $(L\neq 0,R\neq 0)$) e su tutti i tipi di spigoli (`19.5%` assiali, `42.9%` diagonali di quadrato, `37.6%` diagonali di 3-cubo).

---

## 4. Stato epistemico riepilogativo

- `EXACT_CERTIFICATE`: biiezione combinatoria $Q_6 \leftrightarrow 64$ esagrammi; commutazione esatta $[J, M_{\text{vec}}(\varepsilon,\mu)] = 0$ su $\mathbb{Q}$ (`564 ⊕ 564`).
- `NUMERIC`: appartenenza del modo critico $\lambda_7$ al settore $J$-dispari $M_{\text{vec}}^{(-)}$ e sua delocalizzazione su $Q_6$.
- `CONJECTURAL_BRIDGE` / `OPEN`: eventuale interpretazione algebrica o di codice (es. sottospazi di trigrammi / codici di Hamming accorciati) del blocco $J$-dispari $M_{\text{vec}}^{(-)}$ sotto la perturbazione $P_X(\mu)$.
