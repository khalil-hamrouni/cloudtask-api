import pandas as pd

df=pd.read_csv("ai/data/tasks.csv")

print(df.head(10))

df.info()

print(df.describe().to_string())