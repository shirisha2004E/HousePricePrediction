import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import pickle

def generate_data():
    # Create synthetic housing data
    np.random.seed(42)
    size = 500
    
    data = {
        'area': np.random.randint(500, 5000, size),
        'bedrooms': np.random.randint(1, 6, size),
        'bathrooms': np.random.randint(1, 4, size),
        'stories': np.random.randint(1, 5, size),
        'parking': np.random.randint(0, 3, size),
    }
    
    # Create price based on features with some noise
    data['price'] = (
        data['area'] * 1000 + 
        data['bedrooms'] * 50000 + 
        data['bathrooms'] * 30000 + 
        data['stories'] * 100000 + 
        data['parking'] * 20000 + 
        np.random.normal(0, 50000, size))
    
    df = pd.DataFrame(data)
    df.to_csv('house_data.csv', index=False)
    return df

def train_model():
    # Generate or load data
    try:
        df = pd.read_csv('house_data.csv')
    except:
        df = generate_data()
    
    X = df[['area', 'bedrooms', 'bathrooms', 'stories', 'parking']]
    y = df['price']
    
    # Train model
    model = LinearRegression()
    model.fit(X, y)
    
    return model

if __name__ == '__main__':
    model = train_model()
    # Save the model
    with open('house_model.pkl', 'wb') as f:
        pickle.dump(model, f)
    print("Model trained and saved successfully!")