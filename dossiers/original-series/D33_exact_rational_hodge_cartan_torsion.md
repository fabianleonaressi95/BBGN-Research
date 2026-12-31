# D33 — Certificazione Razionale Esatta su $\mathbb{Q}$: Connessione Cartan $SO(3;\mathbb{Q})$, Torsione BBGN e Decomposizione Hodge–Cartan Modificata

**Data:** 2026-12-30  
**Base:** PR #14 (`D32_singer_hodge_cartan_extension.md`)  
**Script riproducibile (`fractions.Fraction`, zero floating-point):** `scripts/audits/q6_d33_exact_rational_hodge_cartan.py`  
**Certificato JSON:** `certificates/Q6_D33_EXACT_RATIONAL_HODGE_CARTAN.json`  
**Test unitari:** `tests/test_q6_d33_exact_rational_hodge_cartan.py`

---

## 1. Connessione Cartan Razionale Esatta $SO(3;\mathbb{Q})$ (`EXACT_CERTIFICATE`)

Sostituiamo i collegamenti floating-point di `build_se3_links()` con la parametrizzazione di Cayley esatta su $\mathbb{Q}$:
$$U(u) = I_3 + \frac{2}{1 + \|u\|^2}\bigl([u]_\times + [u]_\times^2\bigr) \in SO(3;\mathbb{Q}),$$
con vettori razionali dipendenti dal settore ($L$: $u=(1/4, b_{\text{opp}}/5, 0)$; $R$: $u=(0, 1/5, b_{\text{opp}}/4)$). Su tutti i $384$ spigoli orientati di $Q_6$ è certificato esattamente su $\mathbb{Q}$: $U^T U = I_3$, $\det U = 1$.

---

## 2. Integrazione della Torsione BBGN nel Trasporto Geometrico (`PROVED` + `EXACT_CERTIFICATE`)

A partire dalla torsione affine–teleparallela esatta $T_{x;ij} \in \mathbb{Z}^6$ (`q6_affine_teleparallel_torsion.py`, attiva su $96$ quadrati puri: $48$ sinistra + $48$ destra, $0$ misti), definiamo la proiezione $v_f = T_L - T_R \in \mathbb{Q}^3$ e l'operatore di faccia invertibile su $\mathbb{Q}$:
$$M_f(\tau) = I_3 + \tau [v_f]_\times \in M_3(\mathbb{Q}), \qquad \det M_f(\tau) = 1 + \tau^2 \|v_f\|^2 \ge 1 > 0 \quad (\forall \tau \in \mathbb{Q}).$$
L'operatore sulle facce accoppiato alla torsione BBGN è $D_{A,\tau}^{(1)} := M_\tau D_A^{(1)}$ (verificato per $\tau = 1/2$).

---

## 3. Decomposizione di Hodge–Cartan Modificata e Identità Esatte su $\mathbb{Q}$ (`PROVED` + `EXACT_CERTIFICATE`)

Sia $R_A := D_A^{(1)} D_A$ il difetto di curvatura covariante. Per qualsiasi $\Psi \in C^0(Q_6; \mathbb{Q}^3)$ e $F = D_A \Psi = F_L + F_R$:

1. **Legge modificata dei rotori L/R (identica su $\mathbb{Q}$):**
   $$D_{A,\tau}^{(1)} F_L + D_{A,\tau}^{(1)} F_R = M_\tau R_A \Psi, \qquad (R_A \Psi)_{x;i,j} = \bigl(U_{x,i}^T U_{x+i,j}^T - U_{x,j}^T U_{x+j,i}^T\bigr)\Psi_{x+e_i+e_j}.$$
2. **Conservazione esatta del rango su $\mathbb{Q}$:** poiché $\det M_f(\tau) \ge 1$,
   $$\operatorname{rank}_{\mathbb{Q}}(D_{A,\tau}^{(1)} D_A) = \operatorname{rank}_{\mathbb{Q}}(R_A) = \mathbf{150}.$$
3. **Decomposizione di Hodge modificata ($\Delta_{1,A,\tau} = D_A D_A^T + (D_{A,\tau}^{(1)})^T D_{A,\tau}^{(1)}$):** i sottospazi esatto $\operatorname{im}(D_A)$ e coesatto $\operatorname{im}((D_{A,\tau}^{(1)})^T)$ non sono ortogonali, ma il loro accoppiamento è determinato esattamente dal termine di curvatura–torsione $M_\tau R_A$:
   $$\langle D_A \Psi,\ (D_{A,\tau}^{(1)})^T \eta \rangle = \langle M_\tau R_A \Psi,\ \eta \rangle.$$
4. **Valori certificati su $\mathbb{Q}$ (sezione T171 $\Psi = \dot p \otimes e_1$, $\tau = 1/2$):**
   - Quadrati con curvatura non nulla: `224`; quadrati con torsione BBGN non nulla: `96`.
   - $\|D_A^{(1)}(F_L + F_R)\|^2 = \frac{43532234263787}{27818259185703168} > 0$.
   - $\|D_{A,\tau}^{(1)}(F_L + F_R)\|^2 = \frac{9973933835495925677}{5754373822117814519808} > 0$.
