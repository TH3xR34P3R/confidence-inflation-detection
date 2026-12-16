import unittest
from dataclasses import replace
from engine.conflict import AXES, Position, compare, score

class ConflictTests(unittest.TestCase):
    def setUp(self):
        self.a = Position("A", "1", "claim", dict.fromkeys(AXES, .8), ("source",))
        self.b = replace(self.a, participant="B", axes=dict.fromkeys(AXES, .2))

    def test_order_symmetry(self):
        self.assertEqual(compare([self.a,self.b]), compare([self.b,self.a]))

    def test_ceiling(self):
        self.assertLessEqual(compare([self.a,self.b])["shared_confidence_ceiling"], .2 + 1e-9)

    def test_scope(self):
        with self.assertRaises(ValueError):
            compare([self.a,replace(self.b,claim_text="different")])

    def test_unknown_quality(self):
        self.assertIsNone(compare([self.a,self.b])["integrity_indicators"]["A"])

    def test_no_evidence(self):
        self.assertEqual(score(replace(self.a,evidence=()))["score"],0)

    def test_no_deployment(self):
        self.assertFalse(compare([self.a,self.b])["deployment_authorized"])
