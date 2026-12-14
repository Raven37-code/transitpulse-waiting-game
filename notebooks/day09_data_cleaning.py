
import pandas as pd

# Load the processed bus arrival dataset
df = pd.read_csv("data/processed/bus_arrivals_with_delays.csv")

# Display the first five rows
print(df.head())

# Display the dataset size
print("Dataset shape:", df.shape)
# Check for duplicate records
print("Duplicate rows:", df.duplicated().sum())

# Check for duplicate arrival IDs
print("Duplicate arrival IDs:", df["arrival_id"].duplicated().sum())
# Check missing values in every column
print("\nMissing values by column:")
print(df.isnull().sum())

# Calculate total missing values
print("\nTotal missing values:", df.isnull().sum().sum())
# Check for negative delays
negative_delays = df[df["delay_minutes"] < 0]

print("\nNegative delay records:")
print(negative_delays)

# Check for delays greater than 15 minutes
large_delays = df[df["delay_minutes"] > 15]

print("\nDelays greater than 15 minutes:")
print(large_delays[["bus_id", "delay_minutes"]])
# Summarise delay statistics
print("\nDelay summary:")
print(df["delay_minutes"].describe())