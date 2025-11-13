import streamlit as st
import numpy as np
from sklearn.ensemble import RandomForestClassifier

# Initialize Random Forest Classifier
clf = RandomForestClassifier()

# Function to predict soil type
def predict_soil_type(features):
    # Training data
    X_train = np.array([
        [6.5, 120, 250, 0.8, 120, 400],
        [7.2, 150, 300, 0.9, 130, 420],
        [5.9, 100, 200, 0.7, 110, 380],
        [6.3, 130, 270, 0.85, 125, 410]
    ])
    y_train = np.array(['Loamy', 'Sandy Loam', 'Clay', 'Sandy Loam'])  # Corrected to match X_train

    # Fit the classifier
    clf.fit(X_train, y_train)
    prediction = clf.predict([features])  # Predict soil type
    return prediction[0]

# Function to calculate crop percentages based on soil type
def calculate_crop_percentages(soil_type):
    if soil_type == "Loamy":
        return {
            'Wheat': np.random.randint(60, 81),
            'Corn': np.random.randint(50, 70),
            'Rice': np.random.randint(40, 60),
            'Mirchi': np.random.randint(50, 80)
        }
    elif soil_type == "Clay":
        return {
            'Wheat': np.random.randint(40, 60),
            'Corn': np.random.randint(30, 50),
            'Rice': np.random.randint(60, 80),
            'Mirchi': np.random.randint(20, 40)
        }
    elif soil_type == "Sandy Loam":
        return {
            'Wheat': np.random.randint(40, 60),
            'Corn': np.random.randint(50, 70),
            'Rice': np.random.randint(30, 50),
            'Mirchi': np.random.randint(50, 70)
        }
    else:
        return {
            'Wheat': np.random.randint(0, 51),
            'Corn': np.random.randint(0, 51),
            'Rice': np.random.randint(0, 51),
            'Mirchi': np.random.randint(0, 51)
        }

# Soil recommendations for each soil type
soil_recommendations = {
    "Loamy": "Loamy soil is ideal for growing crops like Wheat, Corn, and Mirchi.",
    "Clay": "Clay soil is ideal for growing Rice.",
    "Sandy Loam": "Sandy Loam soil is ideal for growing Corn and Mirchi."
}

# Crop information
crop_soil_info = {
    'Wheat': "Loamy soil with a pH of 6.0 to 7.0 is ideal for Wheat.",
    'Corn': "Corn grows well in loamy or sandy loam soils with a pH of 5.8 to 7.0.",
    'Rice': "Rice grows best in clayey soil, with good water retention and a pH of 5.5 to 7.0.",
    'Mirchi': "Mirchi (Chili) thrives in well-drained, sandy loam soil with a pH of 6.0 to 7.0."
}

# Streamlit UI
st.title("Soil Type and Crop Prediction")

# Sidebar for navigation
page = st.sidebar.radio("Navigation", ["Home", "Prediction", "About"])

if page == "Home":
    st.subheader("Welcome to the Soil Type and Crop Prediction")
    st.write("This web predicts the soil type and suitable crops based on the input features.")
    st.image('water.jpeg')  # Replace with a valid image path

elif page == "Prediction":
    st.subheader("Soil Type Prediction and Crop Recommendation")

    # Sidebar for user input
    st.sidebar.header('Input Features')
    ph = st.number_input('pH', min_value=0.0, max_value=14.0, step=0.1)
    N = st.number_input('Nitrogen (N)', min_value=0, max_value=300, step=1)
    P = st.number_input('Phosphorus (P)', min_value=0, max_value=300, step=1)
    K = st.number_input('Potassium (K)', min_value=0, max_value=300, step=1)
    temperature = st.number_input('Temperature (°C)', min_value=-10, max_value=50, step=1)
    rainfall = st.number_input('Rainfall (mm)', min_value=0, max_value=3000, step=10)

    # Prediction button
    if st.sidebar.button('Recommend'):
        features = [ph, N, P, K, temperature, rainfall]
        predicted_soil = predict_soil_type(features)  # Predict soil type
        st.write(f'Predicted Soil Type: *{predicted_soil}*')  # Display soil type

        # Calculate and display crop percentages
        crop_percentages = calculate_crop_percentages(predicted_soil)
        st.subheader('Crop Percentages for Predicted Soil')
        for crop, percentage in crop_percentages.items():
            st.write(f"{crop}: {percentage:.2f}%")

        # Determine the best crop
        best_crop = max(crop_percentages, key=crop_percentages.get)
        st.subheader('Best Crop for the Predicted Soil')
        st.write(f"*{best_crop}*")

        # Display soil information for the best crop
        st.subheader('Soil Recommendation for the Best Crop')
        st.write(crop_soil_info.get(best_crop, "Soil information not available for this crop."))

        # Display recommendations for the predicted soil type
        st.subheader('Soil Recommendations for the Predicted Soil Type')
        st.write(soil_recommendations.get(predicted_soil, "No recommendations available for this soil type."))

elif page == "About":
    st.subheader("About Soil Type and Crop Prediction")
    st.write("This app predicts the soil type and suggests the best crops based on user input.")
    st.write("It uses a Random Forest Classifier to predict soil type and provides recommendations for suitable crops.")