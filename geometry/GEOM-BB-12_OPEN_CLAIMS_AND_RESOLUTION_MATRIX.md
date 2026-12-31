# GEOM-BB-12 — Open Claims, Traceability & Completion Matrix

**Repository:** `fabianleonaressi95/BBGN-Research` (PR #52, `geom/mobiusons-polariton-fluids-lorentzian-tetrads`)  
**Completion key:**
- **A:** Risposta dimostrata e verificata (`PROVED` / `EXACT_CERTIFICATE`)
- **B:** Risposta esatta sotto ipotesi esplicite (`EXACT_IDENTITY` / `CONDITIONAL`)
- **C:** Risposta numerica con dati e precisione (`NUMERIC`)
- **D:** Risposta condizionale con ipotesi mancanti (`CONDITIONAL`)
- **E:** `OPEN`, con blocco preciso e richiesta di fonte o dato

---

## 1. Rizzo Track (R1–R9)

| ID | Richiesta | Documento | Script / Test | Issue | Esito | Stato epistemico |
|---|---|---|---|---|---|---|
| **R1** | Quadrato p. 3: due leggi di trasporto A/B e ranghi 2 vs 3 | `GEOM-BB-12_RIZZO_COMPLETE_TECHNICAL_RESPONSE.md` §R1 | `certificates/geom_bb_12_rizzo_transport_audit.py` | #54 | **B** | `EXACT_CERTIFICATE` |
| **R2** | Dati Q6 cap-0 e cap-7 $(U_e, E_e)$ (`1.308`, `2.326`, `24/74/2`) | `GEOM-BB-12_RIZZO_COMPLETE_TECHNICAL_RESPONSE.md` §R2 | `certificates/geom_bb_12_source_provenance.json` | #54 | **E** | `OPEN` (mancano $U_e\in SO^+(1,3), E_e, P$) |
| **R3** | Identità di Bianchi affine su 160 cubi vs limite continuo | `GEOM-BB-12_RIZZO_COMPLETE_TECHNICAL_RESPONSE.md` §R3 | `certificates/geom_bb_12_bridge_audit.py` (#10, telescopico) | #53 | **B** | `EXACT_CERTIFICATE` (telescopico) / `OPEN` (continuo) |
| **R4** | Ricostruzione metrica $H^T G_0 H = G_0$ ($U_e$ vs $E_e$, unicità) | `GEOM-BB-12_RIZZO_COMPLETE_TECHNICAL_RESPONSE.md` §R4 | `certificates/geom_bb_12_rizzo_transport_audit.py` (illustrativo) | #54 | **B** | `EXACT_CERTIFICATE` (es. illustr.) / `OPEN` (Q6 reale) |
| **R5** | Azione $S[e,\omega,F]$, variazioni e Nieh–Yan ($J=e_a\wedge T^a=0$) | `GEOM-BB-12_RIZZO_COMPLETE_TECHNICAL_RESPONSE.md` §R5 | `certificates/geom_bb_12_rizzo_transport_audit.py` (#R5) | #54 | **D** | `EXACT_IDENTITY` ($F=1$ su Ricci-piatto) / `OPEN` (non lin.) |
| **R6** | Stabilità e gradi di libertà (Minkowski, H2, de Sitter vs $\omega$ indip.) | `GEOM-BB-12_RIZZO_COMPLETE_TECHNICAL_RESPONSE.md` §R6 | — | #53 | **D/E** | `CONDITIONAL` (metrico) / `OPEN` (conn. indip.) |
| **R7** | Corone di Fibonacci: no-go radiale statico ($m_j^2(r)\ge 0 \implies u\equiv 0$) | `GEOM-BB-12_RIZZO_COMPLETE_TECHNICAL_RESPONSE.md` §R7 | `certificates/geom_bb_12_rizzo_transport_audit.py` | #53 | **B** | `PROVED` / `CONDITIONAL` |
| **R8** | Weber–super-aureo $D=-31$ (PDF p. 8: $f(i\sqrt{31})=\sqrt{2}\psi$) | `GEOM-BB-12_RIZZO_COMPLETE_TECHNICAL_RESPONSE.md` §R8 | `certificates/geom_bb_12_rizzo_transport_audit.py` | #53 | **B** | `EXACT_IDENTITY` + `NUMERIC` (50 cifre) |
| **R9** | Significato fisico di Q6 (vertici, archi, 6 bit, osservabile $s_i$) | `GEOM-BB-12_RIZZO_COMPLETE_TECHNICAL_RESPONSE.md` §R9 | `certificates/geom_bb_12_bridge_audit.py` (#5, #11) | #53/#54 | **D/E** | `CONDITIONAL` / `OPEN` |

---

## 2. Pellis Track (P1–P9)

| ID | Richiesta | Documento | Script / Test | Issue | Esito | Stato epistemico |
|---|---|---|---|---|---|---|
| **P1** | Gerarchia aurea $d_n = R_0\varphi^{-(n+2)}$ ed emergenza da $D^{IV}_5$ | `GEOM-BB-12_PELLIS_COMPLETE_TECHNICAL_RESPONSE.md` §P1 | `certificates/geom_bb_12_pellis_cartan_spectral_audit.py` | #56 | **B/E** | `EXACT_IDENTITY` (alg.) / `OPEN` (emergenza) |
| **P2** | $D^{IV}_5$ Bergman ($20I_{10}$), radici $\mathfrak{so}(5,2)$, $J(t_1,t_2)$ | `GEOM-BB-12_PELLIS_COMPLETE_TECHNICAL_RESPONSE.md` §P2 | `certificates/geom_bb_12_pellis_cartan_spectral_audit.py` | #56 | **A** | `PROVED` / `EXACT_IDENTITY` |
| **P3** | Operatore autoaggiunto $-\Delta_B$ su $L^2(D^{IV}_5, d\mu_B)$ | `GEOM-BB-12_PELLIS_COMPLETE_TECHNICAL_RESPONSE.md` §P3 | — | #56 | **D/E** | `CONDITIONAL` / `OPEN` |
| **P4** | Shell $P_n$ vs proiezioni spettrali ($[P_n, L]\neq 0$) | `GEOM-BB-12_PELLIS_COMPLETE_TECHNICAL_RESPONSE.md` §P4 | `certificates/geom_bb_12_pellis_cartan_spectral_audit.py` | #56 | **B/E** | `EXACT_CERTIFICATE` (non-comm.) / `OPEN` ($F_n$) |
| **P5** | Q6 intertwining scalare ($\tau_{\mathrm{sheet}}U=UP_A$, $\mathrm{AT}\,U=U$) | `GEOM-BB-12_PELLIS_COMPLETE_TECHNICAL_RESPONSE.md` §P5 | `certificates/geom_bb_12_su2_deck_covariance.py` | #55 | **A** | `EXACT_CERTIFICATE` |
| **P6** | Trasporto $SU(2)$: $R$ vs $R^{-1}$ e vincolo $[R^2, A_e]=0$ | `GEOM-BB-12_PELLIS_COMPLETE_TECHNICAL_RESPONSE.md` §P6 | `certificates/geom_bb_12_su2_deck_covariance.py` | #55 | **A/E** | `EXACT_CERTIFICATE` (legge) / `OPEN` (dati RGS) |
| **P7** | Separazione curvatura $\Omega^a{}_b$ e torsione $T^a$ | `GEOM-BB-12_PELLIS_COMPLETE_TECHNICAL_RESPONSE.md` §P7 | `certificates/geom_bb_12_bridge_audit.py` (#8, #10) | #53 | **B/E** | `EXACT_IDENTITY` / `OPEN` |
| **P8** | Limite discreto–continuo e convergenza di Mosco | `GEOM-BB-12_PELLIS_COMPLETE_TECHNICAL_RESPONSE.md` §P8 | — | #56 | **E** | `OPEN` |
| **P9** | $P_{\mathrm{core}}(\varphi) = \frac{264373-88447\sqrt{5}}{486}$, correzioni e $\alpha^{-1}$ | `GEOM-BB-12_PELLIS_COMPLETE_TECHNICAL_RESPONSE.md` §P9 | `certificates/geom_bb_12_pellis_cartan_spectral_audit.py` | #53 | **A/E** | `EXACT_IDENTITY` (alg.) / `OPEN` (fisica $\alpha^{-1}$) |

Per la matrice estesa **5 novembre – 27 dicembre (A–L)** (inclusi $S^3/2I$, PRISM $C_{64}\square C_6^3\square C_5$, audit A13 e `RGS_PSU_Numerical_Verification.py` `0.149635`), vedere `collaborations/pellis/GEOM-BB-12_PELLIS_COMPLETE_TECHNICAL_RESPONSE.md` §1A.

---

## 3. Avvertenze sui 13 gate di `geom_bb_12_bridge_audit.py`

- **Gate #10 (Bianchi su 160 cubi):** verifica una chiusura telescopica per costruzione ($B_i=P_{i+1}^{-1}P_i$); non dimostra la dinamica di Rizzo né i dati cap-0/cap-7.
- **Gate #5 (PMNS 384D):** il recupero PMNS nel limite disaccoppiato non dimostra un accoppiamento fisico.
- **Gate #8 (Nieh–Yan $J=0$):** verifica l'identità per torsione puramente di traccia, non l'intera identità di Nieh–Yan con torsione assiale.
- **Gate #13 (Shell su 6-ciclo):** esempio discreto che non sostituisce il calcolo continuo su $D^{IV}_5$.
- **Gate #12 ($\mathfrak{so}(5,2)$):** risultato esatto e dimostrato da conservare.
