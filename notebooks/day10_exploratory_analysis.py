
import pandas as pd
import matplotlib.pyplot as plt

# Load the processed dataset
df = pd.read_csv("data/processed/bus_arrivals_with_delays.csv")

# Display the dataset
print(df.head())

# Display basic delay statistics
print("\nDelay statistics:")
print(df["delay_minutes"].describe())

# Create a bar chart of bus delays
plt.figure(figsize=(10, 5))

plt.bar(df["bus_id"], df["delay_minutes"])

plt.title("Bus Delay by Bus ID")
plt.xlabel("Bus ID")
plt.ylabel("Delay (minutes)")

# Calculate average delay
average_delay = df["delay_minutes"].mean()

# Draw the average delay line
plt.axhline(
    y=average_delay,
    color="red",
    linestyle="--",
    label=f"Average delay: {average_delay:.1f} min"
)

plt.legend()
plt.tight_layout()
plt.savefig("visuals/bus_delay_by_bus.png", dpi=300)
plt.show()

# Create a histogram of bus delays
plt.figure(figsize=(8, 5))

plt.hist(df["delay_minutes"], bins=5, edgecolor="black")

plt.title("Distribution of Bus Delays")
plt.xlabel("Delay (minutes)")
plt.ylabel("Number of buses")

plt.tight_layout()
plt.savefig("visuals/bus_delay_distribution.png", dpi=300)
plt.show()
