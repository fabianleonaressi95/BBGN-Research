# GEOM-13 — Bianchi Discreta Non-Abeliana e Test Yang–Mills nel Regime Curvo di PR #16

**Stato:** `EXACT_CERTIFICATE` (identità di Bianchi non-abeliana su tutti i `160` 3-cubi; violazione esatta del vuoto Yang–Mills); `OPEN` (costruzione di un detour complex BGG generale senza ipotesi Yang–Mills).  
**Script & Certificato:** `scripts/audits/q6_geom12_13_14_audit.py` $\to$ `certificates/Q6_GEOM12_13_14_AUDIT.json`.

---

## 1. Identità discreta di Bianchi non-abeliana (`EXACT_CERTIFICATE`)

Sulla connessione curva di Cayley $SO(3;\mathbb{Q})$ di PR #16 D34, per ciascuno dei `160` 3-cubi $(x; i, j, k)$ di $Q_6$, il prodotto delle sei olonomie di placchetta opportunamente coniugate al vertice base $x$ soddisfa:
$$W_{jk,i}^{-1}\, F_{ki}\, W_{ij,k}^{-1}\, F_{jk}\, W_{ki,j}^{-1}\, F_{ij} = I_3$$
**identicamente su $\mathbb{Q}$ su tutti i `160/160` 3-cubi**.

## 2. Test della condizione Yang–Mills (`EXACT_CERTIFICATE` — Negativo)

La curvatura $F_A = D_A^{(1)} D_A \in \mathbb{Q}^{720\times 192}$ è non nulla e **non** soddisfa la condizione discreta di vuoto Yang–Mills $D_A^T (D_A^{(1)})^T F_A = 0$: il calcolo esatto in `fractions.Fraction` esibisce un testimone razionale esatto non nullo (`yang_mills_witness_entry` in `Q6_GEOM12_13_14_AUDIT.json`).
Pertanto, come previsto dalla letteratura BGG/Christiansen–Hu (2023) e Gover–Latini–Waldron (2016), un complesso di cocatene nel regime curvo di PR #16 non può basarsi su un detour puramente Yang–Mills ma richiede una correzione generale $\mathcal{M}_A$ dipendente dalla curvatura (`OPEN`).
