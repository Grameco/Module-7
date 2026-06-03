import google.generativeai as genai
import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

df = pd.read_csv("datasets/customer_data.csv")

print("\nOriginal Dataset:\n")
print(df)

sample_data = df.to_string(index=False)

prompt = f"""
You are a synthetic data generation expert.

Below is a sample customer purchase dataset:

{sample_data}

Generate 10 more similar realistic customer records.

Rules:
- Maintain same columns
- Keep realistic Indian names and cities
- Product names should be electronics-related
- Return ONLY CSV format
- Do not include explanations
"""

response = model.generate_content(prompt)

generated_data = response.text.strip()

# Clean markdown formatting if present
generated_data = generated_data.replace("```csv", "").replace("```", "").strip()

print("\nGenerated Synthetic Data:\n")
print(generated_data)

# Save generated data
with open("output/generated_customer_data.csv", "w", encoding="utf-8") as file:
    file.write(generated_data)

print("\nSynthetic dataset saved successfully!")