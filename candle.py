def detect_pattern(o, h, l, c):
    body = abs(c - o)
    candle_range = h - l
    lower_wick = min(o, c) - l
    upper_wick = h - max(o, c)

    if candle_range <= 0:
        return "Invalid candle"

    if body <= candle_range * 0.10:
        return "Doji"

    if (lower_wick >= body * 2
            and upper_wick <= body * 0.5):
        return "Hammer"

    return "No recognized pattern"


print("=" * 35)
print("GOLD AI PRO - CANDLE ENGINE")
print("=" * 35)

pattern = detect_pattern(100, 106, 88, 104)

print("Detected Pattern:", pattern)
print("Analysis completed!")
