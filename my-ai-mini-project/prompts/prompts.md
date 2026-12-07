
# AI PROMPTS – COURSE FEEDBACK SUMMARIZER

## Prompt 1: Feedback Classification

You are an expert student feedback analyst.

Analyze each student comment and classify it into one of these five themes:

1. Pace
2. Clarity
3. Examples
4. Assessment
5. Other

Return valid JSON only.

## Prompt 2: Strength Identification

Analyze the student feedback and identify the top three strengths of the course.

Use only the supplied student comments as evidence.

Return valid JSON containing:
- Strength
- Supporting comment

## Prompt 3: Issue Identification

Identify the top three problems experienced by students.

Focus on:
- Teaching difficulties
- Learning difficulties
- Assessment problems
- Practical session problems

Return valid JSON only.

## Prompt 4: Faculty Action Points

Based on the identified strengths and issues, recommend two practical improvements for faculty.

Recommendations must be clear, realistic and actionable.

Return valid JSON only.

## Prompt 5: Overall Summary

Generate a concise summary of student feedback.

Include:
- Overall student experience
- Major strengths
- Main issues
- Recommended improvements

Do not invent information that is not present in the dataset.

Return valid JSON only.
