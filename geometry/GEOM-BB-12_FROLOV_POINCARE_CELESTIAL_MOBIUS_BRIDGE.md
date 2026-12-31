# GEOM-BB-12 — Unified Frolov–Poincaré–Celestial–Möbius–PSU–Anti-Twin Bridge

**Repository:** `fabianleonaressi95/BBGN-Research`  
**Branch:** `geom/mobiusons-polariton-fluids-lorentzian-tetrads` (Draft PR #52)  
**Tracking:** Issue #53 (and parent dossiers #49, #51)  
**Status:** Central coordination architecture (`PROVED` / `EXACT_IDENTITY` / `EXACT_CERTIFICATE` / `NUMERICAL` / `CONDITIONAL` / `OPEN` tracked per claim).  
**Reproducible audit script:** `certificates/geom_bb_12_bridge_audit.py`

> **Purpose & Architectural Principle.** This dossier is the central linking architecture connecting [GEOM-BB-10](../dossiers/GEOM-BB-10_FROLOV_PHOTON_SPHERE_OPTICAL_SPECTRUM.md), [GEOM-BB-11](../dossiers/GEOM-BB-11_MOBIUSONS_POLARITON_FLUIDS_LORENTZIAN_TETRADS.md), [GEOM-BB-11A](../dossiers/GEOM-BB-11A_RIZZO_PELLIS_INTEGRATION_MAP.md), the December 2026 correspondence ([Rizzo 13 Dec 2026](../collaborations/rizzo/GEOM-BB-11B_RIZZO_EMAIL_2026-12-13_ACTION_ITEMS.md), [Pellis 27 Dec 2026](../collaborations/pellis/GEOM-BB-11B_PELLIS_EMAIL_2026-12-27_ACTION_ITEMS.md)), and the BBGN discrete-geometric programme (`Q6`, `B7`, Fano, Hodge, Vesica). It **does not replace or delete** prior dossiers. It anchors the shared geometric, discrete, and spectral representations on **PSU–Anti-Twin** as the structural organizing principle, while keeping every mathematical layer, attribution, and epistemic status strictly separated.

---

## 1. Structural Principle: PSU–Anti-Twin & Two-Sheet Architecture

### 1.1 Original Definition of PSU and Anti-Twin (Source Recovery)

From the canonical source register in `fabianleonaressi95/theorem` (`research/PSU_MASTER_REGISTER_2026-12-07.md` and `research/PSU_ANTI_TWIN_TWO_SHEET_GEOMETRY_2026-12-07.md`):

- **PSU** stands for **Planck Spherical Unit** — the programme's name for the positive-sheet / $\ell < 0$ sector in the two-sheet construction. It is **not** the projective special unitary group $\mathrm{PSU}(N) = \mathrm{SU}(N)/\mathbb{Z}_N$.
- **Anti-Twin** is the complementary $\ell > 0$ sheet/sector, joined at the candidate matching/throat surface $\Sigma = \{x \in X : \ell(x) = 0\}$.

**Algebraic two-sheet state space (`EXACT_IDENTITY`):**
For a base state space $\mathcal{H}_0$, set $\mathcal{H}_{\mathrm{AT}} = \mathcal{H}_0 \otimes \mathbb{C}^2_{\mathrm{sheet}}$ in the ordered sheet basis $(|+\rangle, |-\rangle)$:
$$J_{\mathrm{AT}} = I_{\mathcal{H}_0} \otimes \tau_1, \qquad Q = q_0\, I_{\mathcal{H}_0} \otimes \tau_3 \quad (q_0 \in \mathbb{R}),$$
$$J_{\mathrm{AT}}^2 = I, \qquad J_{\mathrm{AT}}^* = J_{\mathrm{AT}}, \qquad J_{\mathrm{AT}} Q J_{\mathrm{AT}}^{-1} = -Q.$$
The even/common and odd/relative projectors are $P_c = \frac{1}{2}(I + J_{\mathrm{AT}})$ and $P_r = \frac{1}{2}(I - J_{\mathrm{AT}})$, inducing for any pair of fields $(g^+, g^-)$:
$$g^c = \tfrac{1}{2}(g^+ + g^-), \qquad g^r = \tfrac{1}{2}(g^+ - g^-), \qquad g^\pm = g^c \pm g^r,$$
with $J_{\mathrm{AT}}: g^c \mapsto g^c,\; g^r \mapsto -g^r$.

### 1.2 Two-Sheet Geometric & Möbius Lift

On the five-coordinate two-sheet bundle:
$$X = (x, y, \ell, \theta, s), \qquad s \in \{+1, -1\},$$
define the sheet-exchange involution $\tau$ and the $2\pi$-monodromy / deck shift $M$:
$$\tau(x, y, \ell, \theta, s) = (x, y, \ell, \theta, -s), \qquad \tau^2 = I,$$
$$M(\theta, s) = (\theta + 2\pi, -s), \qquad M^2(\theta, s) = (\theta + 4\pi, s),$$
$$\Phi_\pm = \frac{\Phi \pm \tau^*\Phi}{2}.$$
Here $\Phi_+$ and $\Phi_-$ are the $\tau$-even and $\tau$-odd projections. Identifying $(\theta, s) \sim M(\theta, s)$ constructs the double-cover Möbius structure over the angular circle $S^1_\theta$, while $\ell = 0$ is the candidate Vesica/throat matching locus (keeping the planar Vesica circle $S^1$ distinct from a 2D spherical throat $S^2$).

### 1.3 Q6 128-State Extension ($Q_{6,\mathrm{AT}}$)

On the 6-cube $Q_6 = (\mathbb{Z}_2)^6$ ($64$ vertices, $192$ edges, $240$ squares, $160$ cubes), let $J(v) = v + \mathbf{1} \pmod 2 = 63 - v$ be the global bit-complement (antipodal map $P_A$). Define the 128-state two-sheet carrier:
$$Q_{6,\mathrm{AT}} = Q_6 \times \{+1, -1\}, \qquad \mathrm{AT}(v, s) = (J(v), -s), \qquad \mathrm{AT}^2 = I.$$
In the Hilbert space $\mathbb{C}^{128} \cong \mathbb{C}^2_{\mathrm{sheet}} \otimes \mathbb{C}^{64}_{Q_6}$, $\mathrm{AT} = \tau_x \otimes P_A$.

**Verified properties (`EXACT_CERTIFICATE`, `certificates/geom_bb_12_bridge_audit.py` #5):**
- **Cell counts:** $Q_{6,\mathrm{AT}}$ has $128$ vertices ($64+64$), $384$ edges ($192+192$), $480$ squares ($240+240$), and $320$ cubes ($160+160$).
- **Laplacian compatibility:** $[\mathrm{AT}, I_2 \otimes L_{Q_6}] = 0$ identically.
- **Even/odd decomposition:** $\mathbb{C}^{128} = \mathcal{H}_+ \oplus \mathcal{H}_-$ with $\dim \mathcal{H}_+ = \dim \mathcal{H}_- = 64$, via $P_\pm = \frac{1}{2}(I_{128} \pm \mathrm{AT})$.
- **Relation to Pellis's scalar intertwiner:** For $U e_v = \frac{1}{\sqrt{2}}(e_v \otimes |+\rangle + e_{63-v} \otimes |-\rangle)$ (with sheet factor first or second consistently), $\tau_{\mathrm{sheet}} U = U P_A$ (`GEOM-BB-11B-P` §5) and $\mathrm{AT}\, U = U$, so $\mathrm{Im}(U) = \mathcal{H}_+$ is the $+1$ eigenspace of $\mathrm{AT}$, and $L_{128} U = U L_{Q_6}$.
- **Strict distinction of involutions:** $J = P_A$ (Q6 antipode), $\tau_{\mathrm{sheet}} = \tau_x \otimes I_{64}$ (sheet swap), $\mathrm{AT} = \tau_x \otimes P_A$ (combined Anti-Twin involution), and $n \mapsto -n$ (celestial antipode on $S^2$) are distinct operators and are never conflated without an explicit equivariant map.

---

## 2. Global Dependency & Commutative Architecture

```mermaid
flowchart TB
    AT["PSU–Anti-Twin Principle<br/>(X=(x,y,l,theta,s), tau^2=I, AT=tau_x x P_A)"]
    A["1. Global Lorentzian (Frolov)<br/>ds^2 = -A(r)dt^2 + A(r)^-1 dr^2 + r^2 dOmega^2"]
    B["2. Local Poincaré & Tetrads<br/>ISO+(1,3), e^a, omega^ab, T^a, R^ab"]
    C["3. Celestial Sphere<br/>k^a = omega(u^a + n^a), S^2 ~ CP^1"]
    D["4. Möbius & Double Cover<br/>SL(2,C) -> PSL(2,C), SU(2) -> SO(3), M(theta,s)"]
    E["5. Vesica & Throat<br/>S^1 lens (sqrt(3)) vs S^2 throat r(0)>0"]
    F["6. Discrete BBGN<br/>Q6 (64,192,240,160), Q6_AT (128), B7, Fano"]
    G["7. Cartan IV / Bergman<br/>D^IV_5 = SO_0(5,2)/(SO(5)xSO(2)), J(t1,t2)"]
    R["Rizzo Programme<br/>Affine transport, Nieh-Yan, 1st-order action"]
    P["Pellis Programme<br/>Bergman spectral theory, GSR, Q6/SU(2)"]
    N["Neutrino Sector<br/>H_cand = C^3 x C^2 x C^64 (dim 384)"]

    AT --> D
    AT --> E
    AT --> F
    A -- "Interface A" --> B
    B -- "Interface B" --> C
    C -- "Interface C" --> D
    D -- "Interface D" --> AT
    E -- "Interface F" --> F
    F -- "Interface G" --> G
    B --- R
    G --- P
    F --- N
```

*Note:* Arrows represent mathematical interfaces to be constructed and audited (Section 5), **not** already-proved physical equivalences.

---

## 3. Preservation of Prior Meanings: Frolov & Poincaré

### 3.1 Frolov Geometries (No Arbitrary Metric Substitution)

1. **GEOM-BB-10 Static Charged Frolov Regular Black Hole (`SOURCE-ESTABLISHED` / `PROVED` orbit identities):**  
   In signature `(-+++)` and $G=c=1$ (Frolov 2016, *Phys. Rev. D* **94**, 104056):
   $$ds^2 = -A(r)dt^2 + A(r)^{-1}dr^2 + r^2(d\theta^2 + \sin^2\theta\,d\phi^2), \qquad A(r) = 1 - \frac{(2Mr - q^2)r^2}{r^4 + (2Mr + q^2)\ell^2}.$$
   - $\ell \to 0$: Reissner–Nordström; $q \to 0$: Hayward; $q=\ell=0$: Schwarzschild ($r_h=2M, r_{ph}=3M, b_{sh}=3\sqrt{3}M$).
   - Circular null orbit: $r_{ph} A'(r_{ph}) - 2A(r_{ph}) = 0$, critical impact parameter $b_{sh} = r_{ph}/\sqrt{A(r_{ph})}$, degree-8 photon polynomial, quartic horizon equation.
2. **Frolov–Pinedo Soto (FPS) Nonlocal Kerr–Schild (`OPEN` bridge in `theorem/research/KERR_FROLOV_PSU_ANTI_TWIN_BRIDGE_2026-12-13.md`):**  
   Nonlocal modification of flat-space Poisson kernel $f(\Delta)\Delta G = \delta$, $f(\Delta)=\exp[(-\ell^2\Delta)^N]$ in Kerr–Schild form $g_{\mu\nu} = \eta_{\mu\nu} + \Phi\, l_\mu l_\nu$. Distinct from static Frolov 2016 and from any rotating charged Frolov metric (which remains `OPEN` / non-unique).

### 3.2 Four Distinct Meanings of “Poincaré”

| Meaning | Mathematical Object | Location in Repository |
|---|---|---|
| **Poincaré group** | $ISO^+(1,3) = \mathbb{R}^{1,3} \rtimes SO^+(1,3)$ (spin cover $\mathbb{R}^{1,3} \rtimes SL(2,\mathbb{C})$) | `GEOM-BB-11`, `GEOM-BB-12` Interface A–B |
| **Poincaré Dirichlet / potential theory** | Layer potentials and $\int_\Omega |\nabla u|^2\,dx$ (Poincaré 1896, *Acta Math.* 20) | `research/q6_poincare_dirichlet_green_kubo/README.md` |
| **Poincaré duality** | Homology/cohomology duality on discrete complexes | `theorem/research/frontiers/F2_QUADRATIC_REFINEMENTS_POINCARE_DUALITY.md` |
| **Poincaré sphere (Stokes)** | $S^2_{\mathrm{Stokes}}$ of optical polarization states (distinct from celestial $S^2$ and hyperbolic Poincaré disk/ball models) | `GEOM-BB-11` §1.2–1.3, `GEOM-BB-12` §4 |

---

## 4. Preservation of the Möbius Construction

The Möbius layer is **not** reduced to $PSL(2,\mathbb{C})$ acting on $\mathbb{CP}^1$. Four distinct structures are preserved and linked:

1. **Material Möbiusons (`SOURCE-ESTABLISHED`):** Localized soliton–vortex assemblies in chiral nonpolar liquid crystals (Zhao, Tai, Wu, Smalyukh, *Nature Physics* **19**, 451–459, 2023), where the director identifies $\mathbf{n} \sim -\mathbf{n} \in \mathbb{RP}^2$ and a closed loop reverses a continuous lift $\mathbf{n}(s) \in S^2$.
2. **Optical Polarization Möbius Strips (`SOURCE-ESTABLISHED`):** Non-orientable ribbons of polarization-ellipse major axes $\mathbf{a} \sim -\mathbf{a}$ around C-lines and L-lines (Bauer et al., *Science* **347**, 964–966, 2015; Freund 2010).
3. **Berry Phase & Möbius Microcavities (`SOURCE-ESTABLISHED`):** Holonomy of a connection on the polarization-state bundle along a Möbius resonator; the Berry phase depends on polarization ellipticity and path, and is **not** universally $\pi$ (*Nature Photonics* 2022).
4. **Exciton-Polariton Fluids & Vacuum Photon Distinction (`SOURCE-ESTABLISHED` / `PROVED`):**
   - Free vacuum photon: null four-momentum $p_\mu p^\mu = 0$ ($m=0$, $E = c|\mathbf{p}|$).
   - Cavity exciton-polariton: driven-dissipative hybrid light–matter quasiparticle with dispersion effective mass $m_{\mathrm{eff}} \neq 0$ (never to be conflated with a photon rest mass) and reservoir-coupled Gross–Pitaevskii dynamics. Analogue acoustic metrics for Bogoliubov excitations do **not** derive Einstein gravity.
5. **$SU(2)$ Double Cover & $PSL(2,\mathbb{C})$ Conventions (`EXACT_IDENTITY`):**
   - $SU(2) \to SO(3)$ via $R(U)_{ij} = \frac{1}{2}\operatorname{Tr}(\sigma_i U \sigma_j U^\dagger)$, with $R(-U) = R(U)$ and $R(U_1 U_2) = R(U_1)R(U_2)$.
   - $SL(2,\mathbb{C}) \to SO^+(1,3)$ induces the projective Möbius action $z' = \frac{az+b}{cz+d}$ on $\mathbb{CP}^1 \simeq S^2$ via $PSL(2,\mathbb{C}) = SL(2,\mathbb{C})/\{\pm I\}$.

---

## 5. Geometric Bridge: Interfaces A through G

### Interface A — Frolov $\to$ Poincaré (Global Lorentzian to Local Tetrads & Affine Transport)
- **Domain / Codomain:** Global Frolov spacetime $(M, g)$ (static charged Frolov 2016 in `GEOM-BB-10`, or explicit rotating metric) $\to$ local orthonormal frame bundle $F_{\mathrm{SO}^+(1,3)}(M)$ and affine bundle $A(M)$.
- **Explicit Map:** Coframe $e^a = e^a{}_\mu dx^\mu$ with $g_{\mu\nu} = \eta_{ab} e^a{}_\mu e^b{}_\nu$ (diagonal vierbein $e^0 = \sqrt{A}\,dt$, $e^1 = A^{-1/2}dr$, $e^2 = r\,d\theta$, $e^3 = r\sin\theta\,d\phi$ in static exterior $A>0$), spin connection $\omega^a{}_b$, torsion $T^a = de^a + \omega^a{}_b \wedge e^b$, curvature $\Omega^a{}_b = d\omega^a{}_b + \omega^a{}_c \wedge \omega^c{}_b$, and discrete edge affine transport $A_e(X) = U_e X + E_e$.
- **Hypotheses:** Signature `(-+++)`, exterior static patch $A(r) > 0$ (or declared regular patch), invertible coframe.
- **Preserved Properties:** Local Minkowski norm $\eta_{ab} p^a p^b$, Lorentz covariance of $T^a, \Omega^a{}_b$.
- **Proved / Certified:** Diagonal vierbein & Lorentz norm (`geom_bb_11_mobius_tetrad_audit.py`); Frolov photon/horizon equations (`geom_bb_10_frolov_photon_sphere_audit.py`); Nieh–Yan vanishing $J = e_a \wedge T^a = 0$ for trace-torsion (`geom_bb_12_bridge_audit.py` #8).
- **Open:** Unique rotating Frolov metric; full non-perturbative solutions of Rizzo's first-order action; derivation of discrete $(U_e, E_e)$ from continuum Frolov.
- **Test:** `certificates/geom_bb_10_frolov_photon_sphere_audit.py`, `certificates/geom_bb_11_mobius_tetrad_audit.py`, `certificates/geom_bb_12_bridge_audit.py` (#8, #9).

### Interface B — Poincaré $\to$ Celestial Sphere (Observer Null Directions & Aberration)
- **Domain / Codomain:** Observer unit timelike vector $u^a$ ($u_a u^a = -1$) and future null cone $\mathcal{N}^+_p \subset T_p M$ $\to$ celestial sphere $S^2_p = \{n^a : u_a n^a = 0,\; n_a n^a = 1\}$.
- **Explicit Map:** $k^a = \omega(u^a + n^a)$, with $\omega = -u_a k^a > 0$; Lorentz transformation $\Lambda \in SO^+(1,3)$ induces relativistic aberration $\cos\theta' = \frac{\cos\theta + \beta}{1 + \beta\cos\theta}$ for boost $\beta = \tanh\eta$ along $z$.
- **Hypotheses:** Time-orientation, fixed observer tetrad $(u^a, e_1^a, e_2^a, e_3^a)$.
- **Preserved Properties:** Nullity $k_a k^a = 0$, conformal class of the round metric on $S^2$.
- **Proved / Certified:** Exact aberration identity from $SL(2,\mathbb{C})$ boost (`geom_bb_12_bridge_audit.py` #1).
- **Open:** Coupling of celestial aberration to driven-dissipative polariton dispersion (which breaks exact Lorentz invariance).
- **Test:** `certificates/geom_bb_12_bridge_audit.py` (#1).

### Interface C — Celestial Sphere $\to$ Möbius ($S^2 \simeq \mathbb{CP}^1$, $PSL(2,\mathbb{C})$, $SU(2)$)
- **Domain / Codomain:** $S^2$ with round metric $d\Omega^2$ $\to$ $\mathbb{CP}^1 = \mathbb{C}\cup\{\infty\}$ with Fubini–Study metric and $SU(2)$ spin lift.
- **Explicit Map:** Stereographic projection $z = \frac{n_x + i n_y}{1 - n_z}$ (inverse $n(z) = \left(\frac{2\Re z}{1+|z|^2}, \frac{2\Im z}{1+|z|^2}, \frac{|z|^2 - 1}{1+|z|^2}\right)$); $SL(2,\mathbb{C})$ acts by $z \mapsto \frac{az+b}{cz+d}$; antipodal map $n \mapsto -n$ corresponds to $z \mapsto -1/\bar z$.
- **Hypotheses:** Fixed spin-frame convention; separation of $PSL(2,\mathbb{C})$ conformal action from $SU(2)$ isometric subgroup.
- **Preserved Properties:** Pullback of round metric $\frac{4\,dz\,d\bar z}{(1+|z|^2)^2} = d\Omega^2_{S^2}$; $SU(2) \to SO(3)$ homomorphism.
- **Proved / Certified:** Stereographic Fubini–Study pullback, $SU(2) \to SO(3)$ double cover, and antipodal $z \mapsto -1/\bar z$ (`geom_bb_12_bridge_audit.py` #2, #3, #4).
- **Open:** Physical realization of $SU(2)$ spin lift as an optical Berry-phase bundle in curved Frolov spacetime.
- **Test:** `certificates/geom_bb_12_bridge_audit.py` (#2, #3, #4).

### Interface D — Möbius $\to$ PSU–Anti-Twin (Double-Sheet Lift, Sign Permutation & Invariants)
- **Domain / Codomain:** Double-cover Möbius bundle $(\theta, s) \in S^1 \times \{\pm 1\}$ with $M(\theta, s) = (\theta+2\pi, -s)$ $\to$ PSU–Anti-Twin two-sheet space $X = (x,y,\ell,\theta,s)$ and $\mathcal{H}_{\mathrm{AT}} = \mathcal{H}_0 \otimes \mathbb{C}^2_{\mathrm{sheet}}$.
- **Explicit Map:** $\tau(x,y,\ell,\theta,s) = (x,y,\ell,\theta,-s)$, $\Phi_\pm = (\Phi \pm \tau^*\Phi)/2$, $J_{\mathrm{AT}} = I \otimes \tau_1$, $Q = q_0 I \otimes \tau_3$.
- **Hypotheses:** Explicit choice of $\mathbb{Z}_2$ bundle connection; separation of $\tau$ (sheet swap) from $n \mapsto -n$ (antipode).
- **Preserved Properties:** $\tau^2 = I$, $M^2(\theta,s) = (\theta+4\pi, s)$, $J_{\mathrm{AT}} Q J_{\mathrm{AT}}^{-1} = -Q$, $P_c + P_r = I$.
- **Proved / Certified:** Abstract Möbius monodromy $u(2\pi)=-u(0)$, $P(2\pi)=P(0)$ (`geom_bb_11_mobius_tetrad_audit.py`); two-sheet projector algebra & $M^2$ (`geom_bb_12_bridge_audit.py` #4, #5).
- **Open:** Proof that a specific optical C-line/Möbius-cavity holonomy realizes $J_{\mathrm{AT}}$ as a physical monodromy operator.
- **Test:** `certificates/geom_bb_11_mobius_tetrad_audit.py`, `certificates/geom_bb_12_bridge_audit.py` (#4, #5, #6).

### Interface E — PSU–Anti-Twin $\to$ Vesica (Oriented Matching, Throat Regularity & Nieh–Yan)
- **Domain / Codomain:** Two-sheet space $\ell < 0$ (PSU) / $\ell > 0$ (Anti-Twin) $\to$ matching locus $\ell = 0$ (planar Vesica $S^1$ vs spherical throat $S^2$).
- **Explicit Map:** Planar Vesica lens $V(p,q;r) = D(p,r)\cap D(q,r)$ with height/width ratio $\sqrt{3}$ (`BALDI-VESICA-2016/2020`); spherical throat $r(\ell)$ with $r(0)=r_0>0$, $r'(0)=0$, $r''(0)>0$, and Israel/Cartan junction data $(e^\pm, \omega^\pm)|_{\ell=0}$.
- **Hypotheses:** Smooth flare-out $r''(0)>0$, finite nonzero lapse at $\ell=0$; planar $S^1$ radius is **not** equated to $S^2$ throat radius without an explicit hypothesis.
- **Preserved Properties:** Flare-out geometry, Nieh–Yan identity $d(e_a \wedge T^a) = T_a \wedge T^a - e_a \wedge e_b \wedge \Omega^{ab}$.
- **Proved / Certified:** Vesica $\sqrt{3}$ ratio & throat flare-out check (`geom_bb_12_bridge_audit.py` #7); vanishing of $J = e_a \wedge T^a$ for pure trace torsion (`#8`).
- **Open:** Nonzero axial Nieh–Yan throat flux; full junction conditions for a two-sheet Einstein–Cartan solution.
- **Test:** `certificates/geom_bb_12_bridge_audit.py` (#7, #8).

### Interface F — Vesica $\to$ Q6 / B7 / Fano (Discretization, Incidence & Affine Transport)
- **Domain / Codomain:** Continuum $S^2$ / Vesica sections $\to$ octahedral secant mesh (`GEOM-BB-09`), icosahedral 600-cell link (`GEOM-BB-10`), $B_6/B_7/B_8$ bipyramids (`GEOM-BB-08`), Fano $\mathrm{PG}(2,2)$ ($D=\{0,1,3\}$), and $Q_6 / Q_{6,\mathrm{AT}}$ (`128` states).
- **Explicit Map:** Three-axis frame $(X,Y,Z) \to \mathbb{F}_2^3 \oplus \mathbb{F}_2^3 = Q_6$ ($64 = 1+7+7+49$); $Q_{6,\mathrm{AT}} = Q_6 \times \{\pm 1\}$; affine edge maps $A_e(X) = U_e X + E_e$.
- **Hypotheses:** Ordered $(X,Y,Z)$ basis; explicit vertex/edge bijection (noting a 64-vertex triangulation has 186 edges, whereas $Q_6$ has 192 edges).
- **Preserved Properties:** $Q_6$ & $Q_{6,\mathrm{AT}}$ cell counts, Fano incidence, 6-path affine Bianchi closure on all 160 3-cubes.
- **Proved / Certified:** All-secants identity $\mathcal{Q}_{\mathrm{sec}}(f) = \frac{\pi}{16}\int_{S^2}|\nabla_{S^2}f|^2 dA$ (`GEOM-BB-09`); $B_7$ spectra (`geom_bb_08_bipyramid_exact_audit.py`); icosahedral gap $5-\sqrt{5}$ (`geom_bb_10_icosahedral_link_gap.py`); 160-cube affine Bianchi & $1+7+7+49$ (`geom_bb_12_bridge_audit.py` #10, #11).
- **Open:** Mosco convergence of octahedral/secant FEM; canonical $64\to 60$ reduction; recovery of Rizzo's Q6 cap-0/cap-7 $(U_e, E_e)$ data.
- **Test:** `certificates/geom_bb_08_bipyramid_exact_audit.py`, `certificates/geom_bb_09_octahedral_secant_mesh_audit.py`, `certificates/geom_bb_12_bridge_audit.py` (#9, #10, #11).

### Interface G — Q6 $\to$ Cartan IV / Bergman (Operators, Measures, Shells & Spectrum)
- **Domain / Codomain:** Finite $Q_6 / Q_{6,\mathrm{AT}}$ Hilbert space $\mathbb{C}^{64}, \mathbb{C}^{128}$ $\to$ rank-two bounded symmetric domain $D^{IV}_5 = SO_0(5,2)/(SO(5)\times SO(2))$ with Bergman metric and $L^2(\Omega, J\,dt_1 dt_2)$.
- **Explicit Map:** Candidate approximation/intertwining maps from discrete cochains/sectors to radial $D^{IV}_5$ functions; finite-dimensional scalar intertwiner $U: \mathbb{C}^{64} \to \mathbb{C}^{128}$.
- **Hypotheses:** Self-adjoint domain specification for $\Delta_{\mathrm{rad}}$; explicit mode-convergence topology (Mosco / strong resolvent); strict separation of geometric shell multipliers $P_{m,n} = \chi_{S_{m,n}}$ from spectral projections $E_\Delta(-\Delta_B)$.
- **Preserved Properties:** Restricted-root multiplicities of $\mathfrak{so}(5,2)$ ($m_{\pm e_1 \pm e_2} = 1$, $m_{\pm e_i} = 3$), Bergman metric positivity ($H_0 = 20 I_{10}$), non-commutation $[-\Delta, P_S] \neq 0$.
- **Proved / Certified:** $\mathfrak{so}(5,2)$ root multiplicities & Helgason radial Jacobian $J(t_1,t_2) = \sinh(t_1-t_2)\sinh(t_1+t_2)\sinh^3(t_1)\sinh^3(t_2)$ (`geom_bb_12_bridge_audit.py` #12); shell-vs-spectral non-commutation (`#13`); scalar $U$ intertwining (`#5`).
- **Open:** Self-adjoint spectral type of $-\Delta_B$ on radial $D^{IV}_5$; commutator bounds $[-\Delta_B, \chi_{S_{m,n}}]$; continuum limit $Q_6 \to D^{IV}_5$; independent derivation of GSR / Pellis Function coefficients.
- **Test:** `certificates/geom_bb_12_bridge_audit.py` (#5, #12, #13).

---

## 6. Coordination of the Three Scientific Programmes (Rizzo, Pellis, BBGN)

| Collaborator | Domain & Responsibilities | Key Correspondence Preserved | Strictly Separated / Unattributed |
|---|---|---|---|
| **Alessandro Rizzo** | Lorentzian geometry, tetrads, affine transport, torsion, Nieh–Yan, first-order action, holonomies, gravity | [13 Dec 2026 Letter](../collaborations/rizzo/GEOM-BB-11B_RIZZO_EMAIL_2026-12-13_ACTION_ITEMS.md) (first-order action $S[e,\omega,F]$, Schwarzschild trace-torsion, square affine holonomy, 160-cube Bianchi, GL(4) metric reconstruction, Fibonacci static no-go) | 2025 $\bar\beta=4/3$ / 4 meV / 2 TeV claims demoted by Rizzo himself; **cap-0 / cap-7 per-edge $(U_e, E_e)$ data are MISSING SOURCE DATA (`OPEN`)** |
| **Stergios Pellis** | Cartan IV ($D^{IV}_5$), Bergman kernel/measure, restricted roots, self-adjoint operators, shell vs spectral projections, Pellis Functions & GSR | [27 Dec 2026 Reply](../collaborations/pellis/GEOM-BB-11B_PELLIS_EMAIL_2026-12-27_ACTION_ITEMS.md) ($D^{IV}_5$ Bergman/root programme, shell commutator $[-\Delta_B, \chi_S]$, scalar Q6 intertwiner $U$, $SU(2)$ deck covariance $R$ vs $R^{-1}$, two separate manuscripts) | Earlier 3D Bessel-shell model kept as distinct comparison; $\alpha^{-1}$ GSR formula kept as numerical hypothesis until coefficients are derived |
| **BBGN** (Baldi, Borgi, Guadagnuolo, Naressi) | $Q_6$, $Q_{6,\mathrm{AT}}$, $B_7$, Fano $\mathrm{PG}(2,2)$, Hodge, Vesica, octahedral/icosahedral discretizations, continuum-discrete bridge | `GEOM-BB-08/09/10/11`, `D01–D28`, `BRIDGE-01..04`, `GEOM-01..16` | Independent verifications & corrections by Naressi recorded separately from original Baldi/Borgi/Guadagnuolo/Rizzo/Pellis results |

---

## 7. Neutrino Sector: Propagation and Information

*(Source: `theorem/docs/research/PSU_ANTI_TWIN_NEUTRINO_GAP_SECTORS.md`)*

**Fundamental distinction:** **Anti-Twin is NOT antineutrino.** Anti-Twin is the $\ell > 0$ sheet-exchange sector ($\tau_x \otimes P_A$), whereas antineutrinos are charge-conjugate/antiparticle states in the standard electroweak/PMNS sector.

- **Candidate Hilbert space:** $\mathcal{H}_{\mathrm{cand}} = \mathbb{C}^3_{\mathrm{flavour}} \otimes \mathbb{C}^2_{\mathrm{sheet}} \otimes \mathbb{C}^{64}_{Q_6}$ ($\dim_\mathbb{C} = 384$).
- **Standard PMNS + MSW baseline:** $H_0 = (H_{\mathrm{PMNS}}(E) + V_{\mathrm{MSW}}) \otimes I_2 \otimes I_{64}$, where $H_{\mathrm{PMNS}} = \frac{1}{2E} U_{\mathrm{PMNS}} \mathrm{diag}(m_1^2, m_2^2, m_3^2) U_{\mathrm{PMNS}}^\dagger$.
- **Hermitian extension:** $H_{\mathrm{cand}} = H_0 + H_{\mathrm{sheet}} + H_{Q_6} + H_{\mathrm{mix}}$, with $H_{\mathrm{sheet}} = I_3 \otimes (\epsilon_0 I_2 + \epsilon_x \tau_x + \epsilon_z \tau_z) \otimes I_{64}$ and $H_{Q_6} = I_3 \otimes I_2 \otimes \lambda L_{Q_6}$.
- **GAP $GL(3,2)_L \times GL(3,2)_R$ audit (`|G|=28224`):** Acts on $X = \mathbb{F}_2^3 \times \mathbb{F}_2^3$ ($64 = 1+7+7+49$), with 60-dimensional quotient composition-factor profile $60 = 8\cdot 3 + 4\cdot 9$ (not semisimple; over $\mathbb{F}_2$, not complex unitary PMNS matrices).
- **Verified (`EXACT_CERTIFICATE + NUMERIC`, `geom_bb_12_bridge_audit.py` #5):** Hermiticity of $H_0$, unitarity of $e^{-i H_0 t}$, and exact recovery of 3-flavour PMNS survival probability $P(\nu_e \to \nu_e)$ in the uncoupled limit $\epsilon_0, \epsilon_x, \epsilon_z, \lambda \to 0, H_{\mathrm{mix}} \to 0$. Experimental bounds on $\epsilon_x, \lambda, H_{\mathrm{mix}}$ remain `OPEN`.

---

## 8. Epistemic Registry of Results

| Claim / Result | Epistemic Status | Verification / Source |
|---|---|---|
| Two-sheet algebra $J_{\mathrm{AT}}^2=I$, $J_{\mathrm{AT}}QJ_{\mathrm{AT}}^{-1}=-Q$, $P_c+P_r=I$ | `EXACT_IDENTITY` | `geom_bb_11_mobius_tetrad_audit.py`, `geom_bb_12_bridge_audit.py` #5 |
| $Q_{6,\mathrm{AT}}$ (128 states): $\mathrm{AT}^2=I$, $[\mathrm{AT}, L_{128}]=0$, $128=64_+\oplus 64_-$ | `EXACT_CERTIFICATE` | `geom_bb_12_bridge_audit.py` #5 |
| Pellis scalar intertwiner $\tau_{\mathrm{sheet}} U = U P_A$ and $\mathrm{AT}\,U = U$ | `EXACT_CERTIFICATE` | `geom_bb_12_bridge_audit.py` #5 |
| Lorentz boost $\to$ $PSL(2,\mathbb{C})$ Möbius aberration | `EXACT_IDENTITY` | `geom_bb_12_bridge_audit.py` #1 |
| $S^2 \simeq \mathbb{CP}^1$ Fubini–Study pullback & $SU(2)\to SO(3)$ double cover | `EXACT_IDENTITY` | `geom_bb_12_bridge_audit.py` #2, #3 |
| Antipodal $z\mapsto -1/\bar z$ vs Möbius deck $M(\theta,s)=(\theta+2\pi,-s)$ | `EXACT_IDENTITY` | `geom_bb_12_bridge_audit.py` #4 |
| Holonomy orientation loss under trace: $\operatorname{Tr}(V_{\mathrm{rev}})=\operatorname{Tr}(V)$ | `EXACT_IDENTITY` | `geom_bb_12_bridge_audit.py` #6 |
| Vesica $S^1$ ($\sqrt{3}$) & spherical throat $S^2$ flare-out $r''(0)>0$ | `EXACT_IDENTITY` | `geom_bb_12_bridge_audit.py` #7 |
| Nieh–Yan $J = e_a \wedge T^a = 0$ for Rizzo trace torsion | `EXACT_IDENTITY` | `geom_bb_12_bridge_audit.py` #8 |
| Rizzo square affine holonomy ranks ($2, 2, 3$) | `EXACT_CERTIFICATE` | `geom_bb_12_bridge_audit.py` #9 |
| 6-path affine Bianchi identity on all 160 $Q_6$ cubes | `EXACT_CERTIFICATE` | `geom_bb_12_bridge_audit.py` #10 |
| $Q_6$ sectors $1+7+7+49=64$ & Fano $\mathrm{PG}(2,2)$ ($D=\{0,1,3\}$) | `EXACT_CERTIFICATE` | `geom_bb_12_bridge_audit.py` #11 |
| $D^{IV}_5$ Bergman metric ($H_0=20I_{10}$) & $\mathfrak{so}(5,2)$ root multiplicities $J(t_1,t_2)$ | `PROVED` / `EXACT_IDENTITY` | `geom_bb_12_bridge_audit.py` #12 |
| Sharp shell multiplier $P_S$ vs Laplacian non-commutation | `EXACT_CERTIFICATE` | `geom_bb_12_bridge_audit.py` #13 |
| Neutrino 384-dim PMNS recovery in uncoupled limit | `NUMERIC` | `geom_bb_12_bridge_audit.py` #5 |
| Frolov photon-sphere roots ($M=1, q=0.5, \ell=0.3$) | `NUMERIC` | `geom_bb_10_frolov_photon_sphere_audit.py` |
| Static nonnegative Fibonacci-shell no-go | `CONDITIONAL` | `GEOM-BB-11B-R` §8 |
| Q6 cap-0 / cap-7 per-edge $(U_e, E_e)$ (`1.308`, `2.326`, `24/74/2`) | `OPEN` (Missing Source Data) | Pending Rizzo/Vesica PDF table recovery |
| Rotating charged Frolov metric & full Einstein–Cartan–Maxwell–polariton action | `OPEN` | `GEOM-BB-11` §7, §9 |
| $SU(2)$ deck covariance ($R$ vs $R^{-1}$) on actual transporter data | `OPEN` | `GEOM-BB-11B-P` §6 |
| Continuum limit $Q_6 \to D^{IV}_5$ & GSR $\alpha^{-1}$ coefficient derivation | `OPEN` | `GEOM-BB-11B-P` §7–8 |

---

## 9. Open Issues & Work Packages Index

- **Issue #49:** GEOM-BB-10 Frolov regular black hole, photon sphere & 600-cell link (`OPEN`).
- **Issue #51:** GEOM-BB-11 Möbiusons, polariton fluids & Lorentzian tetrads (`OPEN`).
- **Issue #53:** GEOM-BB-11A / 11B / 12 Rizzo–Pellis–BBGN integration (`OPEN`).
- **Work packages `BB12-01` through `BB12-12`:** See Section 6 of the initial GEOM-BB-12 specification; `BB12-04` (PSU–Anti-Twin & $Q_{6,\mathrm{AT}}$ algebra), `BB12-07` (160-cube Bianchi), and `BB12-08` ($D^{IV}_5$ Bergman/root density $J(t_1,t_2)$) now have reproducible certificates in `certificates/geom_bb_12_bridge_audit.py`, while continuum limits, physical field equations, and missing cap-0/cap-7 $(U_e, E_e)$ data remain `OPEN` (to be tracked in dedicated GitHub issues once GitHub CLI auth is active).

---

## 10. Unified Bibliography (Grouped by Topic)

1. **Frolov and Lorentzian geometries:**
   - V. P. Frolov, *Notes on nonsingular models of black holes*, Phys. Rev. D **94**, 104056 (2016), DOI: `10.1103/PhysRevD.94.104056` — supports static charged Frolov metric $A(r)$ (`GEOM-BB-10` §2).
   - S. A. Hayward, *Formation and evaporation of regular black holes*, Phys. Rev. Lett. **96**, 031103 (2006) — supports $q\to 0$ limit.
   - S. Vagnozzi et al., *Class. Quantum Grav.* **40**, 165007 (2023) — horizon-scale constraints & metric cross-check.
2. **Poincaré group and relativistic geometry:**
   - H. Poincaré, *La méthode de Neumann et le problème de Dirichlet*, Acta Math. **20**, 59–142 (1896) — supports potential-theoretic Dirichlet energy (`research/q6_poincare_dirichlet_green_kubo`).
   - Standard relativistic kinematics ($ISO^+(1,3)$, $p_\mu p^\mu = -m^2 c^2$) — supports `GEOM-BB-11` §4 & Interface B.
3. **Celestial sphere and spinors:**
   - R. Penrose & W. Rindler, *Spinors and Space-Time, Vol. 1*, Cambridge Univ. Press (1984) — supports $SL(2,\mathbb{C}) \to SO^+(1,3)$, $S^2 \simeq \mathbb{CP}^1$, and relativistic aberration (Interface B–C).
4. **Möbius, $\mathbb{CP}^1$ and representations:**
   - T. Needham, *Visual Complex Analysis*, Oxford Univ. Press (1997) — stereographic projection & $PSL(2,\mathbb{C})$ Möbius transformations (Interface C).
5. **Bundles, Berry phase, and polaritons:**
   - H. Zhao et al., *Nature Physics* **19**, 451–459 (2023), DOI: `10.1038/s41567-022-01851-1` — material Möbiusons (`GEOM-BB-11` §1.1).
   - T. Bauer et al., *Science* **347**, 964–966 (2015), DOI: `10.1126/science.1260635` — optical polarization Möbius strips (`GEOM-BB-11` §1.2).
   - *Nature Photonics* (2022), `s41566-022-01107-7` — ellipticity-dependent Berry phase in Möbius microcavities (`GEOM-BB-11` §1.3).
   - I. Carusotto & C. Ciuti, *Rev. Mod. Phys.* **85**, 299 (2013); M. J. Jacquet et al., *Phil. Trans. R. Soc. A* **378**, 20190225 (2020) — polariton fluids & analogue gravity (`GEOM-BB-11` §3).
6. **Torsion, Cartan, and Nieh–Yan:**
   - F. W. Hehl et al., *Rev. Mod. Phys.* **48**, 393 (1976) — Einstein–Cartan torsion & spin (`GEOM-BB-11` §5).
   - H. T. Nieh & M. L. Yan, *J. Math. Phys.* **23**, 373 (1982) — Nieh–Yan 4-form identity $d(e_a \wedge T^a) = T_a \wedge T^a - e_a \wedge e_b \wedge \Omega^{ab}$ (Interface E).
7. **Vesica and throat geometry:**
   - A. C. Sparavigna & M. M. Baldi, *PHILICA* 560 (2016); M. M. Baldi, Zenodo `10.5281/zenodo.4273133` (2020) — Vesica Piscis $\sqrt{3}$ cross ratio (`BALDI-VESICA-2016/2020`, Interface E).
   - G. Dziuk & C. M. Elliott, *Acta Numerica* **22**, 289–396 (2013) — surface FEM on triangulated $S^2$ (`GEOM-BB-09` §10.2).
8. **$Q_6$, graphs, Hodge, and transport:**
   - BBGN dossiers `D01–D28`, `BRIDGE-01..04`, `GEOM-01..16`, `GEOM-BB-08/09` — $Q_6$ combinatorics, B7 sheaf, Hodge, and secant identity $\mathcal{Q}_{\mathrm{sec}} = \frac{\pi}{16}\mathcal{E}_{S^2}$.
9. **Cartan IV and Bergman:**
   - L. K. Hua, *Harmonic Analysis of Functions of Several Complex Variables in the Classical Domains*, AMS (1963) — $D^{IV}_n$ Bergman kernel & metric (Interface G).
   - S. Helgason, *Groups and Geometric Analysis*, Academic Press (1984) — restricted-root radial Jacobian $J(t_1,t_2)$ on $SO_0(5,2)/(SO(5)\times SO(2))$ (`geom_bb_12_bridge_audit.py` #12).
10. **Pellis Functions and GSR:**
    - S. Pellis, *Fine-Structure Constant via the Golden Spheres Resonance*, SSRN 5473588 (2025); `GEOM-BB-11A-P` & `GEOM-BB-11B-P` — shrinking golden shell identities & Cartan IV programme.
11. **Original works of Rizzo and BBGN:**
    - A. Rizzo, *The Foundations of the General Theory of Singularity* (2025); *How can spacetime manifest itself as matter?* (Dec 2026 draft); `GEOM-BB-11A-R` & `GEOM-BB-11B-R`.
    - M. M. Baldi, A. Borgi, F. M. Guadagnuolo, F. Naressi — `BBGN-Research` (`D01–D28`, `GEOM-BB-08..12`) and `theorem` (`PSU_MASTER_REGISTER_2026-12-07.md`).

---

**Repository rule:** PR #52 remains open and in draft until explicit authorization. Never merge, close issues, or delete branches automatically.
