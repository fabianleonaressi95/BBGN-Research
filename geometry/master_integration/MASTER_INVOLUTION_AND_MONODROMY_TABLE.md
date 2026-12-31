# MASTER_INVOLUTION_AND_MONODROMY_TABLE

| Struttura | Spazio | Involuzione / Mappa | Quadrato | Settori scambiati | Simmetria | Stato & Relazione |
|---|---|---|---|---|---|---|
| **$Q_6$ complementare** | $Q_6=(\mathbb{Z}_2)^6$ (64) | $c(x)=x\oplus 63$, $J_k$ | $c^2=I$, $J_k^2=I$ | 32 coppie $\{v, 63-v\}$ | $B_6$ (cubo) / $S_6\times C_2$ (Freud.) | `EXACT_CERTIFICATE` — base discreta |
| **Majorana $s\mapsto -s$** | $\mathbb{RP}^2 = S^2/(s\sim -s)$ | $s \mapsto -s$ ($\mathbf{k}_1\leftrightarrow \mathbf{k}_2$) | $I$ | Direzioni opposte $\mathbf{k}$ | $O(3)$ | `PROVED` — **incompatibile** come mappa con $\ell\mapsto-\ell$ (spazio $\mathbf{k}$ vs spaziotempo) |
| **Permutazione Majorana** | $\mathbb{C}^4_{\mathrm{Maj}}$ | $P_{\mathrm{Maj}} = P_R \oplus P_L$ | $P_{\mathrm{Maj}}^2 = +I_4$ | $A^1\leftrightarrow A^2$, $A^3\leftrightarrow A^4$ | $S_6\times C_2$ (via $T$) | `EXACT_CERTIFICATE` — **coniugata** a $J_{Q_6}\otimes I_2$ tramite $T$ |
| **Scambio PSU–Anti-Twin** | $\mathcal{H}_0\otimes\mathbb{C}^2_{\mathrm{sheet}}$ | $J_{\rm AT} = I\otimes\tau_1$ | $J_{\rm AT}^2 = +I$ | $\ell<0 \leftrightarrow \ell>0$ | $\mathbb{Z}_2$ | `EXACT_IDENTITY` — **compatibile su sottospazio** $\mathcal{H}_{\rm lock}$ con $\mathscr{P}_{\rm AT}$ |
| **Monodromia Möbius** | $\mathcal{M}_{\mathrm{PSU}}$ | $\mathcal{A}(\ell,s)=(-\ell,-s)$ | $\mathcal{A}^2 = I$ | Fogli $s=\pm 1$ + $\ell\mapsto -\ell$ | $\mathbb{Z}_2$ ($\det=-1$) | `EXACT_IDENTITY` — **analogia strutturale** con $T\mathbb{RP}^2|_{\mathbb{RP}^1}$ |
| **Inversione Kerr ($a\mapsto -a$)** | Kerr BL | $a \mapsto -a$ (solo $a$) | $I$ | $\Omega_H \mapsto -\Omega_H$ | Cambia $J$ fisico | `EXACT_IDENTITY` — **non** è isometria senza $\phi\mapsto-\phi$ |
| **Kerr congiunta** | Kerr BL | $(a,\phi)\mapsto(-a,-\phi)$ | $I$ | Stessa metrica $g_{\mathrm{BL}}$ | Isometria esatta | `EXACT_IDENTITY` — **compatibile** con scambio $\ell\mapsto-\ell$ |
| **Lift spinoriale $SU(2)$** | $\mathbb{C}^2_{\mathrm{spin}}$ | $U(2\pi)=-I$, $\widetilde{R}=i\sigma_3$ | $\widetilde{R}^2 = -I_2$ | Spinore $\psi \mapsto -\psi$ | $SU(2)$ / $\mathrm{Spin}(1,3)$ | `EXACT_IDENTITY` — **incompatibilità dimostrata** con $P_{\mathrm{Maj}}^2=+I$ (ordine 4 vs 2) |
| **Settori gauge–fluido** | $(v_+, v_-)$, $(a_+, a_-)$ | $v_+ \leftrightarrow v_-$, $a_+\leftrightarrow a_-$ | $I$ | $A_0\mapsto A_0$, $S_{\rm rel}\mapsto -S_{\rm rel}$ | $\mathbb{Z}_2$ (su $\mathcal{H}_{\rm lock}$) | `EXACT_IDENTITY` — **coniugata** a $J_{\rm AT}$ |
