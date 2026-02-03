import pandas as pd
import joblib
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.naive_bayes import MultinomialNB

# ==============================
# LOAD DISEASE DATA
# ==============================
disease_df = pd.read_csv("data/disease_prediction_dataset_generated_v2.csv")
disease_df = disease_df[["symptoms", "disease"]]

disease_df["symptoms"] = (
    disease_df["symptoms"]
    .str.lower()
    .str.strip()
    .str.split(",")
    .apply(lambda x: [s.strip() for s in x])
)

# Encode symptoms
mlb = MultiLabelBinarizer()
X = mlb.fit_transform(disease_df["symptoms"])
y = disease_df["disease"]

# Train model
model = MultinomialNB(alpha=1.0)
model.fit(X, y)

# ==============================
# LOAD MEDICINE DATA
# ==============================
medicine_df = pd.read_csv("data/medicine_recommendation_dataset_generated_v2.csv")
disease_medicine_map = (
    medicine_df.groupby("disease")["medicine"]
    .apply(list)
    .to_dict()
)

# ==============================
# SAVE EVERYTHING AS PKL
# ==============================
joblib.dump(
    {
        "model": model,
        "mlb": mlb,
        "disease_medicine_map": disease_medicine_map
    },
    "disease_predictor.pkl"
)

print("✅ Model saved as disease_predictor.pkl")
