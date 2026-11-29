import pandas as pd

print("=" * 40)
print("       GOLD AI PRO")
print("   XAUUSD ANALYSIS ENGINE")
print("=" * 40)

# Educational sample data
data = {
    "close": [
        4000, 4005, 4003, 4010, 4015,
        4012, 4020, 4025, 4022, 4030,
        4035, 4032, 4040, 4045, 4050,
        4048, 4055, 4060, 4058, 4065
    ]
}

df = pd.DataFrame(data)

# Calculate EMA
df["EMA_9"] = df["close"].ewm(
    span=9, adjust=False
).mean()

df["EMA_21"] = df["close"].ewm(
    span=21, adjust=False
).mean()

fast = df["EMA_9"].iloc[-1]
slow = df["EMA_21"].iloc[-1]

# Determine sample trend
if fast > slow:
    trend = "Bullish"
elif fast < slow:
    trend = "Bearish"
else:
    trend = "Sideways"

print("\nMARKET ANALYSIS")
print("------------------------")
print("Sample Price:", df["close"].iloc[-1])
print("EMA 9:", round(fast, 2))
print("EMA 21:", round(slow, 2))
print("Market Trend:", trend)

print("\nEducational demo only.")
print("Live Gold data not connected.")
print("\nGOLD AI PRO ENGINE READY!")
