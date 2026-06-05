import numpy as np
import joblib
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, accuracy_score
import os


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def generate_synthetic_data(num_samples=1000):
    X = []
    y = []

    for _ in range(num_samples):

        num_pages = np.random.randint(10, 100)         # Number of pages in reference string
        mem_capacity = np.random.randint(1, 30)        # Number of frames
        algo = np.random.randint(0, 3)                  # 0=FIFO,1=LRU,2=Optimal

    
        
        base_faults = num_pages * (1.5 - 0.05 * mem_capacity)  

        if algo == 0:  # FIFO (worst)
            faults = base_faults * 1.2
        elif algo == 1:  # LRU (better)
            faults = base_faults * 1.0
        else:  # Optimal (best)
            faults = base_faults * 0.8

        faults = max(1, int(faults))  # Minimum 1 fault

        X.append([num_pages, mem_capacity, algo])
        y.append(faults)

    return np.array(X), np.array(y)

def main():
    print("Generating synthetic data...")
    X, y = generate_synthetic_data(1500)

    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Decision Tree Regressor
    print("Training Decision Tree Regressor...")
    dt = DecisionTreeRegressor(random_state=42)
    dt.fit(X_train, y_train)
    dt_pred = dt.predict(X_test)
    print("Decision Tree MSE:", mean_squared_error(y_test, dt_pred))

    # Random Forest Regressor
    print("Training Random Forest Regressor...")
    rf = RandomForestRegressor(n_estimators=100, random_state=42)
    rf.fit(X_train, y_train)
    rf_pred = rf.predict(X_test)
    print("Random Forest MSE:", mean_squared_error(y_test, rf_pred))

    # Logistic Regression (using classification on binned faults)
    print("Training Logistic Regression Classifier...")
    # Bin faults into classes: low(1), medium(2), high(3)
    bins = [0, 30, 60, 1000]
    y_class = np.digitize(y, bins)
    y_train_class = np.digitize(y_train, bins)
    y_test_class = np.digitize(y_test, bins)

    lr = LogisticRegression(max_iter=200)
    lr.fit(X_train, y_train_class)
    lr_pred = lr.predict(X_test)
    print("Logistic Regression Accuracy:", accuracy_score(y_test_class, lr_pred))

    # Save models
    print("Saving models...")
    joblib.dump(dt, os.path.join(BASE_DIR, "decision_tree_model.pkl"))
    joblib.dump(rf, os.path.join(BASE_DIR, "random_forest_model.pkl"))
    joblib.dump(lr, os.path.join(BASE_DIR, "logistic_regression_model.pkl"))
    print("Models saved successfully.")

if __name__ == "__main__":
    main()
