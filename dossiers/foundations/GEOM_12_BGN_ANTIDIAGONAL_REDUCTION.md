# GEOM-12 — Riduzione Anti-Diagonale BGN $\iota_-(v) = (v, -v)$ e Coframe 3D di PR #16

**Stato:** `EXACT_CERTIFICATE` + `PROVED` (pullback di $H_\tau = e_{012} - e_{345}$ e riduzione esatta sui 192 spigoli); `OPEN` (estensione dell'intertwining all'intero operatore $H_{\text{BGN}}$ oltre il coframe 3D).  
**Script & Certificato:** `scripts/audits/q6_geom12_13_14_audit.py` $\to$ `certificates/Q6_GEOM12_13_14_AUDIT.json`.

---

## 1. Pullback della forma di torsione BGN (`PROVED` + `EXACT_CERTIFICATE`)

Su $\mathbb{R}^6 = \mathbb{R}_L^3 \oplus \mathbb{R}_R^3$, la forma di torsione $H_\tau = e_{012} - e_{345}$ sotto l'immersione anti-diagonale $\iota_-(v) = (v, -v)$ soddisfa:
$$\iota_-^* H_\tau = 2\, dx^0 \wedge dx^1 \wedge dx^2,$$
mentre sotto l'immersione diagonale $\iota_+(v) = (v, v)$ si annulla ($\iota_+^* H_\tau = 0$).

## 2. Proiezione anti-diagonale sul coframe 6D $\to$ 3D (`EXACT_CERTIFICATE`)

Applicando la proiezione anti-diagonale $\iota_-^T(v_L, v_R) = v_L - v_R$ al coframe 6D di D33 (`coframe_6d_bbgn(x, i, tau=1/2)`):
- Su tutti i **`96` spigoli $L$** ($i \in \{0,1,2\}$): $\iota_-^T(b_{6D}) = \theta_{3D}^{\text{D34}}(x, i)$ **identicamente**.
- Su tutti i **`96` spigoli $R$** ($i \in \{3,4,5\}$): $\iota_-^T(b_{6D}) = -\theta_{3D}^{\text{D34}}(x, i)$ (segno di orientamento canonico $(-1)^a$).

Pertanto il coframe 3D `bbgn_inspired_3d_edge_coframe` di PR #16 D34 è la proiezione anti-diagonale esatta del coframe 6D su tutti i `192/192` spigoli di $Q_6$ (a meno del segno di canale $(-1)^a$). Resta `OPEN` l'intertwining completo dell'operatore $H_{\text{BGN}}$ con il suo complemento ortogonale.
