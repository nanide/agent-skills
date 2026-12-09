"""Compare a normalized interaction capture with one scenario's expected outcome."""

import argparse
import difflib
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("suite", choices=("ask", "track"))
    parser.add_argument("case")
    parser.add_argument("capture", type=Path)
    args = parser.parse_args()
    fixture = Path(__file__).parent / "fixtures" / f"{args.suite}.json"
    cases = json.loads(fixture.read_text())["cases"]
    if args.case not in cases:
        parser.error(f"Choose a case from {', '.join(cases)}")
    expected = cases[args.case]["expected"]
    observed = json.loads(args.capture.read_text())
    before, after = [json.dumps(item, sort_keys=True, indent=2).splitlines() for item in (expected, observed)]
    if before != after:
        raise SystemExit("\n".join(difflib.unified_diff(before, after, "expected", "observed", lineterm="")))


if __name__ == "__main__":
    main()
