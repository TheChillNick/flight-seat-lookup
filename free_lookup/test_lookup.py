import unittest

from lookup import LAYOUTS, flight_chart, ryanair_lookup


class LookupTest(unittest.TestCase):
    def test_published_capacities(self):
        for code, capacity in [("738", 189), ("7M8", 197), ("320", 180)]:
            layout = LAYOUTS[code]
            with self.subTest(aircraft=code):
                self.assertEqual(sum(len(layout.letters(r)) for r in range(1, 36)), capacity)

    def test_aircraft_specific_seats(self):
        for code, seat, result in [
            ("738", "1D", "does not exist"), ("738", "33F", "33F — window side"),
            ("738", "02C", "2C — aisle"),
            ("7M8", "13", "does not exist"), ("320", "13C", "13C — aisle"),
            ("7M8", "27E", "outer seat"), ("7M8", "28F", "does not exist"),
            ("7M8", "28C", "28C — aisle"), ("7M8", "31E", "31E — middle"),
            ("738", "11A", "view may be obstructed"), ("320", "31A", "does not exist"),
        ]:
            with self.subTest(aircraft=code, seat=seat):
                self.assertIn(result, ryanair_lookup(code, seat))

    def test_row_lookup_and_formatting(self):
        row = ryanair_lookup("7m8", " 28 ")
        self.assertIn("28B — outer seat", row)
        self.assertIn("28D — aisle", row)
        self.assertNotIn("28F —", row)
        with self.assertRaises(ValueError):
            ryanair_lookup("738", "18FF")

    def test_public_flight_link(self):
        for raw, flight in [(" fr 2473 ", "FR2473"), ("6e-123", "6E123"), ("U2123A", "U2123A")]:
            self.assertIn("https://flightseatmap.com/flights/" + flight + "\n", flight_chart(raw))
        for raw in ["1234", "../bad", "FR123456", "FR12?x=y", ""]:
            with self.assertRaises(ValueError):
                flight_chart(raw)


if __name__ == "__main__":
    unittest.main()
