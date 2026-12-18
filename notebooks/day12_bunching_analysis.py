
import pandas as pd
import matplotlib.pyplot as plt

# Load processed bus arrival data
df = pd.read_csv("data/processed/bus_arrivals_with_delays.csv")

# Convert actual arrival times
df["actual_time"] = pd.to_datetime(df["actual_time"])

# Sort buses by actual arrival time
df = df.sort_values("actual_time")

# Calculate headways
df["headway_minutes"] = (
    df["actual_time"].diff().dt.total_seconds() / 60
)

# Display the results
print(df[["bus_id", "headway_minutes"]])

# Create a chart of actual headways
plt.figure(figsize=(10, 5))

plt.bar(df["bus_id"], df["headway_minutes"])

# Add a reference line for the scheduled 10-minute headway
plt.axhline(
    y=10,
    color="red",
    linestyle="--",
    label="Scheduled headway: 10 minutes"
)

plt.title("Time Gap Between Consecutive Buses")
plt.xlabel("Bus ID")
plt.ylabel("Headway (minutes)")

plt.legend()
plt.tight_layout()

# Save the chart
plt.savefig("visuals/bus_headway_analysis.png", dpi=300)

plt.show()
