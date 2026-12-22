import pandas as pd

scores = pd.Series(
    [78, 92, 85, 67, 95],
    index=["Anna", "Ben", "Cathy", "Dan", "Ella"]
)

#Pandas Series

#1. Print the index, values, and data type of scores.
print(scores.index)
print(scores.values)
print(scores.dtype)