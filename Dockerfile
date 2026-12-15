FROM python:3.14-slim

WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY main.py bd.py ./
COPY ai/predictor.py ./ai/predictor.py
COPY ai/models/decision_tree.joblib ./ai/models/decision_tree.joblib

EXPOSE 8000

CMD ["sh", "-c", "python bd.py && exec python -m uvicorn main:app --host 0.0.0.0 --port 8000"]