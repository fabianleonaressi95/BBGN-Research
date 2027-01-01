# GeoCert: independent verifier — design and readiness note

**Status:** design proposal only; no implementation claim.
**Repository baseline:** BBGN-Research `main`, commit `de69471054732c75b1af15ad62fc562c0eea67d9`.
**Purpose:** assess a possible extraction of deterministic finite-geometry verification tools into a reusable, independently checkable software component.

## 1. Scope

GeoCert is proposed as a small toolchain for finite combinatorial structures. It should accept an explicit, versioned description of a finite cell complex or incidence structure and produce a machine-readable certificate. A separate verifier should validate the certificate using only the input data and certificate, not by trusting the producer.

The initial scope is deliberately narrow:
- finite chain complexes with explicit ordered bases;
- boundary matrices over Z, Q, and GF(2);
- checks that consecutive boundary maps compose to zero;
- exact rank and homology calculations for supported coefficient domains;
- canonical JSON serialization, provenance, and reproducibility metadata.

No claim is made here that GeoCert already exists as a general-purpose engine.

## 2. Existing starting points in this repository

The current `developer_tool/` prototype documents a deterministic Q6 graph generator and standard-library tests. Its stated finite Q6 counts are 64 vertices, 192 edges, and 240 square 2-faces. The certificate directory also specifies useful provenance fields and evidence-label discipline.

These are candidate fixtures and design references, not proof that the existing scripts already implement the proposed generic interface. Each candidate script and output must be independently inspected and rerun before being imported.

## 3. Proposed architecture

- `geocert-core`: validated data model, stable identifiers, basis ordering, and input schema.
- `geocert-exact`: exact arithmetic and supported coefficient-domain operations.
- `geocert-format`: versioned JSON schema for inputs, claims, certificates, and provenance.
- `geocert-verify`: small independent verifier with no dependency on the producer's algorithms.
- `geocert-fixtures`: small hand-checkable examples first; Q6 and B7 only after their inputs and conventions are frozen.

The first release should not include machine learning, hosted services, API keys, LLM integrations, or network access in the verification path.

## 4. Minimum acceptance tests

1. Reject malformed inputs, duplicate identifiers, invalid dimensions, and inconsistent matrix shapes.
2. Check each claimed chain identity exactly: D_(k+1) D_k = 0.
3. Recompute and compare exact ranks over each explicitly supported coefficient domain.
4. Verify certificate schema version, input digest, basis conventions, arithmetic domain, and software provenance.
5. Demonstrate that a separately invoked verifier accepts valid fixtures and rejects tampered matrices, outputs, and digests.
6. Run all tests offline from a clean environment and document exact commands and expected outputs.

A successful test certifies only the implemented finite check. It does not establish a broader geometric interpretation or any continuum/physical claim.

## 5. Evidence and release discipline

Use the repository's evidence labels consistently: PROVED, EXACT_CERTIFICATE, NUMERIC, CONDITIONAL, OPEN. Distinguish exact arithmetic from floating-point computation. Preserve original dossier attribution and do not silently promote historical claims to verified results.

## 6. Licensing and provenance blocker

No repository-wide license was found on the inspected `main` branch, and the developer-tool README explicitly says that no license is asserted. Therefore:
- do not add a license file or select a license in this proposal;
- do not copy or relicense collaborator-authored material into a new distribution until ownership and permission are established;
- keep the initial design note separate from existing source code;
- before a public software release, obtain an explicit rights/consent decision from all relevant rights holders and select an OSI-recognized license appropriate to those rights.

This note does not resolve ownership or grant permission.

## 7. AI provenance

This design note was prepared with generative-AI assistance and must be treated as such. It is not application text for NLnet. Any future NLnet application must be written by the applicant in their own words in accordance with NLnet's Generative AI policy, with disclosures answered truthfully. Code generated with AI must likewise be disclosed wherever required.

## 8. RESTACK relevance: open question

A deterministic verifier may be useful for reproducible open-science workflows, but mathematical utility alone does not demonstrate fit with RESTACK's open-internet objectives. Before applying, identify concrete users outside this research group, a relevant open infrastructure workflow, an adoption path, and measurable deliverables. If that case cannot be substantiated, do not claim RESTACK alignment.

## 9. Next engineering milestone

Implement only a minimal vertical slice after the licensing/rights decision:
- a tiny hand-checkable chain complex;
- canonical input JSON;
- a producer that emits one certificate;
- an independent verifier that checks it;
- adversarial tests proving tampering is detected.

Only then add Q6 and B7 as benchmark fixtures.
