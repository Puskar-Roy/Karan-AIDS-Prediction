
import pandas as pd
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.naive_bayes import MultinomialNB

class DiseaseModel:
    def __init__(self):
        self.mlb = MultiLabelBinarizer()
        self.model = MultinomialNB(alpha=1.0)
        self.disease_medicine_map = {}

    def train(self, disease_csv, medicine_csv):
        df = pd.read_csv(disease_csv)[["symptoms", "disease"]]
        df["symptoms"] = df["symptoms"].str.lower().str.strip().str.split(",").apply(lambda x: [s.strip() for s in x])
        X = self.mlb.fit_transform(df["symptoms"])
        y = df["disease"]
        self.model.fit(X, y)

        med_df = pd.read_csv(medicine_csv)
        self.disease_medicine_map = med_df.groupby("disease")["medicine"].apply(list).to_dict()
        return self
