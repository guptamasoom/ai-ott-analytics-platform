import pandas as pd
import random

from faker import Faker

# ---------------------------------------------------
# INITIALIZE
# ---------------------------------------------------

fake = Faker()

# ---------------------------------------------------
# SAMPLE VALUES
# ---------------------------------------------------

cities = [

    "Mumbai",
    "Delhi",
    "Bangalore",
    "Hyderabad",
    "Pune",
    "Chennai",
    "Kolkata"

]

plans = [

    "Basic",
    "Standard",
    "Premium"

]

# ---------------------------------------------------
# GENERATE USERS
# ---------------------------------------------------

users = []

for i in range(1, 1001):

    user = {

        "user_id":
            f"U{i}",

        "name":
            fake.name(),

        "age":
            random.randint(18, 60),

        "city":
            random.choice(cities),

        "subscription_plan":
            random.choice(plans),

        "signup_date":
            fake.date_between(
                start_date='-2y',
                end_date='today'
            )

    }

    users.append(user)

# ---------------------------------------------------
# CREATE DATAFRAME
# ---------------------------------------------------

df = pd.DataFrame(users)

# ---------------------------------------------------
# SAVE DATASET
# ---------------------------------------------------

output_path = (

    "ai_ott_analytics_platform/"
    "datasets/raw/users/users.csv"

)

df.to_csv(

    output_path,

    index=False
)

# ---------------------------------------------------
# SUCCESS MESSAGE
# ---------------------------------------------------

print("\n✅ Users dataset created successfully!\n")

print(df.head())

# python ai_ott_analytics_platform/data_generation/generate_users.py