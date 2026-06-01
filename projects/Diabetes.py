from sklearn.metrics import (classification_report, confusion_matrix,
                             roc_auc_score, roc_curve, ConfusionMatrixDisplay)
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split, cross_val_score
import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings("ignore")


# ── 1. Load the data ──────────────────────────────────────────
df = pd.read_csv("projects/diabetes.csv")
print("Dataset shape:", df.shape)
print("\nClass distribution:")
print(df["Outcome"].value_counts())

# ── 2. Replace impossible zeros with median ───────────────────
# Features like Glucose, BloodPressure, BMI can't physically be 0.
# These are actually missing values coded as 0, so we fix them.
zero_not_ok = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]
for col in zero_not_ok:
    median_val = df[col].replace(0, np.nan).median()
    df[col] = df[col].replace(0, median_val)
    print(f"  Fixed zeros in '{col}' → replaced with median {median_val:.2f}")

# ── 3. Feature / target split ─────────────────────────────────
X = df.drop(columns=["Outcome"])
y = df["Outcome"]

# ── 4. Scale features (important for KNN and SVM) ─────────────
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# ── 5. Train / test split ─────────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42, stratify=y
)

# ── 6. Define models ──────────────────────────────────────────
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
    "KNN (k=7)":           KNeighborsClassifier(n_neighbors=7),
    "SVM (RBF kernel)":    SVC(probability=True, random_state=42),
    "Random Forest":       RandomForestClassifier(n_estimators=100, random_state=42),
}

# ── 7. Train + evaluate each model ────────────────────────────
results = {}
roc_data = {}

print("\n" + "="*60)
for name, model in models.items():
    print(f"\n── {name} ──")
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    y_proba = model.predict_proba(X_test)[:, 1]
    auc = roc_auc_score(y_test, y_proba)

    # 5-fold cross-validation on full scaled data for a more honest estimate
    cv_scores = cross_val_score(model, X_scaled, y, cv=5, scoring="roc_auc")
    print(classification_report(y_test, y_pred,
          target_names=["No Diabetes", "Diabetes"]))
    print(f"ROC-AUC (test): {auc:.4f}")
    print(
        f"CV ROC-AUC (5-fold): {cv_scores.mean():.4f} ± {cv_scores.std():.4f}")

    results[name] = {"model": model, "auc": auc,
                     "y_pred": y_pred, "y_proba": y_proba}
    roc_data[name] = roc_curve(y_test, y_proba)

# ── 8. Best model ─────────────────────────────────────────────
best_name = max(results, key=lambda k: results[k]["auc"])
print(f"\n Best model: {best_name}  (AUC = {results[best_name]['auc']:.4f})")
