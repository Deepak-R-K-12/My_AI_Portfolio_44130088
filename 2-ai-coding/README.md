# AI Coding – Code + Bug Found & Fixed

## Task
Use an AI assistant to write helper functions for my Course Feedback
Summarizer: average faculty rating per course and the percentage of low
ratings (1 and 2) from `my-ai-mini-project/data/dataset.json`.

## Prompt given to the AI
> Write Python functions that read my course feedback dataset.json and report
> the average faculty rating per course and the percentage of low ratings
> (1 and 2).

## Files
| File | Purpose |
| --- | --- |
| `feedback_stats_buggy.py` | First version produced by the AI (has 2 bugs) |
| `feedback_stats_fixed.py` | My corrected version |
| `test_feedback_stats.py` | Tests that prove the bugs and the fix |

## Bugs found
| # | Bug | Why it is wrong | Fix |
| --- | --- | --- | --- |
| 1 | `r["faculty_rating"] < 2` | "Low" means 1 **and** 2, but `< 2` counts only 1. | `r["faculty_rating"] in {1, 2}` |
| 2 | `low / len(records)` | `ZeroDivisionError` when the list is empty. | Return `0.0` if there are no records. |

## Evidence (output of the tests)
```
buggy : 25.0 (expected 50.0)
fixed : 50.0
buggy : ZeroDivisionError on empty list
All tests passed.
```
On the real dataset (100 records) the buggy code reported **15.0 %** low
ratings; the correct value is **21.0 %** (21 records rated 1 or 2).

## Run it
```bash
cd 2-ai-coding
python test_feedback_stats.py
python feedback_stats_fixed.py
```

## Lesson
AI code can look correct and still be wrong. The bug only showed up when I
tested with a small sample where I knew the right answer.
