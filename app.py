from flask import Flask, render_template, request, redirect, url_for, jsonify, session, flash
import joblib
import pandas as pd
import numpy as np
from pymongo import MongoClient
import bcrypt
from bson.objectid import ObjectId
import pdfkit

# Local module imports
from disease_symptom_map import disease_symptom_map
from disease_details import disease_info

path_wkhtmltopdf = r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
config = pdfkit.configuration(wkhtmltopdf=path_wkhtmltopdf)



app = Flask(__name__, static_folder='static', template_folder='templates')
app.secret_key = "m00913057"
model = joblib.load("model.pkl")

client = MongoClient("mongodb+srv://ep04:eliaspaul2004@cluster0.iotzr.mongodb.net/")  # Change this if using Atlas or different port
db = client["PetPulse"]
users_collection = db["registered_users"]
symptom_history = db["symptom_history"] 

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/symptom-checker', methods=['GET', 'POST'])
def symptom_checker():
    # Checks if the user is logged in. If not, redirects home.
    if "user" not in session:
        flash("Please log in to access the Pet Diagnostic Assistant.", "error")
        return redirect(url_for("home"))

    prediction = None
    explanation = None
    confidence_level = None
    disease_meta = {}

    if request.method == 'POST':
        pet_name = request.form.get("Pet_Name")

        # Collects input from the form
        data = {
            'Pet_Name': pet_name,
            'Animal_Type': request.form.get('Animal_Type'),
            'Breed': request.form.get('Breed'),
            'Age': int(request.form.get('Age')),
            'Gender': request.form.get('Gender'),
            'Symptom_1': request.form.get('Symptom_1'),
            'Symptom_2': request.form.get('Symptom_2'),
            'Symptom_3': request.form.get('Symptom_3'),
            'Symptom_4': request.form.get('Symptom_4'),
            'Duration_Days': int(request.form.get('Duration_Days')),
            'Appetite_Loss': int(bool(request.form.get('Appetite_Loss'))),
            'Vomiting': int(bool(request.form.get('Vomiting'))),
            'Diarrhea': int(bool(request.form.get('Diarrhea'))),
            'Coughing': int(bool(request.form.get('Coughing'))),
            'Labored_Breathing': int(bool(request.form.get('Labored_Breathing'))),
            'Lameness': int(bool(request.form.get('Lameness'))),
            'Skin_Lesions': int(bool(request.form.get('Skin_Lesions'))),
            'Nasal_Discharge': int(bool(request.form.get('Nasal_Discharge'))),
            'Eye_Discharge': int(bool(request.form.get('Eye_Discharge')))
        }

        input_df = pd.DataFrame([data])
        prediction = model.predict(input_df)[0]

        selected_symptoms = set()
        for i in range(1, 5):
            sym = request.form.get(f"Symptom_{i}")
            if sym and sym != "No Symptom":
                selected_symptoms.add(sym)

        binary_symptoms = ['Appetite_Loss', 'Vomiting', 'Diarrhea', 'Coughing', 'Labored_Breathing',
                           'Lameness', 'Skin_Lesions', 'Nasal_Discharge', 'Eye_Discharge']
        for bs in binary_symptoms:
            if request.form.get(bs):
                selected_symptoms.add(bs.replace('_', ' '))

        # Saves to MongoDB if logged in
        db["symptom_history"].insert_one({
            "user_email": session["user"]["email"],
            "pet_name": pet_name,
            "animal_type": request.form.get('Animal_Type'), 
            "prediction": prediction,
            "symptoms": list(selected_symptoms),
            "timestamp": pd.Timestamp.now()
        })

        expected = disease_symptom_map.get(prediction, set())
        if not expected:
            explanation = "No reference symptoms available for this condition."
            confidence_level = "No reference"
        else:
            intersection = selected_symptoms & expected
            union = selected_symptoms | expected
            match_count = len(intersection)
            match_ratio = match_count / len(union)

            if selected_symptoms.issubset(expected) or match_ratio >= 0.75:
                confidence = "Very confident"
            elif match_ratio >= 0.4:
                confidence = "Most likely"
            else:
                confidence = "Uncertain"

            confidence_level = confidence

            mismatches = selected_symptoms - expected
            if mismatches:
                explanation = f"{confidence}: {prediction} — based on {match_count} matching symptom(s). However, the following symptoms are less typical: {', '.join(mismatches)}."
            else:
                explanation = f"{confidence}: {prediction} — all key symptoms match."

        disease_meta = disease_info.get(prediction, {
            "severity": "Unknown",
            "recommendation": "No guidance available.",
            "description": "No description available for this disease."
        })

    # Render the template for both GET and POST requests.
    return render_template(
        "symptom-checker.html",
        prediction=prediction,
        explanation=explanation,
        confidence_level=confidence_level,
        disease_meta=disease_meta 
    )


@app.route('/register', methods=['POST'])
def register():
    name = request.form.get("name")
    email = request.form.get("email")
    password = request.form.get("password")

    if not name or not email or not password:
        return "", 400

    email = email.lower()

    if len(password) < 8:
        return "", 422

    if users_collection.find_one({"email": email}):
        return "", 409

    hashed_pw = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

    users_collection.insert_one({
        "name": name,
        "email": email,
        "password": hashed_pw
    })

    # Auto-login newly registered user
    session["user"] = {"name": name, "email": email}

    return "", 201


@app.route('/login', methods=['POST'])
def login():
    email = request.form.get("email")
    password = request.form.get("password")

    user = users_collection.find_one({"email": email})
    if not user:
        return "", 404  # user not found

    if not bcrypt.checkpw(password.encode('utf-8'), user['password']):
        return "", 401  # incorrect password

    session["user"] = {"name": user["name"], "email": user["email"]}
    return "", 200  # success

# Profile route: accessible only if logged in
@app.route('/profile')
def profile():
    if "user" not in session:
        flash("Please log in first.", "error")
        return redirect(url_for("home"))

    user = session["user"]
    # Convert the cursor to a list for proper template handling
    history = list(db["symptom_history"].find({"user_email": user["email"]}).sort("timestamp", -1))

    return render_template("profile.html", user=user, history=history)


# Logout route (optional)
@app.route('/logout')
def logout():
    session.pop("user", None)
    flash("You have been logged out.", "success")
    return redirect(url_for("home"))


@app.route('/update-profile-image', methods=['POST'])
def update_profile_image():
    if "user" not in session:
        return jsonify({"status": "error", "message": "User not logged in"}), 401

    data = request.get_json()
    profile_image = data.get("profile_image")
    if not profile_image:
        return jsonify({"status": "error", "message": "No image provided"}), 400

    # Update the session user data with the chosen image filename.
    session["user"]["profile_image"] = profile_image
    session.modified = True  # Mark the session as modified so the changes persist
    return jsonify({"status": "success", "profile_image": profile_image})

@app.route('/download-report/<record_id>')
def download_report(record_id):
    if "user" not in session:
        flash("Please log in first.", "error")
        return redirect(url_for("home"))
    
    # Get the record from the DB using the record_id
    record = db["symptom_history"].find_one({"_id": ObjectId(record_id)})
    if not record:
        flash("Record not found.", "error")
        return redirect(url_for("profile"))
    
    # Create HTML content for the report using a template
    html_content = render_template("report_template.html", record=record)
    
    # Generate the PDF with the configuration so wkhtmltopdf is located properly
    pdf = pdfkit.from_string(html_content, False, configuration=config)

    
    # Create a response with PDF data and set headers for download
    response = app.response_class(pdf, mimetype='application/pdf')
    response.headers['Content-Disposition'] = f'attachment; filename=report_{record_id}.pdf'
    return response

if __name__ == '__main__':
    app.run(debug=True)