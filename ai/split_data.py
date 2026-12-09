import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

df=pd.read_csv("ai/data/tasks_ml.csv")

x=df[["estimated_minutes","difficulty","priority"]]

y=df["completed_on_time"]


x_train,x_test,y_train,y_test=train_test_split(
    x,y,
    test_size=0.2,
    random_state=42,
    stratify=y

)

print("X_train:", x_train.shape)
print("X_test:", x_test.shape)
print("y_train:", y_train.shape)
print("y_test:", y_test.shape)

print("Train distribution:")
print(y_train.value_counts())
print("Test distribution:")
print(y_test.value_counts())

train_index=set(x_train.index)
test_index=set(x_test.index)

Overlap=train_index.intersection(test_index)

print("overlaping samples:",len(Overlap))

print("Duplicate rows:", df.duplicated().sum())

print("Duplicate task IDs:", df["task_id"].duplicated().sum())


majourty_class=y_train.mode()[0]
print("majourty class:",majourty_class)

Baseline_prediction=[majourty_class]*len(y_test)

baseline_accuracy=accuracy_score(
    y_test,
    Baseline_prediction
)

print("Baseline accuracy:", baseline_accuracy)