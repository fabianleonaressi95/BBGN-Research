# Q6_ANTIPODAL_MAJORANA_INTERTWINER

**Certificates:** `certificates/MAJORANA_Q6_EXACT_AUDIT.py`, `certificates/MAJORANA_PSU_Q6_INTERTWINER_AUDIT.py` (`EXACT_CERTIFICATE`)

1. **Exact Intertwiner Construction:**
   Partition $V(Q_6)$ into the $32$ antipodal pairs $(v_a, 63-v_a)$ with $v_a < 32$. On $\mathbb{C}^{64}\otimes\mathbb{C}^2_{\mathrm{chiral}} \to \mathbb{C}^{32}\otimes\mathbb{C}^4_{\mathrm{Maj}}$, define $T$:
   $$T|v_a, R\rangle = |a, A^1\rangle,\quad T|63-v_a, R\rangle = |a, A^2\rangle,\quad T|v_a, L\rangle = |a, A^3\rangle,\quad T|63-v_a, L\rangle = |a, A^4\rangle.$$
2. **Certified Properties:**
   - $T^T T = I_{128}$ (exact unitary isomorphism);
   - $T(J_{Q_6}\otimes I_2) = (I_{32}\otimes P_{\mathrm{Maj}}) T$;
   - $L_{\mathrm{Maj}} = T(L_{Q_6}\otimes I_2)T^T$ commutes with $I_{32}\otimes P_{\mathrm{Maj}}$;
   - **Symmetry group:** Equivariant under **$S_6 \times C_2$** (order $1440$); **not** $B_6$-equivariant if paired with a fixed Freudenthal diagonal triangulation.
   - **Obstruction:** $P_{\mathrm{Maj}}^2 = +I_4 \neq -I_4$, proving $P_{\mathrm{Maj}}$ cannot be equated to an $SU(2)$ order-4 spinorial lift.
