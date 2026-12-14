
import pandas as pd

# Load our bus arrival dataset
df = pd.read_csv("data/raw/bus_arrivals.csv")

# Display the first five rows
print(df.head())

# Display the number of rows and columns
print(df.shape)

# Display column names and data types
print(df.info())
# Check for missing values in each column
print(df.isnull().sum())
# Convert time columns from text into datetime values
df["scheduled_time"] = pd.to_datetime(
    df["scheduled_time"],
    format="%H:%M"
)

df["actual_time"] = pd.to_datetime(
    df["actual_time"],
    format="%H:%M"
)

# Display the updated data types
print(df.dtypes)
# Calculate delay in minutes
df["delay_minutes"] = (
    df["actual_time"] - df["scheduled_time"]
).dt.total_seconds() / 60

# Display bus IDs and their delays
print(df[["bus_id", "delay_minutes"]])
# Save the updated dataset to a new CSV file
df.to_csv(
    "data/processed/bus_arrivals_with_delays.csv",
    index=False
)