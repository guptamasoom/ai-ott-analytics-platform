import pandas as pd
import snowflake.connector
import boto3
import s3fs

# ---------------------------------------------------
# AWS CONFIG
# ---------------------------------------------------

AWS_PROFILE = "dev1"

BUCKET_NAME = "masoom-ai-ott-lakehouse-2026"

# ---------------------------------------------------
# CREATE AWS SESSION
# ---------------------------------------------------

session = boto3.Session(

    profile_name=AWS_PROFILE,

    region_name="us-east-1"
)

# ---------------------------------------------------
# READ GOLD PARQUET FROM S3
# ---------------------------------------------------

gold_path = (

    "masoom-ai-ott-lakehouse-2026/"
    "gold/user_engagement/"
)

df = pd.read_parquet(

    gold_path,

    filesystem=s3fs.S3FileSystem(
        profile=AWS_PROFILE
    )
)

print("\n✅ Gold data loaded from S3\n")

print(df.head())

# ---------------------------------------------------
# SNOWFLAKE CONNECTION
# ---------------------------------------------------

conn = snowflake.connector.connect(

    user='MYLO0715',

    password='**********',

    account='QZDWHVJ-ZI80761',

    warehouse='OTT_WH',

    database='OTT_AI_ANALYTICS',

    schema='GOLD'

)

cursor = conn.cursor()

# ---------------------------------------------------
# CREATE TABLE
# ---------------------------------------------------

create_table_query = """

CREATE OR REPLACE TABLE USER_ENGAGEMENT (

    USER_ID STRING,

    CITY STRING,

    TOTAL_EVENTS NUMBER,

    TOTAL_WATCH_TIME FLOAT,

    AVG_WATCH_TIME FLOAT,

    ENGAGEMENT_CATEGORY STRING

)

"""

cursor.execute(create_table_query)

print("\n✅ Snowflake table created\n")

# ---------------------------------------------------
# INSERT DATA
# ---------------------------------------------------

for _, row in df.iterrows():

    insert_query = f"""

    INSERT INTO USER_ENGAGEMENT VALUES (

        '{row['user_id']}',
        '{row['city']}',
        {row['total_events']},
        {row['total_watch_time']},
        {row['avg_watch_time']},
        '{row['engagement_category']}'

    )

    """

    cursor.execute(insert_query)

print("\n🔥 Data inserted into Snowflake successfully!\n")

# ---------------------------------------------------
# VERIFY DATA
# ---------------------------------------------------

cursor.execute(

    "SELECT * FROM USER_ENGAGEMENT LIMIT 10"
)

results = cursor.fetchall()

print("\n📊 Sample Snowflake Data:\n")

for row in results:

    print(row)

# ---------------------------------------------------
# CLOSE CONNECTION
# ---------------------------------------------------

cursor.close()

conn.close()