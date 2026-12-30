# Computational certificates and audits

This directory stores reproducible computational evidence associated with individual dossiers.

## Required certificate record

Each certificate must state:

- dossier ID and exact claim being tested;
- mathematical object and canonical basis/order conventions;
- exact input data and parameter values;
- algorithm and software/version;
- whether arithmetic is exact (integer/rational/finite field) or floating-point;
- complete output, exit status, and reproducibility command;
- limitations and claims that the certificate does not establish.

## Evidence discipline

- **EXACT_CERTIFICATE** is reserved for a finite or symbolic check whose inputs and outputs are exact and reproducible.
- **NUMERIC** is reserved for floating-point or empirical evidence.
- A passing CI job certifies only the tests it actually ran; it does not certify unstated mathematical conclusions.
- Do not use a numerical eigenvalue as an exact positivity proof without a separate exact argument or certified bound.

Certificates must be linked to a dossier and must never silently change the status of an original-source theorem.