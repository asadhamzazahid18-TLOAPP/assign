# Bengaluru House Price Dataset - Regression
# Goal: predict house price based on location, size, bath, sqft etc.
# Models used: Linear Regression, Random Forest Regressor, Gradient Boosting Regressor

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import warnings
warnings.filterwarnings('ignore')

# ─── Load Data ────────────────────────────────────────────────────────────────

df = pd.read_csv('projects/Bengaluru_House_Data.csv')
print("Shape:", df.shape)
print("\nFirst few rows:")
print(df.head())
print("\nMissing values:")
print(df.isnull().sum())

# ─── Preprocessing ────────────────────────────────────────────────────────────

# drop rows where target (price) is missing
df = df.dropna(subset=['price'])

# fill missing numerics with median
for col in ['bath', 'balcony', 'total_sqft']:
    if df[col].dtype in ['float64', 'int64']:
        df[col] = df[col].fillna(df[col].median())

# fill missing categoricals with mode
for col in ['size', 'society', 'availability']:
    df[col] = df[col].fillna(df[col].mode()[0])

# extract BHK number from 'size' column (e.g. "2 BHK" -> 2)
df['bhk'] = df['size'].str.extract(r'(\d+)').astype(float)
df['bhk'] = df['bhk'].fillna(df['bhk'].median())

# drop columns that are too high-cardinality or not useful
df = df.drop(columns=['society', 'availability', 'size'])

# encode remaining categorical cols
le = LabelEncoder()
for col in df.select_dtypes(include='object').columns:
    df[col] = le.fit_transform(df[col].astype(str))

# cap price outliers at 99th percentile — extreme outliers hurt regression
upper_limit = df['price'].quantile(0.99)
df = df[df['price'] <= upper_limit]

print(f"\nShape after cleaning: {df.shape}")
print(f"Price range: {df['price'].min():.1f} - {df['price'].max():.1f} Lakhs")

# ─── Feature / Target Split ───────────────────────────────────────────────────

X = df.drop('price', axis=1)
y = df['price']

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

print(f"\nTraining samples: {X_train.shape[0]}")
print(f"Test samples:     {X_test.shape[0]}")

# ─── Helper: print regression metrics ────────────────────────────────────────


def print_metrics(name, y_true, y_pred):
    mae = mean_absolute_error(y_true, y_pred)
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    r2 = r2_score(y_true, y_pred)
    print(f"\n{'='*50}")
    print(f"{name}")
    print(f"{'='*50}")
    print(f"MAE  : {mae:.4f}")
    print(f"RMSE : {rmse:.4f}")
    print(f"R²   : {r2:.4f}")
    return mae, rmse, r2

# ─── Model 1: Linear Regression ───────────────────────────────────────────────


lr = LinearRegression()
lr.fit(X_train, y_train)
lr_preds = lr.predict(X_test)
lr_metrics = print_metrics("Linear Regression", y_test, lr_preds)

# ─── Model 2: Ridge Regression ────────────────────────────────────────────────

ridge = Ridge(alpha=1.0)
ridge.fit(X_train, y_train)
ridge_preds = ridge.predict(X_test)
ridge_metrics = print_metrics("Ridge Regression", y_test, ridge_preds)

# ─── Model 3: Random Forest Regressor ─────────────────────────────────────────

rf = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
rf.fit(X_train, y_train)
rf_preds = rf.predict(X_test)
rf_metrics = print_metrics("Random Forest Regressor", y_test, rf_preds)

# ─── Model 4: Gradient Boosting Regressor ────────────────────────────────────

gb = GradientBoostingRegressor(n_estimators=100, random_state=42)
gb.fit(X_train, y_train)
gb_preds = gb.predict(X_test)
gb_metrics = print_metrics("Gradient Boosting Regressor", y_test, gb_preds)

# ─── Cross Validation (R² score) ─────────────────────────────────────────────

print("\n" + "="*50)
print("5-Fold Cross Validation (R²)")
print("="*50)
for name, model in [("Linear Regression", lr), ("Random Forest", rf), ("Gradient Boosting", gb)]:
    scores = cross_val_score(model, X_scaled, y, cv=5, scoring='r2')
    print(f"{name}: {scores.mean():.4f} ± {scores.std():.4f}")
