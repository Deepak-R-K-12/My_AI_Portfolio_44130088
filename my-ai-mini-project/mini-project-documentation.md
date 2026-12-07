# 07-12-2026 Mini Project Documentation

# **1. Title of the Project**

**AI-Based Student Course Feedback Analysis and Summarization System**

# **2. Problem Statement**

Educational institutions collect feedback from students to understand their satisfaction with courses, teaching methods, faculty performance, and learning experiences.

However, manually analysing large amounts of feedback is time-consuming and difficult. Important student opinions, common problems, and improvement suggestions may be missed.

The proposed system uses Artificial Intelligence (AI) and Natural Language Processing (NLP) to automatically analyse student feedback, identify sentiment, extract important information, and generate meaningful summaries.

# **3. Working Flow and Prompts**

## **Working Flow**

**1. Student Feedback Input**

Collect feedback as text or dataset

**2. Data Preprocessing**

Clean and prepare feedback data

**3. AI Prompt Processing**

Extract structured information using AI

**4. Sentiment Analysis**

Identify positive, negative and neutral feedback

**5. Feedback Summarization**

Generate key points and suggestions

**6. Final Output**

Display results through Streamlit dashboard

## **Prompts Used**

**Prompt 1 – Information Extraction**

```
Extract student course feedback information
from the given text.

Return only valid JSON following the
specified schema.

Use null for missing information.
Do not add explanations.
```

**Prompt 2 – Sentiment Analysis**

```
Analyse the given student feedback.
Classify it as Positive, Negative or Neutral.
Identify the main reason behind the sentiment.
Return structured JSON.
```

**Prompt 3 – Feedback Summarization**

```
Summarize the student feedback.
Identify major strengths, common complaints
and improvement suggestions.
Provide a clear and concise summary.
```

# **4. Input and Output Dataset**

## **Input Dataset**

The input dataset contains student feedback information.

| Column | Description |
| --- | --- |
| Student_ID | Unique student identifier |
| Course_Name | Name of the course |
| Faculty_Name | Faculty name |
| Feedback_Text | Student comments |
| Rating | Course rating |
| Semester | Student semester |
| Department | Student department |

## **Output Dataset**

The system generates structured information from the input feedback.

| Output field | Description |
| --- | --- |
| Sentiment | Positive / Negative / Neutral |
| Key_Points | Important feedback points |
| Strengths | Positive aspects |
| Weaknesses | Areas requiring improvement |
| Suggestions | Student recommendations |
| Summary | AI-generated feedback summary |

# **5. Output Screenshots**

![result.png](result.png)

![strength.png](strength.png)

![filtered feeback review.png](filtered_feeback_review.png)

![filtered feedback.png](filtered_feedback.png)

![issues.png](issues.png)

# **6. Future Enhancements**

1. **Multilingual Support:** Analyse student feedback in different languages.
2. **Voice Feedback:** Allow students to submit feedback through voice recordings.
3. **Advanced Sentiment Analysis:** Improve the accuracy of sentiment classification.
4. **Real-Time Analysis:** Analyse feedback immediately after submission.
5. **Faculty Performance Reports:** Generate individual faculty feedback reports.
6. **Interactive Dashboard:** Provide advanced charts and visual reports.
7. **Historical Comparison:** Compare feedback across different semesters.
8. **Recommendation System:** Suggest improvements based on repeated student complaints.

# **7. Final Conclusion**

The AI-Based Student Course Feedback Analysis and Summarization System provides an efficient way to understand student opinions and improve educational quality.

By integrating Artificial Intelligence, Natural Language Processing, prompt engineering, and a Streamlit-based interface, the system automatically extracts useful information, identifies sentiment, and generates meaningful summaries.

This project reduces manual feedback analysis and helps educational institutions make better decisions based on student opinions.

**Overall, the project demonstrates how AI can transform unstructured student feedback into meaningful and actionable insights.**
