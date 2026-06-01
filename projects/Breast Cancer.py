# Breast Cancer Dataset - Classification
# Goal: predict diagnosis (M = Malignant, B = Benign)
# Models used: Logistic Regression, SVM, Random Forest, KNN

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (accuracy_score, classification_report,
                             confusion_matrix, roc_auc_score, roc_curve)
import warnings
warnings.filterwarnings('ignore')

# ─── Load Data ────────────────────────────────────────────────────────────────

df = pd.read_csv('projects/breast-cancer.csv', delimiter=',')
print("Shape:", df.shape)
print("\nFirst few rows:")
print(df.head(3))
print("\nTarget distribution:")
print(df['diagnosis'].value_counts())

# ─── Preprocessing ────────────────────────────────────────────────────────────

# drop 'id' — not a feature
df = df.drop(columns=['id'], errors='ignore')

# encode target: M -> 1, B -> 0
df['diagnosis'] = (df['diagnosis'] == 'M').astype(int)

# check for any missing values
print("\nMissing values:", df.isnull().sum().sum())

X = df.drop('diagnosis', axis=1)
y = df['diagnosis']

# scale is really important for SVM and KNN
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42, stratify=y
)

print(f"\nTraining samples : {X_train.shape[0]}")
print(f"Test samples     : {X_test.shape[0]}")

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
print(classification_report(y_test, lr_preds,
      target_names=['Benign', 'Malignant']))

# ─── Model 2: Support Vector Machine ─────────────────────────────────────────

svm = SVC(probability=True, kernel='rbf', C=1.0, random_state=42)
svm.fit(X_train, y_train)
svm_preds = svm.predict(X_test)
svm_proba = svm.predict_proba(X_test)[:, 1]

print("\n" + "="*50)
print("Support Vector Machine (RBF)")
print("="*50)
print(f"Accuracy : {accuracy_score(y_test, svm_preds):.4f}")
print(f"ROC-AUC  : {roc_auc_score(y_test, svm_proba):.4f}")
print(classification_report(y_test, svm_preds,
      target_names=['Benign', 'Malignant']))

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
print(classification_report(y_test, rf_preds,
      target_names=['Benign', 'Malignant']))

# ─── Model 4: K-Nearest Neighbors ─────────────────────────────────────────────

knn = KNeighborsClassifier(n_neighbors=7)
knn.fit(X_train, y_train)
knn_preds = knn.predict(X_test)
knn_proba = knn.predict_proba(X_test)[:, 1]

print("\n" + "="*50)
print("K-Nearest Neighbors (k=7)")
print("="*50)
print(f"Accuracy : {accuracy_score(y_test, knn_preds):.4f}")
print(f"ROC-AUC  : {roc_auc_score(y_test, knn_proba):.4f}")
print(classification_report(y_test, knn_preds,
      target_names=['Benign', 'Malignant']))

# ─── Cross Validation ─────────────────────────────────────────────────────────

print("\n" + "="*50)
print("5-Fold Stratified Cross Validation (Accuracy)")
print("="*50)
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
for name, model in [("Logistic Regression", lr), ("SVM", svm),
                    ("Random Forest", rf), ("KNN", knn)]:
    scores = cross_val_score(model, X_scaled, y, cv=skf, scoring='accuracy')
    print(f"{name:<25}: {scores.mean():.4f} ± {scores.std():.4f}")
