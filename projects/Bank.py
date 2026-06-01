# Bank Marketing Dataset - Classification
# Goal: predict if a client will subscribe to a term deposit (yes/no)
# Models used: Logistic Regression, Random Forest, Gradient Boosting
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import (accuracy_score, classification_report,
                             confusion_matrix, roc_auc_score, roc_curve)
import warnings
warnings.filterwarnings('ignore')

# ─── Load Data ───────────────────────────────────────────────────────────────

df = pd.read_csv('projects/bank.csv', delimiter=',')
print("Shape:", df.shape)
print("\nFirst few rows:")
print(df.head())
print("\nTarget value counts:")
print(df['deposit'].value_counts())

# ─── Basic EDA ────────────────────────────────────────────────────────────────

print("\nMissing values:")
print(df.isnull().sum())

print("\nData types:")
print(df.dtypes)

# ─── Preprocessing ────────────────────────────────────────────────────────────

# encode all object/categorical columns using LabelEncoder
le = LabelEncoder()
df_encoded = df.copy()

categorical_cols = df.select_dtypes(include='object').columns.tolist()
for col in categorical_cols:
    df_encoded[col] = le.fit_transform(df_encoded[col])

# separate features and target
X = df_encoded.drop('deposit', axis=1)
y = df_encoded['deposit']

# scale numeric features — important for logistic regression
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# train/test split — 80% train, 20% test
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
print("Logistic Regression Results")
print("="*50)
print(f"Accuracy : {accuracy_score(y_test, lr_preds):.4f}")
print(f"ROC-AUC  : {roc_auc_score(y_test, lr_proba):.4f}")
print("\nClassification Report:")
print(classification_report(y_test, lr_preds, target_names=['No', 'Yes']))

# ─── Model 2: Random Forest ───────────────────────────────────────────────────

rf = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
rf.fit(X_train, y_train)
rf_preds = rf.predict(X_test)
rf_proba = rf.predict_proba(X_test)[:, 1]

print("\n" + "="*50)
print("Random Forest Results")
print("="*50)
print(f"Accuracy : {accuracy_score(y_test, rf_preds):.4f}")
print(f"ROC-AUC  : {roc_auc_score(y_test, rf_proba):.4f}")
print("\nClassification Report:")
print(classification_report(y_test, rf_preds, target_names=['No', 'Yes']))

# ─── Model 3: Gradient Boosting ───────────────────────────────────────────────

gb = GradientBoostingClassifier(n_estimators=100, random_state=42)
gb.fit(X_train, y_train)
gb_preds = gb.predict(X_test)
gb_proba = gb.predict_proba(X_test)[:, 1]

print("\n" + "="*50)
print("Gradient Boosting Results")
print("="*50)
print(f"Accuracy : {accuracy_score(y_test, gb_preds):.4f}")
print(f"ROC-AUC  : {roc_auc_score(y_test, gb_proba):.4f}")
print("\nClassification Report:")
print(classification_report(y_test, gb_preds, target_names=['No', 'Yes']))

# ─── Cross Validation ─────────────────────────────────────────────────────────

print("\n" + "="*50)
print("5-Fold Cross Validation (Accuracy)")
print("="*50)
for name, model in [("Logistic Regression", lr), ("Random Forest", rf), ("Gradient Boosting", gb)]:
    scores = cross_val_score(model, X_scaled, y, cv=5, scoring='accuracy')
    print(f"{name}: {scores.mean():.4f} ± {scores.std():.4f}")
