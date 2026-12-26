"""Regression tests for the bilingual catalog-coverage gate."""
import importlib.util
from pathlib import Path
import unittest

path = Path(__file__).resolve().parents[1] / "scripts" / "retrieval-eval.py"
spec = importlib.util.spec_from_file_location("retrieval_eval", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
validate = module.validate_coverage


def row(skill="alpha", lang="en", split="test", query="Find the relevant workflow"):
    return dict(skill=skill, lang=lang, split=split, query=query)


class CoverageTests(unittest.TestCase):
    def setUp(self):
        self.docs = {"alpha": {}, "beta": {}}
        self.rows = [
            row("alpha", "en"), row("alpha", "pt", query="Ajude no fluxo"),
            row("beta", "en", query="Check the export"),
            row("beta", "pt", query="Confira a exportação"),
        ]

    def test_complete(self):
        self.assertEqual(validate(self.docs, self.rows), (2, []))

    def test_new_skill_without_cases(self):
        n, errors = validate({**self.docs, "gamma": {}}, self.rows)
        self.assertEqual(n, 2)
        self.assertIn("sem caso test: gamma/en", errors)
        self.assertIn("sem caso test: gamma/pt", errors)

    def test_one_language_missing(self):
        n, errors = validate(self.docs, self.rows[:-1])
        self.assertEqual(n, 1)
        self.assertIn("sem caso test: beta/pt", errors)

    def test_dev_does_not_count(self):
        rows = self.rows[:-1] + [row("beta", "pt", "dev")]
        self.assertIn("sem caso test: beta/pt", validate(self.docs, rows)[1])

    def test_invalid_and_empty_rows(self):
        for bad in (row("beta", "xx"), row("beta", "pt", "train"),
                    row("beta", "pt", query="   "), row("unknown", "pt"),
                    {"skill": "beta", "lang": "pt", "split": "test"}):
            with self.subTest(bad=bad):
                n, errors = validate(self.docs, self.rows[:-1] + [bad])
                self.assertEqual(n, 1)
                self.assertEqual(len(errors), 2)

    def test_repeated_dev_test_prompt_rejected(self):
        duplicate = {**self.rows[0], "split": "dev", "query": "  Find  the relevant workflow  "}
        n, errors = validate(self.docs, self.rows + [duplicate])
        self.assertEqual(n, 2)
        self.assertTrue(any("pedido repetido" in e for e in errors))

    def test_no_catalog(self):
        self.assertTrue(validate({}, [])[1])


if __name__ == "__main__":
    unittest.main()
