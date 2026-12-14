import joblib
import pandas as pd

model_path="ai/models/decision_tree.joblib"
model=joblib.load(model_path)

print("Model loaded successfully")
print("Model type:", type(model).__name__)
print("Tree depth:", model.get_depth())
print("Number of leaves:", model.get_n_leaves())
print("Features:", model.feature_names_in_)

new_task = pd.DataFrame({
    "estimated_minutes": [85],
    "difficulty": [3],
    "priority": [2]
})

prediction = model.predict(new_task)

print("Loaded model prediction:", prediction)