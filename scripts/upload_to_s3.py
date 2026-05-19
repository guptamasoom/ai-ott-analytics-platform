import boto3
import os

# ---------------------------------------------------
# AWS PROFILE CONFIG
# ---------------------------------------------------

AWS_PROFILE = "dev1"

BUCKET_NAME = "masoom-ai-ott-lakehouse-2026"

LOCAL_BASE_PATH = (
    "ai_ott_analytics_platform/datasets/raw"
)

# ---------------------------------------------------
# CREATE AWS SESSION
# ---------------------------------------------------

session = boto3.Session(

    profile_name=AWS_PROFILE,

    region_name="us-east-1"
)

# ---------------------------------------------------
# CREATE S3 CLIENT
# ---------------------------------------------------

s3 = session.client("s3")

# ---------------------------------------------------
# FILES TO UPLOAD
# ---------------------------------------------------

files_to_upload = [

    {
        "local_path":
            f"{LOCAL_BASE_PATH}/users/users.csv",

        "s3_key":
            "raw/users/users.csv"
    },

    {
        "local_path":
            f"{LOCAL_BASE_PATH}/movies/movies.csv",

        "s3_key":
            "raw/movies/movies.csv"
    },

    {
        "local_path":
            f"{LOCAL_BASE_PATH}/watch_events/watch_events.csv",

        "s3_key":
            "raw/watch_events/watch_events.csv"
    },

    {
        "local_path":
            f"{LOCAL_BASE_PATH}/subscriptions/subscriptions.csv",

        "s3_key":
            "raw/subscriptions/subscriptions.csv"
    }

]

# ---------------------------------------------------
# UPLOAD FILES
# ---------------------------------------------------

print("\n🚀 Starting S3 Upload Process...\n")

for file in files_to_upload:

    local_path = file["local_path"]

    s3_key = file["s3_key"]

    try:

        if os.path.exists(local_path):

            s3.upload_file(

                local_path,

                BUCKET_NAME,

                s3_key
            )

            print(
                f"✅ Uploaded Successfully: {s3_key}"
            )

        else:

            print(
                f"❌ File Not Found: {local_path}"
            )

    except Exception as e:

        print(
            f"❌ Upload Failed: {s3_key}"
        )

        print("Error:", e)

# ---------------------------------------------------
# COMPLETED
# ---------------------------------------------------

print("\n🔥 All S3 uploads completed!\n")