# Prompt Templates – 5 Prompts, Before / After, Score

Scoring rubric (out of 10): **Specific task** (0-4) + **Defined output
format** (0-3) + **Grounded / no invention** (0-3).

---

## Prompt 1 – Feedback Classification
**Before:** `Classify these student comments.`
**After:**
```
You are an expert student feedback analyst. Classify each comment into one of:
Pace, Clarity, Examples, Assessment, Other. Return valid JSON only:
[{"response_id": "...", "theme": "..."}]
```
| Version | Score | Why |
| --- | --- | --- |
| Before | 2/10 | No categories, no format; output varied each run. |
| After | 9/10 | Fixed theme list and JSON schema; parseable by Python. |

## Prompt 2 – Strength Identification
**Before:** `What is good about this course?`
**After:**
```
Identify the top three strengths of the course using ONLY the supplied
comments as evidence. Return JSON: [{"strength": "...", "supporting_comment": "..."}]
```
| Version | Score | Why |
| --- | --- | --- |
| Before | 3/10 | Generic answer, not tied to the data. |
| After | 9/10 | Exactly three items, each backed by a quoted comment. |

## Prompt 3 – Issue Identification
**Before:** `What are the problems?`
**After:**
```
Identify the top three problems students face. Focus on teaching difficulties,
learning difficulties, assessment problems and practical-session problems.
Return valid JSON only.
```
| Version | Score | Why |
| --- | --- | --- |
| Before | 2/10 | Vague; mixed opinions and facts. |
| After | 8/10 | Scoped to four problem areas, fixed count, JSON output. |

## Prompt 4 – Faculty Action Points
**Before:** `Give suggestions to the teacher.`
**After:**
```
Based on the identified strengths and issues, recommend two practical
improvements for faculty. They must be clear, realistic and actionable.
Return valid JSON only.
```
| Version | Score | Why |
| --- | --- | --- |
| Before | 3/10 | Long, generic advice. |
| After | 8/10 | Two concrete, actionable items in a machine-readable format. |

## Prompt 5 – Overall Summary
**Before:** `Summarize the feedback.`
**After:**
```
Generate a concise summary of the student feedback including overall
experience, major strengths, main issues and recommended improvements.
Do not invent information that is not present in the dataset.
Return valid JSON only.
```
| Version | Score | Why |
| --- | --- | --- |
| Before | 4/10 | Readable but sometimes added facts not in the data. |
| After | 9/10 | Structured sections plus an explicit no-invention rule. |

---

## Score summary
| Prompt | Before | After | Gain |
| --- | --- | --- | --- |
| 1 Classification | 2 | 9 | +7 |
| 2 Strengths | 3 | 9 | +6 |
| 3 Issues | 2 | 8 | +6 |
| 4 Action points | 3 | 8 | +5 |
| 5 Summary | 4 | 9 | +5 |
| **Average** | **2.8** | **8.6** | **+5.8** |

**Takeaway:** naming the role, the allowed categories, the output format and a
"do not invent" rule raised every prompt's score.

Related experiments (PDFs in this folder): Hallucination log, Token
calculator, JSON formatting, Task decomposition, Basic prompt comparison.
