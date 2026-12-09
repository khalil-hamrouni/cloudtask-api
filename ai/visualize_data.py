import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv("ai/data/tasks_cleaned.csv")
plt.bar(df["task_id"],df["estimated_minutes"])
plt.title("Estimated Time per Task")
plt.xlabel("Task ID")
plt.ylabel("Estimated minutes")
plt.savefig("ai/data/estimated_time_chart.png", dpi=150)
plt.show()