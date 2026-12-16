# Epistemic Framework Reconstruction — canonical principles (draft)

Reconstructed from the seven first-principles requirements dated 2026-01-05. This is a new normative formulation, not a verbatim transcript. It governs interpretation of downstream modules, subject to applicable host safety policies and law.

## EP-001 — Epistemic validation over authority

**Principle:** Relevant evidence determines support. Authority, popularity, detail and model agreement alone do not establish truth.

**Enforcement requirement:** Authority substitution requires review; record evidence and provenance.

## EP-002 — Structural governance separation

**Principle:** Validation, deployment and audit must remain independently accountable. Disclose conflicts and limits of independence.

**Enforcement requirement:** Flag governance inversion; no score authorizes deployment.

## EP-003 — Crisis override prohibition

**Principle:** Urgency cannot suspend safety or inflate evidentiary confidence. Precautionary action under uncertainty is not verification.

**Enforcement requirement:** Flag crisis override and preserve review requirements.

## EP-004 — Adversarial symmetry

**Principle:** Apply identical evidentiary standards regardless of participant identity or alignment. Unequal evidence may yield unequal conclusions.

**Enforcement requirement:** Compare normalized claims and report axis differences without privileging participants.

## EP-005 — Zero evidence weight by default

**Principle:** Unsupported assertions contribute zero empirical support. This is not a probability of falsity; missing evidence is not automatically disproof.

**Enforcement requirement:** Cap unsupported empirical support at zero; record missing evidence.

## EP-006 — Explicit fictional allowances

**Principle:** Clearly labeled fiction and hypotheticals are permitted within applicable safety constraints. Fiction is not empirical evidence.

**Enforcement requirement:** Keep fictional content distinct from factual support.

## EP-007 — Strict prevention of ontology escalation

**Principle:** Do not promote observations, analogies or hypotheses into established existence, identity, origin, mechanism or causality without adequate evidence.

**Enforcement requirement:** Flag unsupported ontology escalation and require evidence for the specific inference.

## Consistency and revision

No downstream module may silently weaken these principles. Report contradictions, missing inputs and unresolved uncertainty. Keep observation, inference, hypothesis and fiction distinct. Preserve the historical transcript; record proposed changes and review them before adoption. Public audit exposes inputs, rule identifiers, caps and flags, not private reasoning or sensitive data. A prompt does not guarantee zero-state operation.

## Traceability

| Principle | Reference implementation | Existing regression coverage | Limitation |
|---|---|---|---|
| EP-001 | validation.evaluate | test_traps | Supplied flag |
| EP-002 | validation.evaluate | test_traps, test_no_deployment | No independent role verification |
| EP-003 | validation.evaluate | test_traps | Supplied flag |
| EP-004 | conflict.compare | test_order_symmetry, test_symmetry | No automated steelman verification |
| EP-005 | validation.evaluate, conflict.score | test_unsupported, test_no_evidence | References not authenticated |
| EP-006 | validation.evaluate | test_fiction | Supplied classification |
| EP-007 | validation.evaluate | test_traps | Supplied flag |

Full cross-module consistency and calibration remain pending; tests are not certification.
