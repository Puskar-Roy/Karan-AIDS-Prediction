from health_pkg import DiseaseModel, Predictor

# 1. Train the model
engine = DiseaseModel()
engine.train(
    "data/disease_prediction_dataset_generated_v2.csv",
    "data/medicine_recommendation_dataset_generated_v2.csv"
)

agent = Predictor(engine)

# 2. Take user input from terminal
user_input = input(
    "Enter symptoms (comma separated, e.g. headache, dizziness): "
)

# Convert input string → list
symptoms = [s.strip() for s in user_input.split(",")]

# 3. Prediction
disease = agent.get_diagnosis(symptoms)
meds = agent.get_medicines(disease)

print("\nPrediction:", disease)
print("Recommended Medicines:", meds)
