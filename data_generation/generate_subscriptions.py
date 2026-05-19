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

plans = [

    "Basic",
    "Standard",
    "Premium"

]

statuses = [

    "Active",
    "Cancelled",
    "Expired"

]

payment_methods = [

    "UPI",
    "Credit Card",
    "Debit Card",
    "Net Banking"

]

# ---------------------------------------------------
# GENERATE SUBSCRIPTIONS
# ---------------------------------------------------

subscriptions = []

for i in range(1, 1001):

    start_date = fake.date_between(

        start_date='-2y',

        end_date='today'

    )

    renewal_date = fake.date_between(

        start_date='today',

        end_date='+1y'

    )

    subscription = {

        "subscription_id":
            f"S{i}",

        "user_id":
            f"U{i}",

        "subscription_plan":
            random.choice(plans),

        "subscription_status":
            random.choice(statuses),

        "payment_method":
            random.choice(payment_methods),

        "monthly_price":
            random.choice([199, 499, 799]),

        "start_date":
            start_date,

        "renewal_date":
            renewal_date

    }

    subscriptions.append(subscription)

# ---------------------------------------------------
# CREATE DATAFRAME
# ---------------------------------------------------

df = pd.DataFrame(subscriptions)

# ---------------------------------------------------
# SAVE CSV
# ---------------------------------------------------

output_path = (

    "ai_ott_analytics_platform/"
    "datasets/raw/subscriptions/subscriptions.csv"

)

df.to_csv(

    output_path,

    index=False
)

# ---------------------------------------------------
# SUCCESS MESSAGE
# ---------------------------------------------------

print("\n✅ Subscription dataset created successfully!\n")

print(df.head())
# python ai_ott_analytics_platform/data_generation/generate_subscriptions.py