# QP-02 — Q6 hypercube geometry as a quantum-network model

**Programme:** Q6 quantum networks  
**Related work:** [PR #110](https://github.com/fabianleonaressi95/BBGN-Research/pull/110), [PR #111](https://github.com/fabianleonaressi95/BBGN-Research/pull/111)  
**Status:** mathematical network model; physical/network performance OPEN

## 1. Research question

Can the six-dimensional hypercube (Q_6) provide a useful combinatorial architecture for quantum-network routing, entanglement distribution, and coordination of local operations?

The first task is to separate graph-theoretic properties, quantum-walk properties, and hardware-dependent network performance. They are not interchangeable.

## 2. Canonical graph

The standard six-cube is

[
V(Q_6)=mathbb F_2^6,qquad
xsim y iff d_H(x,y)=1.
]

It has:

- 64 vertices;
- degree 6 at every vertex;
- 192 undirected edges;
- bipartition into 32 even- and 32 odd-parity vertices;
- diameter 6;
- 6 edge-disjoint shortest paths between antipodal vertices (one for each ordering of the six coordinate flips).

Its adjacency operator is

[
A=sum_{j=1}^{6} X_j,
]

where (X_j) flips coordinate (j). This is a mathematical adjacency/walk generator. It is not, without a hardware mapping, a claim that the six (X_j) terms are simultaneously available as physical network links.

For the standard continuous-time walk, the coordinate flips commute. Thus the propagator factorizes as

[
e^{-itA}=igotimes_{j=1}^{6}e^{-itX_j}.
]

At (t=pi/2), the evolution is proportional to the global bit-complement (antipodal) permutation. This exact identity is a useful graph-walk fact. It is not a repeater protocol, a noise-resilient transfer guarantee, or an entanglement-distribution rate.

## 3. Network interpretation to test

Treat vertices as network nodes and edges as elementary quantum links. This is a proposed abstraction, not a description of a deployed network.

Candidate questions:

1. **Routing:** compare shortest-path routing, path diversity, congestion, and edge-disjoint route selection.
2. **Entanglement distribution:** compare direct edge-pair generation followed by swapping against multipartite or graph-state preparation.
3. **Scheduling:** use the six coordinate directions as edge colours; test whether parallel operations are actually disjoint and hardware-compatible.
4. **Fault tolerance:** quantify the effect of edge loss, node failure, memory decoherence, and imperfect Bell-state measurements.
5. **Transport:** compare discrete-time routing, continuous-time walks, and explicit repeater protocols under the same channel model.

A graph path of length (d) only gives a hop count. It does not determine end-to-end fidelity, secret-key rate, latency, or success probability.

## 4. Q6's BBGN/Fano refinement is a separate layer

The repository also uses the structured state labelling

[
mathbb F_2^3oplusmathbb F_2^3
]

with the (1+7+7+49) partition. The 49 mixed pairs can be refined by the canonical Fano pairing into 21 incident and 28 nonincident flags.

This refinement is geometrically meaningful for the Fano programme, but it must not automatically be treated as an equitable quotient or invariant sector decomposition of the standard cube adjacency.

PR #110 explicitly audits the commutators of the corresponding sector projectors with the adjacency and tests equitability. Its key methodological distinction is important: exact antipodal transfer of the standard cube does not imply that the coarse (1+7+7+49) cells, or the refined (1+7+7+21+28) cells, are invariant under that walk. The audit's CI evidence must be checked before upgrading its computational claims.

PR #111 studies a different, Fano-compatible Hamiltonian assembled from incidence data and line graphs. It is a candidate structured Hamiltonian, not the standard (Q_6) adjacency. Any physical interpretation or state-transfer claim for it requires its own spectral and dynamical analysis.

## 5. Proposed benchmark

Use reproducible graph instances and compare:

- shortest-path baseline;
- coordinate-ordered routing;
- randomized routing;
- edge-disjoint multipath routing;
- Fano-aware routing (only where the Fano incidence labels are actually used by the task).

For each topology and workload, report:

- hop count and route stretch;
- maximum and mean edge load;
- number of edge-disjoint routes;
- link generation probability and rate;
- memory lifetime and storage cost;
- swapping success probability;
- end-to-end fidelity and delivery probability;
- classical-control latency.

The network model must explicitly specify whether links are deterministic, heralded, lossy, noisy, memory-limited, or subject to adversarial control. Do not compare algorithms under different channel assumptions.

## 6. Experiments and acceptance criteria

**Stage A — exact graph audit**
- Construct (Q_6) from bit strings.
- Verify 64 vertices, 192 edges, degree 6, bipartition, diameter, and antipodal pairing.
- Verify the adjacency spectrum and antipodal propagator identity exactly or symbolically.

**Stage B — routing simulation**
- Define source/destination demand distributions.
- Compare routing strategies with fixed traffic and channel parameters.
- Include seeds, source data, and confidence intervals.

**Stage C — quantum-network simulation**
- Add link generation, entanglement swapping, memory decoherence, and realistic failure models.
- Report fidelity and rate separately.
- Compare against standard topologies (line, ring, grid, random regular graph) at matched node/edge budgets.

**Stage D — hardware mapping**
- Map abstract nodes and links to a specified platform.
- Account for connectivity, control, calibration, memory, and classical signalling.
- Only then make architecture-efficiency claims.

## 7. Evidence ledger

| Claim | Status | Boundary |
|---|---|---|
| (Q_6) has 64 vertices and 192 edges | PROVED | Definition of the standard six-cube |
| (Q_6) is 6-regular, bipartite, diameter 6 | PROVED | Graph-theoretic |
| Standard cube adjacency has exact antipodal transfer at (t=pi/2) | PROVED | Ideal continuous-time graph walk |
| Fano cells are invariant under standard cube adjacency | OPEN / not to be assumed | PR #110 audits an obstruction |
| Q6 improves quantum-network throughput or fidelity | OPEN | Requires a channel and repeater model |
| Q6 is a fault-tolerant network architecture | OPEN | No fault-tolerance construction supplied |
| Fano-compatible Hamiltonian realizes useful network transport | OPEN | Separate spectral/dynamical analysis required |

## 8. References and project records

- [PR #110 — exact hypercube quantum-network and Fano-sector audit](https://github.com/fabianleonaressi95/BBGN-Research/pull/110).
- [PR #111 — Fano-compatible Hamiltonian and vesica-triphase bridge](https://github.com/fabianleonaressi95/BBGN-Research/pull/111).
- [ITU-T FG QIT4N D2.4 — Quantum key distribution network transport technologies](https://www.itu.int/dms_pub/itu-t/opb/fg/T-FG-QIT4N-2021-D2.4-PDF-E.pdf): network transport context and separation of quantum and classical channels.

**Change log:** 2027-01-01 — initial dossier. Graph identities are separated from network engineering claims.
