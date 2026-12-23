import csv
import unittest
from pathlib import Path

from booking import booking_status


class BookingTests(unittest.TestCase):
    def test_cases(self):
        with Path(__file__).with_name("cases.csv").open(encoding="utf-8") as f:
            cases = list(csv.DictReader(f))
        self.assertEqual(len(cases), 8)
        for row in cases:
            with self.subTest(case=row["case"]):
                actual = booking_status(
                    row["already_booked"] == "1",
                    int(row["minutes_left"]),
                    int(row["places"]),
                )
                self.assertEqual(actual, row["expected"])
