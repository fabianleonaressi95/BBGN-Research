# GEOM-BB-13J — Leibniz transport of two tetrads, Lorentz boost/rotation split, and the Q6 signature obstruction

**Parent:** GEOM-BB-13G/H/I and GEOM-BB-13 quaternionic–Hermitian momentum bridge.  
**Convention:** Minkowski metric \(\eta=\operatorname{diag}(1,-1,-1,-1)\). A tetrad matrix \(E_a\in SO^+(1,3)\) maps observer-local components to one common inertial frame.  
**Scope:** compare two tetrads at the same event, or after a specified common parallel transport to the same tangent space.  
**Epistemic status:** Lorentz Leibniz identity and boost/rotation factorisation PROVED; exact rational example EXACT_CERTIFICATE; physical eye/Q6 identification and any Cartan-torsion interpretation OPEN.

## 1. Two tetrads and the relative Lorentz transformation

Let \(E_L,E_R\in SO^+(1,3)\). Define
\[
\Lambda=E_L^{-1}E_R.
\]
It satisfies
\[
\Lambda^T\eta\Lambda=\eta,\qquad \det\Lambda=1,
\qquad \Lambda^0{}_0\geq 1.
\]
It is the transformation taking right-observer tetrad components into left-observer tetrad components under the stated convention.

A common change of inertial frame on the left, \(E_a\mapsto S E_a\), with \(S\in SO^+(1,3)\), leaves \(\Lambda\) unchanged:
\[
(SE_L)^{-1}(SE_R)=E_L^{-1}E_R.
\]
This is the Lorentzian analogue of the common-frame invariance of \(Q=R_L^TR_R\) in GEOM-BB-13I.

**Important domain condition.** If the two tetrads are based at different spacetime events, their tangent spaces are different. One must first specify a curve and a connection-based parallel transport (or another identification) before forming a relative Lorentz matrix. A coordinate identification alone is not geometric parallel transport.

## 2. Leibniz rule for the relative tetrad

For differentiable tetrad paths in a common trivialisation, define body Lorentz angular velocities
\[
\Omega_L=E_L^{-1}\dot E_L,\qquad
\Omega_R=E_R^{-1}\dot E_R.
\]
Differentiating \(E_a^{-1}E_a=I\) gives
\[
\frac{d}{d\tau}E_L^{-1}=-\Omega_L E_L^{-1}.
\]
The product rule therefore yields the exact identity
\[
\boxed{\dot\Lambda=-\Omega_L\Lambda+\Lambda\Omega_R.}
\]
Equivalently,
\[
\boxed{\Lambda^{-1}\dot\Lambda
=\Omega_R-\operatorname{Ad}_{\Lambda^{-1}}\Omega_L.}
\]
Both expressions lie in \(\mathfrak{so}(1,3)\). At an instant of coincident tetrads (\(\Lambda=I\)):
\[
\boxed{\dot\Lambda=\Omega_R-\Omega_L.}
\]
This is the direct Lorentzian continuation of the Leibniz bridge in GEOM-BB-13I. In curved spacetime the derivatives must be replaced by derivatives defined using the same spacetime connection and a stated comparison/transport convention; otherwise the expression is gauge/trivialisation dependent.

## 3. Rotation and boost parts of the infinitesimal generator

With spatial indices \(i,j=1,2,3\), every \(\Omega\in\mathfrak{so}(1,3)\) splits uniquely into
\[
\Omega=\boldsymbol\omega\cdot\mathbf J+
\boldsymbol\beta\cdot\mathbf K,
\]
where \(\mathbf J\) are spatial rotation generators and \(\mathbf K\) are boost generators. With a consistent right-handed convention their brackets are
\[
[J_i,J_j]=\epsilon_{ijk}J_k,\qquad
[J_i,K_j]=\epsilon_{ijk}K_k,\qquad
[K_i,K_j]=-\epsilon_{ijk}J_k.
\]
At \(\Lambda=I\), the relative infinitesimal generator separates linearly:
\[
\dot\Lambda=
(\boldsymbol\omega_R-\boldsymbol\omega_L)\cdot\mathbf J+
(\boldsymbol\beta_R-\boldsymbol\beta_L)\cdot\mathbf K.
\]
Thus the relative tetrad has both a rotational and a boost sector. Away from identity the left generator must first be transported by \(\operatorname{Ad}_{\Lambda^{-1}}\); simply subtracting the six component vectors is not correct.

## 4. Exact finite boost–rotation factorisation

Fix the time axis \(e_0=(1,0,0,0)^T\) of the left tetrad. Let
\[
u=\Lambda e_0=(\gamma,\mathbf p)^T,
\qquad \gamma^2-|\mathbf p|^2=1,\quad \gamma\geq1.
\]
The unique rotation-free boost taking \(e_0\) to \(u\) is
\[
B(u)=
\begin{pmatrix}
\gamma&\mathbf p^T\\
\mathbf p&I_3+\dfrac{\mathbf p\mathbf p^T}{\gamma+1}
\end{pmatrix}.
\]
It obeys \(B(u)^T\eta B(u)=\eta\) and \(B(u)e_0=u\). Define
\[
R=B(u)^{-1}\Lambda.
\]
Then \(Re_0=e_0\), and Lorentz orthogonality forces
\[
R=\operatorname{diag}(1,R_3),\qquad R_3\in SO(3).
\]
Hence
\[
\boxed{\Lambda=B(u)\operatorname{diag}(1,R_3).}
\]
This is an exact finite decomposition into a rotation-free boost followed by a spatial rotation (for the stated multiplication convention). It depends on the selected time axis; it is not a new independent symmetry or a canonical decomposition without an observer/time direction. The rotation factor is the finite Wigner/Thomas-type residual rotation associated with the chosen boost convention.

## 5. The spinorial lift and the Hermitian four-momentum already in GEOM-BB-13

Identify a real Minkowski vector with a Hermitian matrix
\[
X_H=x^0 I+x^i\sigma_i.
\]
For \(A\in SL(2,\mathbb C)\),
\[
X_H\longmapsto A X_H A^\dagger
\]
preserves determinant and induces an element of \(SO^+(1,3)\); the covering is two-to-one, with lifts \(A\) and \(-A\). The subgroup \(SU(2)\) lifts spatial rotations, while positive Hermitian elements of \(SL(2,\mathbb C)\) lift rotation-free boosts. This is the natural spinorial home for the relative tetrad boost—not the compact Euclidean group \(Spin(6)\).

For the four-momentum Hermitian matrix \(P_H\), the same action preserves
\[
\det P_H=E^2/c^2-|\mathbf p|^2.
\]
Thus the Lorentzian bridge to quadrimpulso is direct once the relative tetrad has been specified. The boost parameter is rapidity, not an ordinary Euclidean rotation angle.

## 6. A crucial obstruction: a Lorentz boost is not a rotation in Euclidean Q6

The existing Q6 carrier \(V_6=V_L\oplus V_R\) is equipped with a positive-definite Euclidean inner product, and the constructed block action lies in \(SO(6)\). The connected Lorentz group is noncompact. There is no nontrivial continuous representation of the simple Lie algebra \(\mathfrak{so}(1,3)\) by skew-symmetric real \(6\times6\) matrices: any nonzero Lie-algebra homomorphism from the simple algebra would be injective, but a subalgebra of the compact algebra \(\mathfrak{so}(6)\) is compact, whereas \(\mathfrak{so}(1,3)\) is not. Therefore the boost generators cannot be appended as additional Euclidean-skew generators to the existing \(SO(6)\) action.

There is, however, a natural real six-dimensional Lorentz representation on bivectors:
\[
\Lambda^2(\mathbb R^{1,3})\cong\mathbb R^{3,3}.
\]
In an electric/magnetic splitting \((\mathbf E,\mathbf B)\), spatial rotations act on both triplets, while boosts mix them. The invariant bilinear form has signature \((3,3)\), not \((6,0)\). This is a mathematically legitimate alternative six-dimensional carrier, but it is **not automatically** the same as the two ocular Majorana triplets or the Euclidean Q6 module. An explicit intertwiner and a deliberate change of metric/signature would be required.

Consequently:
- the already certified \(SO(3)_L\times SO(3)_R\) block action remains valid as a spatial-frame action;
- the relative Lorentz boost belongs naturally to \(SO^+(1,3)\) and its \(SL(2,\mathbb C)\) spin cover;
- a six-component bivector realization belongs to \(SO^+(3,3)\);
- identifying these carriers with the BBGN torsion operator or the two-eye Majorana split remains OPEN.

## 7. Cartan torsion is a separate geometric object

For a tetrad coframe \(e^a\) and Lorentz connection \(\omega^a{}_b\), Cartan's first structure equation is
\[
T^a=de^a+\omega^a{}_b\wedge e^b.
\]
The relative angular velocity \(\Lambda^{-1}\dot\Lambda\) is a one-dimensional kinematic Lie-algebra quantity along a path. It is not a torsion two-form. A relationship could arise only after specifying a spacetime coframe, a connection, and a map from the binocular relative variable into those geometric fields. No such identification is asserted here.

## 8. Claim ledger

| Claim | Status |
|---|---|
| Relative tetrad \(\Lambda=E_L^{-1}E_R\) is Lorentz | PROVED |
| Common left Lorentz-frame invariance | PROVED |
| Leibniz identity for \(\dot\Lambda\) | PROVED |
| Unique boost–rotation split relative to chosen time axis | PROVED |
| \(SL(2,\mathbb C)\) double cover and Hermitian momentum covariance | PROVED |
| Exact rational sample audit | EXACT_CERTIFICATE |
| Nontrivial Lorentz action by Euclidean-skew 6×6 matrices | IMPOSSIBLE |
| Lorentz action on bivectors with signature (3,3) | PROVED |
| Identification of bivector module with the existing Q6 Majorana module | OPEN |
| Physical binocular realization, boost interpretation of observed eye motion | OPEN |
| Relative kinematics equals Cartan/BBGN torsion | OPEN |

## 9. Literature and source notes

1. N. Menotti, *Lectures on Gravitation*, Chapter 1, §§1.4–1.5: \(SL(2,\mathbb C)\) as the double cover of the restricted Lorentz group; Hermitian matrices, rotations and boosts. Lecture notes: https://osiris.df.unipi.it/~menotti/lecturesgravbook.pdf
2. N. Straumann, *General Relativity*, 2nd ed., §3.6 (tetrad formalism): orthonormal coframes, Lorentz-frame changes and connection forms.
3. *Tetrads in General Relativity*, “Connection Coefficients” and “First Cartan Equation”: Lorentz/spin connection and \(T^a=de^a+\omega^a{}_b\wedge e^b\). https://www.natuurkundewijs.nl/Lecnotes/FundamentalsGRT/Text/4_connectioncoef.html and https://www.natuurkundewijs.nl/Lecnotes/FundamentalsGRT/Text/4_firstcartan.html
4. M. Gasperini, *Theory of Gravitational Interactions*; S. Carroll, *Spacetime and Geometry*: tetrads, local Lorentz invariance and spin connection (standard background references).

The cited tetrad sources support the standard frame/connection formalism; the relative-pose Leibniz identity and the rational audit in this dossier are derived and checked here, not quoted as a special theorem from those sources.
