# Adult Census Income Dataset - Classification
# Goal: predict if a person earns >50K or <=50K per year
# Models used: Logistic Regression, Decision Tree, Random Forest, Gradient Boosting

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import (accuracy_score, classification_report,
                             confusion_matrix, roc_auc_score, roc_curve)
import warnings
warnings.filterwarnings('ignore')

# ─── Load Data ────────────────────────────────────────────────────────────────

df = pd.read_csv('projects/adult.csv')
print("Shape:", df.shape)
print("\nFirst few rows:")
print(df.head(3))
print("\nTarget distribution:")
print(df['income'].value_counts())

# ─── Preprocessing ────────────────────────────────────────────────────────────

# strip any leading/trailing whitespace from string columns
df = df.apply(lambda col: col.str.strip() if col.dtype == 'object' else col)

# replace '?' with NaN so we can handle unknowns properly
df = df.replace('?', np.nan)

print("\nMissing values after replacing '?' :")
print(df.isnull().sum()[df.isnull().sum() > 0])

# fill missing categoricals with the mode
for col in df.select_dtypes(include='object').columns:
    df[col] = df[col].fillna(df[col].mode()[0])

# encode the target — >50K -> 1, <=50K -> 0
df['income'] = (df['income'].str.contains('>50K')).astype(int)

# drop 'fnlwgt' — sampling weight, not an actual predictor
df = df.drop(columns=['fnlwgt'])

# label encode all remaining categorical features
le = LabelEncoder()
for col in df.select_dtypes(include='object').columns:
    df[col] = le.fit_transform(df[col])

print("\nColumns used for modeling:")
print(df.columns.tolist())

# ─── Feature / Target Split ───────────────────────────────────────────────────

X = df.drop('income', axis=1)
y = df['income']

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42, stratify=y
)

print(f"\nTraining samples: {X_train.shape[0]}")
print(f"Test samples:     {X_test.shape[0]}")

# ─── Model 1: Logistic Regression ─────────────────────────────────────────────

lr = LogisticRegression(max_iter=500, random_state=42)
lr.fit(X_train, y_train)
lr_preds = lr.predict(X_test)
lr_proba = lr.predict_proba(X_test)[:, 1]

print("\n" + "="*50)
print("Logistic Regression")
print("="*50)
print(f"Accuracy : {accuracy_score(y_test, lr_preds):.4f}")
print(f"ROC-AUC  : {roc_auc_score(y_test, lr_proba):.4f}")
print(classification_report(y_test, lr_preds, target_names=['<=50K', '>50K']))

# ─── Model 2: Decision Tree ────────────────────────────────────────────────────

dt = DecisionTreeClassifier(max_depth=8, random_state=42)
dt.fit(X_train, y_train)
dt_preds = dt.predict(X_test)
dt_proba = dt.predict_proba(X_test)[:, 1]

print("\n" + "="*50)
print("Decision Tree (max_depth=8)")
print("="*50)
print(f"Accuracy : {accuracy_score(y_test, dt_preds):.4f}")
print(f"ROC-AUC  : {roc_auc_score(y_test, dt_proba):.4f}")
print(classification_report(y_test, dt_preds, target_names=['<=50K', '>50K']))

# ─── Model 3: Random Forest ───────────────────────────────────────────────────

rf = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
rf.fit(X_train, y_train)
rf_preds = rf.predict(X_test)
rf_proba = rf.predict_proba(X_test)[:, 1]

print("\n" + "="*50)
print("Random Forest")
print("="*50)
print(f"Accuracy : {accuracy_score(y_test, rf_preds):.4f}")
print(f"ROC-AUC  : {roc_auc_score(y_test, rf_proba):.4f}")
print(classification_report(y_test, rf_preds, target_names=['<=50K', '>50K']))

# ─── Model 4: Gradient Boosting ───────────────────────────────────────────────

gb = GradientBoostingClassifier(n_estimators=100, random_state=42)
gb.fit(X_train, y_train)
gb_preds = gb.predict(X_test)
gb_proba = gb.predict_proba(X_test)[:, 1]

print("\n" + "="*50)
print("Gradient Boosting")
print("="*50)
print(f"Accuracy : {accuracy_score(y_test, gb_preds):.4f}")
print(f"ROC-AUC  : {roc_auc_score(y_test, gb_proba):.4f}")
print(classification_report(y_test, gb_preds, target_names=['<=50K', '>50K']))

# ─── Cross Validation ─────────────────────────────────────────────────────────

print("\n" + "="*50)
print("5-Fold Stratified Cross Validation (Accuracy)")
print("="*50)
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
for name, model in [("Logistic Regression", lr), ("Decision Tree", dt),
                    ("Random Forest", rf), ("Gradient Boosting", gb)]:
    scores = cross_val_score(model, X_scaled, y, cv=skf, scoring='accuracy')
    print(f"{name:<25}: {scores.mean():.4f} ± {scores.std():.4f}")
