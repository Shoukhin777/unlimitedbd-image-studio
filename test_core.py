# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import patch
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_count(self):
        self.assertEqual(run(E)["count"],2)
    def test_prompt(self):
        self.assertEqual(run(E)["jobs"][0]["request"]["prompt"]["1"]["inputs"]["text"],"A geometric cube")
    def test_seed(self):
        self.assertEqual(run(E)["jobs"][1]["request"]["prompt"]["2"]["inputs"]["seed"],43)
    def test_unchanged(self):
        d=copy.deepcopy(E);run(d);self.assertEqual(d,E)
    def test_duplicate(self):
        self.assertRaises(ValueError,run,dict(E,variations=E["variations"]*2))
    def test_selector(self):
        d=copy.deepcopy(E);d["workflow"]["1"]["class_type"]="Unknown";self.assertRaises(ValueError,run,d)
