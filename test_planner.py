import io
import unittest
from planner import FIELDS, load, plan


class Forecast(unittest.TestCase):
    row = dict(zip(FIELDS, 'North A 75 15 0 48 90 120 150'.split()))

    def test_round_up(self):
        self.assertEqual(plan(self.row)[2:], ['120.00', 60, 120, 60, 2, 96])

    def test_exact_cover(self):
        self.assertEqual(plan(self.row, 15)[-1], 0)

    def test_inbound(self):
        self.assertEqual(plan(dict(self.row, incoming=12))[-1], 48)

    def test_invalid_size(self):
        with self.assertRaises(ValueError):
            plan(dict(self.row, cases_per_pallet=0))

    def test_duplicate(self):
        with self.assertRaisesRegex(ValueError, 'duplicate'):
            load(io.StringIO(','.join(FIELDS)+'\n'+(','.join(self.row.values())+'\n')*2), 30)
