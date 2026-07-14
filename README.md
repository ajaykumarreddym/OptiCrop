# OptiCrop – Smart Agricultural Production Optimization Engine

OptiCrop is a Machine Learning-based agricultural recommendation system that helps farmers identify the most suitable crop based on soil nutrients and environmental conditions. The application uses historical agricultural data and machine learning algorithms to analyze user inputs and recommend the best crop for maximum productivity.

## Features
- **Data Preprocessing & Analysis**: Includes a comprehensive Jupyter Notebook for EDA (Exploratory Data Analysis).
- **Machine Learning**: Trains and evaluates KNN, Logistic Regression, Decision Tree, Random Forest, and K-Means models.
- **Web Interface**: A Flask-based responsive web app built with Bootstrap 5.
- **Instant Predictions**: Get accurate crop recommendations based on soil parameters (N, P, K, pH) and environmental conditions (Temperature, Humidity, Rainfall).

## Technologies
- **Backend**: Python, Flask
- **Machine Learning**: Scikit-Learn, Pandas, NumPy, Pickle
- **Data Visualization**: Matplotlib, Seaborn
- **Frontend**: HTML5, CSS3, Bootstrap 5

## Folder Structure
```
OptiCrop/
│── app.py                 # Flask web application
│── train_model.py         # Script to train models and save model.pkl
│── predict.py             # Prediction logic helper script
│── requirements.txt       # Project dependencies
│── README.md              # Project documentation
│── crop.csv               # Dataset
│── model.pkl              # Saved Random Forest model
│
├── notebooks/
│      Crop_Analysis.ipynb # Jupyter notebook with EDA
│
├── models/
│      model.pkl           # Copy of the trained model
│
├── templates/
│      index.html          # Web app home page
│      result.html         # Web app prediction result page
│
├── static/
│      css/
│           style.css      # Custom styling for the web app
│
├── screenshots/           # Screenshots of the app
│
└── outputs/               # Outputs from data analysis and models
```

## Installation & Setup

1. **Clone the repository (if applicable) or navigate to the project folder:**
   ```bash
   cd OptiCrop
   ```

2. **Create a Virtual Environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate the Virtual Environment:**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Dataset
The project requires the `crop.csv` dataset. It should be located in the root of the project directory.

## How to Run

1. **Train the Model:**
   Before running the app, train the model to generate `model.pkl`.
   ```bash
   python train_model.py
   ```

2. **Run the Flask Application:**
   ```bash
   python app.py
   ```

3. **Open Browser:**
   Open your browser and navigate to:
   ```
   http://127.0.0.1:5000/
   ```

## Screenshots Section
*(To be added - Capture screenshots of your Home Page and Result Page and place them in the `screenshots` folder)*

## Future Improvements
- Integration with live weather APIs.
- Adding User Authentication for saved histories.
- Cloud deployment (Heroku, AWS, or GCP).
- Disease prediction and fertilizer recommendation modules.

## Team Members
- Dandupasam Sneha Sri (member)
- KOMME ADISHESHU (member)
- Madireddy Poojitha Reddy (teamLead)
- Sai Santhoshi Vemula (member)
- Bn Nivashini (member)

## License
MIT License
