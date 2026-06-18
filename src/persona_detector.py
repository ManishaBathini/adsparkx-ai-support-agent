import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")


def detect_persona(user_message):

    prompt = f"""
Classify the user into ONE category.

Categories:

1. Technical Expert
- Uses technical terms
- Requests logs, APIs, configurations
- Wants technical explanations

2. Frustrated User
- Emotional language
- Complaints
- Urgent requests

3. Business Executive
- Outcome focused
- Business impact
- Wants concise updates

User Message:
{user_message}

Return ONLY one category name.
"""

    response = model.generate_content(prompt)

    return response.text.strip()


if __name__ == "__main__":

    test_messages = [
        "Can you explain the API authentication failure and provide logs?",
        "I've tried everything and nothing works!",
        "How does this issue impact operations and when will it be resolved?"
    ]

    for msg in test_messages:
        print("\nMessage:", msg)
        print("Persona:", detect_persona(msg))