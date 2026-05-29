import google.generativeai as genai
import json
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load Gemini Model
model = genai.GenerativeModel("gemini-2.5-flash")

# User activity dataset
user_activity = """
User activity:
- User A logged in and purchased a laptop worth $1200
- User B logged in but did not make any purchase
- User C purchased a phone worth $800
"""

# Prompt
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

# Generate response
response = model.generate_content(prompt)

# Raw response text
response_text = response.text.strip()

# Remove markdown formatting if Gemini adds it
response_text = response_text.replace("```json", "").replace("```", "").strip()

# Convert string to JSON
data = json.loads(response_text)

# Pretty print JSON
print(json.dumps(data, indent=4))