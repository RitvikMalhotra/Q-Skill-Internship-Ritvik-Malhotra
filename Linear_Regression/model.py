import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import StandardScaler

# -------------------- Load Dataset --------------------
df = pd.read_csv("Linear_Regression/housing.csv")

print("Dataset Shape:", df.shape)
print("\nFirst 5 rows:\n", df.head())

# -------------------- Encode Categorical Variables --------------------
df_encoded = pd.get_dummies(df, drop_first=True)

# -------------------- Features & Target --------------------
y = df_encoded["Price"]
X = df_encoded.drop("Price", axis=1)

# -------------------- Train-Test Split --------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -------------------- Feature Scaling --------------------
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# -------------------- Train Linear Regression Model --------------------
model = LinearRegression()
model.fit(X_train_scaled, y_train)

# -------------------- Predictions --------------------
y_pred = model.predict(X_test_scaled)

# -------------------- Evaluation --------------------
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print(f"\nRMSE: {rmse:.2f}")
print(f"R² Score: {r2:.2f}")

# -------------------- Visualization --------------------
plt.scatter(y_test, y_pred, alpha=0.6)

min_val = min(y_test.min(), y_pred.min())
max_val = max(y_test.max(), y_pred.max())
plt.plot([min_val, max_val], [min_val, max_val], 'r--', label="Perfect Prediction")

plt.xlabel("Actual House Prices")
plt.ylabel("Predicted House Prices")
plt.title("Actual vs Predicted House Prices (Scaled Features)")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("Linear_Regression/plots/actual_vs_predicted.png")
plt.clf()

print("\n✅ Linear Regression with feature scaling completed successfully.")
