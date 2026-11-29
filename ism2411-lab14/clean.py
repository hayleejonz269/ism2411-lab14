import pandas as pd

print("\nExercise 1")

df = pd.read_csv("data/messy_sales.csv")

df.info()
print(df.isnull().sum())

# Data quality issues:
# 1. Customer ID has 362 missing values (7.54%).
# 2. Quantity Sold has 94 missing values (1.96%).
# 3. Unit Price is stored as a string but should be a float.
# 4. Order Date is stored as a string but should be datetime.
# 5. Order ID has 31 missing values.

print("\nExercise 2")

df.columns = df.columns.str.lower().str.replace(" ", "_")

print(df.columns.tolist())

print("\nExercise 3")

print("Shape before:", df.shape)

# Drop rows with missing order ID or date because
# we need this info to track each order
df = df.dropna(subset=["order_id", "order_date"]).copy()

# Fill missing quantities with the average quantity 
# so we can keep the remaining sale information.
# Exclude 9999 because it is a known placeholder error.
average_quantity = df.loc[df["quantity_sold"]  !=9999, "quantity_sold"]. mean()

df["quantity_sold"] = df["quantity_sold"].fillna(
    round(average_quantity)
)

print("Shape after:", df.shape)
print(df.isnull().sum())

print("\nExercise4")

# Convert order dates to datetime so we can analyze sales by date.
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

print("Invalid dates:", df["order_date"].isna().sum())

# Remove dollar signs and commas so prices can be used in caclulations.
df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False)
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False)

df["unit_price"] = df["unit_price"].astype(float)

# Convert quantitites to integers because they are whole numbers.
df["quantity_sold"] = df["quantity_sold"].astype(int)

# Calculate revenie for each order.
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)

print("\nExercise 5")

duplicates = df.duplicated().sum()

print("Number of duplicates:", duplicates)

# Remove duplicate rows so the same sale
# is not counted more than once.
if duplicates > 0:
    df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)

print("\nExercise 6")

print(df.describe())

# The minimum revenue is -3268.00, which may represent
# customer returns. Keep negative revenue because 
# returns are real business transactions.

# The maximum revenue is 59994.00, which is unusually high.
# This could be caused by incorrect quantities being entered.

# Remove quantities of 9999 because they are placeholder
# errors that make the sales numbers inaccurate.

df = df[df["quantity_sold"] != 9999].copy()

print("Shape after removing errors:", df.shape)

print("\nExercise 7")
# Save the cleaned data without adding an extra index column.
df.to_csv("data/clean_sales.csv", index=False)

print("Clean CSV saved!")

# Reload the CSV to check the data types.
reloaded = pd.read_csv("data/clean_sales.csv")
reloaded.info()

# Reload with parse_dates because CSV files
# do not automatically store dates as datetime.
reloaded = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)

reloaded.info()

# Reflection questions

#1. I think filling missing values is the most ambiguous
# because we do not know what the original value was.
# I would want to know why the information was missing
# before deciding whether to fill it or drop it.

# 2. Yes, I think my comments explain why I made each
# decision. I explained why I removed certain rows
# and why I kept others, such as negative revenue.

# 3. I was surprised that the maximum revenue was 
# $59,994 and the minimum was $3,268. I learned that
# unusual numbers are not always errors because some
# can represent actual transactions, such as returns.