# Disease Prediction System

A machine learning application that predicts diseases based on user-provided symptoms and recommends appropriate medicines.

## Features
- **Disease Prediction**: Uses a Naive Bayes classifier to predict diseases from a list of symptoms.
- **Medicine Recommendation**: Suggests medicines based on the predicted disease.
- **Interactive Mode**: Simple command-line interface for real-time predictions.

## Project Structure
```
Disease_Prediction/
├── data/                               # CSV Datasets
│   ├── disease_prediction_dataset_generated_v2.csv
│   └── medicine_recommendation_dataset_generated_v2.csv
├── health_pkg/                         # Python Package for model logic
├── main.py                             # Interactve script (Train + Predict)
├── train_and_save.py                   # Script to train and save the model (.pkl)
├── setup.py                            # Package setup configuration
└── disease_predictor.pkl               # Saved model file (generated after training)
```

## Prerequisites
- Python 3.x
- pip (Python package installer)

## Installation

1. **Clone or Download the repository.**

2. **Navigate to the project directory:**
   ```bash
   cd "d:\Final Year\Disease_Prediction\Disease_Prediction"
   ```

3. **Create a Virtual Environment (Recommended):**
   ```bash
   python -m venv venv
   ```

4. **Activate the Virtual Environment:**
   - **Windows (PowerShell):**
     ```powershell
     .\venv\Scripts\Activate
     ```
   - **Windows (Command Prompt):**
     ```cmd
     venv\Scripts\activate.bat
     ```
   - **Mac/Linux:**
     ```bash
     source venv/bin/activate
     ```

5. **Install Dependencies:**
   ```bash
   pip install pandas numpy scikit-learn joblib
   ```

## Usage

### 1. Interactive Prediction
Run the main script to train the model on-the-fly and make a prediction:
```bash
python main.py
```
**Example Flow:**
1. The script trains the model using data in the `data/` folder.
2. It asks for input: `Enter symptoms (comma separated, e.g. headache, dizziness):`
3. Enter symptoms: `headache, fever, nausea`
4. Result:
   ```
   Prediction: [Predicted Disease Name]
   Recommended Medicines: [List of Medicines]
   ```

### 2. Train and Save Model
To train the model separately and save it as `disease_predictor.pkl` for later use:
```bash
python train_and_save.py
```
This will create (or overwrite) the `disease_predictor.pkl` file in your directory.

## Data
The model uses synthetic datasets located in the `data/` directory:
- `disease_prediction_dataset_generated_v2.csv`: Contains mappings of symptoms to diseases.
- `medicine_recommendation_dataset_generated_v2.csv`: Contains mappings of diseases to recommended medicines.

## Node.js API

You can also run a Node.js API to serve predictions over HTTP.

### Setup
1. **Navigate to the API directory:**
   ```bash
   cd node_api
   ```
2. **Install Node dependencies:**
   ```bash
   npm install
   ```

### Running the Server
1. **Ensure your Virtual Environment is activated** (so the server can find the Python libraries).
   ```powershell
   # From the project root
   .\venv\Scripts\Activate
   ```
2. **Start the server:**
   ```bash
   node node_api/server.js
   ```
   The server will start at `http://localhost:3000`.

### API Usage
**Endpoint:** `POST /predict`
**Body:** JSON object with `symptoms` array.

**Example Request (using curl):**
```bash
curl -X POST http://localhost:3000/predict -H "Content-Type: application/json" -d "{\"symptoms\": [\"headache\", \"fever\"]}"
```

**Example Response:**
```json
{
    "disease": "Seasonal Flu",
    "medicines": ["Paracetamol", "Antihistamines"],
    "symptoms_processed": ["headache", "fever"]
}
```
