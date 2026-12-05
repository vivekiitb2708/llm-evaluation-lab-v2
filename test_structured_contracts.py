import unittest

from structured_contracts import score_contract,evaluate_contracts


class ContractTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(score_contract({"n":"integer","ok":"boolean"},'{"n":1,"ok":true}')["status"],"pass")

    def test_bool_is_not_int(self):
        self.assertEqual(score_contract({"n":"integer"},'{"n":true}')["wrong_types"],["n"])

    def test_missing_extra(self):
        r=score_contract({"n":"integer"},'{"extra":1}')
        self.assertEqual(r["missing_fields"],["n"])
        self.assertEqual(r["extra_fields"],["extra"])

    def test_invalid_json(self):
        for text in ('{"n":1,"n":2}','{"n":NaN}','{"n":1e999}','```json\n{}\n```'):
            self.assertEqual(score_contract({"n":"number"},text)["status"],"invalid_json")

    def test_version_and_missing(self):
        a=evaluate_contracts({"x":{"a":"number"}},{})
        b=evaluate_contracts({"x":{"a":"integer"}},{})
        self.assertNotEqual(a["contracts_sha256"],b["contracts_sha256"])
        self.assertEqual(a["cases"][0]["status"],"missing")
