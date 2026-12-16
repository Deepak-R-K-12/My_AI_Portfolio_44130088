"""Run with:  python test_feedback_stats.py"""
import feedback_stats_buggy as buggy
import feedback_stats_fixed as fixed

sample = [
    {"course": "Python", "faculty_rating": 1},
    {"course": "Python", "faculty_rating": 2},
    {"course": "Java", "faculty_rating": 5},
    {"course": "Java", "faculty_rating": 4},
]

# Bug 1: rating 2 is "low" too -> expected 50.0 (2 of 4)
print("buggy :", buggy.low_rating_percentage(sample), "(expected 50.0)")
print("fixed :", fixed.low_rating_percentage(sample))
assert fixed.low_rating_percentage(sample) == 50.0
assert buggy.low_rating_percentage(sample) != 50.0

# Bug 2: empty input
try:
    buggy.low_rating_percentage([])
except ZeroDivisionError:
    print("buggy : ZeroDivisionError on empty list")
assert fixed.low_rating_percentage([]) == 0.0

assert fixed.average_rating_per_course(sample) == {"Python": 1.5, "Java": 4.5}
print("All tests passed.")
