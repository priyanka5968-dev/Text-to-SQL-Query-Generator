import streamlit as st
from query_engine import text_to_sql
from db_utils import run_query

st.title("Text-to-SQL Query Generator (Tier A)")

user_input = st.text_input("Enter your query (e.g., 'show all students')")

if st.button("Run"):
    sql_query = text_to_sql(user_input)
    st.write("Generated SQL:", sql_query)

    if sql_query.startswith("SELECT"):
        result = run_query(sql_query)
        st.dataframe(result)
    else:
        st.error(sql_query)
