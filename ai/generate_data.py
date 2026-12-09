import random
import pandas as pd

rng = random.Random(42)

tasks = []

for i in range(1, 201):

    minutes = rng.randint(15, 120)
    difficulty = rng.randint(1, 3)
    priority = rng.randint(1, 3)

    score = minutes + difficulty * 20 - priority * 10

    completed_on_time = int(score <= 100)

    if rng.random() < 0.15:
        completed_on_time = 1 - completed_on_time

    tasks.append({
        "task_id": i,
        "estimated_minutes": minutes,
        "difficulty": difficulty,
        "priority": priority,
        "completed_on_time": completed_on_time
    })

df = pd.DataFrame(tasks)

df.to_csv("ai/data/tasks_ml.csv", index=False)

print(df.head())
print("Shape:", df.shape)
print(df["completed_on_time"].value_counts())
