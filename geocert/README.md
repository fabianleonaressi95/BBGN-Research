# GeoCert 0.1.0 — minimal vertical slice

This is an experimental, standard-library-only prototype for exact certificates of small finite chain complexes. It is not yet a general geometry platform and is not yet licensed for redistribution. The initial implementation was produced with generative-AI assistance and requires human review; this provenance must be disclosed wherever relevant.

## Run

From the repository root:

```sh
python -m geocert.producer geocert/examples/filled_triangle.json -o /tmp/triangle.cert.json
python -m geocert.verify geocert/examples/filled_triangle.json /tmp/triangle.cert.json
python -m unittest geocert.tests.test_geocert -v
```

The fixture is a filled triangle. Over Q, its boundary ranks are 2 and 1, and its Betti numbers are (1,0,0). The producer emits a SHA-256 digest of canonical input JSON, exact boundary ranks, chain identities, and Betti numbers. The verifier is a separate module and does not import the producer.

Supported coefficient domains in this prototype: Q (rational rank) and GF2. Matrix entries in the input are integers; for GF2 they are reduced modulo two.

## Certificate limits

The verifier independently recomputes the digest, dimensions, ranks, chain identities, and Betti numbers. It checks a finite algebraic claim for the supplied matrices only. It does not certify geometric realization, orientability, continuum limits, physical interpretation, or claims outside the input.

This first slice is intentionally small. Before using it for Q6 or B7, add adversarial tests, freeze canonical basis conventions, and review the format. No repository-wide license is asserted; do not redistribute or relicense until rights and licensing are resolved.
