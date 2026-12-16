"""FIXED VERSION - bugs found by testing the AI's code and corrected."""
import json
from collections import defaultdict

LOW_RATINGS = {1, 2}


def load_feedback(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def average_rating_per_course(records):
    totals = defaultdict(int)
    counts = defaultdict(int)
    for r in records:
        totals[r["course"]] += r["faculty_rating"]
        counts[r["course"]] += 1
    return {c: round(totals[c] / counts[c], 2) for c in totals}


def low_rating_percentage(records):
    # FIX 1: ratings 1 AND 2 count as low (membership test, not `< 2`).
    # FIX 2: return 0.0 for an empty list instead of crashing.
    if not records:
        return 0.0
    low = sum(1 for r in records if r["faculty_rating"] in LOW_RATINGS)
    return round(low / len(records) * 100, 2)


if __name__ == "__main__":
    data = load_feedback("../my-ai-mini-project/data/dataset.json")
    print(average_rating_per_course(data))
    print("Low rating %:", low_rating_percentage(data))
