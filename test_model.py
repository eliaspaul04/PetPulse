import pandas as pd
import joblib

# Loads the saved model
clf = joblib.load("model.pkl")

def predict_disease(sample):
    """
    Predicts the disease for a single sample.
    
    The sample should be a dictionary with keys:
      - Animal_Type, Breed, Age, Gender,
      - Symptom_1, Symptom_2, Symptom_3, Symptom_4,
      - Duration_Days, Appetite_Loss, Vomiting, Diarrhea,
      - Coughing, Labored_Breathing, Lameness, Skin_Lesions,
      - Nasal_Discharge, Eye_Discharge
    """
    sample_df = pd.DataFrame([sample])
    prediction = clf.predict(sample_df)
    return prediction[0]

if __name__ == "__main__":
    sample_input = {
        "Animal_Type": "Cow",
        "Breed": "Holstein",
        "Age": 5,
        "Gender": "Female",
        "Symptom_1": "Appetite Loss",  
        "Symptom_2": "Fever",  
        "Symptom_3": "Lethargy",
        "Symptom_4": "No Symptom",
        "Duration_Days": 3,
        "Appetite_Loss": 1,       
        "Vomiting": 0,
        "Diarrhea": 1,
        "Coughing": 0,
        "Labored_Breathing": 0,
        "Lameness": 1,
        "Skin_Lesions": 0,
        "Nasal_Discharge": 0,
        "Eye_Discharge": 1
    }
    predicted_disease = predict_disease(sample_input)
    print("Predicted Disease:", predicted_disease)
