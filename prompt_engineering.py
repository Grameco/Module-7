import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel(os.getenv("MODEL"))

with open("prompts/prompt_engineering.md", "r", encoding="utf-8") as file:
    all_prompts = file.read()

print("\nAVAILABLE PROMPTS:\n")
print("1. SQL Query Optimization")
print("2. Data Quality Validation")
print("3. ETL Pipeline Design")

choice = input("\nEnter prompt number (1/2/3): ")

# Split prompts
prompts = all_prompts.split("PROMPT ")

selected_prompt = ""

# Select prompt
for prompt in prompts:
    if prompt.startswith(choice):
        selected_prompt = "PROMPT " + prompt
        break

# Validate selection
if selected_prompt == "":
    print("\nInvalid choice!")
    exit()

print("\nSending Prompt To Gemini...\n")

response = model.generate_content(selected_prompt)

print(response.text)