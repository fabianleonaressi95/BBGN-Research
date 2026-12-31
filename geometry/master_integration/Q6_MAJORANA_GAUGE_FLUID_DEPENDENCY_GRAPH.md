# Q6_MAJORANA_GAUGE_FLUID_DEPENDENCY_GRAPH

```mermaid
flowchart TB
    classDef exact fill:#d4edda,stroke:#155724,color:#155724
    classDef numeric fill:#d1ecf1,stroke:#0c5460,color:#0c5460
    classDef cond fill:#fff3cd,stroke:#856404,color:#856404
    classDef open fill:#f8d7da,stroke:#721c24,color:#721c24

    Q6["Q6 Antipodal J_0,J_1,J_2<br/>[EXACT_CERTIFICATE]"]:::exact
    TRI["Q6 Triangulation S_6 x C_2 (1440)<br/>[EXACT_CERTIFICATE]"]:::exact
    MAJ["Majorana P_Maj = P_R (+) P_L<br/>[EXACT_IDENTITY]"]:::exact
    INT["Intertwiner T J_Q6 = P_Maj T<br/>[EXACT_CERTIFICATE]"]:::exact
    SPIN["720 deg Spinor U(2pi)=-I, R^2=-I<br/>[EXACT_IDENTITY]"]:::exact
    MOB["Mobius M_PSU (det=-1)<br/>[EXACT_IDENTITY]"]:::exact
    GF["Gauge-Fluid S_rel, -4k|S_rel|^2<br/>[EXACT_IDENTITY]"]:::exact
    A13["A13 SU(2)/U(2) & Derive Torsion<br/>[NUMERIC]"]:::numeric
    KERR["Kerr-Frolov Parity & Tetrad<br/>[EXACT_IDENTITY]"]:::exact
    ADIP["Adiprasito 9.2 Track A/B<br/>[CONDITIONAL / OPEN]"]:::cond
    GIES["Giesler Hesse Naturality<br/>[OPEN]"]:::open
    NS["Unified NS-Gauge-Cartan Action<br/>[OPEN]"]:::open
    CAP["Rizzo cap-0/7 (U_e,E_e)<br/>[OPEN / MISSING]"]:::open

    Q6 --> TRI
    Q6 --> INT
    MAJ --> INT
    TRI --> ADIP
    INT --> MOB
    MOB --> SPIN
    GF --> NS
    KERR --> MOB
    KERR --> NS
    A13 --> GF
    ADIP --> GIES
    Q6 --> CAP
```
