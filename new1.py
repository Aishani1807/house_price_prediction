# Import necessary libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error

# Set random seed for reproducibility
np.random.seed(42)

# Step 1: Generate a realistic synthetic dataset
# We'll create a dataset with features: area (sq ft), bedrooms, bathrooms, age of house (years)
# Target: sale price (in thousands of dollars)
n_samples = 1000
area = np.random.randint(800, 5000, n_samples)  # Area between 800 and 5000 sq ft
bedrooms = np.random.randint(1, 6, n_samples)  # 1 to 5 bedrooms
bathrooms = np.random.randint(1, 4, n_samples)  # 1 to 3 bathrooms
age = np.random.randint(0, 50, n_samples)  # Age between 0 and 50 years

# Generate price with some realistic relationship: price = base + coeff*area + coeff*bedrooms + etc. + noise
price = (50 + 0.05 * area + 10 * bedrooms + 15 * bathrooms - 0.5 * age + np.random.normal(0, 20, n_samples)).astype(int)

# Create a DataFrame
data = pd.DataFrame({
    'area': area,
    'bedrooms': bedrooms,
    'bathrooms': bathrooms,
    'age': age,
    'price': price
})

# Step 2: Data preprocessing
# Check for missing values (in this synthetic dataset, there are none, but in real data, you might need to handle them)
print("Missing values in each column:")
print(data.isnull().sum())

# Feature selection: Use all features for simplicity
X = data[['area', 'bedrooms', 'bathrooms', 'age']]  # Features
y = data['price']  # Target

# Train-test split: 80% train, 20% test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 3: Model training using Multiple Linear Regression
model = LinearRegression()  # Initialize the model
model.fit(X_train, y_train)  # Train the model on training data

# Step 4: Model evaluation
y_pred = model.predict(X_test)  # Predict on test data

# Calculate metrics
r2 = r2_score(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)

print(f"R² Score: {r2:.2f}")
print(f"Mean Squared Error (MSE): {mse:.2f}")
print(f"Root Mean Squared Error (RMSE): {rmse:.2f}")

# Step 5: Display Actual vs Predicted price comparison
plt.figure(figsize=(10, 6))
sns.scatterplot(x=y_test, y=y_pred, alpha=0.6)
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], color='red', linestyle='--')  # Diagonal line for perfect prediction
plt.xlabel('Actual Price (in thousands)')
plt.ylabel('Predicted Price (in thousands)')
plt.title('Actual vs Predicted House Prices')
plt.grid(True)
plt.show()

# Model accuracy interpretation in simple terms
print("\nModel Accuracy Interpretation:")
print(f"The R² score of {r2:.2f} means the model explains about {r2*100:.0f}% of the variance in house prices.")
print(f"The RMSE of {rmse:.2f} indicates the average prediction error is around ${rmse*1000:.0f} in actual dollars.")
print("A higher R² (closer to 1) and lower RMSE suggest better model performance.")