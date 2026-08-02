import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

# ==========================================
# LOAD DATASET
# ==========================================

print("=" * 60)
print("RAILWAY DATA ANALYSIS - LEVEL 3")
print("=" * 60)

df = pd.read_csv("Railway_info.csv")

print("\nDataset Loaded Successfully!")

print("\nFirst 5 Records:")
print(df.head())

# ==========================================
# CREATE OUTPUT FOLDER
# ==========================================

if not os.path.exists("Level3_Output"):
    os.makedirs("Level3_Output")

# ==========================================
# TASK 3.1 - PATTERN ANALYSIS
# ==========================================

print("\n" + "=" * 60)
print("TASK 3.1 - PATTERN ANALYSIS")
print("=" * 60)

# ------------------------------------------
# TRAIN DISTRIBUTION THROUGHOUT WEEK
# ------------------------------------------

day_distribution = df["days"].value_counts()

print("\nTrain Distribution Throughout Week:")
print(day_distribution)

# Save to CSV

day_distribution.to_csv(
    "Level3_Output/day_distribution.csv"
)

# ------------------------------------------
# VISUALIZATION 1
# WEEKLY DISTRIBUTION BAR CHART
# ------------------------------------------

plt.figure(figsize=(10, 6))

sns.barplot(
    x=day_distribution.index,
    y=day_distribution.values
)

plt.title("Train Distribution Throughout the Week")
plt.xlabel("Day")
plt.ylabel("Number of Trains")

plt.tight_layout()

plt.savefig(
    "Level3_Output/train_distribution_week.png"
)

plt.close()

print("\nChart Saved: train_distribution_week.png")

# ------------------------------------------
# SOURCE STATION ANALYSIS
# ------------------------------------------

top_sources = (
    df["Source_Station_Name"]
    .value_counts()
    .head(10)
)

print("\nTop 10 Source Stations:")
print(top_sources)

top_sources.to_csv(
    "Level3_Output/top_source_stations.csv"
)

# ------------------------------------------
# VISUALIZATION 2
# TOP SOURCE STATIONS
# ------------------------------------------

plt.figure(figsize=(12, 6))

sns.barplot(
    x=top_sources.values,
    y=top_sources.index
)

plt.title("Top 10 Source Stations")
plt.xlabel("Number of Trains")
plt.ylabel("Source Station")

plt.tight_layout()

plt.savefig(
    "Level3_Output/top_source_stations.png"
)

plt.close()

print("Chart Saved: top_source_stations.png")

# ------------------------------------------
# DESTINATION STATION ANALYSIS
# ------------------------------------------

top_destinations = (
    df["Destination_Station_Name"]
    .value_counts()
    .head(10)
)

print("\nTop 10 Destination Stations:")
print(top_destinations)

top_destinations.to_csv(
    "Level3_Output/top_destination_stations.csv"
)

# ------------------------------------------
# VISUALIZATION 3
# TOP DESTINATION STATIONS
# ------------------------------------------

plt.figure(figsize=(12, 6))

sns.barplot(
    x=top_destinations.values,
    y=top_destinations.index
)

plt.title("Top 10 Destination Stations")
plt.xlabel("Number of Trains")
plt.ylabel("Destination Station")

plt.tight_layout()

plt.savefig(
    "Level3_Output/top_destination_stations.png"
)

plt.close()

print("Chart Saved: top_destination_stations.png")

# ------------------------------------------
# HEATMAP OF TOP SOURCE-DESTINATION ROUTES
# ------------------------------------------

route_data = pd.crosstab(
    df["Source_Station_Name"],
    df["Destination_Station_Name"]
)

top_route_data = route_data.iloc[:10, :10]

plt.figure(figsize=(12, 8))

sns.heatmap(
    top_route_data,
    annot=False,
    cmap="YlGnBu"
)

plt.title("Source vs Destination Heatmap")

plt.tight_layout()

plt.savefig(
    "Level3_Output/source_destination_heatmap.png"
)

plt.close()

print("Chart Saved: source_destination_heatmap.png")

# ==========================================
# TASK 3.2 - CORRELATION ANALYSIS
# ==========================================

print("\n" + "=" * 60)
print("TASK 3.2 - CORRELATION & INSIGHTS")
print("=" * 60)

# Convert day names to numbers

day_map = {
    "Monday": 1,
    "Tuesday": 2,
    "Wednesday": 3,
    "Thursday": 4,
    "Friday": 5,
    "Saturday": 6,
    "Sunday": 7
}

df["Day_Number"] = df["days"].map(day_map)

daily_counts = (
    df.groupby("Day_Number")
    .size()
)

correlation = daily_counts.corr(
    pd.Series(daily_counts.index)
)

print("\nCorrelation Between Day Number and Train Count:")
print(correlation)

# Save correlation result

with open(
    "Level3_Output/correlation_result.txt",
    "w"
) as file:
    file.write(
        f"Correlation Value: {correlation}"
    )

# ------------------------------------------
# INSIGHTS
# ------------------------------------------

print("\n" + "=" * 60)
print("INSIGHTS")
print("=" * 60)

print("""
1. Train operations are distributed across all days of the week.

2. Some stations serve as major railway hubs
   and originate significantly more trains.

3. Destination traffic is concentrated around
   a few important stations.

4. Source-Destination patterns reveal
   high-demand railway routes.

5. Weekly train schedules can be optimized
   based on demand trends.
""")

# ------------------------------------------
# RECOMMENDATIONS
# ------------------------------------------

print("\n" + "=" * 60)
print("RECOMMENDATIONS")
print("=" * 60)

print("""
1. Increase train frequency on busy routes.

2. Improve infrastructure at major stations.

3. Optimize scheduling based on demand.

4. Monitor underutilized routes.

5. Use data-driven planning for future expansion.
""")

print("\n" + "=" * 60)
print("LEVEL 3 COMPLETED SUCCESSFULLY")
print("=" * 60)

print("""
Generated Files:

1. day_distribution.csv
2. top_source_stations.csv
3. top_destination_stations.csv
4. correlation_result.txt

Charts:

1. train_distribution_week.png
2. top_source_stations.png
3. top_destination_stations.png
4. source_destination_heatmap.png
""")