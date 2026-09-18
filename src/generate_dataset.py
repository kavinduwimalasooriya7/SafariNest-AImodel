import pandas as pd
import numpy as np
from rules import get_zone


ANIMALS = ["Elephant", "Leopard", "Sloth Bear", "Deer", "Peacock"]

TIME_OF_DAY = ["Dawn", "Midday", "Afternoon"]

WEATHER = ["Sunny", "Overcast", "Rainy"]

SEASON = ["Dry", "Wet"]

NUM_RECORDS = 15000  


records = []

for i in range(NUM_RECORDS):

    animal = np.random.choice(ANIMALS)
    time_of_day = np.random.choice(TIME_OF_DAY)
    weather = np.random.choice(WEATHER)
    season = np.random.choice(SEASON)

   
    zone = get_zone(
        animal,
        time_of_day,
        season,
        weather
    )

    records.append([
        animal,
        time_of_day,
        weather,
        season,
        zone
    ])


#creating dataframe
df = pd.DataFrame(
    records,
    columns=[
        "animal",
        "time_of_day",
        "weather",
        "season",
        "zone"
    ]
)


# SAVE DATASET

output_path = "../data/safari_dataset.csv"
df.to_csv(output_path, index=False)

print("Dataset generated successfully!")
print(df.head())
print(df["zone"].value_counts())