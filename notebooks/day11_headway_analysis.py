
import pandas as pd

# Load the processed bus arrival data
df = pd.read_csv("data/processed/bus_arrivals_with_delays.csv")

# Convert actual arrival times into datetime values
df["actual_time"] = pd.to_datetime(
    df["actual_time"]
)

# Sort buses by actual arrival time
df = df.sort_values("actual_time")

# Calculate time between consecutive buses
df["headway_minutes"] = (
    df["actual_time"].diff().dt.total_seconds() / 60
)

# Display bus IDs, arrival times and headways
print(
    df[["bus_id", "actual_time", "headway_minutes"]]
)

# Calculate average actual headway
average_headway = df["headway_minutes"].mean()

print("\nAverage actual headway:", round(average_headway, 2), "minutes")

# Compare with scheduled headway
scheduled_headway = 10

print("Scheduled headway:", scheduled_headway, "minutes")

print(
    "Difference:",
    round(average_headway - scheduled_headway, 2),
    "minutes"
)

# Calculate headway variation
print("\nHeadway analysis:")

print(
    "Shortest headway:",
    df["headway_minutes"].min(),
    "minutes"
)

print(
    "Longest headway:",
    df["headway_minutes"].max(),
    "minutes"
)

print(
    "Headway standard deviation:",
    round(df["headway_minutes"].std(), 2),
    "minutes"
)

# Identify potential bus bunching
bunching = df[df["headway_minutes"] < 5]

print("\nPotential bus bunching:")
print(bunching[["bus_id", "headway_minutes"]])

# Identify long service gaps
long_gaps = df[df["headway_minutes"] > 15]

print("\nLong service gaps:")
print(long_gaps[["bus_id", "headway_minutes"]])

# Create a summary of headway analysis
summary = {
    "average_headway": df["headway_minutes"].mean(),
    "minimum_headway": df["headway_minutes"].min(),
    "maximum_headway": df["headway_minutes"].max(),
    "headway_std": df["headway_minutes"].std(),
    "potential_bunching_events": len(bunching),
    "long_service_gaps": len(long_gaps)
}

# Convert summary into a DataFrame
summary_df = pd.DataFrame([summary])

# Save the summary
summary_df.to_csv(
    "data/processed/headway_summary.csv",
    index=False
)

print("\nHeadway summary saved successfully!")
