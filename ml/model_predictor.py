import joblib
import os
import numpy as np

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

dt_model = joblib.load(os.path.join(BASE_DIR, 'decision_tree_model.pkl'))
rf_model = joblib.load(os.path.join(BASE_DIR, 'random_forest_model.pkl'))
lr_model = joblib.load(os.path.join(BASE_DIR, 'logistic_regression_model.pkl'))

def predict_page_faults(num_pages, memory_capacity, algo_index):
    """
    Predict page faults based on inputs using ML models and average the results.
    Inputs:
      - num_pages (int): number of pages in reference string
      - memory_capacity (int): number of frames in memory
      - algo_index (int): 0=FIFO,1=LRU,2=Optimal
    Returns:
      - int: average predicted page faults rounded
    """
    features = np.array([[num_pages, memory_capacity, algo_index]])
    preds = [
        dt_model.predict(features)[0],
        rf_model.predict(features)[0],
        lr_model.predict(features)[0]
    ]
    avg_pred = int(round(sum(preds) / len(preds)))
    return avg_pred
