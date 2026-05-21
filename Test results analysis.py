# Importing pandas
import pandas as pd

# Read in the data
schools = pd.read_csv("schools.csv")

# Preview the data
schools.head()

#question 1 solved
best_math_schools = schools.loc[:, ["school_name", "average_math"]]
best_math_schools = best_math_schools[best_math_schools["average_math"] >= 640]
best_math_schools = best_math_schools.sort_values(by="average_math", ascending=False)
print(best_math_schools.head(15))

#question 2 solved
top_10_schools = schools.loc[:, ["school_name"]]
top_10_schools["total_SAT"] = schools[["average_math", "average_reading", "average_writing"]].sum(axis=1)
top_10_schools.sort_values(by="total_SAT", ascending=False)

print(top_10_schools.head(10))

#question 3 solved
schools["total_SAT"] = schools["average_math"] + schools["average_reading"] + schools["average_writing"]
boroughs = schools.groupby("borough")["total_SAT"].agg(["count", "mean", "std"]).round(2)
largest_std_dev = boroughs[boroughs["std"] == boroughs["std"].max()]
largest_std_dev = largest_std_dev.rename(columns={"count": "num_schools", "mean": "average_SAT", "std": "std_SAT"})
largest_std_dev.reset_index(inplace=True)
print(largest_std_dev)