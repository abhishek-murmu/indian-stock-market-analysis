# ============================================================
#  NIFTY 50 Stock Market - Exploratory Data Analysis (EDA)
#  Tools : pandas, numpy, matplotlib, seaborn
# ============================================================

# Step 1 : Import all the libraries we need
import pandas as pd          # for reading and working with data
import numpy as np           # for math calculations
import matplotlib.pyplot as plt   # for making charts
import seaborn as sns        # for making better looking charts
import warnings
warnings.filterwarnings("ignore")   # hide unnecessary warning messages


# ============================================================
#  STEP 2 : Load the Dataset
# ============================================================

# Read the CSV file into a DataFrame (like an Excel table in Python)
df = pd.read_csv("NIFTY50_all.csv")

# Convert the "Date" column from text to actual date format
df["Date"] = pd.to_datetime(df["Date"])

# Sort the data by Symbol and Date
df = df.sort_values(["Symbol", "Date"])

# Reset the row numbers after sorting
df = df.reset_index(drop=True)

# Print basic info about the dataset
print("===== DATASET LOADED =====")
print("Total rows    :", len(df))
print("Total columns :", len(df.columns))
print("Column names  :", list(df.columns))
print("Date range    :", df["Date"].min().date(), "to", df["Date"].max().date())
print("Unique stocks :", df["Symbol"].nunique())
print()

# Show the first 5 rows
print("===== FIRST 5 ROWS =====")
print(df.head())
print()

# Show basic statistics (mean, min, max, etc.)
print("===== BASIC STATISTICS =====")
print(df.describe())
print()

# Check for missing values
print("===== MISSING VALUES =====")
print(df.isnull().sum())
print()


# ============================================================
#  STEP 3 : Pick the stocks we want to study
# ============================================================

# List of 6 famous NIFTY 50 stocks we will analyse
my_stocks = ["RELIANCE", "TCS", "INFY", "HDFCBANK", "WIPRO", "HINDUNILVR"]

# Filter the big dataset to keep only our 6 stocks
df_top = df[df["Symbol"].isin(my_stocks)]

print("===== STOCKS SELECTED =====")
print(df_top["Symbol"].value_counts())
print()


# ============================================================
#  CHART 1 : Closing Price History for all 6 stocks
# ============================================================

print("Drawing Chart 1 : Closing Price History ...")

# Create a figure with 6 subplots (2 rows, 3 columns)
fig, axes = plt.subplots(2, 3, figsize=(16, 8))
fig.suptitle("Closing Price History of Top 6 NIFTY Stocks", fontsize=14, fontweight="bold")

# Flatten axes so we can loop through them easily
axes = axes.flatten()

# Different colors for each stock
colors = ["blue", "green", "red", "orange", "purple", "brown"]

# Loop through each stock and draw its chart
for i, stock_name in enumerate(my_stocks):

    # Get data for only this stock
    one_stock = df_top[df_top["Symbol"] == stock_name]

    # Draw the line chart
    axes[i].plot(one_stock["Date"], one_stock["Close"], color=colors[i], linewidth=0.8)

    # Add title and labels
    axes[i].set_title(stock_name, fontsize=12, fontweight="bold")
    axes[i].set_xlabel("Year")
    axes[i].set_ylabel("Price (₹)")

# Adjust spacing between charts
plt.tight_layout()
plt.savefig("chart1_price_history.png", dpi=150)   # save the chart as image
plt.show()
print("Chart 1 saved as chart1_price_history.png")
print()


# ============================================================
#  CHART 2 : Moving Averages for RELIANCE
# ============================================================

print("Drawing Chart 2 : Moving Averages ...")

# Get only RELIANCE data
reliance = df[df["Symbol"] == "RELIANCE"].copy()

# Calculate 50-day moving average
# (average of last 50 closing prices)
reliance["MA_50"] = reliance["Close"].rolling(window=50).mean()

# Calculate 200-day moving average
# (average of last 200 closing prices)
reliance["MA_200"] = reliance["Close"].rolling(window=200).mean()

# Keep only data from 2015 onwards (easier to read the chart)
reliance_recent = reliance[reliance["Date"] >= "2015-01-01"]

# Draw the chart
plt.figure(figsize=(14, 6))
plt.plot(reliance_recent["Date"], reliance_recent["Close"],  label="Close Price",  color="steelblue",  linewidth=1,   alpha=0.7)
plt.plot(reliance_recent["Date"], reliance_recent["MA_50"],  label="50-Day MA",    color="orange",     linewidth=1.5)
plt.plot(reliance_recent["Date"], reliance_recent["MA_200"], label="200-Day MA",   color="green",      linewidth=1.5)

plt.title("RELIANCE — Moving Averages (2015 to 2021)", fontsize=14, fontweight="bold")
plt.xlabel("Date")
plt.ylabel("Price (₹)")
plt.legend()
plt.tight_layout()
plt.savefig("chart2_moving_averages.png", dpi=150)
plt.show()
print("Chart 2 saved as chart2_moving_averages.png")
print()


# ============================================================
#  CHART 3 : Daily Returns for RELIANCE
# ============================================================

print("Drawing Chart 3 : Daily Returns ...")

# Calculate daily return = how much % the price changed each day
# Formula : (today's price - yesterday's price) / yesterday's price * 100
reliance["Daily_Return"] = reliance["Close"].pct_change() * 100

# Remove empty values (first row has no previous day)
daily_returns = reliance["Daily_Return"].dropna()

# Print some stats about daily returns
print("RELIANCE Daily Returns Stats:")
print("Average daily return :", round(daily_returns.mean(), 4), "%")
print("Best day             :", round(daily_returns.max(), 2), "%")
print("Worst day            :", round(daily_returns.min(), 2), "%")
print()

# Draw histogram of daily returns
plt.figure(figsize=(10, 5))
plt.hist(daily_returns, bins=80, color="steelblue", edgecolor="white", alpha=0.8)
plt.axvline(x=0,                    color="red",    linestyle="--", linewidth=1.5, label="Zero line")
plt.axvline(x=daily_returns.mean(), color="orange", linestyle="--", linewidth=1.5, label="Average return")

plt.title("RELIANCE — Distribution of Daily Returns", fontsize=14, fontweight="bold")
plt.xlabel("Daily Return (%)")
plt.ylabel("Number of Days")
plt.legend()
plt.tight_layout()
plt.savefig("chart3_daily_returns.png", dpi=150)
plt.show()
print("Chart 3 saved as chart3_daily_returns.png")
print()


# ============================================================
#  CHART 4 : Volatility Comparison (all 6 stocks)
# ============================================================

print("Drawing Chart 4 : Volatility Comparison ...")

# Empty list to store results
volatility_results = []

# Loop through each stock
for stock_name in my_stocks:

    # Get this stock's data
    one_stock = df_top[df_top["Symbol"] == stock_name].copy()

    # Calculate daily returns
    one_stock["Daily_Return"] = one_stock["Close"].pct_change()

    # Annualised volatility = std deviation of daily returns × √252
    # 252 = number of trading days in a year
    annual_vol = one_stock["Daily_Return"].std() * np.sqrt(252) * 100

    # Total return = how much it grew from start to end
    start_price = one_stock["Close"].iloc[0]
    end_price   = one_stock["Close"].iloc[-1]
    total_return = ((end_price - start_price) / start_price) * 100

    # Save the results
    volatility_results.append({
        "Stock"      : stock_name,
        "Volatility" : round(annual_vol, 2),
        "Total Return": round(total_return, 2)
    })

# Convert list to DataFrame
vol_df = pd.DataFrame(volatility_results)
vol_df = vol_df.sort_values("Volatility", ascending=False)

print("Volatility Summary:")
print(vol_df)
print()

# Draw bar chart
plt.figure(figsize=(10, 5))
bars = plt.bar(vol_df["Stock"], vol_df["Volatility"], color=colors)

# Add value labels on top of each bar
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, height + 0.3,
             f"{height}%", ha="center", fontsize=10)

plt.title("Annualised Volatility — Top 6 Stocks", fontsize=14, fontweight="bold")
plt.xlabel("Stock")
plt.ylabel("Volatility (%)")
plt.tight_layout()
plt.savefig("chart4_volatility.png", dpi=150)
plt.show()
print("Chart 4 saved as chart4_volatility.png")
print()


# ============================================================
#  CHART 5 : Correlation Heatmap
# ============================================================

print("Drawing Chart 5 : Correlation Heatmap ...")

# Create a table of closing prices for all 6 stocks
# Each column = one stock, each row = one date
price_table = df_top.pivot_table(index="Date", columns="Symbol", values="Close")

# Calculate daily returns for all stocks at once
returns_table = price_table.pct_change().dropna()

# Calculate correlation between all stocks
# Correlation = how similarly two stocks move together
# 1.0  = they move exactly together
# 0.0  = no relationship
# -1.0 = they move in opposite directions
correlation = returns_table.corr()

print("Correlation Matrix:")
print(correlation.round(2))
print()

# Draw heatmap
plt.figure(figsize=(9, 7))
sns.heatmap(
    correlation,
    annot=True,          # show numbers inside each cell
    fmt=".2f",           # show 2 decimal places
    cmap="RdYlGn",       # Red = negative, Green = positive correlation
    vmin=-1, vmax=1,
    square=True,
    linewidths=0.5
)
plt.title("Correlation Heatmap — Daily Returns", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig("chart5_correlation.png", dpi=150)
plt.show()
print("Chart 5 saved as chart5_correlation.png")
print()


# ============================================================
#  CHART 6 : Trading Volume Over Time (RELIANCE)
# ============================================================

print("Drawing Chart 6 : Volume Analysis ...")

# Group RELIANCE data by Year and calculate average volume per year
reliance["Year"] = reliance["Date"].dt.year
yearly_volume = reliance.groupby("Year")["Volume"].mean()

# Convert volume to millions for easier reading
yearly_volume_millions = yearly_volume / 1_000_000

# Draw bar chart
plt.figure(figsize=(12, 5))
plt.bar(yearly_volume_millions.index, yearly_volume_millions.values, color="steelblue", edgecolor="white")

plt.title("RELIANCE — Average Daily Volume Per Year", fontsize=14, fontweight="bold")
plt.xlabel("Year")
plt.ylabel("Average Volume (Millions)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("chart6_volume.png", dpi=150)
plt.show()
print("Chart 6 saved as chart6_volume.png")
print()


# ============================================================
#  FINAL SUMMARY
# ============================================================

print("=" * 50)
print("  EDA COMPLETE!")
print("=" * 50)
print("6 charts saved:")
print("  chart1_price_history.png")
print("  chart2_moving_averages.png")
print("  chart3_daily_returns.png")
print("  chart4_volatility.png")
print("  chart5_correlation.png")
print("  chart6_volume.png")
print()
print("Summary Stats (Close Price):")
summary = df_top.groupby("Symbol")["Close"].agg(
    Mean  = "mean",
    Min   = "min",
    Max   = "max"
).round(2)
print(summary)
