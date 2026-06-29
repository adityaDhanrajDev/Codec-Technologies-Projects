# STOCK PREDICTOR - COLAB VERSION (100% CHALEGA)

print("="*60)
print("🚀 STOCK PRICE PREDICTOR - COLAB")
print("="*60)

import yfinance as yf
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')

print("✅ Imports done!")

# ============================================================
# 📊 DATA DOWNLOAD
# ============================================================

print("\n" + "="*60)
print("📊 DOWNLOADING DATA...")
print("="*60)

ticker = "AAPL"
print(f"📈 Downloading {ticker} data...")

df = yf.download(ticker, start="2020-01-01", end="2024-12-31", progress=False)

print(f"✅ {len(df)} rows downloaded!")
print(df.head())

# ============================================================
# 🔧 FEATURES
# ============================================================

print("\n🔧 FEATURE ENGINEERING...")

df['returns'] = df['Close'].pct_change()
df['sma_5'] = df['Close'].rolling(5).mean()
df['sma_10'] = df['Close'].rolling(10).mean()
df['sma_20'] = df['Close'].rolling(20).mean()
df['sma_50'] = df['Close'].rolling(50).mean()
df['volatility'] = df['returns'].rolling(10).std() * np.sqrt(252)
df['lag1'] = df['returns'].shift(1)
df['lag2'] = df['returns'].shift(2)
df['lag3'] = df['returns'].shift(3)

df = df.dropna()
print(f"✅ Clean data: {len(df)} rows")

# ============================================================
# 🎯 TARGET
# ============================================================

df['target'] = df['Close'].shift(-1)
df = df.dropna()
print(f"✅ Target created: {len(df)} rows")

# ============================================================
# 📊 TRAIN-TEST
# ============================================================

feature_cols = ['returns', 'sma_5', 'sma_10', 'sma_20', 'sma_50', 'volatility', 'lag1', 'lag2', 'lag3']
X = df[feature_cols]
y = df['target']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(f"✅ Train: {len(X_train)}, Test: {len(X_test)}")

# ============================================================
# 🤖 MODELS
# ============================================================

print("\n🤖 TRAINING MODELS...")

# Linear Regression
print("\n📈 Linear Regression...")
lr = LinearRegression()
lr.fit(X_train, y_train)
y_pred_lr = lr.predict(X_test)

lr_r2 = r2_score(y_test, y_pred_lr)
print(f"✅ LR - R²: {lr_r2:.4f}")

# Random Forest
print("\n🌲 Random Forest...")
rf = RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42)
rf.fit(X_train, y_train)
y_pred_rf = rf.predict(X_test)

rf_r2 = r2_score(y_test, y_pred_rf)
print(f"✅ RF - R²: {rf_r2:.4f}")

# ============================================================
# 📈 RESULTS
# ============================================================

print("\n" + "="*60)
print("📈 RESULTS")
print("="*60)

lr_dir = (np.sign(y_pred_lr) == np.sign(y_test)).mean() * 100
rf_dir = (np.sign(y_pred_rf) == np.sign(y_test)).mean() * 100

print(f"{'Model':<20} {'R² Score':<12} {'Direction %':<12}")
print("-"*50)
print(f"{'Linear Regression':<20} {lr_r2:<12.4f} {lr_dir:<12.2f}")
print(f"{'Random Forest':<20} {rf_r2:<12.4f} {rf_dir:<12.2f}")

# ============================================================
# 🔥 FEATURE IMPORTANCE
# ============================================================

print("\n" + "="*60)
print("🔥 FEATURE IMPORTANCE")
print("="*60)

importance = pd.DataFrame({
    'Feature': feature_cols,
    'Importance': rf.feature_importances_
}).sort_values('Importance', ascending=False)

print(importance.to_string(index=False))

# ============================================================
# 📊 PLOT
# ============================================================

print("\n📊 PLOTTING...")

plt.figure(figsize=(14, 6))
plt.plot(y_test.values[:50], label='Actual', color='black', linewidth=2)
plt.plot(y_pred_lr[:50], label='LR', linestyle='--', alpha=0.7)
plt.plot(y_pred_rf[:50], label='RF', linestyle=':', alpha=0.7)
plt.legend()
plt.title(f'{ticker} - Stock Price Prediction')
plt.xlabel('Time')
plt.ylabel('Price')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# ============================================================
# 🎉 SUMMARY
# ============================================================

print("\n" + "="*60)
print("🎉 PROJECT COMPLETE!")
print("="*60)

best_model = 'Random Forest' if rf_r2 > lr_r2 else 'Linear Regression'
best_r2 = max(rf_r2, lr_r2)
best_dir = max(rf_dir, lr_dir)

print(f"""
✅ Stock: {ticker}
✅ Data Points: {len(df)}
✅ Best Model: {best_model}
✅ Best R² Score: {best_r2:.4f}
✅ Best Direction Accuracy: {best_dir:.2f}%
✅ Top Feature: {importance.iloc[0]['Feature']}
""")

print("\n🔥 Jai Mata Di! SAB CHAL GAYA!")