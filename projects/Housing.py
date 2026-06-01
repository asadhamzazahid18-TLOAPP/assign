
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split, cross_val_score
import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings("ignore")


# ── 1. Load the data ──────────────────────────────────────────
df = pd.read_csv("projects/housing.csv", delimiter=",")
print("Dataset shape:", df.shape)
print("\nMissing values:\n", df.isnull().sum()[df.isnull().sum() > 0])

# ── 2. Handle missing values ──────────────────────────────────
# total_bedrooms has ~200 missing — fill with median
df["total_bedrooms"].fillna(df["total_bedrooms"].median(), inplace=True)

# ── 3. Feature engineering ────────────────────────────────────
# Raw counts like total_rooms aren't as informative as per-household rates
df["rooms_per_household"] = df["total_rooms"] / df["households"]
df["bedrooms_per_room"] = df["total_bedrooms"] / df["total_rooms"]
df["population_per_household"] = df["population"] / df["households"]

# ── 4. One-hot encode the categorical column ──────────────────
df = pd.get_dummies(df, columns=["ocean_proximity"], drop_first=False)

# ── 5. Feature / target split ─────────────────────────────────
X = df.drop(columns=["median_house_value"])
y = df["median_house_value"]

print(f"\nFinal feature count: {X.shape[1]}")
print("Target stats:")
print(y.describe())

# ── 6. Scale features (matters a lot for linear models) ───────
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# ── 7. Train / test split ─────────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

# ── 8. Define regression models ───────────────────────────────
models = {
    "Linear Regression":    LinearRegression(),
    "Ridge (alpha=10)":     Ridge(alpha=10),
    "Random Forest":        RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1),
    "Gradient Boosting":    GradientBoostingRegressor(n_estimators=100, random_state=42),
}

# ── 9. Train + evaluate each model ────────────────────────────


def evaluate_regressor(name, model, X_tr, X_te, y_tr, y_te):
    model.fit(X_tr, y_tr)
    y_pred = model.predict(X_te)
    mae = mean_absolute_error(y_te, y_pred)
    r2 = r2_score(y_te, y_pred)
    print(f"\n── {name} ──")
    print(f"  MAE  : ${mae:,.0f}")
    print(f"  R²   : {r2:.4f}")
    return {"model": model, "y_pred": y_pred, "mae": mae, "rmse": rmse, "r2": r2}


results = {}
print("\n" + "="*60)
for name, model in models.items():
    results[name] = evaluate_regressor(
        name, model, X_train, X_test, y_train, y_test)

# ── 10. Best model by R² ──────────────────────────────────────
best_name = max(results, key=lambda k: results[k]["r2"])
print(f"\n Best model: {best_name}  (R² = {results[best_name]['r2']:.4f})")
