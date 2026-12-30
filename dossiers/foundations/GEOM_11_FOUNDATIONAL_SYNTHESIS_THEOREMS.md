# GEOM-11 — Sintesi Fondazionale e Teoremi sull'Inerzia `[7, 6, 6, 7]` e sull'Isolamento $J$-Dispari

**Stato:** `CLOSED` (`PROVED` + `EXACT_CERTIFICATE`).  
**Dipendenze:** `BRIDGE-01`, `BRIDGE-02`, `BRIDGE-04`, `T105-REFORM`, `GEOM-01`–`GEOM-10`.

---

## Teorema 1 — Decomposizione Ortogonale Esatta di $M(\varepsilon,\mu)$ (`PROVED` + `EXACT_CERTIFICATE`)

Per entrambe le famiglie $A$ ($1720\times 1720$) e $B$ ($1712\times 1712$) di PR #12, poiché:
1. Le inclusioni locali $X$ e la metrica anisotropa $H(\varepsilon) = \operatorname{diag}(1+\varepsilon, 1-\varepsilon, 1, 1)$ separano $e_0$ da $\{0\}\times\mathbb{Q}^3$;
2. L'involuzione antipodale $J(v) = \mathbf{1} - v$ conserva il supporto $I(\sigma)$ e inverte simultaneamente l'ordine di spigoli e triangoli, commutando esattamente con $M_{\text{vec}}(\varepsilon, \mu)$;

vale su $\mathbb{Q}$ la decomposizione ortogonale esatta in tre blocchi:
$$M(\varepsilon, \mu) \;\cong\; M_{\text{scalar}}(\varepsilon,\mu) \;\oplus\; M_{\text{vec}}^{(+)}(\varepsilon,\mu) \;\oplus\; M_{\text{vec}}^{(-)}(\varepsilon,\mu)$$
con dimensioni `592 ⊕ 564 ⊕ 564` (Famiglia A) e `592 ⊕ 560 ⊕ 560` (Famiglia B).

---

## Teorema 2 — Teorema di Struttura dell'Inerzia `[7, 6, 6, 7]` (`EXACT_CERTIFICATE`)

Su tutti e quattro gli endpoint certificati:

| Endpoint | Dim | $n_-(M_{\text{scalar}})$ | $n_-(M_{\text{vec}}^{(+)})$ ($J$-pari) | $n_-(M_{\text{vec}}^{(-)})$ ($J$-dispari) | Totale $n_-(M)$ |
|---|---:|---:|---:|---:|---:|
| `A_left` | `1720` | `0` | `6` | **`1`** | **`7`** |
| `A_right` | `1720` | `0` | `6` | **`0`** | **`6`** |
| `B_left` | `1712` | `0` | `6` | **`0`** | **`6`** |
| `B_right` | `1712` | `0` | `6` | **`1`** | **`7`** |

Pertanto:
1. La componente scalare ($592$) è definita positiva su tutti e quattro gli endpoint.
2. Il blocco $J$-pari ($M_{\text{vec}}^{(+)}$) porta uno sfondo costante di esattamente `6` autovalori negativi su tutti e quattro gli endpoint.
3. L'intera transizione `[7, 6, 6, 7]` è governata **esclusivamente** dal singolo modo critico nel settore $J$-dispari $M_{\text{vec}}^{(-)}$, che contribuisce `[1, 0, 0, 1]`.

---

## Teorema 3 — Isolamento del Settore $J$-Dispari sotto Accoppiamento $\kappa \neq 0$ (`PROVED` + `EXACT_CERTIFICATE`)

1. Sul sistema accoppiato a due canali $\mathcal{L}(\kappa)$ di `T105-REFORM` (`GEOM-08`, `GEOM-09`), il settore $J$-dispari rimane isolato esattamente per ogni $\kappa$ quando $A_-, A_+, K$ sono $J$-invarianti (realizzato esplicitamente in $S^1(\mathbb{Q})$ con $t_{x,i} = \frac{1}{3}(-1)^{x_{i+3}}$ su $i<3$, che conserva curvatura mista non nulla su 48 placchette).
2. Sul sistema accoppiato $\mathcal{A}_-(\kappa)$ di `BRIDGE-04` (`GEOM-10`):
   - **A $\kappa = 1/100$ (`EXACT_CERTIFICATE`):** l'operatore accoppiato $\mathcal{A}_-(1/100)$ ha inerzia esatta `(1127, 1, 0)`.
   - **Per $|\kappa| < 0.0263$ (`PROVED` per il resto dello spettro, `OPEN` per il conteggio parametrico uniforme della coppia):** dal gap certificato $\lambda_2(A_-) > 0.0263$ e dalla disuguaglianza di Weyl segue rigorosamente che **tutti gli autovalori al di sopra della coppia critica $(\lambda_1(\kappa), \lambda_2(\kappa))$ restano strettamente positivi**; il conteggio esatto dei negativi all'interno della coppia critica sull'intera finestra $|\kappa| < 0.0263$ richiede un argomento parametrico ulteriore (es. complemento di Schur o congruenza parametrica).
