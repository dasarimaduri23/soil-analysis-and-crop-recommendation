import streamlit as st
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# Load the CSV data
df = pd.read_csv('crop_yield_prediction.csv')

# Extract the features (independent variables) and labels (dependent variable)
X = df[['ph', 'Nitrogen', 'Phosphorus', 'Potassium', 'Temperature', 'Rainfall']]
y = df['Soil_Type']

# Initialize Random Forest Classifier
clf = RandomForestClassifier()

# Fit the classifier on the data
clf.fit(X, y)

# Function to predict soil type
def predict_soil_type(features):
    prediction = clf.predict([features])  # Predict soil type
    return prediction[0]

# Static crop percentages based on soil type
crop_percentages = {
    'Loamy': {
        'Wheat': 75,
        'Corn': 60,
        'Rice': 50,
        'Mirchi': 70
    },
    'Clayey': {
        'Wheat': 50,
        'Corn': 40,
        'Rice': 70,
        'Mirchi': 30
    },
    'Sandy Loam': {
        'Wheat': 55,
        'Corn': 65,
        'Rice': 45,
        'Mirchi': 60
    },
}

# Static soil recommendations for each soil type
soil_recommendations = {
    "Loamy": "Loamy soil is ideal for growing crops like Wheat, Corn, and Mirchi.",
    "Clayey": "Clayey soil is ideal for growing Rice.",
    "Sandy Loam": "Sandy Loam soil is ideal for growing Corn and Mirchi."
}

# Static crop information
crop_soil_info = {
    'Wheat': "Loamy soil with a pH of 6.0 to 7.0 is ideal for Wheat.",
    'Corn': "Corn grows well in loamy or sandy loam soils with a pH of 5.8 to 7.0.",
    'Rice': "Rice grows best in clayey soil, with good water retention and a pH of 5.5 to 7.0.",
    'Mirchi': "Mirchi (Chili) thrives in well-drained, sandy loam soil with a pH of 6.0 to 7.0."
}

# Streamlit UI
st.title("Soil Type and Crop Prediction App")

# Sidebar for navigation
page = st.sidebar.radio("Navigation", ["Home", "Prediction", "About"])

if page == "Home":
    st.subheader("Welcome to the Soil Type and Crop Prediction App")
    st.write("This app predicts the soil type and suitable crops based on the input features.")
    st.image('water.jpeg')  # Replace with a valid image path if you want to add an image

elif page == "Prediction":
    st.subheader("Soil Type Prediction and Crop Recommendation")

    # Sidebar for user input
    st.sidebar.header('Input Features')
    ph = st.number_input('pH', min_value=0.0, max_value=14.0, value=6.5, step=0.1)
    N = st.number_input('Nitrogen (N)', min_value=0.0, max_value=200.0, value=100.0, step=1.0)
    P = st.number_input('Phosphorus (P)', min_value=0.0, max_value=300.0, value=250.0, step=1.0)
    K = st.number_input('Potassium (K)', min_value=0.0, max_value=400.0, value=300.0, step=1.0)
    temperature = st.number_input('Temperature (°C)', min_value=0.0, max_value=50.0, value=25.0, step=0.1)
    rainfall = st.number_input('Rainfall (mm)', min_value=0.0, max_value=500.0, value=150.0, step=1.0)

    # Prediction button
    if st.sidebar.button('Predict'):
        features = [ph, N, P, K, temperature, rainfall]
        predicted_soil = predict_soil_type(features)  # Predict soil type
        st.write(f'Predicted Soil Type: **{predicted_soil}**')  # Display soil type

        # Display crop percentages based on the predicted soil type
        st.subheader('Crop Percentages for Predicted Soil')
        crop_percentages_for_soil = crop_percentages.get(predicted_soil, {})
        for crop, percentage in crop_percentages_for_soil.items():
            st.write(f"{crop}: {percentage}%")

        # Determine the best crop based on the highest percentage
        best_crop = max(crop_percentages_for_soil, key=crop_percentages_for_soil.get)
        st.subheader('Best Crop for the Predicted Soil')
        st.write(f"**{best_crop}**")

        # Display soil information for the best crop
        st.subheader('Soil Recommendation for the Best Crop')
        st.write(crop_soil_info.get(best_crop, "Soil information not available for this crop."))

        # Display recommendations for the predicted soil type
        st.subheader('Soil Recommendations for the Predicted Soil Type')
        st.write(soil_recommendations.get(predicted_soil, "No recommendations available for this soil type."))

elif page == "About":
    st.subheader("About Soil Type and Crop Prediction App")
    st.write("This app predicts the soil type and suggests the best crops based on user input.")
    st.write("It uses a Random Forest Classifier to predict soil type and provides recommendations for suitable crops.")
