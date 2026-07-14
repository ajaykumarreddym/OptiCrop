import pickle
import numpy as np
import os

def load_model():
    """Load the trained machine learning model and scaler."""
    model_path = 'model.pkl'
    if not os.path.exists(model_path):
        model_path = 'models/model.pkl'
        
    if not os.path.exists(model_path):
        return None
        
    with open(model_path, 'rb') as f:
        model_data = pickle.load(f)
    return model_data

def predict_crop(N, P, K, temperature, humidity, ph, rainfall):
    """Predict the top 4 crops given environmental and soil conditions."""
    model_data = load_model()
    if not model_data:
        raise Exception("Model file not found. Please train the model first.")
        
    model = model_data['model']
    scaler = model_data['scaler']
    
    # Prepare features
    features = np.array([[N, P, K, temperature, humidity, ph, rainfall]])
    
    # Scale features
    features_scaled = scaler.transform(features)
    
    # Predict probabilities
    probabilities = model.predict_proba(features_scaled)[0]
    classes = model.classes_
    
    # Get top 4 indices
    top_indices = probabilities.argsort()[-4:][::-1]
    
    # Get top 4 crop names
    top_crops = [classes[i] for i in top_indices]
    return top_crops
