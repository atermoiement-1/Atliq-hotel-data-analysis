import pandas as pd
import os

# create outputs folder if not present
os.makedirs("../outputs/tables", exist_ok=True)

# load processed dataset
df = pd.read_csv("../data/processed/hotel_booking_cleaned.csv")

# room category summary
room_summary = df["room_category"].value_counts().reset_index()
room_summary.columns = ["room_category", "booking_count"]

room_summary.to_csv("../outputs/tables/room_category_summary.csv", index=False)

# hotel booking summary
hotel_summary = df["hotel_id"].value_counts().reset_index()
hotel_summary.columns = ["hotel_id", "booking_count"]

hotel_summary.to_csv("../outputs/tables/hotel_booking_summary.csv", index=False)

print("Summary outputs generated successfully.")