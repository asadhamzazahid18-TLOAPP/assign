# Car Price Dataset - Regression
# Goal: predict the selling price of a used car
# Models used: Linear Regression, Random Forest Regressor, Gradient Boosting Regressor

import datetime
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import warnings
warnings.filterwarnings('ignore')

# ─── Load Data ────────────────────────────────────────────────────────────────

df = pd.read_csv('projects/car data.csv', delimiter=',')
print("Shape:", df.shape)
print("\nFirst few rows:")
print(df.head())
print("\nMissing values:")
print(df.isnull().sum())

# ─── Feature Engineering ──────────────────────────────────────────────────────

# create 'Car_Age' from Year — more intuitive than raw year
current_year = datetime.datetime.now().year
df['Car_Age'] = current_year - df['Year']

# drop 'Car_Name' and 'Year' — name is too high cardinality, age replaces year
df = df.drop(columns=['Car_Name', 'Year'])

print("\nAfter feature engineering:")
print(df.head())

# ─── Encode Categoricals ──────────────────────────────────────────────────────

# one-hot encode Fuel_Type, Seller_Type, Transmission
df = pd.get_dummies(
    df, columns=['Fuel_Type', 'Seller_Type', 'Transmission'], drop_first=True)

print("\nColumns after encoding:")
print(df.columns.tolist())

# ─── Feature / Target Split ───────────────────────────────────────────────────

X = df.drop('Selling_Price', axis=1)
y = df['Selling_Price']

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

print(f"\nTraining samples: {X_train.shape[0]}")
print(f"Test samples:     {X_test.shape[0]}")
print(f"Price range: {y.min():.2f} - {y.max():.2f} Lakhs")

# ─── Helper: print regression metrics ────────────────────────────────────────


def print_metrics(name, y_true, y_pred):
    mae = mean_absolute_error(y_true, y_pred)
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    r2 = r2_score(y_true, y_pred)
    print(f"\n{'='*50}")
    print(f"{name}")
    print(f"{'='*50}")
    print(f"MAE  : {mae:.4f} Lakhs")
    print(f"RMSE : {rmse:.4f} Lakhs")
    print(f"R²   : {r2:.4f}")
    return r2

# ─── Model 1: Linear Regression ───────────────────────────────────────────────


lr = LinearRegression()
lr.fit(X_train, y_train)
lr_preds = lr.predict(X_test)
lr_r2 = print_metrics("Linear Regression", y_test, lr_preds)

# ─── Model 2: Random Forest Regressor ─────────────────────────────────────────

rf = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
rf.fit(X_train, y_train)
rf_preds = rf.predict(X_test)
rf_r2 = print_metrics("Random Forest Regressor", y_test, rf_preds)

# ─── Model 3: Gradient Boosting Regressor ────────────────────────────────────

gb = GradientBoostingRegressor(
    n_estimators=100, learning_rate=0.1, random_state=42)
gb.fit(X_train, y_train)
gb_preds = gb.predict(X_test)
gb_r2 = print_metrics("Gradient Boosting Regressor", y_test, gb_preds)

# ─── Cross Validation ─────────────────────────────────────────────────────────

print("\n" + "="*50)
print("5-Fold Cross Validation (R²)")
print("="*50)
for name, model in [("Linear Regression", lr), ("Random Forest", rf), ("Gradient Boosting", gb)]:
    scores = cross_val_score(model, X_scaled, y, cv=5, scoring='r2')
    print(f"{name:<30}: {scores.mean():.4f} ± {scores.std():.4f}")
