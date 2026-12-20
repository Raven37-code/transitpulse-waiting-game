import pandas as pd
import matplotlib.pyplot as plt

# Load individual bus headways
df = pd.read_csv("data/processed/bus_headways.csv")

# Exclude the first bus because it has no previous bus
df = df.dropna(subset=["headway_minutes"])

# Create a hypothetical scenario with a consistent 10-minute headway
df["scenario_headway_minutes"] = 10

# Calculate the difference from the target headway
df["observed_deviation"] = (
    df["headway_minutes"] - 10
)

# Display observed and scenario results
print("Observed vs Hypothetical Headways:")
print(df)

# Compare summary statistics
print("\nScenario Comparison:")
print(
    "Observed average headway:",
    round(df["headway_minutes"].mean(), 2)
)
print(
    "Hypothetical average headway:",
    round(df["scenario_headway_minutes"].mean(), 2)
)
print(
    "Observed headway range:",
    round(df["headway_minutes"].min(), 2),
    "to",
    round(df["headway_minutes"].max(), 2)
)

# Save scenario data
df.to_csv(
    "data/processed/day19_scenario_comparison.csv",
    index=False
)

# Create comparison chart
plt.figure(figsize=(10, 6))

plt.plot(
    df["bus_id"],
    df["headway_minutes"],
    marker="o",
    label="Observed Headway"
)

plt.plot(
    df["bus_id"],
    df["scenario_headway_minutes"],
    marker="o",
    linestyle="--",
    label="Hypothetical 10-Minute Headway"
)

plt.axhline(
    y=10,
    linestyle=":",
    label="10-Minute Target"
)

plt.title("Observed vs Hypothetical Bus Headways")
plt.xlabel("Bus ID")
plt.ylabel("Headway (Minutes)")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(
    "visuals/day19_scenario_comparison.png"
)

plt.show()