# AI SQL Query Generator

Generate SQL queries from natural language using **Google Generative AI** and **Streamlit**.

---

## Overview

The AI SQL Query Generator allows users to describe their data needs in plain English, and instantly generates syntactically correct SQL queries for multiple database dialects. This project showcases the practical integration of **Large Language Models (LLMs)** with interactive web applications.

- Converts plain English requests into SQL queries.
- Supports **MySQL, PostgreSQL, SQLite, and SQL Server**.
- Interactive **Streamlit** interface with polished UI.
- Optional **SQL download** functionality.

---

## Features

- Input your data query in natural language.
- Select your preferred SQL dialect.
- Auto-generation of SQL code using Google Gemini AI.
- Download the generated SQL as a `.sql` file.
- Example prompts included for quick testing.

---

## Tech Stack

- **Frontend**: Streamlit  
- **Backend/AI**: Google Generative AI (Gemini)  
- **Environment**: Python 3.10+  
- **Security**: `.env` file to store API key  
- **Other libraries**: `python-dotenv`

---

## Usage

1. Ensure your `.env` file contains your API key:

