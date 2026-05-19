import ollama

# ---------------------------------------------------
# GENERATE SQL QUERY
# ---------------------------------------------------

def generate_sql(question):

    prompt = f"""

You are a Snowflake SQL generator.

Return ONLY executable SQL.

Table:
USER_ENGAGEMENT

Columns:
USER_ID
CITY
TOTAL_EVENTS
TOTAL_WATCH_TIME
AVG_WATCH_TIME
ENGAGEMENT_CATEGORY

Rules:
- ONLY SELECT statements
- No explanations
- No comments
- No markdown
- No extra text
- Use ONLY these columns
- Do not invent column names
- Use simple SQL only

Example 1:

SELECT CITY,
SUM(TOTAL_WATCH_TIME) AS WATCH_TIME
FROM USER_ENGAGEMENT
GROUP BY CITY
ORDER BY WATCH_TIME DESC;

Example 2:

SELECT ENGAGEMENT_CATEGORY,
COUNT(*) AS TOTAL_USERS
FROM USER_ENGAGEMENT
GROUP BY ENGAGEMENT_CATEGORY
ORDER BY TOTAL_USERS DESC;

User Question:
{question}

SQL:

"""

    # ---------------------------------------------------
    # GENERATE RESPONSE
    # ---------------------------------------------------

    response = ollama.chat(

        model='phi3',

        messages=[

            {
                'role': 'user',

                'content': prompt
            }

        ]

    )

    # ---------------------------------------------------
    # EXTRACT RESPONSE
    # ---------------------------------------------------

    sql_query = response['message']['content']

    # ---------------------------------------------------
    # REMOVE MARKDOWN / LABELS
    # ---------------------------------------------------

    sql_query = sql_query.replace(

        "```sql",

        ""
    )

    sql_query = sql_query.replace(

        "```",

        ""
    )

    sql_query = sql_query.replace(

        "SQL:",

        ""
    )

    sql_query = sql_query.replace(

        "Question:",

        ""
    )

    # ---------------------------------------------------
    # KEEP ONLY SQL STARTING FROM SELECT
    # ---------------------------------------------------

    if "SELECT" in sql_query:

        sql_query = sql_query[

            sql_query.index("SELECT"):
        ]

    # ---------------------------------------------------
    # REMOVE COMMENTS
    # ---------------------------------------------------

    lines = sql_query.split("\n")

    clean_lines = []

    for line in lines:

        line = line.strip()

        if line.startswith("#"):

            continue

        if line.startswith("--"):

            continue

        clean_lines.append(line)

    # ---------------------------------------------------
    # JOIN CLEAN SQL
    # ---------------------------------------------------

    sql_query = "\n".join(clean_lines)

    # ---------------------------------------------------
    # KEEP ONLY FIRST SQL STATEMENT
    # ---------------------------------------------------

    if ";" in sql_query:

        sql_query = sql_query.split(";")[0] + ";"

    # ---------------------------------------------------
    # FINAL CLEAN
    # ---------------------------------------------------

    sql_query = sql_query.strip()

    # ---------------------------------------------------
    # FIX COMMON LLM MISTAKES
    # ---------------------------------------------------

    sql_query = sql_query.replace(

        "WATCH hall",

        "WATCH_TIME"
    )

    sql_query = sql_query.replace(

        "HIGHEST_TEMPORARY_STATISTICS",

        "WATCH_TIME"
    )

    sql_query = sql_query.replace(

        "TOP(5)",

        ""
    )

    return sql_query