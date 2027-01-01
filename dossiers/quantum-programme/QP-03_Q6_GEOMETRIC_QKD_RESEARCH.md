# QP-03 — Q6 geometry and quantum key distribution: an exploratory research programme

**Programme:** Q6-QKD  
**Status:** EXPLORATORY / OPEN — no protocol or security proof is claimed

## 1. Purpose and strict distinction

Quantum key distribution (QKD) is a cryptographic protocol for establishing a shared secret key between authenticated parties using quantum communication and classical post-processing. It is not the same problem as compiling a circuit, nor is it equivalent to distributing arbitrary quantum states through a network.

This dossier asks whether Q6 geometry can help organize a QKD protocol or a QKD network. It does not propose that a hypercube by itself creates secrecy. It does not claim a new QKD protocol, a key rate, or information-theoretic security.

The central requirement is:

> Any Q6-based design must inherit a complete security proof for its precisely specified protocol and implementation model. Geometric elegance or numerical performance cannot replace that proof.

## 2. Established QKD architecture

A conventional prepare-and-measure protocol has at least:

1. state preparation and basis/bit choices;
2. transmission through a quantum channel;
3. measurement by the receiver;
4. authenticated public discussion and sifting;
5. parameter estimation;
6. error correction and verification;
7. privacy amplification;
8. final composable security statement.

Entanglement-based protocols instead distribute entangled systems and infer secrecy from measured correlations, but they still require authenticated classical communication, parameter estimation, and privacy amplification.

The adversary model must be explicit. In standard security analyses, the quantum channel is generally treated as adversarially controlled; practical device assumptions and side channels must be stated rather than silently ignored.

## 3. Where Q6 could enter

The standard graph (Q_6) has 64 vertices and 192 edges. Its six coordinate directions could label:

- a finite set of routing directions or network-link classes;
- a schedule for selecting paths or distributing entangled pairs;
- a combinatorial design for assigning users, relays, or resources;
- a finite family of transformations to be tested as candidate encoding/measurement operations.

These are possible organizational roles only. A 64-vertex graph is not automatically a 64-state QKD alphabet; graph adjacency is not automatically a quantum channel; and a Fano incidence partition is not automatically a secure basis-selection rule.

A first study should compare a Q6-labelled implementation of an established protocol (for example, BB84 or an entanglement-based protocol) with a non-Q6 baseline. The protocol's quantum states, measurements, public communication, authentication, and proof must remain unchanged unless a new proof is supplied.

## 4. Candidate research questions

### QKD-1 — topology-only benefit

Can Q6 improve path selection, link scheduling, or network resource allocation for an already-secure point-to-point QKD primitive?

This is the lowest-risk starting point because the cryptographic protocol can remain fixed. Measure end-to-end key throughput, availability, path diversity, latency, and resource use under identical link models.

### QKD-2 — geometry-aware parameter estimation

Can Fano/Q6 symmetries organize parameter-estimation data or detect anisotropic channel behaviour?

Any reduction in the number of tested settings must be justified by a valid symmetry argument under the actual device and channel model. An assumed symmetry that an adversary can break is not a valid security shortcut.

### QKD-3 — new encoding or protocol

Can Q6 labels define a genuinely new prepare-and-measure or entanglement-based protocol?

This is the most ambitious and highest-risk direction. It requires a full specification of states, measurements, basis probabilities, sifting, authentication, finite-key analysis, error correction, privacy amplification, and a composable proof against the stated attack class. Security cannot be inferred from graph expansion, antipodal transfer, or Fano incidence.

## 5. Mandatory security model

Before proposing a protocol, specify:

- parties and trust assumptions;
- quantum channel model and adversary's allowed operations;
- whether attacks are collective or coherent/general;
- source model, including photon-number statistics and intensity randomization where relevant;
- detector model and side channels;
- authenticated classical channel and authentication-key assumptions;
- finite-size effects and parameter-estimation confidence bounds;
- correctness error (arepsilon_{mathrm{cor}});
- secrecy error (arepsilon_{mathrm{sec}});
- composable total security parameter and its composition rule;
- abort conditions and treatment of loss;
- network relay trust model (trusted relay, untrusted relay, or measurement-device-independent architecture).

A network-level claim must additionally analyze relay compromise, routing/control-plane manipulation, key management, and authentication between endpoints. Security of each optical link does not automatically imply security of the whole network.

## 6. Recommended staged programme

**Stage 0 — literature and protocol selection**
- Choose a mature reference protocol and a precise security proof.
- Record its assumptions and finite-key theorem.
- Select a network model (trusted-node, untrusted-relay, MDI, or entanglement-based).

**Stage 1 — topology-only simulation**
- Keep the cryptographic primitive fixed.
- Compare Q6 routing/scheduling with line, ring, grid, and conventional routing baselines.
- Report secure-key rate only using the reference protocol's proven rate formula and measured/simulated parameters.

**Stage 2 — symmetry audit**
- Determine which Q6/Fano transformations preserve the complete protocol, not merely the graph.
- Test source, detector, loss, and adversarial channels for symmetry breaking.
- Do not reduce parameter-estimation settings until the security proof validates the reduction.

**Stage 3 — new protocol, if justified**
- Define all states, POVMs, probabilities, announcements, and post-processing.
- Prove correctness and secrecy with finite-key effects.
- Include realistic implementation security and side-channel analysis.
- Seek independent review before making a security claim.

## 7. Evidence ledger

| Claim | Status | Boundary |
|---|---|---|
| Standard QKD requires quantum transmission plus authenticated classical post-processing | PROVED / established protocol architecture | Protocol dependent |
| Q6 supplies a 64-node, six-direction graph | PROVED | Pure graph theory |
| Q6 routing may help allocate network resources | OPEN | Must be benchmarked |
| Fano symmetry can reduce QKD parameter-estimation overhead | OPEN | Requires protocol-level proof |
| A Q6-labelled state set defines a secure QKD alphabet | OPEN | No states/POVMs/security proof specified |
| A Q6-QKD protocol is information-theoretically secure | NOT CLAIMED | No protocol or proof exists in this dossier |

## 8. Literature starting points

1. P. W. Shor and J. Preskill, “Simple Proof of Security of the BB84 Quantum Key Distribution Protocol,” *Physical Review Letters* 85, 441 (2000), [arXiv:quant-ph/0003004](https://arxiv.org/abs/quant-ph/0003004).
2. M. Tomamichel and A. Leverrier, “A largely self-contained and complete security proof for quantum key distribution” (2015), [arXiv:1506.08458](https://arxiv.org/abs/1506.08458). Useful for finite-resource and composable-security foundations.
3. “A Review of Security Evaluation of Practical Quantum Key Distribution System,” *Entropy* 24(2), 260 (2022), [doi:10.3390/e24020260](https://doi.org/10.3390/e24020260). Reviews practical device assumptions and implementation vulnerabilities.
4. “Implementation Security in Quantum Key Distribution,” *Advanced Quantum Technologies* (2024), [doi:10.1002/qute.202300380](https://doi.org/10.1002/qute.202300380). Reviews the gap between abstract proofs and deployed devices.
5. “On the Security of Quantum Key Distribution Networks,” *Quantum Reports* 5(4) (2023), [MDPI article](https://www.mdpi.com/2410-387X/7/4/53). Discusses network-level threat analysis, especially relay and conventional-network security.
6. ITU-T FG QIT4N, “Quantum key distribution network transport technologies,” [technical report D2.4 (2021)](https://www.itu.int/dms_pub/itu-t/opb/fg/T-FG-QIT4N-2021-D2.4-PDF-E.pdf).

The literature makes two points especially important for this project: practical device imperfections can invalidate assumptions used by idealized proofs, and network security requires analysis beyond the security of isolated point-to-point links. Therefore Q6 can initially be tested as a topology/scheduling layer while leaving the proven QKD primitive unchanged.

## 9. Non-claims and go/no-go rule

No secret-key rate, protocol novelty, device-independent security, unconditional security, or resistance to any attack is claimed.

**Go** to protocol design only after a topology-only benchmark shows a reproducible benefit and the proposed Q6 symmetry is shown to preserve the chosen protocol's assumptions.

**No-go** for any claim that a Q6/Fano construction itself guarantees secrecy, or that fewer routing settings imply security, without a complete independent proof.

**Change log:** 2027-01-01 — initial exploratory dossier with literature map and security checklist.
