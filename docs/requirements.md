\# ROLE

You are a Senior AI Engineer, Senior Machine Learning Engineer, Senior Python Developer, Senior Flask Developer, and Technical Documentation Expert.

Your task is to build a complete, production-quality academic project named:

\# OptiCrop – Smart Agricultural Production Optimization Engine

The project must strictly follow the given requirements only. Do NOT add unnecessary enterprise features. The objective is to satisfy the academic project requirements completely.

\---

\# PROJECT OBJECTIVE

Develop a Machine Learning-based agricultural recommendation system that predicts the best crop based on environmental and soil parameters.

The system should recommend crops using the following inputs:

\- Nitrogen (N)

\- Phosphorous (P)

\- Potassium (K)

\- Temperature

\- Humidity

\- pH

\- Rainfall

The final application must use Flask as the backend and HTML/CSS/Bootstrap as the frontend.

\---

\# REQUIRED TECH STACK

Python 3.10+

Flask

Scikit-learn

Pandas

NumPy

Matplotlib

Seaborn

SciPy

Pickle

Jupyter Notebook

Bootstrap 5

HTML5

CSS3

Git

\---

\# REQUIRED MACHINE LEARNING MODELS

Train and compare all of the following:

\- K-Nearest Neighbors (KNN)

\- Logistic Regression

\- Decision Tree

\- Random Forest

\- K-Means Clustering

Compare all models using suitable evaluation metrics.

Select the best-performing supervised model.

Save the model as

model.pkl

\---

\# DATASET

Automatically download or use the Crop Recommendation Dataset containing

\- N

\- P

\- K

\- temperature

\- humidity

\- ph

\- rainfall

\- label (crop)

If dataset is unavailable automatically, create instructions to place crop.csv inside the project.

\---

\# PROJECT STRUCTURE

Generate exactly this structure.

OptiCrop/

│── app.py

│── train\_model.py

│── predict.py

│── requirements.txt

│── README.md

│── model.pkl

│── crop.csv

│

├── notebooks/

│ Crop\_Analysis.ipynb

│

├── models/

│ model.pkl

│

├── templates/

│ index.html

│ result.html

│

├── static/

│ css/

│ style.css

│

├── screenshots/

│

└── outputs/

\---

\# DATA ANALYSIS

Create a Jupyter Notebook that performs complete Exploratory Data Analysis.

Include:

Import Libraries

Read Dataset

Dataset Information

Describe Dataset

Shape

Column Types

Missing Values

Duplicate Values

Summary Statistics

Target Distribution

Correlation Matrix

Univariate Analysis

Histogram

Box Plot

Count Plot

Bivariate Analysis

Scatter Plot

Pair Plot

Heatmap

Multivariate Analysis

Feature Relationships

Distribution Analysis

Insights after every graph.

\---

\# DATA PREPROCESSING

Implement

Missing Value Detection

Duplicate Removal

Outlier Detection

Feature Scaling

Feature Selection

Train-Test Split

Random State = 42

Test Size = 20%

\---

\# MODEL TRAINING

Train

KNN

Logistic Regression

Decision Tree

Random Forest

KMeans

Evaluate every model using

Accuracy

Precision

Recall

F1 Score

Confusion Matrix

Classification Report

Create comparison table.

Choose best model.

Save using Pickle.

\---

\# FLASK APPLICATION

Develop a Flask application.

Routes

/

Displays Home Page

/predict

Receives POST request

Predicts crop

Displays Result Page

\---

\# HOME PAGE

Responsive Bootstrap UI

Project Title

Short Description

Input Fields

Nitrogen

Phosphorous

Potassium

Temperature

Humidity

pH

Rainfall

Predict Button

Reset Button

Responsive Layout

Modern Card Design

Green Agricultural Theme

\---

\# RESULT PAGE

Display

Recommended Crop

Prediction Card

Back Button

Beautiful Success UI

\---

\# INPUT VALIDATION

Validate

Empty Fields

Non Numeric Values

Negative Values

Invalid Input

Show user-friendly messages.

\---

\# CSS

Professional UI

Bootstrap

Responsive

Rounded Cards

Soft Shadows

Modern Typography

Green Theme

Hover Effects

Responsive Buttons

\---

\# MODEL PERSISTENCE

Save

model.pkl

Automatically load during prediction.

\---

\# README

Generate a professional README including

Project Description

Features

Technologies

Folder Structure

Installation

Setup

Dataset

How to Run

Screenshots Section

Future Improvements

Contributors

License

\---

\# REQUIREMENTS.TXT

Generate complete requirements file.

\---

\# GITIGNORE

Generate proper Python .gitignore.

\---

\# COMMANDS

Provide terminal commands

Create Virtual Environment

Activate Environment

Install Dependencies

Train Model

Run Flask

Open Browser

\---

\# TESTING

Verify

Dataset Loading

EDA

Preprocessing

Training

Prediction

Flask Application

UI

Model Accuracy

\---

\# EXPECTED OUTPUT

User enters

N

P

K

Temperature

Humidity

pH

Rainfall

↓

Clicks Predict

↓

Flask loads model.pkl

↓

Model predicts crop

↓

Displays

Recommended Crop

Example

Rice

or

Cotton

or

Maize

\---

\# DELIVERABLES

Generate every required file completely.

Do NOT leave placeholders.

Generate complete source code.

Generate complete notebook.

Generate HTML.

Generate CSS.

Generate Flask backend.

Generate ML training code.

Generate prediction module.

Generate README.

Generate requirements.txt.

Generate .gitignore.

Generate Bootstrap UI.

Generate comments throughout the code.

Code must be clean, modular, well-structured, and beginner-friendly.

\---

\# IMPORTANT

Do NOT skip any files.

Do NOT generate partial code.

Do NOT ask follow-up questions.

Generate the entire project from start to finish exactly as specified.

Ensure the project can be cloned, dependencies installed, model trained, and Flask application run locally without additional modifications.