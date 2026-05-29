import google.generativeai as genai
import sqlite3
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")

# Connect to SQLite database
conn = sqlite3.connect("sales_database.db")
cursor = conn.cursor()

# Create customer table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customer (
    customer_id INTEGER PRIMARY KEY,
    name TEXT,
    email TEXT,
    join_date TEXT
)
""")

# Create sales table
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    sale_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product TEXT,
    amount REAL,
    sale_date TEXT,
    FOREIGN KEY(customer_id) REFERENCES customer(customer_id)
)
""")

# Insert sample customer data
customers = [
    (1, 'Aman', 'aman@gmail.com', '2026-01-10'),
    (2, 'Riya', 'riya@gmail.com', '2026-02-15'),
    (3, 'Karan', 'karan@gmail.com', '2026-03-01')
]

cursor.executemany("""
INSERT OR REPLACE INTO customer
VALUES (?, ?, ?, ?)
""", customers)

# Insert sample sales data
sales = [
    (1, 1, 'Laptop', 1200, '2026-05-27'),
    (2, 2, 'Phone', 800, '2026-05-28'),
    (3, 1, 'Mouse', 50, '2026-05-29'),
    (4, 3, 'Tablet', 600, '2026-05-29')
]

cursor.executemany("""
INSERT OR REPLACE INTO sales
VALUES (?, ?, ?, ?, ?)
""", sales)

conn.commit()

print("\nDatabase setup completed successfully!")

# Take natural language query from user
user_question = input("\nEnter your question: ")

# Prompt for Gemini
# prompt = f"""
# You are an expert SQL query generator.

# Database Schema:

# Table: customer
# - customer_id INTEGER PRIMARY KEY
# - name TEXT
# - email TEXT
# - join_date TEXT

# Table: sales
# - sale_id INTEGER PRIMARY KEY
# - customer_id INTEGER
# - product TEXT
# - amount REAL
# - sale_date TEXT

# Convert the following natural language question into a valid SQLite SQL query.

# Rules:
# - Return ONLY SQL query
# - Do not add explanations
# - Use SQLite syntax

# Question:
# {user_question}
# """



# Load prompt template
with open("prompts/sql_prompt.txt", "r", encoding="utf-8") as file:
    prompt_template = file.read()

# Insert user question dynamically
prompt = prompt_template.format(user_question=user_question)







# Generate SQL query
response = model.generate_content(prompt)

# Extract SQL query
sql_query = response.text.strip()

# Remove markdown formatting if present
sql_query = sql_query.replace("```sql", "").replace("```", "").strip()

print("\nGenerated SQL Query:\n")
print(sql_query)

try:
    # Execute generated query
    cursor.execute(sql_query)

    # Fetch results
    results = cursor.fetchall()

    print("\nQuery Results:\n")

    if len(results) == 0:
        print("No results found for the query.")

    else:
        for row in results:
            print(row)

except Exception as e:
    print("\nError executing SQL query:")
    print(e)

# Close connection
conn.close()