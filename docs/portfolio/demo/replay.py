"""Build a standalone review of one fictional proposal using the Python standard library."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LIMIT = 30
VOTES = [
    {"seat": "A", "vote": 1}, {"seat": "B", "vote": 1},
    {"seat": "C", "vote": 1}, {"seat": "D", "vote": 0},
]


def review(weight):
    """Replay the concentration_limit branch with fixed, equally weighted synthetic votes."""
    if not 0 <= weight <= 100:
        raise ValueError("Weight must be between 0 and 100")
    score = sum(v["vote"] for v in VOTES) / len(VOTES)
    blocked = weight > LIMIT
    decision = "VETO" if blocked else "SIGN"  # The fixture has a fixed BUY score of 0.75.
    return {
        "proposal_id": "CASE-01",
        "fixture": "synthetic",
        "votes": VOTES,
        "vote_score": score,
        "rule": {"id": "concentration_limit", "weight_pct": weight,
                 "operator": ">", "limit_pct": LIMIT, "triggered": blocked},
        "decision": decision,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--weight", type=int, choices=range(101), metavar="0..100", default=31)
    parser.add_argument("--out", type=Path, default=Path("review-demo.html"))
    args = parser.parse_args()
    record = review(args.weight)
    page = (ROOT / "page.html.in").read_text(encoding="utf-8")
    records = [review(w) for w in range(101)]
    args.out.write_text(page.replace("__RECORDS__", json.dumps(records))
                       .replace("__INITIAL__", str(args.weight)), encoding="utf-8")
    print(json.dumps(record, indent=2))
    print(args.out.resolve().as_uri())


if __name__ == "__main__":
    main()
