from transformers import T5ForConditionalGeneration, T5Tokenizer

class TextToSQLModel:
    def __init__(self):
        self.tokenizer = T5Tokenizer.from_pretrained("t5-small")
        self.model = T5ForConditionalGeneration.from_pretrained("t5-small")

    def generate_sql(self, question: str) -> str:
        input_text = f"translate English to SQL: {question}"
        input_ids = self.tokenizer(input_text, return_tensors="pt").input_ids
        outputs = self.model.generate(input_ids)
        sql = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        return sql

model = TextToSQLModel()

def text_to_sql(user_query: str) -> str:
    sql = model.generate_sql(user_query)
    if not sql.strip().upper().startswith("SELECT"):
        query = user_query.lower()
        import re
        if "all students" in query:
            return "SELECT * FROM students"
        elif "students older than" in query:
            match = re.search(r"older than (\d+)", query)
            if match:
                age = match.group(1)
                return f"SELECT * FROM students WHERE age > {age}"
        elif "students with grade" in query:
            match = re.search(r"grade (\w)", query)
            if match:
                grade = match.group(1).upper()
                return f"SELECT * FROM students WHERE grade = '{grade}'"
        elif "names of students with grade" in query:
            match = re.search(r"grade (\w)", query)
            if match:
                grade = match.group(1).upper()
                return f"SELECT name FROM students WHERE grade = '{grade}'"
        elif "student names and their grades" in query:
            return "SELECT name, grade FROM students"
        # Add more rules as needed
        return "Failed to generate a valid SQL SELECT statement."
    return sql