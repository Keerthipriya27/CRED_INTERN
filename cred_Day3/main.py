import pandas as pd

# Load dataset
df = pd.read_csv("Iris.csv")
species_df = pd.read_csv("species_info.csv")

print("="*50)
print("BEFORE CLEANING")
print("="*50)

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nSummary Statistics:")
print(df.describe())

print("\nNull Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:", df.duplicated().sum())


# Cleaning
df = df.dropna()
df = df.drop_duplicates()


print("\n" + "="*50)
print("AFTER CLEANING")
print("="*50)

print("\nNull Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:", df.duplicated().sum())

print("\nSummary Statistics:")
print(df.describe())

# Save cleaned dataset
df.to_csv("cleaned_iris.csv", index=False)

print("\nCleaned dataset saved successfully!")

print("\nRows Before:", len(pd.read_csv("Iris.csv")))
print("Rows After:", len(df))

print("\nFirst 5 Rows After Cleaning:")
print(df.head())

print("\n" + "=" * 50)
print("DATA CLEANING SUMMARY")
print("=" * 50)

print(f"Rows Before Cleaning : {len(pd.read_csv('Iris.csv'))}")
print(f"Rows After Cleaning  : {len(df)}")
print(f"Duplicates Removed   : {pd.read_csv('Iris.csv').duplicated().sum()}")
print(f"Null Values Removed  : {pd.read_csv('Iris.csv').isnull().sum().sum()}")

original_df = pd.read_csv("Iris.csv")

total_rows = len(original_df)
duplicates = original_df.duplicated().sum()
nulls = original_df.isnull().sum().sum()

score = ((total_rows - duplicates - nulls) / total_rows) * 100

print(f"\nData Quality Score: {score:.2f}%")

merged_df = pd.merge(df, species_df, on="Species", how="left")

merged_df.to_csv("normalized_report.csv", index=False)

print("\nNormalized report saved successfully!")

print("\nMerged Dataset:")
print(merged_df.head())

original_df = pd.read_csv("Iris.csv")

duplicates = original_df.duplicated().sum()
nulls = original_df.isnull().sum().sum()
total_rows = len(original_df)

quality_score = ((total_rows - duplicates - nulls) / total_rows) * 100

print("\n" + "="*50)
print("DATA QUALITY SCORE")
print("="*50)
print(f"Quality Score: {quality_score:.2f}%")