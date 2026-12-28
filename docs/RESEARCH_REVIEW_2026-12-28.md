# Research review — 2026-12-28

This is a retrospective of recovered project discussions and research leads, not an exhaustive archive of daily briefings or an independent literature review. The existing [implementation order](IMPLEMENTATION_ORDER.md) remains authoritative.

| Lead | Existing foundation | Next acceptance gate |
| --- | --- | --- |
| Ranta/GF, Informath, sTeX | Controlled grammar, language packs, typed declaration realizations | Shared compositional recognition and generation; ambiguous cases retained (#128, #130) |
| Binding/substitution, CwF | Scoped.lean, Dependent.lean, native judgment codec | Explicit checked partial bridge between core and proof IR (#127) |
| Contract lenses, structural fidelity | Conservative local patch and round-trip checks | Preserve untouched source and distinguish occurrence, structural and type equality (#4, #7) |
| Candidate forests, ambiguity | Scoped candidate graph and bounded search | Preserve alternatives under edits; cold/incremental equivalence |
| Lean traces, proof provenance, FaithAlign | Native extraction and InfoTree | Separate observed term references from source observations; never infer necessity from occurrence (#129) |
| Informath, Naproche, proof discourse | Bounded deterministic reading and recursive proof IR | Reviewed assertion-level inference and explicit opaque regions (#129) |
| Faithfulness Gap, LeanReviewBench, external formalization coverage discussion (Dec 27) | Lean checks and axiom audit | Independently supplied intended statements and human-reviewed definition correspondence; report uncovered claims |
| Mathlib, Tychonoff, RH, Boolean Fourier outreach | Existing fixtures and proposed paired benchmark | Held-out cases, independent reference explanations, source-linked review |

## First implementation increment

PR #179 adds paired evidence collection, native statement comparison and separate observed-reference indexes for term and source evidence. Evidence identifiers are case-local. The reference index is not a logical dependency graph or a proof-method classifier. A negative definitional equality result is not logical inequivalence. Reference explanations must remain independent of extraction.

## Evaluation dimensions

Record separately: Lean validity and axioms; statement correspondence; proof-route fidelity; evidence coverage and unresolved regions; human readability; edit consistency. Do not combine these into a single unvalidated score. For statement correspondence to informal mathematics, human review is necessary even when a formal target comparison succeeds.

## Remaining work

Prioritize existing #127–130 and #4/#7 rather than duplicate subsystems. Add a real paired finite-sum fixture after obtaining the researcher's source and independent explanations. Test source/term provenance and assertion-level recovery before expanding automatic narration. Verify exact-head CI before merging. No external code or data imported.
