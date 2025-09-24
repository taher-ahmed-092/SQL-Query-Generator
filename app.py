import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
genai.configure(api_key=os.getenv("GENAI_API_KEY"))

# Initialize model
model = genai.GenerativeModel("gemini-1.5-pro")

# Streamlit page config
st.set_page_config(
    page_title="AI SQL Query Generator",
    page_icon="🧠",
    layout="centered",
    initial_sidebar_state="auto",
    menu_items={
        'About': "Generate SQL queries from natural language using Google Generative AI and Streamlit."
    }
)

# Custom CSS for polished UI
st.markdown(
    """
    <style>
    .main {
        background: linear-gradient(135deg, #e0e7ff 0%, #f0fdfa 100%);
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 4px 32px rgba(0,0,0,0.08);
    }
    .stTextInput>div>div>input, .stTextArea>div>div>textarea {
        border-radius: 10px;
        border: 2px solid #6366f1;
    }
    .stButton>button {
        background: linear-gradient(90deg, #6366f1 0%, #06b6d4 100%);
        color: white;
        border-radius: 10px;
        font-weight: bold;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Page title
st.title("SQL Query Generator")
st.subheader("Describe your data need in plain English, get SQL instantly!")

# Example prompts
example_prompts = [
    "Show all customers from California who purchased in 2023",
    "List top 10 products by revenue in 2024",
    "Find employees with salary above 50000 in New York",
    "Count the number of orders per month in 2023"
]

# SQL dialect selection
dialect = st.selectbox("Choose SQL dialect", ["MySQL", "PostgreSQL", "SQLite", "SQL Server"])

# User input
with st.form("sql_form"):
    user_input = st.text_area(
        "Enter your request",
        height=120,
        placeholder="Type your data question here..."
    )
    submitted = st.form_submit_button("Generate SQL")

# Main generation logic
if submitted:
    if user_input.strip():
        with st.spinner("Generating SQL query..."):
            prompt = (
                f"You are an expert SQL developer. "
                f"Given the following request, write a syntactically correct {dialect} SQL query. "
                "Only output the SQL code, nothing else.\n\n"
                f"Request: {user_input}\n\nSQL:"
            )
            try:
                response = model.generate_content(prompt)
                sql_code = response.text.strip()
                st.code(sql_code, language="sql")
                st.success("✅ SQL query generated!")
                
                # Optional: Download SQL
                st.download_button(
                    label="Download SQL",
                    data=sql_code,
                    file_name="generated_query.sql",
                    mime="text/sql"
                )
            except Exception as e:
                st.error(f"Error generating SQL: {e}")
    else:
        st.warning("⚠️ Please enter a request to generate SQL.")

# Footer
st.markdown(
    """
    <style>
    /* Main container background */
    .main {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%); /* dark blue-gray gradient */
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 4px 32px rgba(0,0,0,0.5);
        color: #f1f5f9; /* light text color */
    }

    /* Title and subtitles text color */
    .css-1v3fvcr h1, .css-1v3fvcr h2, .css-1v3fvcr h3 {
        color: #f8fafc; /* bright white */
        font-weight: bold;
    }

    /* TextArea and TextInput styling */
    .stTextInput>div>div>input,
    .stTextArea>div>div>textarea {
        border-radius: 10px;
        border: 2px solid #3b82f6;
        background-color: #1e293b; /* dark input background */
        color: #f1f5f9; /* light text */
    }

    /* Button styling */
    .stButton>button {
        background: linear-gradient(90deg, #3b82f6 0%, #06b6d4 100%);
        color: white;
        border-radius: 10px;
        font-weight: bold;
    }

    /* Dropdown styling */
    .stSelectbox>div>div>div>div {
        border-radius: 10px;
        border: 2px solid #3b82f6;
        background-color: #1e293b;
        color: #f1f5f9;
    }

    /* Markdown text color */
    .stMarkdown p, .stMarkdown li {
        color: #f1f5f9;
    }
    </style>
    """,
    unsafe_allow_html=True
)
