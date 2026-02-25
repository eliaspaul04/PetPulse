import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, cross_val_score, learning_curve
from sklearn.ensemble import RandomForestClassifier
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

# Load your updated dataset
df = pd.read_csv("data/corrected_dataset.csv")

# Define features and target
features = [
    'Animal_Type', 'Breed', 'Age', 'Gender',
    'Symptom_1', 'Symptom_2', 'Symptom_3', 'Symptom_4',
    'Duration_Days', 'Appetite_Loss', 'Vomiting', 'Diarrhea',
    'Coughing', 'Labored_Breathing', 'Lameness', 'Skin_Lesions',
    'Nasal_Discharge', 'Eye_Discharge'
]
target = 'Disease_Prediction'

X = df[features]
y = df[target]

# Define categorical and numeric features
categorical_features = ['Animal_Type', 'Breed', 'Gender', 'Symptom_1', 'Symptom_2', 'Symptom_3', 'Symptom_4']
numeric_features = ['Age', 'Duration_Days', 'Appetite_Loss', 'Vomiting', 'Diarrhea',
                    'Coughing', 'Labored_Breathing', 'Lameness', 'Skin_Lesions',
                    'Nasal_Discharge', 'Eye_Discharge']

# Create a ColumnTransformer for preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features),
        ('num', 'passthrough', numeric_features)
    ]
)

# Define the model pipeline
clf = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('classifier', RandomForestClassifier(random_state=42))
])

#  Cross-Validation to check for overfitting
cv_scores = cross_val_score(clf, X, y, cv=5, scoring='accuracy')
print("Cross-Validation Scores:", cv_scores)
print("Mean CV Score:", np.mean(cv_scores))

# Learning Curve Plot
train_sizes, train_scores, validation_scores= learning_curve(
    clf, X, y, cv=5, #split into 5 folds
    train_sizes=np.linspace(0.1, 1.0, 10), 
    scoring='accuracy'
)

train_scores_mean = np.mean(train_scores, axis=1)
validation_scores_mean = np.mean(validation_scores, axis=1)

plt.figure(figsize=(8, 6))
plt.plot(train_sizes, train_scores_mean, 'o-', color="r", label="Training Score")
plt.plot(train_sizes, validation_scores_mean, 'o-', color="g", label="Validation Score")
plt.xlabel("Training Examples")
plt.ylabel("Accuracy")
plt.title("Learning Curve")
plt.legend(loc="best")
plt.grid(True)
plt.show()
