import os
import numpy as np
import mysql.connector
from flask import Flask, render_template, request, redirect, url_for, flash, session
from werkzeug.utils import secure_filename
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change_this_in_production")

# ── CONFIG ─────────────────────────────────────────────
UPLOAD_FOLDER = "static/uploads"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

model = load_model("model/vgg16_skin_cancer.h5")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ── DB ────────────────────────────────────────────────
def get_db_connection():
    return mysql.connector.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        user=os.environ.get("DB_USER", "root"),
        password=os.environ.get("DB_PASSWORD", ""),
        database=os.environ.get("DB_NAME", "skin_cancer_db")
    )


# ── UTILS ─────────────────────────────────────────────
def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def predict_skin_cancer(img_path):
    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0) / 255.0

    prediction = model.predict(img_array)[0][0]

    if prediction >= 0.5:
        return "Malignant", float(prediction)
    else:
        return "Benign", float(1 - prediction)


# ── LOGIN ─────────────────────────────────────────────
@app.route("/", methods=["GET", "POST"])
def login():
    if "user" in session:
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
        user = cursor.fetchone()
        cursor.close()
        conn.close()

        if user and user["password"].strip() == password:
            session["user"] = username
            return redirect(url_for("dashboard"))

        flash("Nom d'utilisateur ou mot de passe incorrect.", "danger")

    return render_template("login.html")


# ── DASHBOARD ─────────────────────────────────────────
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT COUNT(DISTINCT name) AS total FROM patients")
    total_patients = cursor.fetchone()["total"]

    cursor.execute("SELECT COUNT(*) AS today FROM patients WHERE DATE(created_at) = CURDATE()")
    analyses_today = cursor.fetchone()["today"]

    cursor.execute("SELECT COUNT(*) AS malignant FROM patients WHERE result = 'Malignant'")
    malignant_count = cursor.fetchone()["malignant"]

    cursor.close()
    conn.close()

    return render_template(
        "dashboard.html",
        total_patients=total_patients,
        analyses_today=analyses_today,
        malignant_count=malignant_count
    )


# ── PREDICT ───────────────────────────────────────────
@app.route("/predict", methods=["GET", "POST"])
def predict():
    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        age = request.form.get("age", "").strip()
        file = request.files.get("image")

        if not name or not age:
            flash("Veuillez remplir tous les champs.", "warning")
            return redirect(url_for("predict"))

        if not file or file.filename == "":
            flash("Veuillez sélectionner une image.", "warning")
            return redirect(url_for("predict"))

        if not allowed_file(file.filename):
            flash("Format non supporté.", "warning")
            return redirect(url_for("predict"))

        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        file.save(file_path)

        result, prob = predict_skin_cancer(file_path)
        img_path_html = "/" + file_path.replace("\\", "/")

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO patients (name, age, result, probability, image_path) VALUES (%s, %s, %s, %s, %s)",
            (name, int(age), result, prob, img_path_html)
        )
        conn.commit()
        cursor.close()
        conn.close()

        return render_template(
            "result.html",
            result=result,
            prob=round(prob * 100, 2),
            img=img_path_html,
            name=name,
            age=age
        )

    return render_template("predict.html")


# ── PATIENTS ─────────────────────────────────────────
@app.route("/patients")
def patients():
    if "user" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM patients ORDER BY created_at DESC")
    patients_list = cursor.fetchall()
    cursor.close()
    conn.close()

    return render_template("patients.html", patients=patients_list)


# ── LOGOUT ────────────────────────────────────────────
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))


# ── RUN ───────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True)