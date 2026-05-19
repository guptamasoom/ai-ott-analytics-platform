from sql_generator import generate_sql

from sql_executor import execute_sql

from prompt_builder import build_prompt

from ollama_generator import generate_response

# ---------------------------------------------------
# USER QUESTION
# ---------------------------------------------------

question = input(

    "\n💬 Ask your analytics question:\n\n"
)

# ---------------------------------------------------
# GENERATE SQL
# ---------------------------------------------------

sql_query = generate_sql(

    question
)

# ---------------------------------------------------
# PRINT GENERATED SQL
# ---------------------------------------------------

print("\n🔥 Generated SQL:\n")

print(sql_query)

# ---------------------------------------------------
# EXECUTE SQL
# ---------------------------------------------------

df = execute_sql(

    sql_query
)

# ---------------------------------------------------
# PRINT DATA
# ---------------------------------------------------

print("\n📊 Retrieved Analytics Data:\n")

print(df)

# ---------------------------------------------------
# CONVERT DATA TO CONTEXT
# ---------------------------------------------------

context = df.to_string(index=False)

# ---------------------------------------------------
# BUILD PROMPT
# ---------------------------------------------------

prompt = build_prompt(

    question,

    context
)

# ---------------------------------------------------
# GENERATE FINAL AI RESPONSE
# ---------------------------------------------------

response = generate_response(

    prompt
)

# ---------------------------------------------------
# PRINT FINAL RESPONSE
# ---------------------------------------------------

print("\n🤖 AI Business Insight:\n")

print(response)