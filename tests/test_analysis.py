import copy
import json
from pathlib import Path
import unittest
from src.analysis import assess
from src.core import InputError

FIXTURE = Path(__file__).resolve().parents[1] / 'data' / 'synthetic.json'


class AssessmentTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(FIXTURE.read_text(encoding='utf-8'))

    def test_deterministic(self):
        self.assertEqual(assess(self.data), assess(copy.deepcopy(self.data)))

    def test_unknown_root_field_rejected(self):
        self.data['unexpected'] = True
        with self.assertRaises(InputError):
            assess(self.data)

    def test_wrong_root_type_rejected(self):
        with self.assertRaises(InputError):
            assess([])

    def test_fixture_risk_findings(self):
        report = assess(self.data)
        self.assertEqual(report['high_risk_findings'], 2)
        self.assertEqual(len(report['findings']), 5)
        self.assertEqual(report['review_state'], 'remediation_required')

    def test_compliant_asset_is_ready_only_for_review(self):
        self.data['assets'].pop()
        self.assertEqual(assess(self.data)['review_state'], 'ready_for_human_review')

    def test_string_boolean_rejected(self):
        self.data['assets'][0]['logging'] = 'true'
        with self.assertRaises(InputError):
            assess(self.data)

    def test_negative_retention_rejected(self):
        self.data['assets'][0]['retention_days'] = -1
        with self.assertRaises(InputError):
            assess(self.data)

    def test_duplicate_asset_rejected(self):
        self.data['assets'].append(copy.deepcopy(self.data['assets'][0]))
        with self.assertRaises(InputError):
            assess(self.data)
