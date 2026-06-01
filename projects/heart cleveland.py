

from sklearn.metrics import (classification_report, confusion_matrix,
                             roc_auc_score, roc_curve, ConfusionMatrixDisplay)
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split, cross_val_score
import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings("ignore")


# ── 1. Load and inspect the data ──────────────────────────────
df = pd.read_csv("projects/heart_cleveland_upload.csv", delimiter=',')
print("Dataset shape:", df.shape)
print("\nMissing values:\n", df.isnull().sum()[df.isnull().sum() > 0])
print("\nClass distribution (condition):")
print(df["condition"].value_counts())

# ── 2. Drop any rows with missing values (only a few, if any) ─
df.dropna(inplace=True)
print(f"\nShape after dropping NaNs: {df.shape}")

# ── 3. Feature / target split ─────────────────────────────────
X = df.drop(columns=["condition"])
y = df["condition"]

# ── 4. Scale numeric features ─────────────────────────────────
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# ── 5. Train / test split ─────────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42, stratify=y
)

# ── 6. Define models ──────────────────────────────────────────
models = {
    "Logistic Regression":   LogisticRegression(max_iter=1000, random_state=42),
    "Decision Tree":         DecisionTreeClassifier(max_depth=5, random_state=42),
    "Random Forest":         RandomForestClassifier(n_estimators=100, random_state=42),
    "Gradient Boosting":     GradientBoostingClassifier(n_estimators=100, random_state=42),
}

# ── 7. Train + evaluate ───────────────────────────────────────
results = {}
roc_data = {}

print("\n" + "="*60)
for name, model in models.items():
    print(f"\n── {name} ──")
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    y_proba = model.predict_proba(X_test)[:, 1]
    auc = roc_auc_score(y_test, y_proba)

    cv_scores = cross_val_score(model, X_scaled, y, cv=5, scoring="accuracy")
    print(classification_report(y_test, y_pred,
          target_names=["No Disease", "Disease"]))
    print(f"ROC-AUC: {auc:.4f}")
    print(
        f"CV Accuracy (5-fold): {cv_scores.mean():.4f} ± {cv_scores.std():.4f}")

    results[name] = {"model": model, "auc": auc,
                     "y_pred": y_pred, "y_proba": y_proba}
    roc_data[name] = roc_curve(y_test, y_proba)

# ── 8. Best model ─────────────────────────────────────────────
best_name = max(results, key=lambda k: results[k]["auc"])
print(f"\n Best model: {best_name}  (AUC = {results[best_name]['auc']:.4f})")
