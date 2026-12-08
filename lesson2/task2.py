import pandas as pd

calories = {"Day 1": 1700, "Day 2": 2100, "Day 3": 1800, "Day 4": 1600, "Day 5": 1800}

series = pd.Series(calories)

print(series[series >= 2000])

print(series)

