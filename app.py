import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os, json, sqlite3
import pandas as pd
from pypdf import PdfReader
from io import StringIO

# Config
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"),)
model = genai.GenerativeModel(os.getenv("MODEL"))

st.set_page_config(page_title="GenAI for Data Engineering", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;600&family=IBM+Plex+Mono&display=swap');

*, body { font-family: 'IBM Plex Sans', sans-serif; }

[data-testid="stSidebar"] { background: #f7f7f7; padding-top: 2rem; }

h1 { font-size: 1.8rem; font-weight: 600; color: #111; margin-bottom: 4px; }
p.sub { color: #888; font-size: 0.9rem; margin-bottom: 2rem; }

.stButton > button {
    background: #111; color: #fff; border: none;
    border-radius: 6px; padding: 10px 22px;
    font-family: 'IBM Plex Mono', monospace; font-size: 0.82rem;
}
.stButton > button:hover { background: #333; }

.card {
    background: #fff; border: 1px solid #e8e8e8;
    border-radius: 8px; padding: 20px 24px; margin-bottom: 12px;
}
.card strong { color: #111; display: block; margin-bottom: 4px; }
.card span { color: #777; font-size: 0.85rem; }
</style>
""", unsafe_allow_html=True)


# Sidebar
with st.sidebar:
    st.markdown("### GenAI · Data Engineering")
    st.markdown("---")
    page = st.radio("Go to", [
        "Home",
        "Prompt Engineering",
        "Programmatic Chat",
        "Data Augmentation",
        "Document QA",
        "NL to SQL",
    ], label_visibility="collapsed")


def clean(text, fences=("```json","```sql","```csv","```")):
    for f in fences:
        text = text.replace(f, "")
    return text.strip()


# Home
if page == "Home":
    st.markdown("<h1>GenAI for Data Engineering</h1>", unsafe_allow_html=True)
    st.markdown('<p class="sub">Pick a task from the sidebar to get started.</p>', unsafe_allow_html=True)

    tasks = [
        ("Prompt Engineering",  "Three well-structured prompts for SQL, data quality, and ETL pipeline design."),
        ("Programmatic Chat",   "Send user activity logs to Gemini and get back structured JSON insights."),
        ("Data Augmentation",   "Upload a CSV and generate realistic synthetic rows using Gemini."),
        ("Document QA",         "Upload a PDF and ask questions — Gemini answers from the document content."),
        ("NL to SQL",           "Ask a question in plain English, Gemini writes the SQL and runs it live."),
    ]
    col1, col2 = st.columns(2)
    for i, (title, desc) in enumerate(tasks):
        with (col1 if i % 2 == 0 else col2):
            st.markdown(f'<div class="card"><strong>{title}</strong><span>{desc}</span></div>', unsafe_allow_html=True)


# Prompt Engineering
elif page == "Prompt Engineering":
    st.markdown("<h1>Prompt Engineering</h1>", unsafe_allow_html=True)
    st.markdown('<p class="sub">Three structured prompts ready to send to Gemini.</p>', unsafe_allow_html=True)

    PROMPTS = {
        "SQL Query Optimisation": """
**Context:** I have a fact table with 1B+ rows in a data warehouse and this query is slow:

```sql
SELECT customer_id, SUM(amount) as total
FROM sales
WHERE sale_date >= '2025-01-01'
GROUP BY customer_id
ORDER BY total DESC;
```

**Role:** Senior data warehouse optimisation expert (Snowflake / Databricks).

**Task:** Optimise this query for performance.

**Constraints:** Performance only, no functional changes. Distributed compute environment.

**Format:** Optimised query + bullet-point explanation of each change.
""",
        "Data Quality Validation": """
**Context:** Our ETL pipeline ingests customer data from a CRM. Issues include nulls, duplicate IDs, and inconsistent date formats.

**Role:** Data quality engineer (Great Expectations, dbt).

**Task:** Design a validation suite for the `customer` table (customer_id, name, email, join_date).

**Constraints:** Cover completeness, uniqueness, validity. No schema changes.

**Format:** Table with columns — Check | SQL Assertion | GE Expectation
""",
        "ETL Pipeline Design": """
**Context:** Move 500 GB/day from on-premise PostgreSQL to Snowflake. Tables: orders, order_items, products. Latency SLA: under 4 hours.

**Role:** Senior data engineer (Airflow, cloud ETL).

**Task:** Design an incremental ETL pipeline.

**Constraints:** Incremental only. Handle schema drift and late data. Cost-optimise Snowflake compute.

**Format:** 1) Architecture overview  2) Airflow DAG outline  3) Key trade-offs
""",
    }

    choice = st.selectbox("Choose a prompt", list(PROMPTS.keys()))
    st.markdown("---")
    with st.expander("View prompt", expanded=True):
        st.markdown(PROMPTS[choice])

    if st.button("Send to Gemini"):
        with st.spinner("Thinking..."):
            st.markdown(model.generate_content(PROMPTS[choice]).text)


# Programmatic Chat 
elif page == "Programmatic Chat":
    st.markdown("<h1>Programmatic Chat</h1>", unsafe_allow_html=True)
    st.markdown('<p class="sub">Paste activity logs and get structured JSON back.</p>', unsafe_allow_html=True)

    logs = st.text_area("User activity logs", height=150, value="""User activity:
- User A logged in and purchased a laptop worth $1200
- User B logged in but did not make any purchase
- User C purchased a phone worth $800""")

    if st.button("Analyse"):
        prompt = f"""
Analyse the following user activity logs.

Return ONLY valid JSON, no markdown, no extra text:

{{
  "summary": "...",
  "total_users": 0,
  "purchasing_users": 0,
  "total_revenue": 0,
  "insights": ["...", "..."]
}}

{logs}
"""
        with st.spinner("Analysing..."):
            raw = clean(model.generate_content(prompt).text)

        try:
            data = json.loads(raw)
            c1, c2, c3 = st.columns(3)
            c1.metric("Total Users", data.get("total_users"))
            c2.metric("Purchasing Users", data.get("purchasing_users"))
            c3.metric("Total Revenue ($)", data.get("total_revenue"))
            st.markdown(f"**Summary:** {data.get('summary','')}")
            for ins in data.get("insights", []):
                st.markdown(f"- {ins}")
            with st.expander("Raw JSON"):
                st.json(data)
        except:
            st.warning("Could not parse JSON.")
            st.code(raw)


# Data Augmentation
elif page == "Data Augmentation":
    st.markdown("<h1>Data Augmentation</h1>", unsafe_allow_html=True)
    st.markdown('<p class="sub">Upload a CSV, generate more rows like it.</p>', unsafe_allow_html=True)

    uploaded = st.file_uploader("Upload a CSV file", type=["csv"])
    n_rows = st.slider("Rows to generate", 5, 30, 10)

    if uploaded:
        df = pd.read_csv(uploaded)
        st.markdown("**Your data**")
        st.dataframe(df, use_container_width=True)

        if st.button("Generate synthetic rows"):
            prompt = f"""
You are a synthetic data expert. Here is a dataset:

{df.to_string(index=False)}

Generate {n_rows} more realistic rows following the exact same columns and style.
Return ONLY raw CSV (header + rows), no markdown, no explanation.
"""
            with st.spinner("Generating..."):
                csv_text = clean(model.generate_content(prompt).text)

            try:
                gen_df = pd.read_csv(StringIO(csv_text))
                st.markdown("**Generated rows**")
                st.dataframe(gen_df, use_container_width=True)
                st.download_button("Download CSV", csv_text, "synthetic_data.csv", "text/csv")
            except:
                st.warning("Could not parse output.")
                st.code(csv_text)
    else:
        st.info("Upload a CSV to get started.")


# Document QA 
elif page == "Document QA":
    st.markdown("<h1>Document QA</h1>", unsafe_allow_html=True)
    st.markdown('<p class="sub">Upload a PDF and ask anything about it.</p>', unsafe_allow_html=True)

    uploaded_pdf = st.file_uploader("Upload a PDF", type=["pdf"])

    if uploaded_pdf:
        reader = PdfReader(uploaded_pdf)
        doc_text = "".join(p.extract_text() or "" for p in reader.pages)
        st.success(f"{len(reader.pages)} page(s) loaded, {len(doc_text):,} characters extracted.")

        with st.expander("Preview text"):
            st.text(doc_text[:1000])

        question = st.text_input("Your question")
        if st.button("Get answer") and question.strip():
            prompt = f"""
Answer the question based ONLY on the PDF below. If the answer isn't there, say so.

PDF:
{doc_text}

Question: {question}
"""
            with st.spinner("Reading..."):
                st.markdown(model.generate_content(prompt).text)
    else:
        st.info("Upload a PDF to get started.")


# NL to SQL
elif page == "NL to SQL":
    st.markdown("<h1>Natural Language to SQL</h1>", unsafe_allow_html=True)
    st.markdown('<p class="sub">Ask a question in plain English — Gemini writes and runs the SQL.</p>', unsafe_allow_html=True)

    @st.cache_resource
    def get_db():
        conn = sqlite3.connect(":memory:", check_same_thread=False)
        conn.executescript("""
        CREATE TABLE customer (customer_id INTEGER PRIMARY KEY, name TEXT, email TEXT, join_date TEXT);
        CREATE TABLE sales (sale_id INTEGER PRIMARY KEY, customer_id INTEGER, product TEXT, amount REAL, sale_date TEXT);
        INSERT INTO customer VALUES (1,'Aman','aman@gmail.com','2026-01-10'),(2,'Riya','riya@gmail.com','2026-02-15'),
            (3,'Karan','karan@gmail.com','2026-03-01'),(4,'Priya','priya@gmail.com','2026-03-20'),(5,'Rohan','rohan@gmail.com','2026-04-05');
        INSERT INTO sales VALUES (1,1,'Laptop',1200,'2026-05-27'),(2,2,'Phone',800,'2026-05-28'),
            (3,1,'Mouse',50,'2026-05-29'),(4,3,'Tablet',600,'2026-05-29'),(5,4,'Headphones',300,'2026-05-30'),
            (6,5,'Keyboard',150,'2026-05-31'),(7,2,'Monitor',950,'2026-06-01'),(8,3,'Webcam',120,'2026-06-02');
        """)
        conn.commit()
        return conn

    conn = get_db()

    with st.expander("See the data"):
        c1, c2 = st.columns(2)
        c1.markdown("**Customers**")
        c1.dataframe(pd.read_sql("SELECT * FROM customer", conn), use_container_width=True)
        c2.markdown("**Sales**")
        c2.dataframe(pd.read_sql("SELECT * FROM sales", conn), use_container_width=True)

    st.markdown("**Try one of these:**")
    suggestions = [
        "Which customer has the highest total sales?",
        "List all products sold in the last 3 days",
        "How many purchases did each customer make?",
        "Total revenue per product",
    ]
    cols = st.columns(2)
    for i, s in enumerate(suggestions):
        if cols[i % 2].button(s, key=f"s{i}"):
            st.session_state["q"] = s

    question = st.text_input("Or type your own question", value=st.session_state.get("q", ""))

    if st.button("Generate and run SQL") and question.strip():
        prompt = f"""
You are a SQLite expert. Convert this question to a SQL query.

Tables:
- customer(customer_id, name, email, join_date)
- sales(sale_id, customer_id, product, amount, sale_date  -- format YYYY-MM-DD)

Rules: Return ONLY the SQL query, no markdown, no explanation. Use DATE('now','-N days') for relative dates.

Question: {question}
"""
        with st.spinner("Generating SQL..."):
            sql = clean(model.generate_content(prompt).text, fences=("```sql","```"))

        st.markdown("**Generated SQL**")
        st.code(sql, language="sql")

        try:
            cur = conn.cursor()
            cur.execute(sql)
            rows = cur.fetchall()
            cols_names = [d[0] for d in cur.description] if cur.description else []
            st.markdown("**Results**")
            if not rows:
                st.info("No results found.")
            else:
                st.dataframe(pd.DataFrame(rows, columns=cols_names), use_container_width=True)
                st.caption(f"{len(rows)} row(s) returned.")
        except Exception as e:
            st.error(f"Error running query: {e}")