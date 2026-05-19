import snowflake.connector
import pandas as pd

# ---------------------------------------------------
# GET ANALYTICS DATA
# ---------------------------------------------------

def get_analytics_data():

    # ---------------------------------------------------
    # SNOWFLAKE CONNECTION
    # ---------------------------------------------------

    conn = snowflake.connector.connect(

        user='MYLO0715',

        password='**********',

        account='888888',

        warehouse='OTT_WH',

        database='OTT_AI_ANALYTICS',

        schema='GOLD'
    )

    # ---------------------------------------------------
    # QUERY
    # ---------------------------------------------------

    query = """

    SELECT
        city,
        SUM(total_watch_time) AS total_watch_time,
        AVG(avg_watch_time) AS avg_watch_time
    FROM USER_ENGAGEMENT
    GROUP BY city
    ORDER BY total_watch_time DESC
    LIMIT 5

    """

    # ---------------------------------------------------
    # FETCH DATA
    # ---------------------------------------------------

    df = pd.read_sql(

        query,

        conn
    )

    # ---------------------------------------------------
    # CLOSE CONNECTION
    # ---------------------------------------------------

    conn.close()

    # ---------------------------------------------------
    # RETURN DATAFRAME
    # ---------------------------------------------------

    return df