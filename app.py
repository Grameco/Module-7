import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")

# Page title
st.title("Generative AI for Data Engineering")

st.write("Ask anything related to Data Engineering, SQL, ETL, or AI.")

# User input
user_input = st.text_area("Enter your prompt")

# Button
if st.button("Generate Response"):

    if user_input.strip() == "":
        st.warning("Please enter a prompt.")

    else:
        with st.spinner("Generating response..."):

            response = model.generate_content(user_input)

            st.subheader("Gemini Response")

            st.write(response.text)