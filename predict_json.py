import sys
import json
import joblib
import pandas as pd
import numpy as np

# Load the saved model components
try:
    data = joblib.load("disease_predictor.pkl")
    model = data["model"]
    mlb = data["mlb"]
    disease_medicine_map = data["disease_medicine_map"]
except FileNotFoundError:
    print(json.dumps({"error": "Model file 'disease_predictor.pkl' not found. Please run 'train_and_save.py' first."}))
    sys.exit(1)
except Exception as e:
    print(json.dumps({"error": str(e)}))
    sys.exit(1)

def get_diagnosis(symptoms_list):
    # Preprocess symptoms: lower case and strip
    processed_symptoms = [s.lower().strip() for s in symptoms_list]
    # Transform using the loaded MultiLabelBinarizer
    # Note: simple ignore of unknown symptoms or just passing them (mlb handles unknowns if set, usually errors or ignores)
    # scikit-learn's MLB throws error for unknown labels by default on transform? 
    # Actually MLB.transform expects labels to be known. 
    # Safe way: filter symptoms that are in mlb.classes_
    valid_symptoms = [s for s in processed_symptoms if s in mlb.classes_]
    
    if not valid_symptoms:
        return None
        
    encoded = mlb.transform([valid_symptoms])
    prediction = model.predict(encoded)[0]
    return prediction

def get_medicines(disease):
    if disease not in disease_medicine_map:
        return ["Consult Doctor"]
    
    raw_list = disease_medicine_map[disease]
    medicines = []
    # Logic copied from Predictor class
    for combo in raw_list:
        if isinstance(combo, str):
            for med in combo.split(","):
                medicines.append(med.strip())
        else:
             medicines.append(str(combo))
             
    return list(dict.fromkeys(medicines))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({"error": "No symptoms provided"}))
        sys.exit(1)
        
    input_data = sys.argv[1]
    
    # Try to parse as JSON list, otherwise split by comma
    try:
        symptoms = json.loads(input_data)
        if not isinstance(symptoms, list):
             symptoms = [str(s) for s in input_data.split(",")]
    except:
        symptoms = [str(s) for s in input_data.split(",")]
        
    disease = get_diagnosis(symptoms)
    
    if disease:
        medicines = get_medicines(disease)
        result = {
            "disease": disease,
            "medicines": medicines,
            "symptoms_processed": symptoms
        }
    else:
        result = {
            "disease": "Unknown",
            "medicines": ["Consult Doctor"],
            "note": "No matching symptoms found in model knowledge base."
        }
        
    print(json.dumps(result))
