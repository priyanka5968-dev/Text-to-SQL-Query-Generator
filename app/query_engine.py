def text_to_sql(user_input: str) -> str:
    user_input = user_input.lower()

    if "all students" in user_input:
        return "SELECT * FROM students;"
    elif "names of students" in user_input:
        return "SELECT name FROM students;"
    elif "students with grade a" in user_input:
        return "SELECT * FROM students WHERE grade='A';"
    elif "average age" in user_input:
        return "SELECT AVG(age) as avg_age FROM students;"
    else:
        return "INVALID QUERY - Not supported yet"
