import joblib
import pandas as pd

model_path = "ai/models/decision_tree.joblib"

model = joblib.load(model_path)

def predict_completion(
    estimated_minutes: int,
    difficulty: int,
    priority: int
) -> int:

    features = pd.DataFrame({
        "estimated_minutes": [estimated_minutes],
        "difficulty": [difficulty],
        "priority": [priority]
    })

    prediction = model.predict(features)

    return int(prediction[0])