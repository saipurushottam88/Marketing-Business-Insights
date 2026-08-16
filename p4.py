import pandas as pd

# Load dataset
df = pd.read_csv(r"C:\Users\Yashs\Downloads\archive (4)\marketing_campaign_dataset.csv")

# Display first 5 rows
print("First 5 Rows:")
print(df.head())

# Dataset shape
print("\nDataset Shape:")
print(df.shape)

# Dataset information
print("\nDataset Information:")
print(df.info())

# Check missing values
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

print("\nTotal Missing Values:")
print(df.isnull().sum().sum())


# Check duplicate rows
print("\nDuplicate Rows Before Removing:")
print(df.duplicated().sum())


# Remove duplicate rows
df = df.drop_duplicates()


print("\nDuplicate Rows After Removing:")
print(df.duplicated().sum())


# Convert Acquisition Cost from string to numeric
df["Acquisition_Cost"] = (
    df["Acquisition_Cost"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)


# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")


# Check data types after conversion
print("\nData Types After Cleaning:")
print(df[["Acquisition_Cost", "Date"]].dtypes)


# Check missing values again
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nTotal Missing Values After Cleaning:")
print(df.isnull().sum().sum())

# ==============================
# STEP 3: BASIC BUSINESS METRICS
# ==============================

print("\n========== BUSINESS METRICS ==========")

# Total campaigns
print("Total Campaigns:", df["Campaign_ID"].nunique())

# Average ROI
print("Average ROI:", round(df["ROI"].mean(), 2))

# Average Conversion Rate
print("Average Conversion Rate:", round(df["Conversion_Rate"].mean(), 4))

# Total Clicks
print("Total Clicks:", df["Clicks"].sum())

# Total Impressions
print("Total Impressions:", df["Impressions"].sum())

# Average Engagement Score
print("Average Engagement Score:", round(df["Engagement_Score"].mean(), 2))

# Total Acquisition Cost
print("Total Acquisition Cost:", round(df["Acquisition_Cost"].sum(), 2))

# ==============================
# CHANNEL-WISE PERFORMANCE
# ==============================

channel_analysis = df.groupby("Channel_Used").agg(
    Campaigns=("Campaign_ID", "count"),
    Avg_ROI=("ROI", "mean"),
    Avg_Conversion_Rate=("Conversion_Rate", "mean"),
    Total_Clicks=("Clicks", "sum"),
    Total_Impressions=("Impressions", "sum"),
    Avg_Engagement=("Engagement_Score", "mean"),
    Total_Cost=("Acquisition_Cost", "sum")
).reset_index()

print("\n========== CHANNEL-WISE PERFORMANCE ==========")
print(channel_analysis.sort_values("Avg_ROI", ascending=False))

# ==============================
# CAMPAIGN TYPE PERFORMANCE
# ==============================

campaign_analysis = df.groupby("Campaign_Type").agg(
    Campaigns=("Campaign_ID", "count"),
    Avg_ROI=("ROI", "mean"),
    Avg_Conversion_Rate=("Conversion_Rate", "mean"),
    Total_Clicks=("Clicks", "sum"),
    Avg_Engagement=("Engagement_Score", "mean")
).reset_index()

print("\n========== CAMPAIGN TYPE PERFORMANCE ==========")
print(campaign_analysis.sort_values("Avg_ROI", ascending=False))

# ==============================
# STEP 4: MARKETING FUNNEL
# ==============================

total_impressions = df["Impressions"].sum()
total_clicks = df["Clicks"].sum()

# Estimated leads based on conversion rate
total_conversions = (
    df["Clicks"] * df["Conversion_Rate"]
).sum()

print("\n========== MARKETING FUNNEL ==========")
print("Impressions:", int(total_impressions))
print("Clicks:", int(total_clicks))
print("Estimated Conversions:", int(total_conversions))

# Funnel rates
click_through_rate = total_clicks / total_impressions
conversion_rate = total_conversions / total_clicks

print("\nClick-Through Rate:", round(click_through_rate * 100, 2), "%")
print("Click-to-Conversion Rate:", round(conversion_rate * 100, 2), "%")

import matplotlib.pyplot as plt
import pandas as pd

# =========================================================
# RED THEME
# =========================================================

colors = [
    "#FF0000",   # Bright Red
    "#E60000",   # Strong Red
    "#CC0000",   # Deep Red
    "#B30000",   # Dark Red
    "#990000",   # Darker Red
    "#800000"    # Maroon
]

plt.rcParams["font.family"] = "DejaVu Sans"


# =========================================================
# 1. ROI BY MARKETING CHANNEL
# =========================================================

channel_roi = df.groupby("Channel_Used")["ROI"].mean().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
bars = plt.bar(
    channel_roi.index,
    channel_roi.values,
    color=colors[:len(channel_roi)]
)

plt.title("ROI by Marketing Channel", fontsize=16, fontweight="bold")
plt.xlabel("Marketing Channel")
plt.ylabel("Average ROI")
plt.xticks(rotation=30)
plt.grid(axis="y", alpha=0.2)

for bar, value in zip(bars, channel_roi.values):
    plt.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height(),
        f"{value:.2f}",
        ha="center",
        va="bottom",
        fontsize=9
    )

plt.tight_layout()
plt.savefig("roi_by_channel.png", dpi=300, bbox_inches="tight")
plt.show()


# =========================================================
# 2. CONVERSION RATE BY CHANNEL
# =========================================================

channel_conversion = (
    df.groupby("Channel_Used")["Conversion_Rate"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))

bars = plt.bar(
    channel_conversion.index,
    channel_conversion.values * 100,
    color=colors[:len(channel_conversion)]
)

plt.title(
    "Conversion Rate by Marketing Channel",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Marketing Channel")
plt.ylabel("Average Conversion Rate (%)")
plt.xticks(rotation=30)
plt.grid(axis="y", alpha=0.2)

for bar, value in zip(bars, channel_conversion.values * 100):
    plt.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height(),
        f"{value:.2f}%",
        ha="center",
        va="bottom",
        fontsize=9
    )

plt.tight_layout()
plt.savefig(
    "conversion_rate_by_channel.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()


# =========================================================
# 3. CLICKS BY MARKETING CHANNEL
# =========================================================

channel_clicks = (
    df.groupby("Channel_Used")["Clicks"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))

bars = plt.bar(
    channel_clicks.index,
    channel_clicks.values,
    color=colors[:len(channel_clicks)]
)

plt.title(
    "Total Clicks by Marketing Channel",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Marketing Channel")
plt.ylabel("Total Clicks")
plt.xticks(rotation=30)
plt.grid(axis="y", alpha=0.2)

for bar, value in zip(bars, channel_clicks.values):
    plt.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height(),
        f"{value/1_000_000:.1f}M",
        ha="center",
        va="bottom",
        fontsize=9
    )

plt.tight_layout()
plt.savefig(
    "clicks_by_channel.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()


# =========================================================
# 4. MARKETING FUNNEL
# =========================================================

total_impressions = df["Impressions"].sum()
total_clicks = df["Clicks"].sum()

# Estimated conversions
estimated_conversions = int(
    total_clicks * df["Conversion_Rate"].mean()
)

funnel_labels = [
    "Impressions",
    "Clicks",
    "Estimated Conversions"
]

funnel_values = [
    total_impressions,
    total_clicks,
    estimated_conversions
]

plt.figure(figsize=(10, 6))

bars = plt.bar(
    funnel_labels,
    funnel_values,
    color=[
        "#800000",
        "#CC0000",
        "#FF0000"
    ]
)

plt.title(
    "Marketing Funnel",
    fontsize=16,
    fontweight="bold"
)

plt.ylabel("Number of Users / Events")
plt.grid(axis="y", alpha=0.2)

for bar, value in zip(bars, funnel_values):
    plt.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height(),
        f"{value/1_000_000:.2f}M",
        ha="center",
        va="bottom",
        fontsize=10
    )

plt.tight_layout()
plt.savefig(
    "marketing_funnel.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()


# =========================================================
# FINAL BUSINESS INSIGHT
# =========================================================

best_roi_channel = channel_roi.idxmax()
best_conversion_channel = channel_conversion.idxmax()
best_click_channel = channel_clicks.idxmax()

print("\n========== FINAL BUSINESS INSIGHTS ==========")

print(
    f"Best ROI Channel: {best_roi_channel} "
    f"({channel_roi.max():.2f})"
)

print(
    f"Best Conversion Channel: {best_conversion_channel} "
    f"({channel_conversion.max()*100:.2f}%)"
)

print(
    f"Highest Click Channel: {best_click_channel} "
    f"({channel_clicks.max():,} clicks)"
)

print("\nCharts saved successfully!")