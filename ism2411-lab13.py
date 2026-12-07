# AI USE: Debugger (helped fix exercise, 1, 3, 5, 6,  8)


#Reflection

# Q1: It checks every row one by one agenst a condition and give true or false for every one. Then it only keeps the ones that are marked true.

# Q2: Single brackets returns a series, while double brackets returns a dataframe. This matters when a function needs somthing like a table or you wanna keep selecting columns by name.

# Q3: The biggest reason to choose pandas over excel is that it is repeatible.  The code can be written over and over again and can run on new data very quickly with no manual steps.


import pandas as pd

# Exercise 1
print("Exercise 1")
df = pd.read_csv("data/retail_sales.csv")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2
print("\nExercise 2")
south = df[df["region"] == "South"]  # boolean filter: keeps only South rows
print(len(south))
print(south.head())

# Exercise 3
print("\nExercise 3")
top5 = df.sort_values("revenue", ascending=False).head(5)
print(top5)  # index is not 0-4 because the index was not reset

# Exercise 4
print("\nExercise 4")
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]  # & needs parentheses around each condition
print(len(big_south))
print(big_south.head())

# Exercise 5
print("\nExercise 5")
df["per_unit"] = df["revenue"] / df["quantity"]  # new column, calculated row by row
print(df.head())
print(df["per_unit"].mean())

# Exercise 6
print("\nExercise 6")
print(df["region"].unique())
print(df["region"].value_counts(dropna=False))  # dropna=False also counts missing values

# Exercise 7
print("\nExercise 7")
subset = df[["region", "product", "revenue"]]  # double brackets select several columns
print(subset.shape)

# Exercise 8
print("\nExercise 8")
df.to_csv("data/explored.csv", index=False)  # index=False keeps the row numbers out of the file
print("Saved data/explored.csv")