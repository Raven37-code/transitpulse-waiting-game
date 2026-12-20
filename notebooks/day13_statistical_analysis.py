
import pandas as pd
import matplotlib.pyplot as plt

# Load the processed dataset
df = pd.read_csv("data/processed/bus_arrivals_with_delays.csv")

# Convert actual arrival times
df["actual_time"] = pd.to_datetime(df["actual_time"])

# Sort by actual arrival time
df = df.sort_values("actual_time")

# Calculate headway between consecutive buses
df["headway_minutes"] = (
    df["actual_time"].diff().dt.total_seconds() / 60
)
# Export individual bus headways for Power BI
df[["bus_id", "headway_minutes"]].to_csv(
    "data/processed/bus_headways.csv",
    index=False
)
# Display data
print(df[["bus_id", "delay_minutes", "headway_minutes"]])

# Calculate Pearson correlation
correlation = df["delay_minutes"].corr(
    df["headway_minutes"]
)

print("\nCorrelation coefficient:", round(correlation, 3))

# Create scatter plot
plt.figure(figsize=(8, 5))

plt.scatter(
    df["headway_minutes"],
    df["delay_minutes"]
)

plt.title("Relationship Between Headway and Bus Delay")
plt.xlabel("Headway (minutes)")
plt.ylabel("Bus Delay (minutes)")

plt.tight_layout()
plt.savefig("visuals/headway_vs_delay.png", dpi=300)
plt.show()
# Categorize headway patterns
df["headway_category"] = df["headway_minutes"].apply(
    lambda x: (
        "Short headway" if x < 5
        else "Normal headway" if x <= 15
        else "Long headway"
    ) if pd.notna(x) else "First bus"
)

# Compare average delays by headway category
category_analysis = df.groupby(
    "headway_category"
)["delay_minutes"].mean()

print("\nAverage delay by headway category:")
print(category_analysis.round(2))