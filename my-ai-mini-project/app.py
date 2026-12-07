
import os
import json
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATASET_PATH = os.path.join(
    BASE_DIR,
    "data",
    "dataset.json"
)
import streamlit as st
import pandas as pd
from groq import Groq

# --------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Course Feedback Summarizer",
    page_icon="📘",
    layout="wide"
)

MODEL = "openai/gpt-oss-20b"

REQUIRED_KEYS = [
    "response_id",
    "course",
    "faculty_rating",
    "content_rating",
    "comment"
]

THEMES = [
    "Pace",
    "Clarity",
    "Examples",
    "Assessment",
    "Other"
]

st.title("📘 Course Feedback Summarizer")

st.write(
    "An AI-powered application to analyse student "
    "feedback and improve teaching quality."
)

# --------------------------------
# 2. API KEY CONFIGURATION
# --------------------------------

try:
    API_KEY = st.secrets.get("GROQ_API_KEY", "")
except Exception:
    API_KEY = ""

API_KEY = API_KEY or os.getenv("GROQ_API_KEY", "")

# --------------------------------
# 3. LOAD JSON DATASET
# --------------------------------

st.sidebar.header("Dataset Settings")

uploaded_file = st.sidebar.file_uploader(
    "Upload student feedback JSON",
    type=["json"]
)

use_sample = st.sidebar.checkbox(
    "Load default dataset",
    value=uploaded_file is None
)


df = None

try:
    if uploaded_file is not None:
        data = json.load(uploaded_file)

    elif use_sample:
        if not os.path.exists(DATASET_PATH):
            st.error(f"Dataset file not found: {DATASET_PATH}")
            st.stop()

        with open(DATASET_PATH, "r", encoding="utf-8") as file:
            data = json.load(file)

    else:
        data = None

    if data is not None:
        if not isinstance(data, list) or len(data) == 0:
            st.error("Dataset must be a non-empty JSON list.")
            st.stop()

        df = pd.DataFrame(data)

        missing = [
            key for key in REQUIRED_KEYS
            if key not in df.columns
        ]

        if missing:
            st.error(f"Missing required JSON keys: {missing}")
            st.stop()

        df = df[REQUIRED_KEYS].copy()

        if df.isnull().any().any():
            st.error("Dataset contains missing values.")
            st.stop()

        if df["response_id"].duplicated().any():
            st.error("Duplicate response IDs found.")
            st.stop()

        for column in ["faculty_rating", "content_rating"]:
            df[column] = pd.to_numeric(
                df[column], errors="coerce"
            )

            if (
                df[column].isna().any()
                or not df[column].between(1, 5).all()
            ):
                st.error(
                    f"{column} must contain ratings from 1 to 5."
                )
                st.stop()

        df["comment"] = df["comment"].astype(str).str.strip()

        if (df["comment"] == "").any():
            st.warning(
                "Some comments are empty and will be excluded from AI analysis."
            )

        st.success(
            f"Successfully loaded {len(df)} feedback records!"
        )

except Exception as error:
    st.error(f"Dataset loading error: {error}")
    st.stop()

if df is None:
    st.info("Upload a JSON file or select the default dataset.")
    st.stop()


# --------------------------------
# 4. DATASET PREVIEW
# --------------------------------

st.header("1. Student Feedback Dataset")

st.dataframe(
    df,
    width="stretch",
    hide_index=True
)

# --------------------------------
# 5. PANDAS ANALYTICS
# --------------------------------

st.header("2. Course Rating Dashboard")

course_summary = df.groupby("course").agg(
    average_faculty_rating=(
        "faculty_rating", "mean"
    ),
    average_content_rating=(
        "content_rating", "mean"
    ),
    total_feedback=(
        "response_id", "count"
    )
).reset_index()

all_ratings = pd.concat([
    df["faculty_rating"],
    df["content_rating"]
])

low_rating_percentage = (
    all_ratings.isin([1, 2]).mean() * 100
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Feedback",
    len(df)
)

col2.metric(
    "Total Courses",
    df["course"].nunique()
)

col3.metric(
    "Faculty Rating",
    f"{df['faculty_rating'].mean():.2f}/5"
)

col4.metric(
    "Content Rating",
    f"{df['content_rating'].mean():.2f}/5"
)

st.metric(
    "Low Rating Percentage",
    f"{low_rating_percentage:.2f}%"
)

st.subheader("Course-wise Faculty Ratings")

st.bar_chart(
    course_summary.set_index("course")[
        "average_faculty_rating"
    ]
)

st.subheader("Course-wise Content Ratings")

st.bar_chart(
    course_summary.set_index("course")[
        "average_content_rating"
    ]
)

st.dataframe(
    course_summary.round(2),
    width="stretch",
    hide_index=True
)

# --------------------------------
# 6. GROQ CLIENT
# --------------------------------

def get_client():

    if not API_KEY:
        raise ValueError(
            "GROQ_API_KEY is missing. "
            "Configure your Streamlit secrets."
        )

    return Groq(api_key=API_KEY)


# --------------------------------
# 7. GROQ JSON RESPONSE
# --------------------------------

def ask_groq(client, system_prompt, user_data):

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": json.dumps(
                    user_data,
                    ensure_ascii=False
                )
            }
        ],
        response_format={
            "type": "json_object"
        },
        temperature=0.1
    )

    result = response.choices[0].message.content

    return json.loads(result)


# --------------------------------
# 8. AI REQUEST EXTRACTION PROMPT
# --------------------------------

EXTRACTION_PROMPT = """
You are a student feedback analysis assistant.

Extract the user's analysis preferences.

Return a valid JSON object with exactly:
{
    "course": "course name or All",
    "min_faculty_rating": 1,
    "max_faculty_rating": 5
}

Rules:
1. Use only the course names supplied in the dataset.
2. If no course is mentioned, select All.
3. If the user asks for low-rated feedback,
   use a maximum faculty rating of 2.
4. If no rating preference is mentioned,
   use the full range from 1 to 5.
5. Never invent course names.
6. Return JSON only.
"""

# --------------------------------
# 9. FEEDBACK ANALYSIS PROMPT
# --------------------------------

ANALYSIS_PROMPT = """
You are an expert student feedback analyst.

Analyse ONLY the supplied filtered student feedback.

Return one valid JSON object containing:

1. classifications:
   A list containing response_id and theme.

2. strengths:
   Three objects containing:
   response_id, point, quote.

3. issues:
   Three objects containing:
   response_id, point, quote.

4. action_points:
   Exactly two practical faculty improvements.

5. overall_summary:
   A short summary of the feedback.

Allowed themes:
Pace, Clarity, Examples, Assessment, Other.

IMPORTANT RULES:

- Use only supplied response IDs.
- Every classification ID must exist in the input.
- Every quote must be copied exactly from an original comment.
- Do not invent or modify student comments.
- Do not include personal student names.
- Never create unsupported claims.
- Return valid JSON only.
"""

# --------------------------------
# 10. AI ANALYSIS SECTION
# --------------------------------

st.header("3. AI Feedback Analysis")

user_request = st.text_area(
    "Enter your analysis request",
    placeholder=(
        "Example: Analyse Python course feedback "
        "and identify teaching problems."
    )
)

if st.button(
    "Analyse Student Feedback",
    type="primary"
):

    if not user_request.strip():

        st.warning(
            "Please enter your analysis request."
        )

    else:

        try:

            client = get_client()

            # Step 1: Extract user request as JSON

            with st.spinner(
                "Step 1: Extracting user preferences..."
            ):

                preferences = ask_groq(
                    client,
                    EXTRACTION_PROMPT,
                    {
                        "user_request": user_request,
                        "available_courses": (
                            df["course"].unique().tolist()
                        )
                    }
                )

            st.subheader("Extracted Preferences")

            st.json(preferences)

            # Allow user to correct extracted preferences

            available_courses = [
                "All"
            ] + sorted(df["course"].unique().tolist())

            extracted_course = preferences.get(
                "course", "All"
            )

            if extracted_course not in available_courses:
                extracted_course = "All"

            selected_course = st.selectbox(
                "Confirm course",
                available_courses,
                index=available_courses.index(
                    extracted_course
                )
            )

            min_rating = st.number_input(
                "Minimum faculty rating",
                min_value=1,
                max_value=5,
                value=max(
                    1,
                    min(
                        5,
                        int(preferences.get(
                            "min_faculty_rating", 1
                        ))
                    )
                )
            )

            max_rating = st.number_input(
                "Maximum faculty rating",
                min_value=1,
                max_value=5,
                value=max(
                    1,
                    min(
                        5,
                        int(preferences.get(
                            "max_faculty_rating", 5
                        ))
                    )
                )
            )

            if min_rating > max_rating:

                st.error(
                    "Minimum rating cannot exceed maximum rating."
                )
                st.stop()

            # Step 2: Pandas filtering BEFORE AI

            filtered_df = df.copy()

            if selected_course != "All":

                filtered_df = filtered_df[
                    filtered_df["course"] == selected_course
                ]

            filtered_df = filtered_df[
                filtered_df["faculty_rating"].between(
                    min_rating,
                    max_rating
                )
            ]

            st.subheader("Filtered Feedback")

            st.write(
                f"Matching records: {len(filtered_df)}"
            )

            st.dataframe(
                filtered_df,
                width="stretch",
                hide_index=True
            )

            if filtered_df.empty:

                st.warning(
                    "No feedback matches your selected filters."
                )
                st.stop()

            # Step 3: Send only filtered records to AI

            clean_feedback = filtered_df[
                filtered_df["comment"].str.strip() != ""
            ]

            if clean_feedback.empty:

                st.warning(
                    "No usable comments are available for AI analysis."
                )
                st.stop()

            records = clean_feedback.to_dict(
                orient="records"
            )

            with st.spinner(
                "Step 2: Analysing filtered feedback with Groq AI..."
            ):

                analysis = ask_groq(
                    client,
                    ANALYSIS_PROMPT,
                    {
                        "feedback": records
                    }
                )

            # Step 4: Verify IDs and exact quotes in Python

            valid_ids = set(
                clean_feedback["response_id"].astype(str)
            )

            original_comments = {
                str(row["response_id"]): row["comment"]
                for _, row in clean_feedback.iterrows()
            }

            classifications = []
            seen_ids = set()

            for item in analysis.get(
                "classifications", []
            ):

                response_id = str(
                    item.get("response_id", "")
                )

                theme = item.get("theme", "")

                if (
                    response_id in valid_ids
                    and response_id not in seen_ids
                    and theme in THEMES
                ):

                    classifications.append({
                        "response_id": response_id,
                        "theme": theme
                    })

                    seen_ids.add(response_id)

            # Verify each insight and quote

            def verify_insights(items):

                verified = []

                for item in items:

                    response_id = str(
                        item.get("response_id", "")
                    )

                    quote = str(
                        item.get("quote", "")
                    )

                    point = str(
                        item.get("point", "")
                    )

                    if (
                        response_id in valid_ids
                        and response_id in original_comments
                        and quote == original_comments[response_id]
                        and point.strip()
                    ):

                        verified.append({
                            "response_id": response_id,
                            "point": point,
                            "quote": quote
                        })

                return verified

            strengths = verify_insights(
                analysis.get("strengths", [])
            )

            issues = verify_insights(
                analysis.get("issues", [])
            )

            # Step 5: Display final results

            st.session_state["analysis"] = {
                "preferences": preferences,
                "classifications": classifications,
                "strengths": strengths,
                "issues": issues,
                "actions": [
                    str(x)
                    for x in analysis.get(
                        "action_points", []
                    )[:2]
                ],
                "summary": analysis.get(
                    "overall_summary", ""
                ),
                "course": selected_course
            }

            st.success(
                "AI feedback analysis completed!"
            )

        except Exception as error:

            st.error(
                f"Analysis failed: {error}"
            )


# --------------------------------
# 11. DISPLAY AI RESULTS
# --------------------------------

if "analysis" in st.session_state:

    result = st.session_state["analysis"]

    st.header("4. AI Analysis Results")

    st.subheader("Overall Summary")

    st.write(result["summary"])

    # Theme classification

    st.subheader("Theme Classification")

    if result["classifications"]:

        theme_df = pd.DataFrame(
            result["classifications"]
        )

        theme_counts = (
            theme_df["theme"]
            .value_counts()
            .reindex(THEMES, fill_value=0)
        )

        st.bar_chart(theme_counts)

        st.dataframe(
            theme_df,
            width="stretch",
            hide_index=True
        )

    else:

        st.warning(
            "No valid theme classifications were returned."
        )

    # Strengths

    st.subheader("Top Three Course Strengths")

    if result["strengths"]:

        for item in result["strengths"]:

            st.success(item["point"])

            st.caption(
                f"Verified ID: {item['response_id']}"
            )

            st.write(
                f"Verified quote: {item['quote']}"
            )

    else:

        st.warning(
            "No strengths with verified quotes were returned."
        )

    # Issues

    st.subheader("Top Three Course Issues")

    if result["issues"]:

        for item in result["issues"]:

            st.warning(item["point"])

            st.caption(
                f"Verified ID: {item['response_id']}"
            )

            st.write(
                f"Verified quote: {item['quote']}"
            )

    else:

        st.warning(
            "No issues with verified quotes were returned."
        )

    # Action points

    st.subheader("Faculty Action Points")

    for index, action in enumerate(
        result["actions"], start=1
    ):

        st.write(f"{index}. {action}")

    # Download report

    report = {
        "course": result["course"],
        "overall_summary": result["summary"],
        "classifications": result["classifications"],
        "strengths": result["strengths"],
        "issues": result["issues"],
        "action_points": result["actions"]
    }

    st.download_button(
        label="Download AI Report (JSON)",
        data=json.dumps(
            report,
            indent=4
        ),
        file_name="course_feedback_report.json",
        mime="application/json"
    )

# --------------------------------
# 12. RESPONSIBLE AI
# --------------------------------

st.divider()

st.caption(
    "Responsible AI: Use synthetic or approved anonymised "
    "student feedback. Only verified IDs and exact-match "
    "quotes are displayed. AI recommendations require "
    "human review."
)
