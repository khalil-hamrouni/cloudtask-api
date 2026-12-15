import joblib
import pandas as pd
from pathlib import Path

model_path = Path(__file__).resolve().parent / "models" / "decision_tree.joblib"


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

    return int(model.predict(features)[0])