import google.generativeai as genai
import json
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel(os.getenv("MODEL"))

# User activity dataset
user_activity = """
User activity:
- User A logged in and purchased a laptop worth $1200
- User B logged in but did not make any purchase
- User C purchased a phone worth $800
"""

prompt = f"""
Analyze the following user activity logs.

Tasks:
1. Summarize user activity
2. Extract structured insights

Return ONLY valid JSON in this format:

{{
  "summary": "...",
  "total_users": number,
  "purchasing_users": number,
  "total_revenue": number,
  "insights": [
    "...",
    "..."
  ]
}}

User Activity:
{user_activity}
"""

response = model.generate_content(prompt)

response_text = response.text.strip()

# Remove markdown formatting if Gemini adds it
response_text = response_text.replace("```json", "").replace("```", "").strip()

# Convert string to JSON
data = json.loads(response_text)

# Print JSON
print(json.dumps(data, indent=4))