import streamlit as st

from scripts.sql_generator import generate_sql

from scripts.sql_executor import execute_sql

from scripts.prompt_builder import build_prompt

from scripts.ollama_generator import generate_response

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(

    page_title="AI OTT Analytics Assistant",

    layout="wide"
)

# ---------------------------------------------------
# PAGE TITLE
# ---------------------------------------------------

st.title(

    "🎬 AI OTT Analytics Assistant"
)

st.write(

    "Ask business questions using natural language."
)

# ---------------------------------------------------
# SESSION STATE
# ---------------------------------------------------

if "messages" not in st.session_state:

    st.session_state.messages = []

# ---------------------------------------------------
# DISPLAY CHAT HISTORY
# ---------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(

        message["role"]
    ):

        st.markdown(

            message["content"]
        )

# ---------------------------------------------------
# USER INPUT
# ---------------------------------------------------

question = st.chat_input(

    "Ask your OTT analytics question..."
)

# ---------------------------------------------------
# PROCESS QUESTION
# ---------------------------------------------------

if question:

    # ---------------------------------------------------
    # SAVE USER MESSAGE
    # ---------------------------------------------------

    st.session_state.messages.append(

        {
            "role": "user",

            "content": question
        }
    )

    # ---------------------------------------------------
    # DISPLAY USER MESSAGE
    # ---------------------------------------------------

    with st.chat_message("user"):

        st.markdown(question)

    try:

        # ---------------------------------------------------
        # GENERATE SQL
        # ---------------------------------------------------

        sql_query = generate_sql(

            question
        )

        # ---------------------------------------------------
        # DEBUG SQL
        # ---------------------------------------------------

        st.subheader(

            "🛠 DEBUG SQL"
        )

        st.code(

            sql_query,

            language="sql"
        )

        # ---------------------------------------------------
        # EXECUTE SQL
        # ---------------------------------------------------

        df = execute_sql(

            sql_query
        )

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
        # GENERATE AI RESPONSE
        # ---------------------------------------------------

        response = generate_response(

            prompt
        )

        # ---------------------------------------------------
        # SAVE ASSISTANT MESSAGE
        # ---------------------------------------------------

        st.session_state.messages.append(

            {
                "role": "assistant",

                "content": response
            }
        )

        # ---------------------------------------------------
        # DISPLAY RESPONSE
        # ---------------------------------------------------

        with st.chat_message("assistant"):

            st.subheader(

                "🔥 Generated SQL"
            )

            st.code(

                sql_query,

                language="sql"
            )

            st.subheader(

                "📊 Retrieved Analytics Data"
            )

            st.dataframe(df)

            st.subheader(

                "🤖 AI Business Insights"
            )

            st.markdown(response)

    except Exception as e:

        st.error(

            f"❌ Error occurred:\n\n{str(e)}"
        )

    # C:/Users/masoo/AppData/Local/Programs/Python/Python311/python.exe -m streamlit run ai_ott_analytics_platform/app.py