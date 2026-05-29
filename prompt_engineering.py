import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")

# Read prompt file
with open("prompts/prompt_engineering.md", "r", encoding="utf-8") as file:
    all_prompts = file.read()

# Show available prompts
print("\nAVAILABLE PROMPTS:\n")
print("1. SQL Query Optimization")
print("2. Data Quality Validation")
print("3. ETL Pipeline Design")

# User selection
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

# Generate response
response = model.generate_content(selected_prompt)

# Print response
print(response.text)