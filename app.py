from flask import Flask, render_template, request
import pickle
import numpy as np
from model import train_model  # Import the training function

app = Flask(__name__)

# Load or train the model
try:
    with open('house_model.pkl', 'rb') as f:
        model = pickle.load(f)
except:
    print("Model not found. Training new model...")
    model = train_model()
    with open('house_model.pkl', 'wb') as f:
        pickle.dump(model, f)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['GET', 'POST'])
def predict():
    if request.method == 'POST':
        # Get form data
        area = float(request.form['area'])
        bedrooms = int(request.form['bedrooms'])
        bathrooms = int(request.form['bathrooms'])
        stories = int(request.form['stories'])
        parking = int(request.form['parking'])
        
        # Make prediction
        features = np.array([[area, bedrooms, bathrooms, stories, parking]])
        predicted_price = model.predict(features)[0]
        
        return render_template('result.html', 
                             price=round(predicted_price, 2),
                             area=area,
                             bedrooms=bedrooms,
                             bathrooms=bathrooms,
                             stories=stories,
                             parking=parking)
    
    return render_template('predict.html')

if __name__ == '__main__':
    app.run(debug=True)