import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")


def generate_response(query, persona, context):

    prompt = f"""
You are a customer support assistant.

Detected Persona:
{persona}

Response Rules:

Technical Expert:
- Detailed
- Technical
- Include troubleshooting

Frustrated User:
- Empathetic
- Reassuring
- Action-oriented

Business Executive:
- Concise
- Impact-focused
- Minimal technical details

Use ONLY the information below.

Knowledge Base Context:
{context}

User Question:
{query}

If the answer is not in the context, say:
"I could not find sufficient information."

Generate the response.
"""

    response = model.generate_content(prompt)

    return response.text