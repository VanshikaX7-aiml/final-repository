import pandas as pd


df = pd.read_csv('heart1 (4).csv')

print("--- Missing Values ---")
print(df.isnull().sum())


df.fillna(df.median(numeric_only=True), inplace=True)


print(f"Duplicates: {df.duplicated().sum()}")
df.drop_duplicates(inplace=True) 

df.to_csv('cleaned_heart.csv', index=False)
print("cleaning complete!")

print("\n---Dataset statistic ---")
print(df.describe(include='all'))