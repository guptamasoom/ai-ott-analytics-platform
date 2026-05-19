import pandas as pd
import random

from faker import Faker
from datetime import datetime, timedelta

# ---------------------------------------------------
# INITIALIZE
# ---------------------------------------------------

fake = Faker()

# ---------------------------------------------------
# SAMPLE VALUES
# ---------------------------------------------------

event_types = [

    "play",
    "pause",
    "stop",
    "like",
    "watch_complete"

]

devices = [

    "mobile",
    "tv",
    "tablet",
    "laptop"

]

cities = [

    "Mumbai",
    "Delhi",
    "Bangalore",
    "Hyderabad",
    "Pune",
    "Chennai"

]

# ---------------------------------------------------
# GENERATE EVENTS
# ---------------------------------------------------

events = []

for i in range(1, 10001):

    event_time = fake.date_time_between(

        start_date='-30d',

        end_date='now'

    )

    event = {

        "event_id":
            f"E{i}",

        "user_id":
            f"U{random.randint(1,1000)}",

        "movie_id":
            f"M{random.randint(1,200)}",

        "event_type":
            random.choice(event_types),

        "device_type":
            random.choice(devices),

        "city":
            random.choice(cities),

        "watch_time_mins":
            random.randint(1,180),

        "event_timestamp":
            event_time

    }

    events.append(event)

# ---------------------------------------------------
# CREATE DATAFRAME
# ---------------------------------------------------

df = pd.DataFrame(events)

# ---------------------------------------------------
# SAVE CSV
# ---------------------------------------------------

output_path = (

    "ai_ott_analytics_platform/"
    "datasets/raw/watch_events/watch_events.csv"

)

df.to_csv(

    output_path,

    index=False
)

# ---------------------------------------------------
# SUCCESS MESSAGE
# ---------------------------------------------------

print("\n✅ Watch events dataset created successfully!\n")

print(df.head())
# python ai_ott_analytics_platform/data_generation/generate_watch_events.py