# Text-to-SQL Query Generator

A Streamlit app that converts natural language queries into SQL statements using NLP and rule-based logic, and executes them on a sample database.

## Features

- Enter natural language queries (e.g., "show all students", "students older than 21").
- Converts queries to SQL using a sequence-to-sequence model and rule-based fallback.
- Executes SQL on a sample SQLite database and displays results.
- User-friendly Streamlit interface.

## Setup

1. **Clone the repository
   
   git clone https://github.com/yourusername/Text-to-SQL.git
   cd Text-to-SQL
  

2. **Install dependencies
   
   pip install -r requirements.txt
   
   (If you don’t have a requirements.txt, install manually: streamlit transformers torch sentencepiece pandas)

3. **Run the app
   
   streamlit run app/ui.py
   

## Example Queries

- Show all students
- List students older than 21
- Show students with grade A
- Names of students with grade B
- Student names and their grades

## Project Structure


app/
  ├── ui.py           # Streamlit UI
  ├── query_engine.py # NLP and rule-based SQL generation
  └── db_utils.py     # Database connection and query execution
data/
  └── sample.db       # Sample SQLite database


## Screenshots
<img width="1900" height="718" alt="image" src="https://github.com/user-attachments/assets/735f23ed-12f7-4b53-be4b-2dfdeea94eee" />



## License

MIT License
