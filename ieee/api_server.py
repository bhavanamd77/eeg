<<<<<<< HEAD
# from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel
# import joblib
# import numpy as np
# import os

# # Path to the trained model
# MODEL_PATH = r"D:\ieee\models\model_eeg_active.pkl"

# # Try to load the model
# if os.path.exists(MODEL_PATH):
#     model = joblib.load(MODEL_PATH)
#     print("✅ Model loaded successfully.")
# else:
#     model = None
#     print(f"⚠️ Model file not found at {MODEL_PATH}. Please train and save the model.")

# # Define the input data structure
# class Features(BaseModel):
#     data: list  # List of feature values

# app = FastAPI()

# @app.post("/predict")
# def predict(features: Features):
#     if model is None:
#         raise HTTPException(status_code=500, detail="Model not loaded. Please check the model path.")
    
#     X = np.array(features.data).reshape(1, -1)
#     pred = model.predict(X)[0]
#     return {"attentive": bool(pred), "raw_prediction": int(pred)}

# @app.get("/")
# def root():
#     return {"status": "API running"}



from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import numpy as np
import os

# Path to the trained model
MODEL_PATH = "models/model_eeg_active.pkl"

# Try to load the model
if os.path.exists(MODEL_PATH):
    model = joblib.load(MODEL_PATH)
    print("✅ Model loaded successfully.")
else:
    model = None
    print(f"⚠️ Model file not found at {MODEL_PATH}. Please train and save the model.")

# Define the input data structure
class Features(BaseModel):
    data: list  # List of feature values

app = FastAPI()

@app.post("/predict")
def predict(features: Features):
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded. Please check the model path.")
    
    # Preprocess input
    X = np.array(features.data).reshape(1, -1)
    pred = model.predict(X)[0]
    attentive = bool(pred)

    # Simulated IoT logic (just printing for now)
    if not attentive:
        print("💡 IoT Action: Student inattentive → Light ON")   #here you need to put the iot code since
                                                                    #i dont have the hardware to test it please replace the hardware code
    else:
        print("✅ IoT Action: Student attentive → Light remains OFF")

    return {"attentive": attentive, "raw_prediction": int(pred)}

@app.get("/")
def root():
    return {"status": "API running"}
=======
# from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel
# import joblib
# import numpy as np
# import os

# # Path to the trained model
# MODEL_PATH = r"D:\ieee\models\model_eeg_active.pkl"

# # Try to load the model
# if os.path.exists(MODEL_PATH):
#     model = joblib.load(MODEL_PATH)
#     print("✅ Model loaded successfully.")
# else:
#     model = None
#     print(f"⚠️ Model file not found at {MODEL_PATH}. Please train and save the model.")

# # Define the input data structure
# class Features(BaseModel):
#     data: list  # List of feature values

# app = FastAPI()

# @app.post("/predict")
# def predict(features: Features):
#     if model is None:
#         raise HTTPException(status_code=500, detail="Model not loaded. Please check the model path.")
    
#     X = np.array(features.data).reshape(1, -1)
#     pred = model.predict(X)[0]
#     return {"attentive": bool(pred), "raw_prediction": int(pred)}

# @app.get("/")
# def root():
#     return {"status": "API running"}



from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import numpy as np
import os

# Path to the trained model
MODEL_PATH = "models/model_eeg_active.pkl"

# Try to load the model
if os.path.exists(MODEL_PATH):
    model = joblib.load(MODEL_PATH)
    print("✅ Model loaded successfully.")
else:
    model = None
    print(f"⚠️ Model file not found at {MODEL_PATH}. Please train and save the model.")

# Define the input data structure
class Features(BaseModel):
    data: list  # List of feature values

app = FastAPI()

@app.post("/predict")
def predict(features: Features):
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded. Please check the model path.")
    
    # Preprocess input
    X = np.array(features.data).reshape(1, -1)
    pred = model.predict(X)[0]
    attentive = bool(pred)

    # Simulated IoT logic (just printing for now)
    if not attentive:
        print("💡 IoT Action: Student inattentive → Light ON")   #here you need to put the iot code since
                                                                    #i dont have the hardware to test it please replace the hardware code
    else:
        print("✅ IoT Action: Student attentive → Light remains OFF")

    return {"attentive": attentive, "raw_prediction": int(pred)}

@app.get("/")
def root():
    return {"status": "API running"}
>>>>>>> 4825a8c6a7f54ff0493e825a0e9268e73109c063
