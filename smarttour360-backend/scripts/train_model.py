"""
XGBoost Risk Scorer — model training script.
Run once to generate models/risk_scorer_v1.pkl for edge inference.

Usage:
    python scripts/train_model.py
"""
import os, joblib, numpy as np
from sklearn.model_selection import train_test_split
import xgboost as xgb

FEATURES = ["crime_index", "weather_severity", "air_quality_index", "crowd_density", "uv_index"]
N_SAMPLES = 5000
np.random.seed(42)

# ── Synthetic training data ────────────────────────────────────────────────────
crime   = np.random.uniform(0, 100, N_SAMPLES)
weather = np.random.uniform(0, 10,  N_SAMPLES)
aqi     = np.random.uniform(0, 500, N_SAMPLES)
crowd   = np.random.randint(0, 1000, N_SAMPLES).astype(float)
uv      = np.random.uniform(0, 11,  N_SAMPLES)

X = np.column_stack([crime, weather, aqi, crowd, uv])

# Target: weighted risk formula (same as RiskCalculator, with noise)
risk = (
    0.45 * (crime / 100) +
    0.35 * (weather / 10) +
    0.20 * (aqi / 500)
)
risk = np.clip(risk + np.random.normal(0, 0.03, N_SAMPLES), 0, 1)

X_train, X_test, y_train, y_test = train_test_split(X, risk, test_size=0.2, random_state=42)

# ── Train XGBoost ─────────────────────────────────────────────────────────────
model = xgb.XGBRegressor(
    n_estimators=200,
    max_depth=5,
    learning_rate=0.05,
    subsample=0.8,
    colsample_bytree=0.8,
    random_state=42,
    n_jobs=-1,
)
model.fit(X_train, y_train, eval_set=[(X_test, y_test)], verbose=False)

preds = model.predict(X_test)
rmse = float(np.sqrt(np.mean((preds - y_test) ** 2)))
print(f"Model trained — RMSE on test set: {rmse:.4f}")

os.makedirs("models", exist_ok=True)
joblib.dump(model, "models/risk_scorer_v1.pkl")
print("Model saved to models/risk_scorer_v1.pkl")
