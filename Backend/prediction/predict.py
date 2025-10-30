import sys
import json
import joblib
import os

# Get the directory of the current script
base_dir = os.path.dirname(os.path.abspath(__file__))

# Load model and encoders using absolute path
model = joblib.load(os.path.join(base_dir, "rf_model.pkl"))
encoders = joblib.load(os.path.join(base_dir, "rf_encoders.pkl"))

# Read JSON input
input_data = json.loads(sys.stdin.read())

try:
    # Encode categorical features
    encoded = [
        encoders['District Name'].transform([input_data['District Name']])[0],
        encoders['Market Name'].transform([input_data['Market Name']])[0],
        encoders['Commodity'].transform([input_data['Commodity']])[0],
        encoders['Variety'].transform([input_data['Variety']])[0],
        encoders['Grade'].transform([input_data['Grade']])[0],
        input_data['day'],
        input_data['month'],
        input_data['year']
    ]

    # Predict
    prediction = model.predict([encoded])[0]

    # Output result
    result = {
        "Min Price": round(prediction[0], 2),
        "Max Price": round(prediction[1], 2),
        "Modal Price": round(prediction[2], 2)
    }
    print(json.dumps(result))

except Exception as e:
    print(json.dumps({"error": str(e)}))
