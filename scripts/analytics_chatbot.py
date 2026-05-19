from snowflake_retriever import get_analytics_data

from prompt_builder import build_prompt

from ollama_generator import generate_response

# ---------------------------------------------------
# USER QUESTION
# ---------------------------------------------------

question = input(

    "\n💬 Ask your OTT analytics question:\n\n"
)

# ---------------------------------------------------
# RETRIEVE DATA
# ---------------------------------------------------

df = get_analytics_data()

# ---------------------------------------------------
# CONVERT DATA TO TEXT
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
# GENERATE AI RESPONSE
# ---------------------------------------------------

response = generate_response(

    prompt
)

# ---------------------------------------------------
# PRINT RESPONSE
# ---------------------------------------------------

print("\n🤖 AI Analytics Response:\n")

print(response)