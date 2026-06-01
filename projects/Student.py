# =============================================================
#  Student Performance — Classification + Regression
#  Dataset: student-por.csv  (Portuguese class grades)
#  Target (Classification) : pass/fail  → G3 >= 10 = pass
#  Target (Regression)     : G3  (final grade, 0–20 scale)
#
#  This dataset has a mix of numeric and categorical features.
#  We encode the categoricals, then run both tasks. G1 and G2
#  (earlier period grades) are strong predictors and intentionally
#  kept in — they reflect real-world data availability.
# =============================================================

import matplotlib
import matplotlib.pyplot as plt
from sklearn.metrics import (classification_report, confusion_matrix,
                             roc_auc_score, roc_curve, ConfusionMatrixDisplay,
                             mean_absolute_error, mean_squared_error, r2_score)
from sklearn.ensemble import (RandomForestClassifier, GradientBoostingClassifier,
                              RandomForestRegressor, GradientBoostingRegressor)
from sklearn.linear_model import LogisticRegression, LinearRegression, Ridge
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split, cross_val_score
import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings("ignore")


# ── 1. Load the data ──────────────────────────────────────────
df = pd.read_csv("projects/student-por.csv",
                 delimiter=",")   # semicolon-delimited
print("Dataset shape:", df.shape)
print("\nMissing values:", df.isnull().sum().sum())
print("\nGrade (G3) distribution:")
print(df["G3"].describe())

# ── 2. Encode all categorical columns ─────────────────────────
# LabelEncoder keeps it simple — for a small dataset like this
# it works fine without exploding dimensionality.
cat_cols = df.select_dtypes(include="object").columns.tolist()
print(f"\nCategorical columns ({len(cat_cols)}): {cat_cols}")

le = LabelEncoder()
for col in cat_cols:
    df[col] = le.fit_transform(df[col].astype(str))

# ── 3. Build classification target: pass / fail ───────────────
# Standard passing threshold in Portuguese schools is 10 out of 20
df["pass"] = (df["G3"] >= 10).astype(int)
print("\nPass / Fail distribution:")
print(df["pass"].value_counts())

# =============================================================
#  PART A — CLASSIFICATION  (predict pass / fail)
# =============================================================
print("\n" + "="*60)
print("  PART A — CLASSIFICATION  (Pass / Fail)")
print("="*60)

X_cls = df.drop(columns=["G3", "pass"])
y_cls = df["pass"]

scaler_cls = StandardScaler()
X_cls_scaled = scaler_cls.fit_transform(X_cls)

X_tr_c, X_te_c, y_tr_c, y_te_c = train_test_split(
    X_cls_scaled, y_cls, test_size=0.2, random_state=42, stratify=y_cls
)

cls_models = {
    "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
    "Random Forest":       RandomForestClassifier(n_estimators=100, random_state=42),
    "Gradient Boosting":   GradientBoostingClassifier(n_estimators=100, random_state=42),
}

cls_results = {}
cls_roc_data = {}

for name, model in cls_models.items():
    print(f"\n── {name} ──")
    model.fit(X_tr_c, y_tr_c)

    y_pred = model.predict(X_te_c)
    y_proba = model.predict_proba(X_te_c)[:, 1]
    auc = roc_auc_score(y_te_c, y_proba)

    cv = cross_val_score(model, X_cls_scaled, y_cls, cv=5, scoring="accuracy")
    print(classification_report(y_te_c, y_pred, target_names=["Fail", "Pass"]))
    print(f"ROC-AUC : {auc:.4f}")
    print(f"CV Acc  : {cv.mean():.4f} ± {cv.std():.4f}")

    cls_results[name] = {"model": model, "auc": auc,
                         "y_pred": y_pred, "y_proba": y_proba}
    cls_roc_data[name] = roc_curve(y_te_c, y_proba)

best_cls = max(cls_results, key=lambda k: cls_results[k]["auc"])
print(
    f"\n Best classifier: {best_cls}  (AUC = {cls_results[best_cls]['auc']:.4f})")

# ── Plot: confusion matrix + ROC ──────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

cm = confusion_matrix(y_te_c, cls_results[best_cls]["y_pred"])
disp = ConfusionMatrixDisplay(cm, display_labels=["Fail", "Pass"])
disp.plot(ax=axes[0], colorbar=False)
axes[0].set_title(f"Confusion Matrix — {best_cls}")

for name, (fpr, tpr, _) in cls_roc_data.items():
    axes[1].plot(
        fpr, tpr, label=f"{name} (AUC={cls_results[name]['auc']:.3f})")
axes[1].plot([0, 1], [0, 1], "k--", linewidth=0.8)
axes[1].set_xlabel("False Positive Rate")
axes[1].set_ylabel("True Positive Rate")
axes[1].set_title("ROC Curves — Classification")
axes[1].legend(fontsize=9)

plt.tight_layout()
plt.savefig("student_classification.png", dpi=150)
plt.close()
print("Classification plot saved → student_classification.png")

# =============================================================
#  PART B — REGRESSION  (predict actual G3 score)
# =============================================================
print("\n" + "="*60)
print("  PART B — REGRESSION  (Predict G3 Score)")
print("="*60)

X_reg = df.drop(columns=["G3", "pass"])
y_reg = df["G3"]

scaler_reg = StandardScaler()
X_reg_scaled = scaler_reg.fit_transform(X_reg)

X_tr_r, X_te_r, y_tr_r, y_te_r = train_test_split(
    X_reg_scaled, y_reg, test_size=0.2, random_state=42
)

reg_models = {
    "Linear Regression":  LinearRegression(),
    "Ridge (alpha=1)":    Ridge(alpha=1.0),
    "Random Forest":      RandomForestRegressor(n_estimators=100, random_state=42),
    "Gradient Boosting":  GradientBoostingRegressor(n_estimators=100, random_state=42),
}

reg_results = {}

for name, model in reg_models.items():
    model.fit(X_tr_r, y_tr_r)
    y_pred = model.predict(X_te_r)
    mae = mean_absolute_error(y_te_r, y_pred)
    rmse = mean_squared_error(y_te_r, y_pred)
    r2 = r2_score(y_te_r, y_pred)
    print(f"\n── {name} ──")
    print(f"  MAE  : {mae:.3f} grade points")
    print(f"  RMSE : {rmse:.3f} grade points")
    print(f"  R²   : {r2:.4f}")
    reg_results[name] = {"model": model, "y_pred": y_pred,
                         "mae": mae, "rmse": rmse, "r2": r2}

best_reg = max(reg_results, key=lambda k: reg_results[k]["r2"])
print(
    f"\n Best regressor: {best_reg}  (R² = {reg_results[best_reg]['r2']:.4f})")

# ── Plot: predicted vs actual + residuals ─────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

best_preds = reg_results[best_reg]["y_pred"]
axes[0].scatter(y_te_r, best_preds, alpha=0.5, color="steelblue", s=30)
axes[0].plot([0, 20], [0, 20], "r--")
axes[0].set_xlabel("Actual G3 Score")
axes[0].set_ylabel("Predicted G3 Score")
axes[0].set_title(f"Predicted vs Actual — {best_reg}")

residuals = y_te_r.values - best_preds
axes[1].hist(residuals, bins=25, color="mediumseagreen", edgecolor="white")
axes[1].axvline(0, color="red", linestyle="--")
axes[1].set_xlabel("Residual (grade points)")
axes[1].set_ylabel("Count")
axes[1].set_title("Residuals Distribution")

plt.tight_layout()
plt.savefig("student_regression.png", dpi=150)
plt.close()
print("Regression plot saved → student_regression.png")

# ── Feature importance from best tree model ───────────────────
best_reg_model = reg_results[best_reg]["model"]
if hasattr(best_reg_model, "feature_importances_"):
    importances = pd.Series(best_reg_model.feature_importances_,
                            index=X_reg.columns)
    top12 = importances.nlargest(12)
    fig, ax = plt.subplots(figsize=(8, 5))
    top12.sort_values().plot(kind="barh", ax=ax, color="mediumpurple")
    ax.set_title(f"Top-12 Feature Importances — {best_reg} (Regression)")
    ax.set_xlabel("Importance")
    plt.tight_layout()
    plt.savefig("student_feature_importance.png", dpi=150)
    plt.close()
    print("Feature importance plot saved → student_feature_importance.png")

print("\nAll done!")
