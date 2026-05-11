#import os; os.system('pip install pandas numpy scikit-learn')
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
import os

# Week 03: OOP Concepts (Class and Objects)
class PropertyAI:
    def __init__(self, filename):
        self.filename = filename
        self.model = LinearRegression()
        self.data = None

    # Week 07: File Handling & Data Preprocessing
    def create_sample_data(self):
        """Agar file nahi hai to sample data banao (Week 04: Data Structures)"""
        data = {
            'area_sqft': [1000, 1500, 1200, 2500, 1800, 900, 3000, 2200],
            'bedrooms': [2, 3, 2, 4, 3, 1, 5, 3],
            'age_years': [5, 10, 2, 1, 8, 15, 2, 6],
            'price_lakhs': [50, 75, 65, 120, 85, 40, 150, 100]
        }
        df = pd.DataFrame(data)
        df.to_csv(self.filename, index=False)
        print(f"Dataset created: {self.filename}")

    # Week 05: NumPy & Pandas Operations
    def load_and_prepare(self):
        if not os.path.exists(self.filename):
            self.create_sample_data()
        
        self.data = pd.read_csv(self.filename)
        
        # Week 07: Handling missing values & Normalization basics
        self.data.fillna(self.data.mean(), inplace=True)
        
        # Week 05: Vectorized operation using NumPy
        # Price per sqft nikalna (Feature Engineering)
        self.data['price_per_sqft'] = self.data['price_lakhs'] / self.data['area_sqft']
        
        print("Data loaded and cleaned successfully!")
        print(self.data.head())

    # Week 08: Machine Learning Pipeline
    def train(self):
        # Features (X) and Target (y)
        X = self.data[['area_sqft', 'bedrooms', 'age_years']]
        y = self.data['price_lakhs']

        # Splitting dataset (Week 08)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        # Training
        self.model.fit(X_train, y_train)

        # Evaluation (Week 08)
        predictions = self.model.predict(X_test)
        print(f"\nModel Performance:")
        print(f"R2 Score: {r2_score(y_test, predictions):.2f}")
        print(f"Mean Absolute Error: {mean_absolute_error(y_test, predictions):.2f}")

    # Week 02: Problem Solving & Decision Making
    def predict_price(self):
        print("\n--- Price Prediction Tool ---")
        try:
            area = float(input("Enter Area in sqft: "))
            beds = int(input("Enter number of bedrooms: "))
            age = int(input("Enter house age (years): "))

            # Input ko model ke liye format karna
            input_data = np.array([[area, beds, age]])
            prediction = self.model.predict(input_data)

            # Decision making logic (Week 02)
            predicted_val = prediction[0]
            print(f"\nEstimated Price: {predicted_val:.2f} Lakhs")

            if predicted_val > 100:
                print("Category: Luxury Property")
            else:
                print("Category: Budget Friendly")
        except Exception as e:
            print(f"Invalid input! Error: {e}")

# Main Execution
if __name__ == "__main__":
    # Object Creation
    my_bot = PropertyAI("house_data.csv")
    
    # Running the Pipeline
    my_bot.load_and_prepare()
    my_bot.train()
    my_bot.predict_price()
