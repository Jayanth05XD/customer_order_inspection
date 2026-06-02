import pandas as pd

#Task 1

orders = pd.read_csv("D:\Jay\Downloads\orders.csv", index_col="order_id")
df = pd.DataFrame(orders)
print(df)
print("First 5 rows: \n", df.head())
print("Last 5 rows: \n", df.tail())

#Task 2

print(f"Dataset has {df.shape[0]} rows and {df.shape[1]} columns in the Dataset")
print(df.isna().sum())
print("'order_date' column required to change the datatype before date-based analysis using '.to_datetime' function")
print(f"Datatype before conversion: {df['order_date'].dtype}")
df["order_date"] = pd.to_datetime(df["order_date"])
print(f"Datatype after conversion: {df['order_date'].dtype}")

#Task 3
median = df["unit_price"].median()
print(f"Median of unit_price: {median}")
print(df["unit_price"].describe())
print("Data is right-skewed")