import joblib
from pathlib import Path
import pandas as pd
from django.conf import settings

MODEL_PATH = (
    Path(settings.BASE_DIR) / "fuel_consumption_model.pkl"
)

model = joblib.load(MODEL_PATH)


def predict_fuel_consumption(vehicle):
    data = pd.DataFrame([{
        "Model Year": vehicle["model_year"],
        "Make": vehicle["make"],
        "Model": vehicle["model"],
        "Vehicle Class": vehicle["vehicle_class"],
        "Engine Size(L)": vehicle["engine_size"],
        "Cylinders": vehicle["cylinders"],
        "Transmission": vehicle["transmission"],
        "Fuel Type": vehicle["fuel_type"],
    }])

    prediction = model.predict(data)[0]

    return round(max(float(prediction), 0), 2)