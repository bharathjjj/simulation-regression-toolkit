import unittest
from tool import compare

class RegressionTests(unittest.TestCase):
    def test_tolerance(self):
        records = compare({'a': 100}, {'a': 100.5}, 0, 0.01)
        self.assertEqual(records[0]['status'], 'pass')
    def test_zero_reference(self):
        self.assertEqual(compare({'a': 0}, {'a': 0.2}, 0.1, 0)[0]['status'], 'fail')
    def test_missing_and_unexpected(self):
        records = compare({'a': 1}, {'b': 1}, 0, 0)
        self.assertEqual([r['status'] for r in records], ['missing', 'unexpected'])
    def test_invalid_tolerance(self):
        with self.assertRaises(ValueError):
            compare({'a': 1}, {'a': 1}, -1, 0)
