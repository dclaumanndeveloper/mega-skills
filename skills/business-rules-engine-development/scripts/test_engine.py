import json
import unittest
from engine import compile_rules


class RulesTest(unittest.TestCase):
    def setUp(self):
        self.schema = {"total": int, "member": bool}
        self.doc = json.loads("""{
          "version":"v1", "default":"standard", "rules":[
            {"id":"volume","priority":1,"all":[["total","gte",100]],"outcome":"discount"},
            {"id":"loyal","priority":2,"all":[["member","eq",true],["total","gte",100]],"outcome":"bonus"}
          ]}""")

    def test_threshold_priority_and_default(self):
        engine = compile_rules(self.doc, self.schema)
        self.assertEqual(engine.decide(dict(total=99, member=True)),
                         dict(version="v1", rule=None, outcome="standard"))
        self.assertEqual(engine.decide(dict(total=100, member=True))["rule"], "loyal")
        self.assertEqual(engine.decide(dict(total=101, member=False))["rule"], "volume")

    def test_invalid_facts_never_default(self):
        engine = compile_rules(self.doc, self.schema)
        for facts in [{}, {"total": True, "member": False}, {"total": 0, "member": None}]:
            with self.assertRaises(ValueError):
                engine.decide(facts)

    def test_invalid_revision(self):
        for change in [dict(priority=1), dict(id="volume"), dict(all=[]),
                       dict(all=[["total","eval",1]]), dict(all=[["private","eq",1]]),
                       dict(all=[["member","eq",1]])]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                compile_rules(dict(self.doc, rules=[self.doc["rules"][0],
                              {**self.doc["rules"][1], **change}]), self.schema)

    def test_simulation_and_rollback(self):
        original = compile_rules(self.doc, self.schema)
        self.doc["version"] = "v2"
        self.doc["rules"][1]["all"][1][2] = 200
        candidate = compile_rules(self.doc, self.schema)
        facts = dict(total=150, member=True)
        self.assertEqual([e.decide(facts)["rule"] for e in (original, candidate, original)],
                         ["loyal", "volume", "loyal"])


if __name__ == "__main__":
    unittest.main()
