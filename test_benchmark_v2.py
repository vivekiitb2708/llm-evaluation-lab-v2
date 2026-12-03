import unittest
from benchmark_v2 import cases, evaluate
class BenchmarkTests(unittest.TestCase):
    def test_count(self):
        self.assertEqual(len(cases()), 100)
        self.assertEqual(len({c["id"] for c in cases()}), 100)
    def test_perfect(self):
        d = cases()
        self.assertEqual(evaluate(d, {c["id"]: c["expected"] for c in d})["passed"], 100)
    def test_missing(self):
        self.assertEqual(evaluate(cases(), {})["cases"][0]["reason"], "missing")
    def test_wrong(self):
        self.assertEqual(evaluate(cases(), {"math-1":"wrong"})["passed"], 0)
    def test_unknown(self):
        with self.assertRaises(ValueError): evaluate(cases(), {"unknown":"x"})
    def test_type(self):
        with self.assertRaises(ValueError): evaluate(cases(), {"math-1":1})
    def test_strict(self):
        self.assertEqual(evaluate(cases(), {"instruction-1":"item1"})["passed"], 0)
    def test_categories(self):
        self.assertEqual(len(evaluate(cases(), {})["categories"]), 5)
