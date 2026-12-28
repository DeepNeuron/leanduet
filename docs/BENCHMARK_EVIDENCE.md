# Comparing imported proof occurrences

For a trusted Lake checkout and an installed matching Lean toolchain, supply
two to four selectors in a JSON array. Each selector has only a unique
opaque label, a project-relative Lean path, a qualified theorem declaration
and the SHA-256 digest of the file bytes.

```sh
python scripts/benchmark_evidence.py PROJECT selectors.json initial.json
sha256sum initial.json
python scripts/proof_dependencies.py initial.json ports.json
```

Use a clean checkout. Both commands refuse to replace their output. Keep
labels and locations separate from reviewed answers. Archive the initial
file before comparing with a guide. Record the project's own commit,
manifest, exact build and comparison profile separately. The local server
also exposes POST /api/project-benchmark-evidence with a cases array. Only
the CLI adds the provenance envelope. Running Lean executes trusted code.

## Schema 2

The batch reuses project source validation and builds each distinct module
once. In the combined imported environment Lean checks declaration ownership,
collects transitive axioms, compares statement types with positional universe
alignment and exports the native recursive occurrence tree in compact form.
A negative statement comparison includes universe-arity mismatch. This says
nothing about logical inequivalence. The imported term and statement use the
existing structural codec, with metadata erased. The compact view stores the
whole term once, with inferred types at each proof occurrence. The ordinary
editable judgment projection and its decoder are unchanged.

A binding ID is scoped to a case and its introducing path. Numeric slots
only resolve references within the current stack. Follow a body edge to
extend that stack. In particular, sibling bodies can have the same slot and
printed name. Source local observations have no cross-channel binding ID.
A term reference is populated only for a native constant head. Both a head
occurrence and its application may mention it. The index is not a use count.

Depth, occurrence, encoding, timeout and byte limits are recorded by the
CLI. A failed compact projection leaves its reason and the independent
source evidence when available. A batch error, timeout or malformed source
is a failed submission. Never infer absence from missing data. InfoTree
re-elaboration runs separately for each selected command. Block IDs group
identical nonempty half-open UTF-8 ranges inside that command. Raw wrappers
may repeat or be opaque. They are not independent corroboration.

## Proof ports v1

The second command follows proof-valued inputs, including function heads
and indexed implicit arguments. A constant head is retained on its application.
Proof-valued let and checked letFun introductions point to one producer.
Uses keep separate evidence paths. The witness table records these links.
An assumption can be in the telescope, occur anywhere in the body (including
types), appear directly at an application or propagate through a chain.
Free proof inputs follow only these proof ports, discharging lambda binders.
An unused local proof may occur in the term without supporting the result.
Non-proof arguments, dependent object definitions and their identities stay
in the native complement. This graph alone is not a lossless representation.

No proof is synthesized. The graph retains administrative inferences,
instances and transports. Its scope and use discipline correspond to
context extension and cut in the dependent model, without a proof of a
general lowering law. Candidate blocks record co-occurrence of exact global
references in non-opaque observations. Even a unique candidate cannot
establish local attribution. Script ablation, logical necessity, assertion
normalization and human review require separate evidence.
