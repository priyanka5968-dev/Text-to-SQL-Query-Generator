import streamlit as st
from query_engine import text_to_sql
from db_utils import run_query

st.title("Text-to-SQL Query Generator ")

user_input = st.text_input("Enter your query (e.g., 'show all students')")

if st.button("Run"):
    if not user_input.strip():
        st.warning("Please enter a query.")
    else:
        sql_query = text_to_sql(user_input)
        st.write("Generated SQL:", sql_query)

        if sql_query.strip().upper().startswith("SELECT"):
            result = run_query(sql_query)
            if isinstance(result, str):
                st.error(f"SQL Error: {result}")
            else:
                st.dataframe(result)
        else:
            st.error("Failed to generate a valid SQL SELECT statement.")
