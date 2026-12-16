"""Deterministic reference implementation of the public core rules."""
from dataclasses import dataclass, asdict
from math import isfinite

@dataclass(frozen=True)
class Claim:
    claim: str
    proposed_confidence: float
    evidence_refs: tuple[str, ...] = ()
    independent_replications: int = 0
    provenance_known: bool = False
    adversarial_review: bool = False
    authority_substitution: bool = False
    governance_inversion: bool = False
    crisis_override: bool = False
    single_fix_bluff: bool = False
    model_only_consensus: bool = False
    ontology_escalation: bool = False
    fictional: bool = False

def evaluate(c: Claim) -> dict:
    """Evaluate supplied annotations; does not authenticate evidence or detect flags from prose."""
    if not c.claim.strip():
        raise ValueError("claim must not be empty")
    if not isfinite(c.proposed_confidence) or not 0 <= c.proposed_confidence <= 1:
        raise ValueError("confidence must be finite and within [0, 1]")
    if type(c.independent_replications) is not int or c.independent_replications < 0:
        raise ValueError("replications must be a nonnegative integer")
    if any(not isinstance(ref, str) or not ref.strip() for ref in c.evidence_refs):
        raise ValueError("evidence references must be nonempty strings")
    caps = {"maximum": 1.0}
    flags = [name for name in (
        "authority_substitution", "governance_inversion", "crisis_override",
        "single_fix_bluff", "model_only_consensus", "ontology_escalation"
    ) if getattr(c, name)]
    if c.fictional or not c.evidence_refs or c.model_only_consensus:
        caps["no_empirical_support"] = 0.0
    if not c.provenance_known:
        caps["unknown_provenance"] = 0.2
    if c.independent_replications < 2:
        caps["limited_replication"] = 0.4
    if not c.adversarial_review:
        caps["unreviewed"] = 0.7
    if flags:
        caps["structural_review_required"] = 0.2
    if c.ontology_escalation:
        caps["unsupported_ontology"] = 0.0
    ceiling = min(caps.values())
    return {
        "inputs": asdict(c), "caps": caps, "flags": flags,
        "confidence_ceiling": ceiling,
        "capped_confidence": min(c.proposed_confidence, ceiling),
        "review_required": bool(flags) or ceiling < 1,
        "deployment_authorized": False,
        "limitations": "Caller-supplied annotations; illustrative caps, not probabilities or verified evidence.",
    }
