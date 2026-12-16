# Reflection

## What I learned
- A clear prompt (role, categories, output format, "do not invent") gives far
  better results than a short vague one. My prompt scores rose from about 2.8
  to 8.6 out of 10.
- Strict JSON output lets my Python code read the AI's answer reliably, unlike
  free text or CSV.
- Different AI tools behave differently: in my hallucination test one tool
  gave papers that could not be found online, so AI answers must be verified.

## What was difficult
- Keeping API keys out of GitHub (I used Streamlit secrets and `.env.example`).
- Getting the AI to return valid JSON every time.
- Finding bugs in AI-written code: its "low rating" logic looked right but
  counted only rating 1 and crashed on empty data.

## What I will do next
- Always test AI code with small examples where I know the answer.
- Verify facts and sources from AI before using them.
- Improve the project with multilingual feedback and a richer dashboard.

## Final thought
AI is a strong assistant, but I stay responsible for checking its work.
