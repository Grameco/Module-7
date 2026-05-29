import google.generativeai as genai
import os
from dotenv import load_dotenv
from pypdf import PdfReader

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")

# PDF path
pdf_path = "docs/sample.pdf"

# Read PDF
reader = PdfReader(pdf_path)

# Extract text
document_text = ""

for page in reader.pages:
    text = page.extract_text()
    
    if text:
        document_text += text

# Show extracted text preview
print("\nPDF Text Extracted Successfully!\n")

print(document_text[:1000])

# Ask question
question = input("\nEnter your question about the PDF: ")

# Prompt
prompt = f"""
You are a document analysis assistant.

Answer the user's question ONLY based on the following PDF content.

PDF Content:
{document_text}

Question:
{question}
"""

# Generate response
response = model.generate_content(prompt)

# Print answer
print("\nAnswer:\n")
print(response.text)