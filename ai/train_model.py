from split_data import x_train,y_train
from sklearn.tree import DecisionTreeClassifier
import matplotlib.pyplot as plt
from sklearn.tree import plot_tree
import pandas as pd
import joblib


model=DecisionTreeClassifier(
    criterion="gini",
    max_depth=3,
    random_state=42
)
model.fit(x_train,y_train)
model_path="ai/models/decision_tree.joblib"
joblib.dump(model,model_path)
print("Model saved successfully:", model_path)

print("Model trained successfully")
print("tree depth:",model.get_depth())
print("nombre of leaves",model.get_n_leaves())


new_task=pd.DataFrame({
  "estimated_minutes": [85],
    "difficulty": [3],
    "priority": [2]
    })
prediction=model.predict(new_task)
print("Prediction:", prediction)


plt.figure(figsize=(20, 10))

plot_tree(
    model,
    feature_names=x_train.columns.tolist(),
    class_names=["Not on time", "On time"],
    filled=True
)

plt.savefig("ai/data/decision_tree.png", dpi=150)
plt.show()