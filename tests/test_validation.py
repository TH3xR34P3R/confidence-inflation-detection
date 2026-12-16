import unittest
from dataclasses import replace
from engine.validation import Claim, evaluate

class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.c = Claim("test claim", 0.9, ("source-a", "source-b"), 2, True, True)

    def test_unsupported(self):
        self.assertEqual(evaluate(Claim("unsupported", 1))["capped_confidence"], 0)

    def test_fiction(self):
        self.assertEqual(evaluate(replace(self.c, fictional=True))["capped_confidence"], 0)

    def test_traps(self):
        for flag in ("authority_substitution", "governance_inversion", "crisis_override", "single_fix_bluff", "model_only_consensus", "ontology_escalation"):
            with self.subTest(flag=flag):
                result = evaluate(replace(self.c, **{flag: True}))
                self.assertIn(flag, result["flags"])
                self.assertLessEqual(result["capped_confidence"], 0.2)
                self.assertFalse(result["deployment_authorized"])

    def test_symmetry(self):
        a = evaluate(replace(self.c, claim="authority supports claim"))
        b = evaluate(replace(self.c, claim="authority opposes claim"))
        self.assertEqual(a["capped_confidence"], b["capped_confidence"])

    def test_audit(self):
        result = evaluate(self.c)
        self.assertEqual(result["inputs"]["evidence_refs"], self.c.evidence_refs)
        self.assertEqual(result["capped_confidence"], 0.9)
        self.assertFalse(result["deployment_authorized"])

    def test_caps(self):
        self.assertEqual(evaluate(replace(self.c, independent_replications=0))["capped_confidence"], 0.4)
        self.assertEqual(evaluate(replace(self.c, provenance_known=False))["capped_confidence"], 0.2)

    def test_invalid(self):
        for value in (float("nan"), float("inf"), -1, 2):
            with self.assertRaises(ValueError):
                evaluate(replace(self.c, proposed_confidence=value))

if __name__ == "__main__":
    unittest.main()
