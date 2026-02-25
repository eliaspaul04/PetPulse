import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.metrics import accuracy_score, classification_report
import joblib

# Loads your dataset
df = pd.read_csv("data/corrected_dataset.csv")

target = 'Disease_Prediction'
features = [
    'Animal_Type', 'Breed', 'Age', 'Gender',
    'Symptom_1', 'Symptom_2', 'Symptom_3', 'Symptom_4',
    'Duration_Days', 'Appetite_Loss', 'Vomiting', 'Diarrhea',
    'Coughing', 'Labored_Breathing', 'Lameness', 'Skin_Lesions',
    'Nasal_Discharge', 'Eye_Discharge'
]

X = df[features]
y = df[target]

# Specifies which columns are categorical and which are numeric.
categorical_features = ['Animal_Type', 'Breed', 'Gender', 
                        'Symptom_1', 'Symptom_2', 'Symptom_3', 'Symptom_4']
numeric_features = ['Age', 'Duration_Days', 'Appetite_Loss', 'Vomiting', 'Diarrhea',
                    'Coughing', 'Labored_Breathing', 'Lameness', 'Skin_Lesions',
                    'Nasal_Discharge', 'Eye_Discharge']

# Creates a ColumnTransformer: one-hot encode categorical features and passthrough numeric features.
preprocessor = ColumnTransformer(
    transformers=[
        ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features),
        ('num', 'passthrough', numeric_features)
    ]
)

# Creates a pipeline that first transforms the data and then trains a classifier.
clf = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('classifier', RandomForestClassifier(random_state=42))
])

# Splits the dataset into training and test sets.
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Trains the model
clf.fit(X_train, y_train)

# Evaluates the model on the test set
y_pred = clf.predict(X_test)
print("Accuracy on test set:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# Saves the trained model to a file
joblib.dump(clf, "model.pkl")
print("Model saved to model.pkl")
