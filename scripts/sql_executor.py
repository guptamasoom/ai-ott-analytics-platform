import snowflake.connector
import pandas as pd

# ---------------------------------------------------
# EXECUTE SQL QUERY
# ---------------------------------------------------

def execute_sql(query):

    # ---------------------------------------------------
    # SNOWFLAKE CONNECTION
    # ---------------------------------------------------

    conn = snowflake.connector.connect(

        user='MYLO0715',

        password='**********',

        account='88888',
        warehouse='OTT_WH',

        database='OTT_AI_ANALYTICS',

        schema='GOLD'
    )

    # ---------------------------------------------------
    # EXECUTE QUERY
    # ---------------------------------------------------

    df = pd.read_sql(

        query,

        conn
    )

    # ---------------------------------------------------
    # CLOSE CONNECTION
    # ---------------------------------------------------

    conn.close()

    return df