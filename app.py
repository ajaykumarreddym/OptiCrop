from flask import Flask, render_template, request
from predict import predict_crop

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    """Displays Home Page."""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Receives POST request, predicts crop, and displays Result Page."""
    if request.method == 'POST':
        try:
            # Retrieve values from form
            N = request.form['nitrogen']
            P = request.form['phosphorous']
            K = request.form['potassium']
            temperature = request.form['temperature']
            humidity = request.form['humidity']
            ph = request.form['ph']
            rainfall = request.form['rainfall']
            
            # Input validation: check for empty fields
            if not all([N, P, K, temperature, humidity, ph, rainfall]):
                error = "All fields are required. Please fill in every field."
                return render_template('index.html', error=error)
            
            # Input validation: parse to numeric and check for negative values
            N = float(N)
            P = float(P)
            K = float(K)
            temperature = float(temperature)
            humidity = float(humidity)
            ph = float(ph)
            rainfall = float(rainfall)
            
            if any(val < 0 for val in [N, P, K, humidity, ph, rainfall]):
                error = "Soil parameters (except temperature) cannot be negative."
                return render_template('index.html', error=error)
            
            # Predict top crops
            predictions = predict_crop(N, P, K, temperature, humidity, ph, rainfall)
            
            # Format predictions
            formatted_predictions = [str(p).capitalize() for p in predictions]
            
            return render_template('result.html', predictions=formatted_predictions)

        except ValueError:
            error = "Invalid input: Please enter numeric values only."
            return render_template('index.html', error=error)
        except Exception as e:
            error = f"An error occurred: {str(e)}"
            return render_template('index.html', error=error)
    
    return render_template('index.html')

if __name__ == "__main__":
    app.run(debug=True, port=5000)
