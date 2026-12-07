
import json
import random
from pathlib import Path

random.seed(42)

courses = [
    "Python",
    "Java",
    "Artificial Intelligence",
    "Data Science",
    "Machine Learning",
    "Web Development"
]

positive_comments = [
    "The faculty explains concepts clearly with practical examples.",
    "The practical sessions helped me understand the subject.",
    "The teaching materials are well organized.",
    "The instructor explains difficult topics patiently.",
    "The real-world examples make learning interesting."
]

negative_comments = [
    "The teaching pace is too fast.",
    "More practical examples are needed.",
    "The assessment instructions are unclear.",
    "The concepts need more detailed explanations.",
    "There is not enough time for practical sessions."
]

neutral_comments = [
    "The course is useful but needs more practice.",
    "The assignments are relevant to the subject.",
    "The course covers several interesting topics.",
    "More revision sessions would be helpful."
]

feedback_data = []

for i in range(1, 101):

    mood = random.choice(["positive", "negative", "neutral"])

    if mood == "positive":
        comment = random.choice(positive_comments)
        faculty_rating = random.randint(4, 5)
        content_rating = random.randint(4, 5)

    elif mood == "negative":
        comment = random.choice(negative_comments)
        faculty_rating = random.randint(1, 3)
        content_rating = random.randint(1, 3)

    else:
        comment = random.choice(neutral_comments)
        faculty_rating = random.randint(3, 4)
        content_rating = random.randint(3, 4)

    record = {
        "response_id": f"FB{i:03d}",
        "course": random.choice(courses),
        "faculty_rating": faculty_rating,
        "content_rating": content_rating,
        "comment": comment
    }

    feedback_data.append(record)

output_path = Path("data/dataset.json")
output_path.parent.mkdir(parents=True, exist_ok=True)

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(feedback_data, file, indent=4)

print("Dataset generated successfully!")
print("Total records:", len(feedback_data))
print("Saved to:", output_path)
