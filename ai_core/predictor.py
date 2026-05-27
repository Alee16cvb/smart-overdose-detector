import joblib
import numpy as np
import os

BASE_DIR = os.path.dirname(__file__)

scaler_path = os.path.join(
    BASE_DIR,
    "models",
    "scaler.pkl"
)

model_path = os.path.join(
    BASE_DIR,
    "models",
    "iso_forest_model.pkl"
)

scaler = joblib.load(scaler_path)

model = joblib.load(model_path)

def detectar_riesgo(fc_bpm, edad):

    datos = np.array([[fc_bpm, edad]])

    datos_scaled = scaler.transform(datos)

    pred = model.predict(datos_scaled)

    if pred[0] == -1:
        return {
            "riesgo": "CRITICO",
            "alerta": True
        }

    return {
        "riesgo": "NORMAL",
        "alerta": False
    }

# =====================================================
# PRUEBA DEL MODELO
# =====================================================

resultado = detectar_riesgo(
    fc_bpm=35,
    edad=40
)

print(resultado)