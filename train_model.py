import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.cluster import KMeans
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, classification_report
import warnings
warnings.filterwarnings('ignore')

def preprocess_data(df):
    """Preprocess the dataset according to requirements."""
    # 1. Missing Value Detection
    df = df.dropna()
    
    # 2. Duplicate Removal
    df = df.drop_duplicates()
    
    # 3. Outlier Detection (using IQR method for numeric columns)
    numeric_cols = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
    for col in numeric_cols:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        # Cap outliers to bounds to keep the dataset size relatively stable, or drop them
        df = df[(df[col] >= lower_bound) & (df[col] <= upper_bound)]
    
    # 4. Feature Selection
    X = df[numeric_cols]
    y = df['label']
    
    # 5. Train-Test Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 6. Feature Scaling
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    return X_train_scaled, X_test_scaled, y_train, y_test, scaler, list(y.unique())

def train_and_evaluate_models(X_train, X_test, y_train, y_test):
    """Train multiple models and compare them."""
    models = {
        'KNN': KNeighborsClassifier(),
        'Logistic Regression': LogisticRegression(max_iter=1000),
        'Decision Tree': DecisionTreeClassifier(random_state=42),
        'Random Forest': RandomForestClassifier(random_state=42)
    }
    
    # Unsupervised KMeans mapped for comparison (as requested in the PRD, though it's unsupervised)
    # We will just fit it and report inertia, as it doesn't directly predict labels out of the box like supervised models
    kmeans = KMeans(n_clusters=len(np.unique(y_train)), random_state=42)
    kmeans.fit(X_train)
    
    results = []
    best_model = None
    best_acc = 0
    best_model_name = ""
    
    print("\n--- Model Evaluation ---")
    for name, model in models.items():
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        
        acc = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred, average='weighted', zero_division=0)
        rec = recall_score(y_test, y_pred, average='weighted', zero_division=0)
        f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0)
        
        print(f"\n[{name}]")
        print(f"Accuracy: {acc:.4f}")
        print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
        print("Classification Report:\n", classification_report(y_test, y_pred, zero_division=0))
        
        results.append({
            'Model': name,
            'Accuracy': acc,
            'Precision': prec,
            'Recall': rec,
            'F1 Score': f1
        })
        
        if acc > best_acc:
            best_acc = acc
            best_model = model
            best_model_name = name

    # Also log KMeans info
    print("\n[K-Means Clustering]")
    print(f"K-Means trained with {kmeans.n_clusters} clusters. Inertia: {kmeans.inertia_:.4f}")
    print("Note: K-Means is unsupervised and thus not compared using accuracy.")

    results_df = pd.DataFrame(results)
    print("\n--- Comparison Table ---")
    print(results_df.to_string(index=False))
    
    print(f"\nBest Model: {best_model_name} with Accuracy {best_acc:.4f}")
    return best_model

if __name__ == "__main__":
    print("Loading dataset...")
    df = pd.read_csv("crop.csv")
    
    print("Preprocessing data...")
    X_train, X_test, y_train, y_test, scaler, classes = preprocess_data(df)
    
    print("Training models...")
    best_model = train_and_evaluate_models(X_train, X_test, y_train, y_test)
    
    print("Saving the best model and scaler...")
    # Package model and scaler together to use in prediction
    model_data = {
        'model': best_model,
        'scaler': scaler,
        'classes': classes
    }
    
    with open('model.pkl', 'wb') as f:
        pickle.dump(model_data, f)
        
    with open('models/model.pkl', 'wb') as f:
        pickle.dump(model_data, f)
        
    print("Model saved successfully as model.pkl")
