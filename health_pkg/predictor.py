
class Predictor:
    def __init__(self, trained_model):
        self.engine = trained_model

    def get_diagnosis(self, symptoms):
        symptoms = [s.lower().strip() for s in symptoms]
        encoded = self.engine.mlb.transform([symptoms])
        return self.engine.model.predict(encoded)[0]

    def get_medicines(self, disease):
        if disease not in self.engine.disease_medicine_map:
            return ["Consult Doctor"]
        raw_list = self.engine.disease_medicine_map[disease]
        medicines = []
        for combo in raw_list:
            for med in combo.split(","):
                medicines.append(med.strip())
        return list(dict.fromkeys(medicines))
