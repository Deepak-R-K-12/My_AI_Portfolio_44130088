# AI-Based Course Feedback Summarizer

## 1. Project Overview

The AI-Based Course Feedback Summarizer is a web application that collects, filters, and analyzes student course feedback using Artificial Intelligence.

It helps identify student opinions, common feedback themes, course strengths, problems, and suggestions for faculty improvement.

## 2. Project Objectives

- Extract course preferences from user prompts.
- Filter student feedback based on selected criteria.
- Classify feedback into meaningful themes.
- Identify the top three course strengths.
- Identify the top three course issues.
- Generate useful faculty action points.
- Provide structured JSON output.

## 3. Technologies Used

- Python
- Streamlit
- Pandas
- Groq API
- JSON
- Git and GitHub
- Visual Studio Code

## 4. Project Folder Structure

```text
my-ai-mini-project/
│
├── app.py
├── generate_data.py
├── requirements.txt
├── README.md
├── test-log.md
├── .env.example
├── .gitignore
│
├── data/
│   └── dataset.json
│
├── prompts/
│   └── prompts.md
│
└── .streamlit/
    └── secrets.toml
```

## 5. Dataset Description

The project uses a synthetic dataset containing 100 student feedback records in JSON format.

Each record includes:
- response_id
- course
- faculty_rating
- content_rating
- comment

## 6. AI Analysis Features

### Preference Extraction
Extracts course name and minimum and maximum faculty ratings from the user's prompt.

### Feedback Filtering
Filters feedback records according to the extracted preferences.

### Theme Classification
Classifies feedback into:
- Pace
- Clarity
- Examples
- Assessment
- Other

### Strength Identification
Identifies the three main positive aspects of the course.

### Issue Identification
Identifies the three major problems reported by students.

### Faculty Action Points
Generates recommendations for improving teaching and learning.

### JSON Output
Provides structured JSON containing the analysis results.

## 7. Installation Instructions

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Configure your Groq API key in:

`.streamlit/secrets.toml`

Example:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

Never upload your actual API key to GitHub.

## 8. How to Run the Project

Run the following command in the terminal:

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal:

`http://localhost:8501`

## 9. Sample Testing Results

- Total generated feedback records: 100
- Selected course: Python
- Faculty rating range: 1–5
- Matching feedback records: 19
- AI analysis: Successful
- JSON download: Successful

## 10. Expected Output

The application generates:
- Extracted preferences
- Filtered feedback
- Overall course summary
- Theme classification
- Top three strengths
- Top three issues
- Faculty action points
- Downloadable JSON analysis

## 11. Conclusion

The AI-Based Course Feedback Summarizer converts unstructured student feedback into meaningful insights using Artificial Intelligence.

It helps educational institutions understand student opinions, identify areas for improvement, and make better academic decisions.

## 12. Project Repository

GitHub: https://github.com/Deepak-R-K-12/AI
https://myaiportfolio44130088-ldiwxscuqn5nr3qqxrqq9t.streamlit.app/
