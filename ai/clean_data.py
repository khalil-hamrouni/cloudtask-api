import pandas as pd

df = pd.read_csv("ai/data/tasks_dirty.csv")

# print(df.isna().sum())

# print(df.isna().sum().sum())

# df_clean=df.dropna()

# print(df_clean.to_string())


df_unique=df.drop_duplicates()

median_time=df_unique["estimated_minutes"].median()
mod_proit=df_unique["priority"].mode()[0]

df_clean=df_unique.fillna(
    {
        "estimated_minutes":median_time,
        "priority":mod_proit
    }
)

print("shape",df_clean.shape)
print("misssing values",df_clean.isna().sum().sum())
print("duplacite",df_clean.duplicated().sum())

df_clean.to_csv("ai/data/tasks_cleaned.csv",index=False)