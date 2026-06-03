import google.generativeai as genai
import os
from dotenv import load_dotenv
from pypdf import PdfReader

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

pdf_path = "docs/sample.pdf"

reader = PdfReader(pdf_path)

# Extract text
document_text = ""

for page in reader.pages:
    text = page.extract_text()
    
    if text:
        document_text += text

print("\nPDF Text Extracted Successfully!\n")

print(document_text[:1000])

question = input("\nEnter your question about the PDF: ")

prompt = f"""
You are a document analysis assistant.

Answer the user's question ONLY based on the following PDF content.

PDF Content:
{document_text}

Question:
{question}
"""

response = model.generate_content(prompt)

print("\nAnswer:\n")
print(response.text)