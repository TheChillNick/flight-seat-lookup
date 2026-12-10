#!/usr/bin/env python3
"""Free public flight charts and offline Ryanair seat positions."""

import argparse
from dataclasses import dataclass
import re


@dataclass(frozen=True)
class Layout:
    name: str
    last_row: int
    exceptions: dict[int, str]
    chart: str
    reference: str
    limited_view: frozenset[str]

    def letters(self, row: int) -> str:
        if not 1 <= row <= self.last_row:
            return ""
        return self.exceptions.get(row, "ABCDEF")


LAYOUTS = {
    "738": Layout("Ryanair Boeing 737-800 (189 seats)", 33, {1: "ABC", 13: ""},
                  "ryanair-73h", "fr-738", frozenset({"11A", "12A", "12F"})),
    "7M8": Layout("Ryanair Boeing 737 MAX 8-200 (197 seats)", 35,
                  {1: "BC", 13: "", 27: "ABCDE", 28: "BCDE"},
                  "ryanair-7m8", "fr-7m8", frozenset({"12A", "14A", "14F"})),
    "320": Layout("Lauda Europe Airbus A320 (180 seats, operated for Ryanair)", 30, {},
                  "ryanair-320", "lw-320", frozenset()),
}


def flight_chart(flight_number: str) -> str:
    """Return a free public chart link for an IATA flight number."""
    number = re.fullmatch(r"([A-Z0-9]{2})[ -]?([0-9]{1,4}[A-Z]?)",
                          flight_number.strip().upper(), re.ASCII)
    if not number or number[1].isdigit():
        raise ValueError("Use the two-character airline code and flight number, such as FR 2473.")
    flight = "".join(number.groups())
    return (f"{flight} · https://flightseatmap.com/flights/{flight}\n"
            "This link is keyed by flight number. Confirm the date, operating airline and aircraft "
            "on your booking. A published layout shows seat positions only.")


def ryanair_lookup(aircraft: str, position: str = "") -> str:
    """Return the layout guide, a row, or one seat for a known Ryanair configuration."""
    key = aircraft.strip().upper()
    if key not in LAYOUTS:
        raise ValueError("Choose 738 (737-800), 7M8 (737 MAX 8-200), or 320 (Lauda A320).")
    layout = LAYOUTS[key]
    result = [layout.name]
    position = position.strip().upper()
    if position:
        parsed = re.fullmatch(r"([1-9][0-9]?)([A-F]?)", position, re.ASCII)
        if not parsed:
            raise ValueError("Enter a row or seat, such as 18 or 18C.")
        row, selected = int(parsed[1]), parsed[2]
        letters = layout.letters(row)
        if not letters:
            result.append(f"Row {row} does not exist on this layout.")
        elif selected and selected not in letters:
            result.append(f"{position} does not exist. Row {row} has {', '.join(letters)}.")
        else:
            for letter in selected or letters:
                seat = f"{row}{letter}"
                if letter in "CD":
                    label = "aisle"
                elif letter in "AF":
                    label = "window side"
                elif (letter == "B" and "A" not in letters) or (letter == "E" and "F" not in letters):
                    label = "outer seat with a gap beside it"
                else:
                    label = "middle"
                if seat in layout.limited_view:
                    label += " · view may be obstructed or missing"
                result.append(f"{seat} — {label}")
    else:
        result.append("Standard rows: A and F are window side, C and D are aisle, B and E are middle.")
        result.append(f"Rows 1–{layout.last_row}.")
        for row, letters in layout.exceptions.items():
            result.append(f"Row {row}: {', '.join(letters)} only." if letters else f"Row {row} is skipped.")
        if layout.limited_view:
            result.append("Potentially obstructed or missing view: " + ", ".join(sorted(layout.limited_view)) + ".")
    result.append(f"Cabin chart: https://flightseatmap.com/seatmaps/{layout.chart}")
    result.append(f"Detailed layout: https://www.aerolopa.com/{layout.reference}")
    return "\n".join(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--flight", help="IATA flight number, e.g. FR2473")
    group.add_argument("--ryanair", type=str.upper, choices=LAYOUTS, help="confirmed aircraft layout")
    parser.add_argument("--seat", metavar="ROW_OR_SEAT", help="e.g. 18 or 18C")
    args = parser.parse_args()
    if args.flight is not None and args.seat is not None:
        parser.error("--seat needs a confirmed --ryanair layout")
    try:
        print(flight_chart(args.flight) if args.flight is not None
              else ryanair_lookup(args.ryanair, args.seat or ""))
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
