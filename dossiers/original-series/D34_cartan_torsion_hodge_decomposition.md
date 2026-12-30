# D34 — Connessione $SE(3;\mathbb{Q})$ di Cartan con Torsione e Somma Hodge–Cartan su $Q_6$ con intersezione controllata

**Data:** 2026-12-30  
**Base:** PR #15 (`D33_exact_rational_hodge_cartan_torsion.md`)  
**Script riproducibile:** `scripts/audits/q6_d34_cartan_torsion_hodge.py`  
**Certificato JSON:** `certificates/Q6_D34_CARTAN_TORSION_HODGE.json`  
**Test unitari:** `tests/test_q6_d34_cartan_torsion_hodge.py`

---

## 1. Connessione Genuina $SE(3;\mathbb{Q})$ di Cartan (`PROVED` + `EXACT_CERTIFICATE`)

Superando il limite di D33, la connessione su ciascuno dei $384$ spigoli orientati di $Q_6$ è definita come coppia $g_e = (U_e, U_e \theta_e) \in SE(3;\mathbb{Q})$, dove $U_e \in SO(3;\mathbb{Q})$ (parametrizzazione di Cayley) e $\theta_e \in \mathbb{Q}^3$ è un ansatz di coframe tridimensionale ispirato a BBGN ($\tau = 1/2$).

Dall'olonomia ordinata di placchetta $(H_f, t_f) = g_{x,j}^{-1} g_{xj,i}^{-1} g_{xi,j} g_{x,i} \in SE(3;\mathbb{Q})$ emergono simultaneamente:
- **Curvatura di Cartan:** $\Omega_f = I_3 - H_f$;
- **Torsione di Cartan:** $T_f^{\text{Cartan}} = H_f^T t_f \in \mathbb{Q}^3$.

La torsione di Cartan $T_f^{\text{Cartan}}$ induce direttamente l'operatore di faccia $M_f = I_3 + [T_f^{\text{Cartan}}]_\times$ ($\det M_f = 1 + \|T_f^{\text{Cartan}}\|^2 \ge 1$) e l'operatore accoppiato $D_{A,T}^{(1)}$.

---

## 2. Decomposizione Hodge–Cartan a 3 Componenti su $C^1(Q_6; \mathbb{Q}^3) = \mathbb{Q}^{576}$

Per $\Delta_{1,A,T} = D_A D_A^T + (D_{A,T}^{(1)})^T D_{A,T}^{(1)}$, i ranghi sono calcolati con eliminazione sparsa esatta su $\mathbb{Q}$ mediante `fractions.Fraction`. Si pone
\[
E=\operatorname{im}(D_A),\qquad C=\operatorname{im}((D_{A,T}^{(1)})^T),\qquad
\mathcal H_{A,T}=\ker(D_A^T)\cap\ker(D_{A,T}^{(1)}).
\]
Allora $\mathbb Q^{576}=(E+C)\oplus\mathcal H_{A,T}$ ortogonalmente. Nel caso curvo, $E$ e $C$ si intersecano e non formano una somma diretta. Attenzione: nel regime curvo $D_{A,T}^{(1)}D_A\ne0$, quindi $\mathcal H_{A,T}$ è il nucleo armonico dell'operatore modificato, non un gruppo di coomologia $H^1$:

| Regime $SE(3;\mathbb{Q})$ | Placchette $\Omega_f \neq 0$ | Placchette $T_f \neq 0$ | $\dim\operatorname{im}(D_A)$ | $\dim\operatorname{im}((D_{A,T}^{(1)})^T)$ | $\dim(\text{esatto} + \text{coesatto})$ | $\dim(\text{esatto} \cap \text{coesatto})$ | $\dim \mathcal H_{A,T}$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| **0. Teleparallelo piatto** ($U_e = I_3$) | **0** | **96** | $189$ | $387$ | $576$ | **0** | **0** |
| **1. Cartan curvo + BBGN** ($U_e^{\text{Cayley}}$) | **224** | **240** | $192$ | $532$ | $576$ | **148** | **0** |

---

## 3. Portata Epistemica

- **`PROVED` + `EXACT_CERTIFICATE`:** nel modello teleparallelo piatto ($U_e=I_3$, $T_f \neq 0$ su $96$ quadrati), $\operatorname{im}(D_A)$ e $\operatorname{im}((D_{A,T}^{(1)})^T)$ restano **disgiunti** ($\dim\cap = 0$, $\dim\mathcal H_{A,T} = 0$, $189 + 387 = 576$).
- **`EXACT_CERTIFICATE` (eliminazione sparsa esatta su $\mathbb{Q}$):** nel modello curvo Cayley + coframe BBGN-inspired, la curvatura genera un mescolamento di dimensione `148` tra i sottospazi esatto e co-esatto; il nucleo armonico modificato $\mathcal H_{A,T}$ ha dimensione `0`.
- **Limite dichiarato:** i valori `148` e `532` riguardano la specifica famiglia razionale Cayley + coframe BBGN-inspired ($\tau=1/2$), non un teorema universale. La derivazione della coframe dall'operatore/tensore BBGN canonico $H_{\rm BGN}=e^{012}-e^{345}$ resta `OPEN`. Nel regime curvo $E\cap C$ ha dimensione `148`: pertanto $C^1=(E+C)\oplus\mathcal H_{A,T}$ è la decomposizione ortogonale completa, ma $E+C$ non è una somma diretta $E\oplus C$.


## 4. Audit del metodo di rango e limiti geometrici

La routine principale usa clearing dei denominatori per riga seguito dal rango intero FLINT `fmpz_mat.rank()` per tutti e tre i ranghi. La documentazione FLINT specifica che `fmpz_mat_rank` restituisce il rango su $\\mathbb Q$ e usa riduzione esatta; non è una stima floating o una sola concordanza modulare. Il run CI `52781022796` ha eseguito 12 test in 1.951 s e ha prodotto i ranghi dichiarati con `rank_method=exact_Q_FLINT_fmpz_mat_rank_after_row_denominator_clearing`. Il JSON versionato deve riportare questo metodo, non i precedenti metadati modulari. La certificazione si riferisce alla specifica matrice razionale costruita dallo script. La connessione è un campo di link discreti in $SE(3;\mathbb Q)$; la sua lettura come discretizzazione canonica della geometria BBGN richiede una derivazione della coframe, non fornita dal solo ansatz attuale.


## 5. Precisazione coomologica e riproducibilità

Nel caso teleparallelo piatto la composizione è nulla e la sequenza considerata è un complesso; nel caso curvo la curvatura rende $D_{A,T}^{(1)}D_A\ne0$. Perciò il numero armonico curvo $0$ non va chiamato $\dim H^1$: è soltanto $\dim\mathcal H_{A,T}$ per il Laplaciano modificato sopra definito. Il coframe resta un ansatz BBGN-inspired; la derivazione dal tensore canonico $H_{\rm BGN}$ è ancora OPEN.
