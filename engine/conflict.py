"""Symmetric comparison of annotated evaluations, not a truth adjudicator."""
from dataclasses import dataclass
from math import isfinite
from itertools import combinations

AXES = ("origin", "replication", "narrative", "detail", "adversarial", "temporal")

@dataclass(frozen=True)
class Position:
    participant: str
    claim_id: str
    claim_text: str
    axes: dict
    evidence: tuple = ()
    traps: tuple = ()
    steelman: float | None = None
    red_team: float | None = None
    fictional: bool = False

def score(p):
    if set(p.axes) != set(AXES):
        raise ValueError("All six rubric axes required")
    values = list(p.axes.values())
    values += [v for v in (p.steelman, p.red_team) if v is not None]
    if any(not isfinite(v) or not 0 <= v <= 1 for v in values):
        raise ValueError("Scores must be finite in [0,1]")
    a = p.axes
    caps = {"maximum": 1.0}
    for axis, threshold, cap in (("origin", .3, .3), ("replication", .3, .4),
                                 ("adversarial", .3, .5), ("narrative", .3, .6)):
        if a[axis] <= threshold:
            caps[axis] = cap
    if a["origin"] - a["detail"] >= .3:
        caps["detail_mismatch"] = .6
    if p.traps:
        caps["trap_review"] = .2
    if not p.evidence or p.fictional or set(p.traps) & {"ontology_escalation", "model_only_consensus"}:
        caps["unsupported"] = 0.0
    base = sum(a[k] for k in AXES) / len(AXES)
    return {"axes": dict(a), "base": base, "caps": caps,
            "score": min(base, *caps.values()), "deployment_authorized": False}

def compare(positions):
    ps = sorted(positions, key=lambda p: p.participant)
    if len(ps) < 2 or len({p.participant for p in ps}) != len(ps):
        raise ValueError("At least two distinct participants required")
    if len({(p.claim_id, p.claim_text) for p in ps}) != 1:
        raise ValueError("Normalize claim scope before comparison")
    scores = {p.participant: score(p) for p in ps}
    deltas = {k: max(p.axes[k] for p in ps) - min(p.axes[k] for p in ps) for k in AXES}
    traps = set().union(*(set(p.traps) for p in ps))
    types = {}
    if max(deltas["origin"], deltas["replication"]) >= .3:
        types["A"] = "Compare primary data and independently replicate."
    if all(set(p.evidence) == set(ps[0].evidence) for p in ps) and max(deltas.values()) >= .3:
        types["B"] = "Inspect scoring differences; weighting disagreement is only a candidate."
    if deltas["narrative"] >= .3:
        types["C"] = "Review narrative pressure and trace evidence."
    if "governance_inversion" in traps:
        types["D"] = "Independently investigate reported governance conflict."
    if all(p.axes["origin"] <= .3 and p.axes["replication"] <= .3 for p in ps):
        types["E"] = "Obtain primary evidence and independent replication."
    quality = {p.participant: None if p.steelman is None or p.red_team is None
               else (p.steelman + p.red_team) / 2 for p in ps}
    known = [v for v in quality.values() if v is not None]
    if len(known) == len(ps) and max(known) - min(known) >= .3:
        types["F"] = "Review asymmetric critique quality; do not infer factual truth."
    return {"claim_id": ps[0].claim_id, "claim_text": ps[0].claim_text,
            "participants": scores, "axis_deltas": deltas, "conflict_types": sorted(types),
            "evidence_needed": types, "traps": sorted(traps), "integrity_indicators": quality,
            "shared_confidence_ceiling": min(s["score"] for s in scores.values()),
            "deployment_authorized": False,
            "limitations": "Candidate classifications from supplied annotations; no independent verification."}
