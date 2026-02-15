import joblib
import numpy as np

# Load trained model
model = joblib.load("water_model.pkl")

print("----- Water Potability Prediction System -----")

ph = float(input("Enter pH value: "))
hardness = float(input("Enter Hardness: "))
solids = float(input("Enter Solids (TDS): "))
chloramines = float(input("Enter Chloramines: "))
sulfate = float(input("Enter Sulfate: "))
conductivity = float(input("Enter Conductivity: "))
organic_carbon = float(input("Enter Organic Carbon: "))
trihalomethanes = float(input("Enter Trihalomethanes: "))
turbidity = float(input("Enter Turbidity: "))

# Create input array
input_data = np.array([[ph, hardness, solids, chloramines, sulfate,
                        conductivity, organic_carbon,
                        trihalomethanes, turbidity]])

# Predict
prediction = model.predict(input_data)

# Output result
if prediction[0] == 1:
    print("\nResult: Water is SAFE for drinking (Potable)")
else:
    print("\nResult: Water is NOT SAFE for drinking")
